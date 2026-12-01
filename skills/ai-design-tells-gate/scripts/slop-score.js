/* slop-score.js: counts AI design tells on the page that is open in the browser.
   How to run: open the page, open DevTools > Console, paste this whole file, press Enter.
   Or with Playwright/Puppeteer: page.evaluate(fs.readFileSync("slop-score.js", "utf8")).
   Optional: set window.SLOP_ROOT = document.querySelector("main") first to score one region only.

   Returns and logs { score, tells, examples, data }.
   score starts at 100 and loses points for each tell (see references/twenty-tells.md).
   It counts the tells a script can measure. The rest (fonts, photos, colour roles,
   placeholder content) you score by eye. A score of 100 is not a review. */
(() => {
  const root = window.SLOP_ROOT || document.body;
  const vis = (el) => {
    const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== "hidden" && s.display !== "none" && Number(s.opacity) > 0.05;
  };
  const txt = (el) => (el.innerText || "").trim();
  const own = (el) => Array.from(el.childNodes).filter((n) => n.nodeType === 3).map((n) => n.textContent).join("").trim();
  const isCard = (el) => {
    const s = getComputedStyle(el), r = el.getBoundingClientRect();
    const bw = parseFloat(s.borderTopWidth) || 0, rad = parseFloat(s.borderTopLeftRadius) || 0;
    const bg = s.backgroundColor !== "rgba(0, 0, 0, 0)" || s.backgroundImage !== "none";
    return r.width > 60 && r.height > 40 && rad >= 8 && (bw >= 1 || (bg && s.boxShadow !== "none")) && bg;
  };

  const all = Array.from(root.querySelectorAll("*")).filter(vis);
  const out = {};
  const add = (k, el, t) => {
    out[k] = out[k] || { n: 0, eg: [] };
    out[k].n++;
    if (out[k].eg.length < 3) out[k].eg.push(String(t || txt(el) || el.tagName).slice(0, 40));
  };

  all.forEach((el) => {
    const s = getComputedStyle(el), t = own(el) || (el.children.length ? "" : txt(el));
    const fs = parseFloat(s.fontSize), ls = parseFloat(s.letterSpacing) || 0;
    if (t && t.length >= 3 && t.length <= 40 && fs <= 13.5 && (s.textTransform === "uppercase" || (t === t.toUpperCase() && /[A-Z]{3}/.test(t))) && ls >= 0.4) add("eyebrows", el, t);
    if (el.matches("a, button, [role=button]") && /[→↗›»➔⟶]/.test(txt(el))) add("arrows", el);
    if (s.animationIterationCount === "infinite" && s.animationName !== "none") add("loops", el, el.className + " " + s.animationName);
    if (/gradient\(/.test(s.backgroundImage)) add("gradients", el, el.className || el.tagName);
    if (/0px 0px (1[5-9]|[2-9]\d|\d{3})px/.test(s.boxShadow)) add("glow", el, el.className || el.tagName);
    if (isCard(el)) add("cards", el, el.className || el.tagName);
    if (/[✨⚡🚀🔥💡]/u.test(t)) add("emoji", el, t);
  });

  root.querySelectorAll("h1, h2, h3").forEach((h) => {
    if (vis(h) && (h.querySelector("em, i") || getComputedStyle(h).fontStyle === "italic")) add("italicHeadline", h);
  });

  // Three equal cards in a row.
  all.forEach((p) => {
    const kids = Array.from(p.children).filter(vis);
    if (kids.length !== 3 || !kids.every(isCard)) return;
    const ys = kids.map((k) => Math.round(k.getBoundingClientRect().top));
    const ws = kids.map((k) => Math.round(k.getBoundingClientRect().width));
    if (Math.max(...ys) - Math.min(...ys) < 6 && Math.max(...ws) - Math.min(...ws) < 12) add("threeCards", p, p.className || p.tagName);
  });

  // Stat rows: 3+ siblings on one line that each lead with a big number.
  all.forEach((p) => {
    const kids = Array.from(p.children).filter(vis);
    if (kids.length < 3) return;
    const tops = kids.map((k) => Math.round(k.getBoundingClientRect().top));
    if (Math.max(...tops) - Math.min(...tops) > 8) return;
    const big = kids.filter((k) => {
      const f = Math.max(...Array.from(k.querySelectorAll("*")).concat([k]).map((x) =>
        /^[↑↓]?[\d₹$€£~.,%★+ kKmM]+$/.test((x.innerText || "").trim()) ? parseFloat(getComputedStyle(x).fontSize) : 0));
      return f >= 20;
    });
    if (big.length >= 3) add("statRow", p, p.className || p.tagName);
  });

  // Two-word sentences ("Pure sound. Every moment.").
  root.querySelectorAll("h1, h2, h3, p, span, div").forEach((el) => {
    if (!vis(el) || el.children.length) return;
    const t = txt(el);
    if (/^(\S+\s\S+\.\s*){2,}$/.test(t)) add("twoWord", el, t);
  });

  // Data readability: numbers written as text against visual marks (svg, bars, meters, sparklines).
  let numbers = 0;
  all.forEach((el) => {
    if (el.children.length) return;
    const m = (el.innerText || "").match(/\d[\d,.]*\s*(%|days?|×)?/g);
    if (m) numbers += m.length;
  });
  const visuals = all.filter((el) => el.tagName.toLowerCase() === "svg" || el.tagName === "CANVAS" ||
    /(^|[\s_-])(bar|chart|meter|spark|hist|track|fill)([\s_-]|$)/.test(typeof el.className === "string" ? el.className : "")).length;

  const WEIGHTS = { eyebrows: 10, arrows: 6, loops: 8, gradients: 6, glow: 8, threeCards: 12, statRow: 8, italicHeadline: 8, twoWord: 6, emoji: 10 };
  let score = 100;
  for (const [k, w] of Object.entries(WEIGHTS)) {
    const n = (out[k] || {}).n || 0;
    if (n) score -= Math.min(w * 2, w + (n - 1) * Math.ceil(w / 4));
  }
  const cards = (out.cards || {}).n || 0;
  if (cards > 6) score -= Math.min(16, Math.round((cards - 6) * 1.5)); // "everything in a card"
  score = Math.max(0, score);

  const result = {
    score,
    tells: Object.fromEntries(Object.entries(out).map(([k, v]) => [k, v.n])),
    examples: Object.fromEntries(Object.entries(out).map(([k, v]) => [k, v.eg])),
    data: { numbersAsText: numbers, visualMarks: visuals },
    width: window.innerWidth,
  };
  console.log(`slop-score ${score}/100 at ${window.innerWidth}px`, result);
  return result;
})();
