---
name: ai-design-tells-gate
description: Check a landing page, app screen or dashboard for the 20 design tells that make it look AI-built (tiny all-caps eyebrows, arrows on every button, three icon cards, stat rows, gradient heroes, everything in a card). Scores the page before and after, and requires you to look at full-size screenshots at 1440 and 390 px yourself. Use when asked to "de-slop this UI", "does this look AI-made", "review this page", or before showing any UI.
---

# AI design tells gate

A gate for any screen a customer or founder will see. It finds the patterns that make a page read as "an AI built this", scores them before and after your changes, and makes you look at the real page at full size before you call it done.

## When to use

- Before showing a landing page, pricing page, app screen, dashboard, browser extension panel or email template.
- After a page was built or heavily edited by an AI tool.
- When someone says a design "looks generic", "looks like every other AI site" or "looks fake".

It sits alongside other design skills (impeccable, design-review, web-design-guidelines, frontend-design). Those help you design. This one is the check before anyone else sees it.

## Inputs you need

- A URL or a local file you can open in a browser.
- A headless browser (Playwright or Puppeteer) or a normal browser with DevTools.
- The real content: product photos, real numbers, real customer quotes. If you only have placeholders, that is finding number one.

## The 20 tells (short list)

Full list with checks and fixes: `references/twenty-tells.md`.

1. Tiny all-caps eyebrows above headings
2. Three icon cards in a row (the biggest tell)
3. Everything in a card
4. Stat rows ("99.9% / 4.9 stars / 12M+")
5. Soft gradient hero
6. Gradient blobs and mesh backgrounds
7. Glassmorphism panels
8. Glow shadows
9. One italic word in the headline
10. Two-word sentences ("Pure sound. Every moment.")
11. The same thin display serif every startup uses
12. "AI-powered", "supercharge", "seamless" copy
13. Arrows on every button
14. Pulsing "live" dots and endless animations
15. Sparkle icons and emoji as icons
16. Text characters used as icons
17. Thick coloured side stripes on cards
18. Dithered or over-processed photos
19. One accent colour used for many roles
20. Placeholder data, and numbers as text where a chart would read faster

## Method

### 1. Capture the before state
Take full-page screenshots at two widths before changing anything:

```
npx playwright screenshot --viewport-size=1440,900 --full-page <url> before-1440.png
npx playwright screenshot --viewport-size=390,844 --full-page <url> before-390.png
```

### 2. Score it
Open the page at each width, paste `scripts/slop-score.js` into the DevTools console (or run it with `page.evaluate`). It prints a score out of 100, the count for each measurable tell, examples of the offending text, and how many numbers are shown as text against how many visual marks (charts, bars, meters).

Then score the manual tells (6, 7, 11, 12, 16, 17, 18, 19, 20) by eye and write them down. Record both:

```
Before: slop-score 62/100 at 1440, 58/100 at 390. Manual: tells 11, 19, 20.
```

### 3. Remove the tells
Work from the highest weight down: three cards, eyebrows, emoji, glow, loops, stat rows, italic headline. For each, use the fix in the reference file. Prefer one strong composition per section and real data visuals over more cards and labels.

Do not chase the number. Cutting type sizes or deleting hierarchy to raise a score makes the page worse. The score exists to catch defaults. The design decisions are still yours.

### 4. Capture and score the after state
Same widths, same commands, same script. Report before and after side by side.

### 5. Look at every crop yourself, at full size
Open each screenshot at 1x and scroll through it section by section, at 1440 and at 390. Look for:
- broken charts (lines below the axis, labels overlapping, empty states),
- misaligned forms and buttons,
- text overflowing or cut off on the phone width,
- placeholder text, test numbers or fake logos,
- sections that only work at one width.

Why: a design was once sent after checking only its text and an agent's report that it was "checked in screenshots". The reviewer opened it and found a broken chart and a misaligned signup form in seconds. An agent's "checked in screenshots" is not your check. If you have not looked, say so instead of sending it.

Also why full size: review at 0.5x or thumbnail scale hides exactly the problems above, and makes plain backgrounds and dull colour look fine when they are not.

### 6. Check motion if the page has any
Record or step through hover, scroll and open/close states. Confirm nothing loops forever without a reason and that reduced-motion settings are respected.

## Rules and why

- **Real assets or nothing.** Placeholder ads, stock clips and fake testimonials make the whole product look fake. Public pages carry no internal test data (one public page once showed numbers from a test log).
- **Desktop and phone both.** Many products are discovered on phones and used on laptops. A layout built only for one width fails the other group.
- **Study references at full size and in motion, across 4 or 5 products.** Copying one reference's surface (its line style, its font) misses its colour system and its motion.
- **Industry-grade by default for data screens.** A grey app background with white surfaces, coloured status badges with icons, key numbers as tiles with meters. Black-and-white pages with plain lists read as unfinished.
- **Raise brand conflicts with the owner.** If an approved brand guide asks for a tell (for example, one italic word in the headline), ask before keeping or dropping it.
- **Copy counts.** Run the words on the page through the [`plain-english-copy-gate`](https://github.com/vishant-art/plain-english-copy-gate) skill. A clean layout with "Unlock seamless growth" on it still reads as AI.

## Common traps

- Treating 100/100 as approval. The script measures eleven tells. Fonts, photos, colour roles and fake content need your eyes.
- Scoring only the hero. Tells pile up in pricing tables, footers and empty states.
- Checking at one width. A page can score 90 at 1440 and break at 390.
- Fixing by swapping one default for another (three cards become four cards, gradient becomes glow).
- Agreeing with feedback before checking. Look at the screen, then say what you see.

## Worked example

A SaaS landing page, before:
- slop-score 23/100 at 1440. Tells: eyebrows 7, threeCards 2, arrows 9, statRow 1, italicHeadline 1, loops 1 (pulsing dot), gradients 1 (purple-to-blue hero). Numbers as text 31, visual marks 0.
- Manual: "AI-powered" in the headline (12), brand orange used on buttons, tags, links and chart lines (19).

Changes: removed eyebrows and put the section names into the headings; replaced the two three-card rows with one product screenshot showing a real report and a short sentence under it; arrows kept only on the one "Start free trial" button; stat row replaced by one sourced line ("Example: 1,240 brands scanned in November"); pulsing dot removed; italic word taken out of the headline; gradient hero replaced by a flat background; orange kept for the main button only; the key comparison turned into a small bar chart.

After: slop-score 94/100 at 1440 and at 390 (the 6 points lost are the one arrow kept on purpose). Manual tells: none found. Crops reviewed at 1440 and 390: the chart's labels overlapped at 390, fixed by moving them below the bars.

## What good output looks like

A short report with:
- before and after slop-score at 1440 and 390,
- the manual tells found and fixed,
- what you saw in the full-size crops and what you fixed,
- anything not checked (for example, "motion not reviewed, the page has none" or "logged-in screens not reviewed"),
- links or paths to the before and after screenshots.
