// node checktex.js <lessons_dir> <book_dir> NN [backup_dir]
// 1) every $$..$$ and \(..\) in lesson NN md, key, ex json renders in KaTeX
// 2) with backup_dir: ex/NN.json non-string values (answers, tol, kinds, counts) unchanged
const fs = require('fs'), path = require('path'), katex = require(path.join(__dirname, 'katex.min.js'));
const [L, B, nn, bak] = process.argv.slice(2); let bad = 0, n = 0;
const files = [...fs.readdirSync(L).filter(f => f.startsWith(nn + '-') && f.endsWith('.md')).map(f => path.join(L, f)),
  ...fs.readdirSync(path.join(L, 'keys')).filter(f => f.startsWith(nn + '-')).map(f => path.join(L, 'keys', f)), path.join(B, 'ex', nn + '.json')];
const strs = (x, out) => { if (typeof x === 'string') out.push(x); else if (x && typeof x === 'object') Object.values(x).forEach(v => strs(v, out)); return out; };
for (const f of files) {
  const texts = f.endsWith('.json') ? strs(JSON.parse(fs.readFileSync(f, 'utf8')), []) : [fs.readFileSync(f, 'utf8')];
  for (const t of texts) for (const m of t.matchAll(/\$\$([\s\S]+?)\$\$|\\\(([\s\S]+?)\\\)/g)) { n++;
    try { katex.renderToString(m[1] ?? m[2], {displayMode: m[1] !== undefined, throwOnError: true}); } catch (e) { bad++; console.log('KATEX', path.basename(f), JSON.stringify((m[1] ?? m[2]).slice(0, 80)), e.message.slice(0, 100)); } }
  for (const t of texts) { const left = t.replace(/\$\$[\s\S]+?\$\$|\\\([\s\S]+?\\\)/g, ''); if (/\$\$|\\\(|\\\)/.test(left)) { bad++; console.log('UNCLOSED', path.basename(f), left.match(/.{0,30}(\$\$|\\\(|\\\)).{0,30}/)[0]); } }
}
if (bak) { const skel = x => typeof x === 'string' ? 's' : Array.isArray(x) ? x.map(skel) : x && typeof x === 'object' ? Object.fromEntries(Object.entries(x).filter(([k]) => !['hints', 'steps', 'hint'].includes(k)).map(([k, v]) => [k, skel(v)])) : x;
  const a = JSON.stringify(skel(JSON.parse(fs.readFileSync(path.join(bak, 'ex', nn + '.json'), 'utf8')))), b = JSON.stringify(skel(JSON.parse(fs.readFileSync(path.join(B, 'ex', nn + '.json'), 'utf8'))));
  if (a !== b) { bad++; console.log('CHANGED non-text values in ex/' + nn + '.json'); }
  // t-kind accepted answers are strings but must not change
  const ta = j => JSON.stringify(['discover', 'items'].map(k => (j[k] || []).map(it => it.k === 't' ? it.a : it.k === 'm' ? it.o.length : 0)));
  if (ta(JSON.parse(fs.readFileSync(path.join(bak, 'ex', nn + '.json'), 'utf8'))) !== ta(JSON.parse(fs.readFileSync(path.join(B, 'ex', nn + '.json'), 'utf8')))) { bad++; console.log('CHANGED text answers'); } }
console.log(`${nn}: ${n} formulas, ${bad ? bad + ' problems' : 'OK'}`); process.exit(bad ? 1 : 0);
