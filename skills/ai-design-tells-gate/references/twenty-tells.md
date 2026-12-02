# The 20 AI design tells

Each tell is something a visitor reads, often without knowing why, as "an AI built this page". The first eleven come from a design breakdown of AI-built landing pages that was shared widely online (not linked here; treat its rankings as one reviewer's view, not a measured study). The rest come from our own design reviews of SaaS screens and landing pages that were rejected.

For each tell: what it looks like, why it reads as AI, how to check, and what to do instead. The weight is what `scripts/slop-score.js` subtracts from 100 for the first hit (repeat hits cost a little more, capped at twice the weight). Tells marked "manual" are not counted by the script; you score them by eye.

## Layout and composition

### 1. Tiny all-caps eyebrows above headings (weight 10)
- Looks like: a 11 to 13 px uppercase, letter-spaced label ("FEATURES", "HOW IT WORKS") above every heading.
- Why: very common on AI-generated pages. It is a default, so it signals a default.
- Check: any text 13.5 px or smaller, uppercase, letter-spacing 0.4 px or more.
- Instead: let the heading stand alone. If a section needs a label, make it part of the heading in normal case.

### 2. Three icon cards in a row (weight 12)
- Looks like: three equal boxes, each with an icon, a bold title and two lines of text.
- Why: the single biggest tell in the breakdown. It is the first layout every generator reaches for.
- Check: a parent with exactly three visible card children at the same top and width.
- Instead: one strong composition per section. Show the actual product doing the thing, or a real data visual.

### 3. Everything in a card (counted when more than 6 cards)
- Looks like: every block has a rounded border or a shadow, cards inside cards.
- Why: cards are a way to avoid deciding hierarchy.
- Check: elements wider than 60 px and taller than 40 px with radius 8 px or more and a border or shadow plus a background.
- Instead: use space, rules and type size to group. Keep cards for things the user can pick up, move or open.

### 4. Stat rows (weight 8)
- Looks like: "99.9% uptime / 4.9 stars / 12M+ users" in big numbers across the page.
- Why: generic proof with no source. Visitors have learned to skip it.
- Check: three or more siblings on one line that each lead with a number 20 px or larger.
- Instead: one real number with its source and date, placed next to the claim it proves.

### 5. Soft gradient hero (weight 6)
- Looks like: a pastel purple-to-blue or peach-to-pink wash behind the headline.
- Why: the default background of AI page builders.
- Check: any `gradient(` in a computed background image.
- Instead: a flat surface and a real product image, or one studio-lit photograph with a real shadow.

### 6. Gradient blobs and mesh backgrounds (manual, often caught by tell 5)
- Looks like: blurred colour blobs floating behind content.
- Instead: nothing. Empty space is a design choice.

### 7. Glassmorphism (manual)
- Looks like: frosted, blurred translucent panels over a colourful background.
- Why: it looked new in 2021 and now reads as a template.
- Instead: solid surfaces with clear contrast.

### 8. Glow shadows (weight 8)
- Looks like: a coloured halo of 15 px or more around buttons or cards.
- Check: box-shadow with 0 offset and 15 px or more blur.
- Instead: no shadow, or one offset shadow used on one element only.

## Type and words

### 9. One italic word in the headline (weight 8)
- Looks like: "Build ads that *actually* sell", often in a second colour.
- Why: a common AI-generator habit.
- Check: an `em` or `i` inside an h1 to h3, or an italic heading.
- Instead: let the sentence carry the emphasis. If a brand system asks for it, flag the conflict to the owner instead of silently keeping or dropping it.

### 10. Two-word sentences (weight 6)
- Looks like: "Pure sound. Every moment." "Same products. Same website."
- Why: slogan generator rhythm.
- Check: a text line made of two or more two-word sentences.
- Instead: one plain sentence that says what the product does, with a number if you have one.

### 11. Instrument-style serif display font by default (manual)
- Looks like: the same thin, high-contrast display serif on every new startup page.
- Instead: pick type for the content. A dense data product often wants a strong sans and tabular numbers.

### 12. "AI-powered", "supercharge", "seamless", "unlock" copy (manual, use plain-english-copy-gate)
- Why: these words describe nothing a user can check.
- Instead: say what the screen does: "Shows which ads have run longer than 30 days."

## Decoration

### 13. Arrows on every button (weight 6)
- Looks like: "Get started →", "Learn more ↗", "See pricing →" on every link and button.
- Check: a button or link containing an arrow character.
- Instead: arrows only where the button leaves the page or moves forward in a flow, if at all.

### 14. Pulsing "live" dots and endless animations (weight 8)
- Looks like: a green dot that pulses forever, shimmer loops, rotating badges.
- Why: motion with no event behind it. It also costs battery and attention.
- Check: any element with `animation-iteration-count: infinite`.
- Instead: animate only when something changed, and respect reduced motion.

### 15. Sparkle icons and emoji used as icons (weight 10)
- Looks like: sparkles next to any AI feature, rockets, lightning, fire, light bulbs.
- Check: those characters in your own UI text.
- Instead: a plain SVG icon set, or no icon.

### 16. Text characters used as icons (manual)
- Looks like: "+", "x", ">" typed as glyphs for buttons, misaligned with the text.
- Instead: SVG icons with a fixed size and alignment.

### 17. Thick coloured side stripes on cards (manual)
- Looks like: a 4 px coloured left border on every callout.
- Instead: change the background tint slightly, or use a heading.

### 18. Dithered or over-processed photos (manual)
- Looks like: grainy duotone or halftone treatment on stock photos.
- Instead: real product photos, lit and cropped well.

## Colour and data

### 19. One accent colour used for many roles (manual)
- Looks like: the brand colour on the main button, tags, links, chart bars, badges and the sparkline at once, so it stops meaning anything.
- Check: list every place the accent appears. More than two roles is a problem.
- Instead: the accent for the one main action per view and for one data meaning (for example, proven winners). Everything else neutral.

### 20. Placeholder data, and numbers written as text where a visual would read faster (manual)
- Looks like: "Lorem ipsum", fake logos, made-up testimonials, test-log numbers on a public page; or a wall of figures with no bar, meter or chart.
- Why: placeholder content makes the whole product look fake. A user who cannot interpret the numbers will not trust the tool.
- Check: every name, logo, quote and number on the page has a real source. Count numbers shown as text against visual marks; `slop-score.js` prints both.
- Instead: real assets or nothing. Turn the key comparison on each screen into a small chart.

## The premium recipe from the same breakdown

What the pages that did not look AI-built had in common:
- Monumental type running edge to edge.
- A real product image placed over the type, breaking the flat layer.
- One studio light with a real shadow.
- A Swiss grid with about 60 percent empty space.
- One floating control dock instead of many buttons.
- One living moment in the hero, and still elsewhere.

For dense SaaS screens the equivalent is: a calm grey app background, white working surfaces, coloured status badges with icons, key numbers as stat tiles with meters, and one accent for the main action.
