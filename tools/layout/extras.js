#!/usr/bin/env node
// Collectibles from the bible's "The pull": the Keeper rank card and the endpaper map piece, one of each per book.
//
//   node tools/layout/extras.js 1        -> out/rank-card-book-1.pdf/.png, out/endpaper-book-1.pdf/.png
//
// The map is one picture (art/pics/ca-map-hidden-library.*) cut into 7 torn pieces that tile exactly:
// pieces 1-4 across the top, 5-7 across the bottom. Book N prints piece N in color and the missing pieces as outlines.

const fs = require('fs');
const path = require('path');
const ROOT = path.resolve(__dirname, '..', '..');
const LAYOUT = __dirname;
const LETTERS = ['א', 'ב', 'ג', 'ד', 'ה', 'ו', 'ז'];
const RANK = ['Aleph', 'Beis', 'Gimmel', 'Daled', 'Hei', 'Vav', 'Zayin'];
const TITLES = ['The Key in the Snow', 'The Tunnel under the Old City', 'On Wings of Eagles', 'Thunder in the Night',
  'Paratroopers at the Gate', 'The King Who Chose', 'The Attic in Cairo'];
const OATH = 'אֲנִי שׁוֹמֵר. הַסּוֹד בְּלִבִּי.';

const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const fontCSS = () => {
  const css = fs.readFileSync(path.join(LAYOUT, 'book.css'), 'utf8');
  return css.split(':root')[0].replace(/url\('fonts\//g, `url('file://${path.join(LAYOUT, 'fonts')}/`);
};
function pic(id) {
  for (const dir of ['pics', 'pictures']) for (const ext of ['png', 'jpg', 'webp']) {
    const f = path.join(ROOT, 'art', dir, `${id}.${ext}`);
    if (fs.existsSync(f)) return f;
  }
  return null;
}

// ---------- the 7 map pieces (same cut in every book) ----------
const W = 1500, H = 1000;
function noise(seed) {           // smooth deterministic wobble, 0 at both ends
  return t => (Math.sin(t * 9.1 + seed) * 11 + Math.sin(t * 23.7 + seed * 2.3) * 6 + Math.sin(t * 57 + seed * 5.1) * 3) * Math.sin(Math.PI * t);
}
const hCut = noise(1.3);
const hy = x => H / 2 + hCut(x / W);
const vLine = (x0, ya, yb, seed) => {   // points down a vertical torn edge from ya to yb
  const n = noise(seed), pts = [];
  for (let i = 0; i <= 20; i++) { const t = i / 20; const y = ya(x0) + (yb(x0) - ya(x0)) * t; pts.push([x0 + n(t), y]); }
  return pts;
};
const hLine = (xa, xb) => { const pts = []; const step = (xb - xa) / 24; for (let i = 0; i <= 24; i++) { const x = xa + step * i; pts.push([x, hy(x)]); } return pts; };
const top = () => 0, bottom = () => H;
function pieces() {
  const tops = [0, 375, 750, 1125, W], bots = [0, 520, 1010, W], out = [];
  const edge = (x, ya, yb, seed) => (x === 0 || x === W) ? [[x, ya(x)], [x, yb(x)]] : vLine(x, ya, yb, seed);
  for (let i = 0; i < 4; i++) {
    const a = tops[i], b = tops[i + 1];
    out.push([[a, 0], [b, 0], ...edge(b, top, hy, 10 + i + 1), ...hLine(a, b).reverse(), ...edge(a, top, hy, 10 + i).reverse()]);
  }
  for (let i = 0; i < 3; i++) {
    const a = bots[i], b = bots[i + 1];
    out.push([...hLine(a, b), ...edge(b, hy, bottom, 30 + i + 1), [b, H], [a, H], ...edge(a, hy, bottom, 30 + i).reverse()]);
  }
  return out.map(p => p.map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join(' '));
}

function mapSVG(book) {
  const file = pic('ca-map-hidden-library');
  const ps = pieces();
  const art = file
    ? `<image href="file://${file}" x="0" y="0" width="${W}" height="${H}" preserveAspectRatio="xMidYMid slice"/>`
    : `<rect width="${W}" height="${H}" fill="url(#parch)"/><g stroke="#7a5a2e" stroke-width="3" fill="none" opacity="0.55">
        <path d="M120 120 h420 v260 h-420z M600 160 h300 v200 h-300z M200 520 h500 v300 h-500z M820 560 a150 150 0 1 0 1 0 M1100 180 v600 M1200 300 h220 v400 h-220z"/>
        <path d="M150 150 h360 M150 190 h360 M150 230 h360 M150 270 h360 M150 310 h360 M150 350 h360" stroke-dasharray="6 5"/></g>
       <text x="${W / 2}" y="${H / 2 + 10}" text-anchor="middle" font-family="Literata" font-size="34" fill="#7a5a2e">map picture ca-map-hidden-library (ordered)</text>`;
  const missing = ps.map((pts, i) => i === book - 1 ? '' :
    `<polygon points="${pts}" fill="rgba(122,90,46,0.06)" stroke="#8a6a3a" stroke-width="2.5" stroke-dasharray="9 7"/>
     <text x="${centroid(pts)[0]}" y="${centroid(pts)[1] + 22}" text-anchor="middle" class="ghost">${LETTERS[i]}</text>`).join('');
  return `<svg viewBox="-30 -30 ${W + 60} ${H + 60}" class="map">
    <defs>
      <radialGradient id="parch" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#f3e4bf"/><stop offset="1" stop-color="#cfae74"/></radialGradient>
      <clipPath id="mine"><polygon points="${ps[book - 1]}"/></clipPath>
      <filter id="lift" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-opacity="0.45"/></filter>
    </defs>
    ${missing}
    <g filter="url(#lift)"><g clip-path="url(#mine)">${art}</g>
      <polygon points="${ps[book - 1]}" fill="none" stroke="#5c3f17" stroke-width="2"/></g>
  </svg>`;
}
function centroid(pts) {
  const p = pts.split(' ').map(s => s.split(',').map(Number));
  return [p.reduce((a, q) => a + q[0], 0) / p.length, p.reduce((a, q) => a + q[1], 0) / p.length].map(v => Math.round(v));
}

// ---------- pages ----------
function endpaperHTML(book) {
  return `<section class="endpaper">
    <div class="ep-head"><div class="ep-kicker">Keeper map &middot; piece ${book} of 7</div><h1>The Hidden Library</h1></div>
    ${mapSVG(book)}
    <div class="ep-note">You hold piece <b lang="he">${LETTERS[book - 1]}</b>. The other six are hidden in the next books. Find them all, and the map is whole.</div>
  </section>`;
}

function rankHTML(book) {
  const L = LETTERS[book - 1];
  const dots = LETTERS.map((l, i) => `<span class="dot ${i < book ? 'got' : ''}" lang="he">${l}</span>`).join('');
  return `<section class="card front">
    <div class="frame">
      <div class="rc-top">Code Aleph &middot; Keeper</div>
      <div class="seal"><span lang="he">${L}</span></div>
      <div class="rc-rank">Rank ${RANK[book - 1]}</div>
      <div class="rc-book">Book ${book} &middot; ${esc(TITLES[book - 1])}</div>
      <div class="rc-oath" lang="he" dir="rtl">${OATH}</div>
    </div>
  </section>
  <section class="card back">
    <div class="rb-head">This Keeper card belongs to</div>
    <div class="line"></div>
    <div class="rb-text">who read <i>${esc(TITLES[book - 1])}</i> and passed the Mission Check.</div>
    <div class="sign"><div><div class="line"></div>Teacher</div><div><div class="line"></div>Date</div></div>
    <div class="dots">${dots}</div>
    <div class="rb-oath" lang="he" dir="rtl">${OATH}</div>
    <div class="rb-small">Collect all seven ranks. A full Keeper earns <span lang="he" class="he-s">ז</span>.</div>
  </section>`;
}

const CSS = `
:root { --navy:#1b2a4a; --gold:#c9971c; --gold-hi:#f3cf63; --paper:#fffdf7; --ink:#1f1d1a; --brown:#5c3f17; }
html,body{margin:0} body{-webkit-print-color-adjust:exact;print-color-adjust:exact}
.goldtext{background:linear-gradient(160deg,#fff4c2,var(--gold-hi) 35%,var(--gold) 65%,#8a6410);-webkit-background-clip:text;background-clip:text;color:transparent}

/* endpaper: 14 x 10 in spread */
.endpaper{width:14in;height:10in;box-sizing:border-box;padding:0.55in 0.7in;position:relative;overflow:hidden;
  background: radial-gradient(ellipse at 30% 20%, rgba(255,255,255,0.35), transparent 60%),
    repeating-linear-gradient(17deg, rgba(120,90,40,0.035) 0 2px, transparent 2px 7px), #e9dcbb;}
.endpaper::after{content:"";position:absolute;top:0;bottom:0;left:50%;width:0.5in;transform:translateX(-50%);
  background:linear-gradient(to right,transparent,rgba(60,40,10,0.12),transparent)}
.ep-head{text-align:center;color:var(--brown)}
.ep-kicker{font:700 11pt Literata;letter-spacing:.3em;text-transform:uppercase;color:#8a6a3a}
.ep-head h1{font:34pt 'Alfa Slab One';font-weight:400;margin:4pt 0 0;color:var(--navy)}
.map{display:block;width:10.6in;margin:0.12in auto 0}
.ghost{font:700 64px 'Noto Serif Hebrew';fill:rgba(138,106,58,0.35)}
.ep-note{position:absolute;bottom:0.5in;left:0;right:0;text-align:center;font:17pt 'Patrick Hand';color:var(--brown)}
.ep-note b{font:700 20pt 'Noto Serif Hebrew';color:var(--gold)}

/* rank card: 2.5 x 3.5 in, front and back */
.card{width:2.5in;height:3.5in;box-sizing:border-box;overflow:hidden;position:relative;break-after:page}
.front{background:
   radial-gradient(circle at 50% 42%, rgba(243,207,99,0.18), transparent 45%),
   repeating-radial-gradient(circle at 50% 42%, rgba(255,255,255,0.045) 0 1px, transparent 1px 7px),
   linear-gradient(160deg,#22365e,#0f1a31);padding:0.12in}
.frame{height:100%;box-sizing:border-box;border:1.6pt solid var(--gold);outline:0.6pt solid rgba(243,207,99,0.55);outline-offset:-4pt;border-radius:7pt;
  display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:0.16in 0.1in 0.14in;text-align:center;color:#fff}
.rc-top{font:700 6.5pt Literata;letter-spacing:.32em;text-transform:uppercase;color:var(--gold-hi)}
.seal{width:1.15in;height:1.15in;border-radius:50%;display:flex;align-items:center;justify-content:center;
  background:radial-gradient(circle at 40% 35%,#2c4473,#101b33 70%);border:2pt solid var(--gold);box-shadow:0 0 0 3pt rgba(201,151,28,0.25),inset 0 0 10pt rgba(0,0,0,0.6)}
.seal span{font:700 52pt/1 'Noto Serif Hebrew';background:linear-gradient(160deg,#fff4c2,var(--gold-hi) 35%,var(--gold) 65%,#8a6410);-webkit-background-clip:text;background-clip:text;color:transparent;margin-top:-6pt}
.rc-rank{font:19pt/1 'Alfa Slab One';letter-spacing:.02em}
.rc-book{font:italic 7pt/1.3 Literata;color:rgba(255,255,255,0.8);margin-top:-6pt}
.rc-oath{font:700 10pt 'Noto Serif Hebrew';color:var(--gold-hi);border-top:0.6pt solid rgba(243,207,99,0.5);padding-top:5pt;width:85%}
.back{display:flex;flex-direction:column;justify-content:space-between;background:var(--paper);border:1.6pt solid var(--navy);border-radius:7pt;padding:0.22in 0.2in;color:var(--ink);font-family:Literata}
.rb-head{font:13pt 'Patrick Hand';color:var(--navy);white-space:nowrap}
.line{border-bottom:0.8pt solid #9a917f;height:0.3in}
.rb-text{font-size:7.5pt;line-height:1.4;margin-top:5pt}
.sign{display:flex;gap:0.15in;font-size:6pt;color:#6b6457;margin-top:2pt}.sign>div{flex:1}
.dots{display:flex;justify-content:space-between;margin:0.2in 0 6pt}
.dot{width:0.24in;height:0.24in;border-radius:50%;border:1pt dashed #9a917f;display:flex;align-items:center;justify-content:center;font:700 9pt/1 'Noto Serif Hebrew';color:#b8ae99}
.dot.got{border:1pt solid var(--gold);background:var(--navy);color:var(--gold-hi)}
.he-s{font:700 8pt 'Noto Serif Hebrew';color:var(--navy)}
.rb-oath{text-align:center;font:700 9pt 'Noto Serif Hebrew';color:var(--navy)}
.rb-small{font-size:6.5pt;color:#6b6457;text-align:center}
`;

async function render(html, file, w, h, pages) {
  const { chromium } = require('playwright');
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: Math.round(w * 96), height: Math.round(h * 96) }, deviceScaleFactor: 2 });
  const htmlFile = file.replace(/\.pdf$/, '.html');
  fs.writeFileSync(htmlFile, html);
  await pg.goto('file://' + htmlFile);
  await pg.evaluate(() => document.fonts.ready);
  await pg.pdf({ path: file, width: `${w}in`, height: `${h}in`, printBackground: true });
  if (pages === 1) await pg.screenshot({ path: file.replace(/\.pdf$/, '.png') });
  else await pg.setViewportSize({ width: Math.round(w * 96), height: Math.round(h * 96 * pages) }),
    await pg.screenshot({ path: file.replace(/\.pdf$/, '.png'), fullPage: true });
  await b.close();
  fs.unlinkSync(htmlFile);
  console.log('wrote', path.relative(ROOT, file));
}

(async () => {
  const book = Number(process.argv[2] || 1);
  const out = path.join(ROOT, 'out');
  fs.mkdirSync(out, { recursive: true });
  const doc = body => `<!doctype html><html><head><meta charset="utf-8"><style>${fontCSS()}${CSS}</style></head><body>${body}</body></html>`;
  await render(doc(rankHTML(book)), path.join(out, `rank-card-book-${book}.pdf`), 2.5, 3.5, 2);
  await render(doc(endpaperHTML(book)), path.join(out, `endpaper-book-${book}.pdf`), 14, 10, 1);
})().catch(e => { console.error(e); process.exit(1); });
