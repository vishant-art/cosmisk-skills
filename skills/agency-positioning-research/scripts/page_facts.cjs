#!/usr/bin/env node
/*
 * page_facts.cjs: pull layout facts from a live landing page on desktop and phone.
 *
 * Prints JSON with, per viewport: page height, horizontal overflow, H1 and headings
 * with their y position, call-to-action buttons and links with y, sticky or fixed
 * elements, forms and their fields, WhatsApp links, and lines with numbers in them.
 * Optionally saves first-screen and full-page screenshots.
 *
 * Needs puppeteer:  npm install puppeteer  (run it in the folder you run this script from)
 *
 * Usage:
 *   node page_facts.cjs <url> [--out facts.json] [--shots <dir>] [--name <slug>]
 *                       [--only desktop|mobile] [--wait 2500]
 *
 * The DOM facts tell you where things are. They do not tell you what a visitor sees
 * (pop-ups, hidden elements). Always look at the screenshots before writing a finding.
 */
const fs = require('fs');
const path = require('path');

function args(argv) {
  const a = { url: null, out: null, shots: null, name: null, only: null, wait: 2500 };
  for (let i = 0; i < argv.length; i++) {
    const k = argv[i];
    if (k === '-h' || k === '--help') a.help = true;
    else if (k === '--out') a.out = argv[++i];
    else if (k === '--shots') a.shots = argv[++i];
    else if (k === '--name') a.name = argv[++i];
    else if (k === '--only') a.only = argv[++i];
    else if (k === '--wait') a.wait = Number(argv[++i]);
    else if (!a.url) a.url = k;
  }
  return a;
}

const VIEWPORTS = {
  desktop: { width: 1440, height: 900, deviceScaleFactor: 1 },
  mobile: { width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true },
};
const MOBILE_UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1';

function collect() {
  const y = (el) => Math.round(el.getBoundingClientRect().top + window.scrollY);
  const txt = (el) => (el.innerText || el.value || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim();
  const visible = (el) => {
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none' && Number(cs.opacity) > 0;
  };
  const ctaWords = /book|call|audit|start|apply|get|talk|contact|schedule|free|demo|quote|whatsapp|chat/i;

  const headings = [...document.querySelectorAll('h1,h2,h3')]
    .filter(visible).slice(0, 40)
    .map((h) => ({ tag: h.tagName, y: y(h), text: txt(h).slice(0, 160) }));

  const ctas = [...document.querySelectorAll('a,button,input[type=submit]')]
    .filter(visible)
    .map((el) => ({ text: txt(el).slice(0, 80), y: y(el), href: el.getAttribute('href') || '' }))
    .filter((c) => c.text && c.text.length <= 60 && ctaWords.test(c.text))
    .sort((p, q) => p.y - q.y);

  const fixed = [...document.querySelectorAll('body *')]
    .filter((el) => { const p = getComputedStyle(el).position; return (p === 'fixed' || p === 'sticky') && visible(el); })
    .slice(0, 20)
    .map((el) => { const r = el.getBoundingClientRect(); return { tag: el.tagName, pos: getComputedStyle(el).position, top: Math.round(r.top), h: Math.round(r.height), w: Math.round(r.width), text: txt(el).slice(0, 80) }; });

  const forms = [...document.querySelectorAll('form')].map((f) => ({
    y: y(f), visible: visible(f),
    fields: [...f.querySelectorAll('input,select,textarea')]
      .filter((i) => !['hidden', 'submit'].includes(i.type))
      .map((i) => i.name || i.placeholder || i.type),
  }));

  const whatsapp = [...document.querySelectorAll('a[href*="wa.me"],a[href*="whatsapp"]')]
    .map((a) => ({ y: y(a), href: a.getAttribute('href') }));

  const numberLines = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const seen = new Set();
  while (walker.nextNode()) {
    const t = walker.currentNode.textContent.replace(/\s+/g, ' ').trim();
    if (t.length < 2 || t.length > 160 || seen.has(t)) continue;
    if (/[₹$£€]\s?\d|\d\s?(%|x\b|X\b|\+|Cr|L\b|K\b|M\b)/.test(t)) {
      const el = walker.currentNode.parentElement;
      if (el && visible(el)) { seen.add(t); numberLines.push({ y: y(el), text: t }); }
    }
    if (numberLines.length >= 60) break;
  }

  return {
    height: document.documentElement.scrollHeight,
    viewportWidth: window.innerWidth,
    scrollWidth: document.documentElement.scrollWidth,
    overflowsSideways: document.documentElement.scrollWidth > window.innerWidth,
    title: document.title,
    headings, ctas, fixed, forms, whatsapp, numberLines,
  };
}

(async () => {
  const a = args(process.argv.slice(2));
  if (a.help || !a.url) {
    console.log(fs.readFileSync(__filename, 'utf8').replace(/^#!.*\n/, '').split('*/')[0].replace('/*', '').replace(/^ \* ?/gm, ''));
    process.exit(a.url || a.help ? 0 : 1);
  }
  let puppeteer;
  // Look next to this script first, then in the folder you run it from.
  try { puppeteer = require(require.resolve('puppeteer', { paths: [__dirname, process.cwd()] })); } catch (e) {
    console.error('puppeteer not found. Run: npm install puppeteer  (in the folder you run this from)'); process.exit(2);
  }
  const name = a.name || new URL(a.url).hostname.replace(/^www\./, '').replace(/[^a-z0-9]+/gi, '-');
  if (a.shots) fs.mkdirSync(a.shots, { recursive: true });

  const browser = await puppeteer.launch({ headless: true });
  const result = { url: a.url, fetchedAt: new Date().toISOString() };
  try {
    for (const [label, vp] of Object.entries(VIEWPORTS)) {
      if (a.only && a.only !== label) continue;
      const page = await browser.newPage();
      if (label === 'mobile') await page.setUserAgent(MOBILE_UA);
      await page.setViewport(vp);
      await page.goto(a.url, { waitUntil: 'networkidle2', timeout: 60000 });
      // scroll through once so lazy sections render, then return to the top
      await page.evaluate(async () => {
        for (let p = 0; p < document.documentElement.scrollHeight; p += 700) { window.scrollTo(0, p); await new Promise((r) => setTimeout(r, 120)); }
        window.scrollTo(0, 0);
      });
      await new Promise((r) => setTimeout(r, a.wait));
      result[label] = await page.evaluate(collect);
      if (a.shots) {
        const short = label === 'desktop' ? 'desk' : 'mob';
        await page.screenshot({ path: path.join(a.shots, `${name}-${short}-first.png`) });
        await page.screenshot({ path: path.join(a.shots, `${name}-${short}-full.png`), fullPage: true });
      }
      await page.close();
    }
  } finally {
    await browser.close();
  }
  const json = JSON.stringify(result, null, 1);
  if (a.out) { fs.writeFileSync(a.out, json); console.log(`wrote ${a.out}`); } else console.log(json);
  for (const label of Object.keys(VIEWPORTS)) {
    const r = result[label]; if (!r) continue;
    const h1 = r.headings.find((h) => h.tag === 'H1');
    console.error(`${label}: height ${r.height}px, sideways overflow ${r.overflowsSideways ? 'YES (' + r.scrollWidth + 'px)' : 'no'}, H1 at y=${h1 ? h1.y : 'none'}, ${r.ctas.length} CTAs, first CTA y=${r.ctas[0] ? r.ctas[0].y : 'none'}, ${r.fixed.length} sticky/fixed, ${r.forms.length} forms, ${r.whatsapp.length} WhatsApp links`);
  }
})().catch((e) => { console.error(e.message); process.exit(1); });
