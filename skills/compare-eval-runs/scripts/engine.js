'use strict';

const SameSet = (() => {
  const MAX_ROWS = 50000;

  function parseCSV(text, language = 'en') {
    const zh = language === 'zh';
    if (typeof text !== 'string') throw new Error(zh ? 'CSV 必须是文本。' : 'CSV input must be text.');
    if (text.startsWith('\uFEFF')) text = text.slice(1);

    let headers;
    const rows = [];
    let row = [];
    let field = '';
    let quoted = false;
    let closed = false;
    let line = 1;
    let startLine = 1;

    function endField() {
      row.push(field);
      field = '';
      closed = false;
    }

    function endRow() {
      // Ignore empty physical lines, but keep explicit empty cells and quoted fields.
      if (!row.length && !field && !closed) return;
      endField();
      if (!headers) {
        headers = row.map(s => s.trim());
        const seen = new Set();
        headers.forEach((name, i) => {
          if (!name) throw new Error(zh ? `CSV 第 ${i + 1} 列的表头为空。` : `CSV column ${i + 1} has an empty header.`);
          if (seen.has(name)) throw new Error(zh ? `CSV 表头重复：${name}。` : `Duplicate CSV header “${name}”.`);
          seen.add(name);
        });
      } else {
        if (row.length !== headers.length) {
          throw new Error(zh ? `CSV 第 ${startLine} 行列数不符，应为 ${headers.length} 列，实际为 ${row.length} 列。` : `CSV line ${startLine} has ${row.length} columns. Expected ${headers.length}.`);
        }
        if (rows.length >= MAX_ROWS) throw new Error(zh ? 'CSV 超过 50000 条数据记录。' : `CSV exceeds the limit of 50000 data rows.`);
        rows.push(row);
      }
      row = [];
    }

    for (let i = 0; i < text.length; i++) {
      const ch = text[i];
      if (ch === '\r' || ch === '\n') {
        const crlf = ch === '\r' && text[i + 1] === '\n';
        if (quoted) field += crlf ? '\r\n' : ch;
        else endRow();
        if (crlf) i++;
        line++;
        if (!quoted) startLine = line;
      } else if (quoted) {
        if (ch !== '"') field += ch;
        else if (text[i + 1] === '"') {
          field += '"';
          i++;
        } else {
          quoted = false;
          closed = true;
        }
      } else if (ch === ',') {
        endField();
      } else if (closed) {
        throw new Error(zh ? `CSV 第 ${line} 行的闭引号后有多余字符。` : `CSV line ${line} has extra characters after a closing quote.`);
      } else if (ch === '"') {
        if (field) throw new Error(zh ? `CSV 第 ${line} 行的引号位置错误。` : `CSV line ${line} has a misplaced quote.`);
        quoted = true;
      } else {
        field += ch;
      }
    }
    if (quoted) throw new Error(zh ? `CSV 第 ${startLine} 行起的引号未闭合。` : `CSV line ${startLine} starts a quoted field that never closes.`);
    endRow();
    if (!headers) throw new Error(zh ? 'CSV 为空，缺少表头。' : `The CSV file is empty. Add column headers.`);
    if (!rows.length) throw new Error(zh ? 'CSV 没有数据记录。' : `The CSV file has no data rows.`);
    return { headers, rows };
  }

  function indexRows(rows, side, zh) {
    if (!Array.isArray(rows) || !rows.length) throw new Error(zh ? `${side} 表为空。` : `File ${side} has no data rows.`);
    const map = new Map();
    let hasInput;
    for (const [i, row] of rows.entries()) {
      if (!row || typeof row.id !== 'string' || !row.id.trim()) {
        throw new Error(zh ? `${side} 第 ${i + 1} 条记录的 ID 为空或类型无效。` : `File ${side}, row ${i + 1} has a blank or invalid ID.`);
      }
      const id = row.id.trim();
      const location = zh ? `${side} 第 ${i + 1} 条记录（ID ${id}）` : `File ${side}, row ${i + 1} (ID ${id})`;
      if (map.has(id)) throw new Error(zh ? `${location} 的 ID 重复。` : `${location} has a duplicate ID.`);
      if (typeof row.truth !== 'string' || !row.truth.trim()) {
        throw new Error(zh ? `${location} 的真值为空或类型无效。` : `${location} has an empty or invalid reference label.`);
      }
      if (typeof row.pred !== 'string') {
        throw new Error(zh ? `${location} 缺少预测列或预测值不是文本。缺失预测请用空字符串表示。` : `${location} needs a text prediction. Leave the cell blank for a missing prediction.`);
      }
      const inputPresent = Object.prototype.hasOwnProperty.call(row, 'input');
      if (i === 0) hasInput = inputPresent;
      if (inputPresent !== hasInput) throw new Error(zh ? `${location} 的输入列与其他记录不一致。` : `${location} has an inconsistent input column.`);
      if (hasInput && (typeof row.input !== 'string' || !row.input.trim())) {
        throw new Error(zh ? `${location} 的输入为空或类型无效。` : `${location} has an empty or invalid input.`);
      }
      map.set(id, {
        truth: row.truth.trim(),
        pred: row.pred.trim(),
        input: hasInput ? row.input.trim() : undefined
      });
    }
    return { map, hasInput };
  }

  function analyze(A, B, language = 'en') {
    const zh = language === 'zh';
    const left = indexRows(A, 'A', zh);
    const right = indexRows(B, 'B', zh);
    if (left.hasInput !== right.hasInput) {
      throw new Error(zh ? `${left.hasInput ? 'B' : 'A'} 表缺少输入列。请在 A、B 两边同时指定或同时省略输入列。` : `File ${left.hasInput ? "B" : "A"} has no input column selected. Select one in both files or skip both.`);
    }
    const ids = new Set([...left.map.keys(), ...right.map.keys()]);
    const result = {
      n: ids.size, verified: left.hasInput,
      a: { n: 0, c: 0 }, b: { n: 0, c: 0 }, p: { n: 0, a: 0, b: 0 },
      fixed: 0, lost: 0, both: 0, neither: 0,
      missingA: 0, missingB: 0, missingBoth: 0,
      deltaMin: 0, deltaMax: 0, records: []
    };
    for (const id of ids) {
      const x = left.map.get(id);
      const y = right.map.get(id);
      if (x && y) {
        if (x.truth !== y.truth) throw new Error(zh ? `A 与 B 中 ID ${id} 的真值不一致。` : `ID ${id} has different reference labels in A and B.`);
        if (x.input !== y.input) throw new Error(zh ? `A 与 B 中 ID ${id} 的输入不一致。` : `ID ${id} has different inputs in A and B.`);
      }
      const truth = (x || y).truth;
      const a = x ? x.pred : '';
      const b = y ? y.pred : '';
      const correctA = a === truth;
      const correctB = b === truth;
      if (a) result.a.n++;
      else result.missingA++;
      if (b) result.b.n++;
      else result.missingB++;
      if (correctA) result.a.c++;
      if (correctB) result.b.c++;
      let kind;
      if (!a && !b) {
        kind = 'none';
        result.missingBoth++;
      } else if (!a) kind = 'noA';
      else if (!b) kind = 'noB';
      else {
        result.p.n++;
        if (correctA) result.p.a++;
        if (correctB) result.p.b++;
        if (correctA) kind = correctB ? 'both' : 'lost';
        else kind = correctB ? 'fixed' : 'neither';
        result[kind]++;
      }
      result.records.push({ id, truth, a, b, kind });
    }
    // Treat the ID union as a hypothetical universe. Missing predictions may
    // each be right or wrong. These are deterministic bounds, not a CI.
    const diff = result.b.c - result.a.c;
    result.deltaMin = (diff - result.missingA) / result.n;
    result.deltaMax = (diff + result.missingB) / result.n;
    return result;
  }

  return { parseCSV, analyze };
})();

if (typeof module !== 'undefined') module.exports = SameSet;
