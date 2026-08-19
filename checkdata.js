// Validate the catalog data block on its own, without booting the page.
const fs = require('fs');
const src = fs.readFileSync(process.argv[2], 'utf8');

function grab(name) {
  const start = src.indexOf('var ' + name + ' = ');
  const open = src.indexOf(name === 'CATS' ? '{' : '[', start);
  let depth = 0, i = open;
  const [o, c] = name === 'CATS' ? ['{', '}'] : ['[', ']'];
  for (; i < src.length; i++) {
    if (src[i] === o) depth++;
    else if (src[i] === c && --depth === 0) break;
  }
  return eval('(' + src.slice(open, i + 1) + ')');
}

const P = grab('PRODUCTS');
const CATS = grab('CATS');

const AUTHORISED = ['KSB', 'KBR Pumps', 'Swastik Pipes', 'Finolex Plasson', 'RDK Plast',
  'Superjet', 'Ultratech', 'Vicat', 'Polad Steel', 'TATA Shakti', 'TATA Wireon',
  'Lisha', 'Finolex'];

const fail = [];
const ids = new Set(), skus = new Set();

P.forEach(p => {
  ['id', 'cat', 'sub', 'icon', 'mr', 'en', 'sku', 'unit', 'specs', 'variants', 'desc', 'features', 'app']
    .forEach(k => { if (p[k] == null) fail.push(`${p.id}: missing ${k}`); });
  if (ids.has(p.id)) fail.push(`duplicate id ${p.id}`);
  ids.add(p.id);
  if (skus.has(p.sku)) fail.push(`duplicate sku ${p.sku}`);
  skus.add(p.sku);
  if (p.brand && !AUTHORISED.includes(p.brand)) fail.push(`${p.id}: unauthorised brand "${p.brand}"`);
  if (typeof p.stock !== 'boolean') fail.push(`${p.id}: stock not boolean`);
  if (!p.unit.mr || !p.unit.en) fail.push(`${p.id}: unit not bilingual`);
  if (!p.desc.mr || !p.desc.en) fail.push(`${p.id}: desc not bilingual`);
  if (!p.app.mr || !p.app.en) fail.push(`${p.id}: app not bilingual`);
  p.features.forEach((f, i) => { if (!f.mr || !f.en) fail.push(`${p.id}: feature ${i} not bilingual`); });
  p.specs.forEach((s, i) => { if (!s.mr || !s.en || !s.v) fail.push(`${p.id}: spec ${i} incomplete`); });

  let priced = 0;
  p.variants.forEach(g => {
    if (!g.id || !g.mr || !g.en || !g.opts.length) fail.push(`${p.id}: variant group incomplete`);
    if (g.def != null && !g.opts[g.def]) fail.push(`${p.id}/${g.id}: def index out of range`);
    g.opts.forEach(o => { if (o.price != null) priced++; });
  });
  if (!priced) fail.push(`${p.id}: no option carries a price`);

  // The default selection must produce a usable rate.
  let rate = null, qty = 1;
  p.variants.forEach(g => {
    const o = g.opts[g.def || 0];
    if (o.price != null) rate = o.price;
    if (o.qty != null) qty *= o.qty;
  });
  if (rate == null) fail.push(`${p.id}: default selection yields no rate`);
  if (rate != null && (rate <= 0 || rate * qty > 5000000)) fail.push(`${p.id}: implausible total ${rate * qty}`);

  const cat = CATS[p.cat];
  if (!cat) fail.push(`${p.id}: unknown category ${p.cat}`);
  else if (!cat.some(c => c.id === p.sub)) fail.push(`${p.id}: unknown sub-category ${p.sub}`);
});

console.log(`products: ${P.length}`);
Object.keys(CATS).forEach(c => {
  CATS[c].forEach(s => {
    const n = P.filter(p => p.sub === s.id).length;
    console.log(`  ${c.padEnd(13)} ${s.id.padEnd(12)} ${n}${n < 3 ? '   <-- under 3' : ''}`);
  });
});
console.log(fail.length ? '\nFAILURES:\n' + fail.join('\n') : '\nAll data checks passed.');
process.exit(fail.length ? 1 : 0);
