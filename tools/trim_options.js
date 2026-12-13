// Cuts every multiple-choice question to 3 options: the right answer + 2 wrong ones (students asked for this, Dec 2026).
// Run after build_site_data.js:  node tools/trim_options.js
// Which wrong options stay: ones the explanation talks about first (so it still makes sense), never "none of the above"
// unless nothing else is left, then a fixed pseudo-random pick (same result every run). Original order is kept,
// so "all of the above" stays last. Questions that already have 3 or fewer options are left alone.
const fs = require('fs'), path = require('path');
const file = path.join(__dirname, '..', 'site', 'data.js'), P = 'window.MKT_DATA = ';
const D = JSON.parse(fs.readFileSync(file, 'utf8').slice(P.length).replace(/;\s*$/, ''));
const STOP = new Set('the a an of and or to in on for by with is are be as at from that this its their it which into'.split(' '));
const words = s => (s.toLowerCase().match(/[a-z]{3,}/g) || []).filter(w => !STOP.has(w)).map(w => w.slice(0, 5)); // 5-letter stems: target ~ targeting
const hash = s => { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; };
let cut = 0;
for (const ch of D.chapters) for (const q of ch.questions) {
  if (q.type !== 'mcq' || q.options.length <= 3) continue;
  const exp = q.exp.toLowerCase(), ew = new Set(words(q.exp));
  const wrong = q.options.map((o, i) => i).filter(i => i !== q.answer).map(i => {
    const o = q.options[i], ws = words(o);
    let score = exp.includes(o.toLowerCase()) ? 100 : 0;
    if (ws.length) score += 10 * ws.filter(w => ew.has(w)).length / ws.length;
    if (/none of the above/i.test(o)) score -= 1000;
    return { i, score, tie: hash(q.id + ':' + i) };
  }).sort((a, b) => b.score - a.score || a.tie - b.tie);
  const keep = new Set([q.answer, wrong[0].i, wrong[1].i]);
  const opts = q.options.map((o, i) => [o, i]).filter(([, i]) => keep.has(i));
  q.answer = opts.findIndex(([, i]) => i === q.answer); q.options = opts.map(([o]) => o); cut++;
}
fs.writeFileSync(file, P + JSON.stringify(D) + ';\n');
console.log(`trimmed ${cut} questions to 3 options`);
