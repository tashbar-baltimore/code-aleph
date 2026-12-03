#!/usr/bin/env node
// Code Aleph book layout: chapter .md files -> HTML -> print PDF (Chromium via Playwright).
//
//   node tools/layout/build.js books/book-1/ch01.md [more chapters...] [--out out/name.pdf] [--print]
//
// --print adds 0.125in bleed on every side (for the printer). Without it the PDF is trim size, 7 x 10 in.
// Pictures: art/pictures/<order-id>.(jpg|png|webp). Until a picture arrives a labelled placeholder is drawn.
// Settings per picture (a letter the designer sets in, etc.) live in tools/layout/pictures.json.

const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..', '..');
const LAYOUT = __dirname;

const BOOK_TITLES = {
  1: 'The Key in the Snow', 2: 'The Tunnel under the Old City', 3: 'On Wings of Eagles',
  4: 'Thunder in the Night', 5: 'Paratroopers at the Gate', 6: 'The King Who Chose', 7: 'The Attic in Cairo',
};
// Body type size per book (grade 2 -> 8).
const BODY_PT = { 1: 15, 2: 14, 3: 13, 4: 12.5, 5: 12, 6: 12, 7: 12 };

// ---------- parsing ----------
function parseChapter(file) {
  const src = fs.readFileSync(file, 'utf8');
  const m = src.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  if (!m) throw new Error(`${file}: no front matter`);
  const meta = {};
  for (const line of m[1].split('\n')) {
    const kv = line.match(/^(\w+):\s*(.*)$/);
    if (kv) meta[kv[1]] = kv[2].trim();
  }
  const sections = { story: [] };
  let cur = 'story';
  for (const line of m[2].split('\n')) {
    const h = line.match(/^##\s+(.*)$/);
    if (h) {
      const t = h[1].toLowerCase();
      cur = t.includes('notebook') ? 'notebook' : t.includes('code') ? 'code' : t.includes('picture') ? 'pictures' : t;
      sections[cur] = [];
      continue;
    }
    sections[cur].push(line);
  }
  const notebook = (sections.notebook || [])
    .filter(l => l.trim().startsWith('|') && !/^\|\s*-/.test(l.trim()))
    .slice(1)
    .map(l => l.trim().replace(/^\||\|$/g, '').split('|').map(s => s.trim()))
    .filter(r => r[0]);
  const pictures = (sections.pictures || [])
    .map(l => l.match(/^\d+\.\s+(.*)$/))
    .filter(Boolean)
    .map(x => {
      const text = x[1];
      const id = (text.match(/`([a-z0-9-]+)`/) || [])[1] || null;
      const desc = text.replace(/\s*\(Ordered:.*?\)\.?/, '').trim();
      return { id, desc, spread: /spread/i.test(text), last: /^last page/i.test(text) };
    });
  // A line with no `id` tag gets its id from an order (art/orders/*.json, "line": "b1-ch2-1"),
  // or else the standard id ca-bN-chC-K (K = the line's number in the chapter's Pictures list).
  pictures.forEach((p, i) => {
    if (p.id) return;
    const key = `b${meta.book}-ch${meta.chapter}-${i + 1}`;
    p.id = orderIds[key] || `ca-b${meta.book}-ch${meta.chapter}-${i + 1}`;
  });
  return {
    book: Number(meta.book), chapter: Number(meta.chapter), title: meta.title,
    story: paragraphs(sections.story), notebook,
    code: paragraphs(sections.code || []), pictures,
  };
}

function paragraphs(lines) {
  const out = [];
  let buf = [];
  for (const l of lines) {
    if (l.trim() === '') { if (buf.length) out.push(buf.join(' ')); buf = []; } else buf.push(l.trim());
  }
  if (buf.length) out.push(buf.join(' '));
  return out;
}

// ---------- inline text ----------
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const HEB = '[\\u0591-\\u05F4\\uFB1D-\\uFB4F]';
const HEB_RUN = new RegExp(`${HEB}+(?:[\\s\\u05BE]+${HEB}+)*`, 'g');

// Typeset quotes: straight quotes become curly ones.
const smart = s => s
  .replace(/(^|[\s(\[\u2014-])"/g, '$1\u201C').replace(/"/g, '\u201D')
  .replace(/(^|[\s(\[\u2014-])'/g, '$1\u2018').replace(/'/g, '\u2019');

function inline(text) {
  let h = esc(smart(text));
  h = h.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>').replace(/\*(.+?)\*/g, '<em>$1</em>');
  // A Hebrew word, and its meaning in parentheses if one follows: kept together, meaning styled as a gloss.
  h = h.replace(new RegExp(`(${HEB_RUN.source})(\\s*\\(([^()]+)\\))?`, 'g'), (_, he, g, gl) => {
    const span = `<span class="he" lang="he" dir="rtl">${he}</span>`;
    return gl ? `<span class="pair">${span} <span class="gloss">(${gl})</span></span>` : span;
  });
  return h;
}

// ---------- pictures ----------
const orderIds = {};
const ORDERS = path.join(ROOT, 'art', 'orders');
if (fs.existsSync(ORDERS)) for (const f of fs.readdirSync(ORDERS).filter(f => f.endsWith('.json'))) {
  for (const p of JSON.parse(fs.readFileSync(path.join(ORDERS, f), 'utf8')).pictures || []) if (p.line) orderIds[p.line] = p.file;
}
const picSettings = fs.existsSync(path.join(LAYOUT, 'pictures.json'))
  ? JSON.parse(fs.readFileSync(path.join(LAYOUT, 'pictures.json'), 'utf8')) : {};

function pictureFile(id) {
  if (!id) return null;
  for (const ext of ['jpg', 'jpeg', 'png', 'webp']) {
    for (const dir of ['pics', 'pictures']) {
      const f = path.join(ROOT, 'art', dir, `${id}.${ext}`);
      if (fs.existsSync(f)) return f;
    }
  }
  return null;
}

function picture(p, cls) {
  const file = pictureFile(p.id);
  const set = picSettings[p.id] || {};
  const patch = set.patch
    ? `<span class="set-patch" style="left:${set.letter_x}%;top:${set.letter_y}%;width:${set.patch}cqw;height:${set.patch}cqw"></span>` : '';
  const overlay = patch + (set.letter
    ? `<span class="set-letter" lang="he" style="left:${set.letter_x ?? 50}%;top:${set.letter_y ?? 50}%;font-size:${set.letter_size ?? 30}cqw">${esc(set.letter)}</span>` : '');
  if (file) {
    const bg = `background-image:url('file://${file}')`;
    // A spread: one wide picture, each page shows its own half (no stretching).
    if (cls.includes('half')) return `<div class="pic ${cls}"><div class="spread-img" style="${bg}"></div>${overlay}</div>`;
    return `<div class="pic ${cls}" style="${bg}">${overlay}</div>`;
  }
  missingPictures++;
  return `<div class="pic ${cls} placeholder"><div class="ph-label"><b>PICTURE</b><br>${esc(p.id || 'not ordered yet')}<br><small>${esc(p.desc)}</small></div>${overlay}</div>`;
}

// ---------- page building ----------
function chapterHTML(ch) {
  const parts = [];
  const opener = ch.pictures[0];
  const rest = ch.pictures.slice(1);

  // Chapter opener: a two-page spread (starts on a left page) or one full page.
  const label = `<div class="opener-title"><div class="ch-num">Chapter ${ch.chapter}</div><h1>${esc(ch.title)}</h1></div>`;
  if (opener && opener.spread) {
    parts.push(`<section class="spread-left">${picture(opener, 'half left')}</section>`);
    parts.push(`<section class="spread-right">${picture(opener, 'half right')}${label}</section>`);
  } else if (opener) {
    parts.push(`<section class="opener-page">${picture(opener, 'full')}${label}</section>`);
  }

  // Story. A paragraph that is a single Hebrew letter is set huge in gold.
  // "Last page" pictures go before the final stretch of text; other pictures are spread through the story.
  const lastPics = rest.filter(p => p.last);
  const midPics = rest.filter(p => !p.last);
  const n = ch.story.length;
  const story = [];
  let letterUsed = false;
  ch.story.forEach((para, i) => {
    midPics.forEach((p, k) => { if (i === Math.round((n * (k + 1)) / (midPics.length + 1))) story.push(picture(p, 'inline')); });
    const bare = para.replace(/[\s֑-ׇ]/g, '');
    if (/^[א-ת]$/.test(bare)) {
      // The big letter reveal. If a "last page" picture shows this letter, the picture goes here.
      const pic = lastPics.find(p => (picSettings[p.id] || {}).letter === para.trim());
      if (pic) { story.push(picture(pic, 'inline square')); letterUsed = pic; }
      else story.push(`<p class="big-letter" lang="he">${esc(para.trim())}</p>`);
      return;
    }
    const first = i === 0 ? ' class="first"' : '';
    story.push(`<p${first}>${inline(para)}</p>`);
  });
  for (const p of lastPics) if (p !== letterUsed) story.splice(Math.max(1, story.length - 6), 0, picture(p, 'inline square'));
  story.push('<div class="end-mark">&#10022; &#10022; &#10022;</div>');
  parts.push(`<section class="story" style="page:ch${ch.chapter}">${story.join('\n')}</section>`);

  // Keeper Notebook (torn page, meanings upside down) + audio QR + Code corner.
  const rows = ch.notebook.map(([he, mean]) =>
    `<div class="nb-row"><span class="nb-he" lang="he" dir="rtl">${esc(he)}</span><span class="nb-mean">${esc(mean)}</span></div>`).join('');
  parts.push(`<section class="back-matter" style="page:ch${ch.chapter}">
    <div class="notebook">
      <div class="nb-head">Kivi's Keeper Notebook</div>
      <div class="nb-sub">Chapter ${ch.chapter} &middot; Cover the right side. Say the meaning. Then turn the book to check.</div>
      ${rows}
    </div>
    <div class="qr-row"><div class="qr-box">QR<br><small>audio</small></div>
      <div class="qr-text"><b>Hear the words.</b> Scan to hear every Hebrew word in this chapter, read aloud.</div></div>
    <div class="code-corner">
      <div class="cc-tab"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2" fill="currentColor"/><path d="M8 11V8a4 4 0 0 1 8 0v3" fill="none" stroke="currentColor" stroke-width="2.2"/></svg> Code Corner</div>
      ${ch.code.map(p => `<p>${inline(p)}</p>`).join('\n')}
    </div>
  </section>`);
  return `<article class="chapter" data-title="${esc(ch.title)}">${parts.join('\n')}</article>`;
}

// A torn top edge for the notebook page: a fixed, ragged polygon (same every build).
function tornEdge() {
  const pts = [];
  let seed = 7;
  const rnd = () => ((seed = (seed * 9301 + 49297) % 233280) / 233280);
  for (let x = 0; x <= 100; x += 2.5) pts.push(`${x}% ${(rnd() * 1.6 + (x % 5 ? 0.9 : 0)).toFixed(2)}%`);
  return `polygon(${pts.join(',')},100% 100%,0% 100%)`;
}

function coverPage(book) {
  const file = pictureFile(`ca-b${book}-cover`);
  const bg = file ? `style="background-image:url('file://${file}')"` : '';
  return `<section class="cover-page"><div class="pic full ${file ? '' : 'placeholder'}" ${bg}></div>
    <div class="cv-top">
      <div class="cv-series"><span class="cv-aleph" lang="he">א</span> Code Aleph <span class="cv-dot">&middot;</span> Book ${book}</div>
      <h1 class="cv-title">${esc(BOOK_TITLES[book] || '')}</h1>
    </div></section>
  <section class="inside-cover"></section>`;
}

let missingPictures = 0;

function titlePage(book) {
  return `<section class="title-page">
    <div class="tp-series">Code Aleph</div>
    <div class="tp-aleph" lang="he">א</div>
    <div class="tp-book">Book ${book}</div>
    <h1 class="tp-title">${esc(BOOK_TITLES[book] || '')}</h1>
    <div class="tp-pub">Tashbar Baltimore</div>
    ${missingPictures ? '<div class="tp-sample">Sample layout &middot; some pictures are placeholders until they arrive</div>' : ''}
  </section>`;
}

function documentHTML(chapters, opts) {
  const book = chapters[0].book;
  const css = fs.readFileSync(path.join(LAYOUT, 'book.css'), 'utf8')
    .replace(/url\('fonts\//g, `url('file://${path.join(LAYOUT, 'fonts')}/`);
  const vars = `:root{--bleed:${opts.print ? '0.125in' : '0in'};--body-pt:${BODY_PT[book] || 12}pt;--torn:${tornEdge()};}`;
  const q = s => s.replace(/["\\]/g, '\\$&');
  const heads = [`@page :left { @top-left { content: "Code Aleph \\00B7  ${q(BOOK_TITLES[book])}" } }`]
    .concat(chapters.map(c => `@page ch${c.chapter}:right { @top-right { content: "${c.chapter} \\00B7  ${q(c.title)}" } }`)).join('\n');
  const body = chapters.map(chapterHTML).join('\n');
  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Code Aleph Book ${book}</title>
<style>${css}\n${vars}\n${heads}</style></head><body>
${opts.titlePage ? coverPage(book) + titlePage(book) : ''}
${body}
</body></html>`;
}

// ---------- main ----------
async function main() {
  const args = process.argv.slice(2);
  const opts = { print: args.includes('--print'), titlePage: !args.includes('--no-title') };
  const oi = args.indexOf('--out');
  const files = args.filter((a, i) => !a.startsWith('--') && !(oi >= 0 && i === oi + 1));
  if (!files.length) { console.error('usage: build.js chapter.md [...] [--out file.pdf] [--print]'); process.exit(1); }
  const chapters = files.map(f => parseChapter(path.resolve(f)));
  const out = path.resolve(oi >= 0 ? args[oi + 1] : path.join(ROOT, 'out', `book-${chapters[0].book}-sample.pdf`));
  fs.mkdirSync(path.dirname(out), { recursive: true });
  const html = documentHTML(chapters, opts);
  const htmlFile = out.replace(/\.pdf$/, '.html');
  fs.writeFileSync(htmlFile, html);

  const { chromium } = require('playwright');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + htmlFile, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const bleed = opts.print ? 0.125 : 0;
  await page.pdf({
    path: out, width: `${7 + 2 * bleed}in`, height: `${10 + 2 * bleed}in`,
    printBackground: true, preferCSSPageSize: true,
  });
  await browser.close();
  console.log(`wrote ${path.relative(ROOT, out)} (${chapters.length} chapter${chapters.length > 1 ? 's' : ''})`);
}

main().catch(e => { console.error(e); process.exit(1); });
