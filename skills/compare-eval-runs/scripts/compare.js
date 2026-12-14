#!/usr/bin/env node
'use strict';

const fs = require('node:fs');
const { parseCSV, analyze } = require('./engine');
const { parseArgs } = require('node:util');
const usage = 'node compare.js A.csv B.csv [--lang en|zh] [--a id,truth,pred[,input]] [--b id,truth,pred[,input]]';
const roles = [['id', 'sample_id'], ['truth', 'label'], ['pred', 'prediction'], ['input']];

class PublicError extends Error {}

function readCSV(file) {
  const stats = fs.statSync(file);
  if (!stats.isFile() || stats.size > 8 * 1024 * 1024) throw new Error();
  return new TextDecoder('utf-8', { fatal: true }).decode(fs.readFileSync(file));
}

function load(file, side, mapping, read, t) {
  const fail = (en, zh) => { throw new PublicError(side + ' · ' + t(en, zh)); };
  let text, parsed;
  try {
    text = read(file);
  } catch {
    fail('Use a readable UTF-8 file up to 8 MiB.', '请提供可读取且不超过 8 MiB 的 UTF-8 文件。');
  }
  try {
    parsed = parseCSV(text);
  } catch {
    fail('Check CSV quoting, unique headers, row widths and the 50,000-row limit.',
         '请检查 CSV 引号、表头唯一性、列数和 50,000 条记录上限。');
  }
  const { headers, rows } = parsed;
  const indices = mapping !== undefined
    ? mapping.split(',').map(name => headers.indexOf(name.trim()))
    : roles.map((aliases, i) => {
        const found = aliases.map(name => headers.indexOf(name)).filter(index => index >= 0);
        if (i === 3 && !found.length) return null;
        return found.length === 1 ? found[0] : -1;
      }).filter(index => index !== null);
  if (![3, 4].includes(indices.length) || indices.includes(-1) || new Set(indices).size !== indices.length) {
    fail('Check column mapping. Supply unique headers for ID, reference, prediction and optional input.',
         '请检查列映射，依次指定 ID、标准答案、预测和可选输入，列名不能重复。');
  }
  const [id, truth, pred, input] = indices;
  return rows.map(row => ({
    id: row[id], truth: row[truth], pred: row[pred],
    ...(input === undefined ? {} : { input: row[input] })
  }));
}

function percentage(fraction) {
  const n = Math.abs(fraction) * 100;
  return String(n && n < 0.01 ? Number(n.toPrecision(3)) : Number(n.toFixed(2)));
}

function markdown(r, t) {
  const { a, b, p } = r;
  const score = (hits, total) => total ? hits + '/' + total + ' (' + percentage(hits / total) + '%)' : '—';
  const delta = d => d === null ? '—' : (d > 0 ? '+' : d < 0 ? '−' : '') + percentage(d);
  const raw = a.n && b.n ? (b.c * a.n - a.c * b.n) / (a.n * b.n) : null;
  const paired = p.n ? (p.b - p.a) / p.n : null;
  const reversed = p.n && raw * paired < 0;
  const verdict = !p.n ? t('No shared predictions. A paired ranking is unavailable.', '没有共同作答的样本，无法比较排名。')
    : reversed ? t('The ranking flips on shared IDs.', '在共同样本上，排名反转。')
    : paired === 0 ? t('The two runs tie on shared IDs.', '双方在共同样本上打平。')
    : (paired > 0 ? 'B' : 'A') + t(' leads on shared IDs.', ' 在共同样本上领先。');
  const lines = [
    '### ' + verdict, '',
    t('| Scoring set | A | B | B − A (pp) |', '| 计分范围 | A | B | B − A（百分点） |'),
    '| --- | ---: | ---: | ---: |',
    '| ' + t('Each run', '各自作答') + ' | ' + score(a.c, a.n) + ' | ' + score(b.c, b.n) + ' | ' + delta(raw) + ' |',
    '| ' + t('Same IDs', '共同作答') + ' | ' + score(p.a, p.n) + ' | ' + score(p.b, p.n) + ' | ' + delta(paired) + ' |',
    '',
    t(`Of ${r.n} observed IDs, A missed ${r.missingA}, B missed ${r.missingB} and both missed ${r.missingBoth}.`,
      `共出现 ${r.n} 个 ID。A 缺测 ${r.missingA} 个，B 缺测 ${r.missingB} 个，其中双方均缺测 ${r.missingBoth} 个。`),
    r.verified ? t('Shared rows agree on reference labels and input text.', '已核对重叠记录的标准答案和输入文本。')
      : t('Input text was not checked.', '未核对输入文本。')
  ];
  if (p.n) lines.push('', t(
    `On ${p.n} paired cases, B fixed ${r.fixed} errors and introduced ${r.lost}. Both were correct on ${r.both} and wrong on ${r.neither}.`,
    `共同作答 ${p.n} 题，B 改对 ${r.fixed} 题，改错 ${r.lost} 题。双方都答对 ${r.both} 题，都答错 ${r.neither} 题。`));
  if (r.missingA || r.missingB) {
    const lo = delta(r.deltaMin), hi = delta(r.deltaMax);
    lines.push('', t(
      `If these IDs form the full test set, B − A could range from ${lo} to ${hi} percentage points after filling gaps. These limits cover missing answers only.`,
      `若这些 ID 构成完整测试集，补齐后 B 减 A 的差值为 ${lo} 至 ${hi} 个百分点。此范围仅考虑缺测情况。`));
    if (r.deltaMin < 0 && r.deltaMax > 0) {
      lines.push(t('Either model could still win.', '完整测试集上的胜负仍未确定。'));
    }
  }
  return lines.join('\n');
}

function compare(args, read = readCSV) {
  let parsed;
  try {
    parsed = parseArgs({ args, options: {
      lang: { type: 'string', default: 'en' }, a: { type: 'string' }, b: { type: 'string' },
      help: { type: 'boolean' }
    }, allowPositionals: true });
  } catch { throw new PublicError(usage); }
  const { values, positionals } = parsed;
  if (values.help) return usage;
  if (positionals.length !== 2 || !['en', 'zh'].includes(values.lang)) throw new PublicError(usage);
  const t = (en, zh) => values.lang === 'zh' ? zh : en;
  const A = load(positionals[0], 'A', values.a, read, t);
  const B = load(positionals[1], 'B', values.b, read, t);
  let result;
  try {
    result = analyze(A, B);
  } catch (err) {
    // Engine errors may include row IDs. Only fixed descriptions may leave the process.
    const rules = [
      ['has a duplicate ID.', 'Duplicate IDs. Each file needs unique IDs.', 'ID 重复，每份文件内的 ID 必须唯一。'],
      ['has different reference labels in A and B.', 'Reference labels disagree across runs.', '两份文件的标准答案存在冲突。'],
      ['has different inputs in A and B.', 'Input text disagrees across runs.', '两份文件的输入文本存在冲突。'],
      ['or skip both.', 'Map input text in both files or neither.', '两边需同时指定输入列，或同时省略。']
    ];
    const rule = rules.find(([suffix]) => err.message.endsWith(suffix));
    throw new PublicError(rule ? t(rule[1], rule[2])
      : t('Check for blank IDs, references or mapped inputs.', '请检查 ID、标准答案及选中的输入列是否有空值。'));
  }
  return markdown(result, t);
}

if (require.main === module) {
  try {
    console.log(compare(process.argv.slice(2)));
  } catch (err) {
    console.error(err instanceof PublicError ? err.message : 'Comparison failed.');
    process.exitCode = 1;
  }
}
module.exports = { compare };
