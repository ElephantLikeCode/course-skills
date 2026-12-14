'use strict';
const { test } = require('node:test');
const assert = require('node:assert/strict');
const { spawnSync } = require('node:child_process');
const path = require('node:path');
const cli = path.resolve(__dirname, '../skills/compare-eval-runs/scripts/compare.js');
const { compare } = require(cli);
const sample = name => path.resolve(__dirname, '../examples/predictions', name + '.csv');
function run(a, b, ...options) {
  return compare(['A', 'B', ...options], name => name === 'A' ? a : b);
}

test('the bundled synthetic example reverses and yields valid bounds in both languages', () => {
  for (const lang of ['en', 'zh']) {
    const child = spawnSync(process.execPath, [cli, sample('A'), sample('B'), '--lang', lang], {encoding:'utf8'});
    assert.equal(child.status, 0, child.stderr);
    const output = child.stdout;
    assert.match(output, lang === 'en' ? /ranking flips/ : /排名反转/);
    assert.match(output, /80\/100 .*68\/80 .*\+5/);
    assert.match(output, /72\/80 .*68\/80 .*−5/);
    assert.match(output, /−12 .*\+8/);
    assert.match(output, lang === 'en' ? /fixed 3 errors and introduced 7/ : /改对 3 题，改错 7 题/);
    assert.doesNotMatch(output, /Q0|sample-|\.csv|predictions[\\/]/);
  }
});

test('explicit mappings align rows by ID and never echo values', () => {
  const a = 'ref,key,output,x\nprivateYES,opaqueA,privateYES,"private,text"\nprivateNO,opaqueB,,privateB';
  const b = 'uid,label,res,input\nopaqueB,privateNO,privateNO,privateB\nopaqueA,privateYES,privateNO,"private,text"';
  const text = run(a, b, '--a', 'key,ref,output,x', '--b', 'uid,label,res,input');
  assert.match(text, /Same IDs \| 1\/1 .* 0\/1 .*−100/);
  assert.match(text, /A missed 1, B missed 0/);
  assert.doesNotMatch(text, /private|opaque/);
});

test('blank and absent predictions do not introduce a paired winner', () => {
  const report = run('id,truth,pred\na,x,\nb,x,x', 'id,truth,pred\nc,y,y\na,x,');
  assert.match(report, /No shared predictions/);
  assert.match(report, /both missed 1/);
  assert.match(report, /Same IDs \| — \| — \| —/);
  const blank = run('id,truth,pred\na,x,', 'id,truth,pred\na,x,');
  assert.doesNotMatch(blank, /NaN|Infinity/);
  assert.match(blank, /−100 to \+100/);
});

test('reference conflicts, input conflicts and duplicate IDs block output without echoing rows', () => {
  const a = 'id,truth,pred,input\nprivateID,X,X,privateText';
  for (const [other, reason] of [
    [a.replace(',X,X,', ',Y,X,'), /labels disagree/],
    [a.replace('privateText','privateNew'), /Input text disagrees/],
    [a + '\nprivateID,X,X,privateText', /Duplicate IDs/],
    ['id,truth,pred\nprivateID,X,X', /Map input/],
    ['id,truth,pred\nprivateID,,X', /blank IDs/],
    ['id,id,truth,pred\nprivateID,x,X,X', /CSV quoting/]
  ]) {
    assert.throws(() => run(a, other), error => reason.test(error.message) && !/private/.test(error.message));
  }
});

test('invalid mappings and inaccessible files fail safely', () => {
  const a = 'id,sample_id,truth,pred\na,b,c,c';
  assert.throws(() => run(a, a), /column mapping/);
  assert.throws(() => run(a, a, '--a', 'id,truth,truth'), /column mapping/);
  const child = spawnSync(process.execPath, [cli, sample('privateMissingFile'), sample('B')], {encoding:'utf8'});
  assert.equal(child.status, 1);
  assert.equal(child.stdout, '');
  assert.doesNotMatch(child.stderr, /privateMissingFile|\.csv|predictions[\\/]/);
});
