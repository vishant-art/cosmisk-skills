---
name: ad-format-library
description: A catalogue of about 150 ad execution formats (animation, live action, UGC, static, AI-made, native and trend) used to widen a brand's creative mix when every ad has drifted into one style. Audits what the account runs, finds formats it has never tried, picks the ones that fit the product, and sources one watched reference per pick. Use for "our ads all look the same", "new creative formats", "creative diversity", "what else can we make".
---

# Ad format library

A format is a production style: how an ad is made and how it looks (stop-motion, street interview, fake text thread, slow-motion macro). An angle is what the ad says (price, proof, problem, gift). This skill is about formats. The full catalogue is in `references/formats.md`.

Why keep them apart: when a brand says "we need new creative", it usually means every ad looks alike, even if the messages differ. Meta says ads that look too similar can be grouped together in delivery, so ten new angles in the same format can behave like one ad. Changing the format is what gives the system something new to test.

## When to use

- An account's ads have settled into one or two styles (for example, all creator talking heads, or all product-on-white statics) and results have flattened.
- Planning a new batch of ads and you want each concept to be made in a different way.
- A brand asks "what else could we make?" and you need a list grounded in real ads.

Do not use it to choose the message. Pick angles from customer research and account data first, then use this skill to choose how to make each one. For turning a chosen format into a shootable script, pair it with the [`creative-concept-brief`](https://github.com/vishant-art/creative-concept-brief) skill. For finding live references, use [`competitor-ad-research`](https://github.com/vishant-art/competitor-ad-research).

## Inputs you need

- The brand's live and recent ads (the last 60-90 days), from Ads Manager or the brand's page in the Meta Ad Library.
- The product, price point and who buys it.
- The production budget and what the brand can actually shoot (studio, creators, founder on camera, product only).
- Any formats the brand has ruled out (for example, no AI-made people).

## Method

### 1. Audit what the account already runs

List every live and recent ad and tag each with one format from the catalogue. Count them.

Example result: 31 ads; 22 creator talking heads, 6 product-on-colour statics, 3 carousels. That is two formats doing almost all the work.

Write the count down. It is the "before" picture and it makes the gap obvious to the brand.

### 2. Find the white space

Go through the six sections of `references/formats.md`. Mark each format as:

- **Running**: the account already has it.
- **Tried and dropped**: the brand ran it before. Find out why it stopped before you suggest it again.
- **Never tried**.

Only the "never tried" and "dropped for a fixable reason" rows go forward.

### 3. Pick formats that fit the product

Score each remaining format on three questions:

1. **Does it show what this product needs shown?** Texture and craft need macro or process formats. A result needs before/after or a demonstration. A gift needs unboxing or still life.
2. **Can the brand make it this month** with the people and budget it has?
3. **Does it fit how the brand wants to be seen?** A premium brand can run one absurd or meme test. It should not make that its main line.

Pick 5 to 8 formats, spread across at least three of the six sections. Rank them in three tiers: highest fit, needs a reference from another category, cheap pattern-interrupt tests.

Why spread across sections: picking five UGC sub-formats still gives you five creator videos. The point is variety in how the ads are made.

### 4. Source one watched reference per pick

For each picked format, find one live ad that uses it and watch the whole ad. Record the brand, the Ad Library ID, the start date, and what happens in the first, middle and last frames.

Rules:
- **Never invent a link or an ID.** If you cannot find a live example, write `unverified` next to the format and say "reference still to find".
- **Watch past the thumbnail.** Sample at least three frames from every video. In our own research several thumbnails suggested a bold format and the frames showed a standard creator video.
- **Look outside the category.** Many formats that are new to a category already run elsewhere. If no brand in the category uses a format, that is a gap the brand can own, and the reference has to come from another category. The mechanic is what you copy. The category does not matter.

The [`competitor-ad-research`](https://github.com/vishant-art/competitor-ad-research) skill covers searching the Ad Library by country, ranking by days live and downloading by library ID.

### 5. Hand over as concepts

For each pick, write one short block:

- Format name and the watched reference (brand, ID, days live).
- What the ad would show for this product, in two or three plain sentences.
- What it needs: people, location, props, shoot days, edit effort.
- Which angle it carries.
- Why it fits (the answer from step 3).

Then hand the chosen ones to [`creative-concept-brief`](https://github.com/vishant-art/creative-concept-brief) for the full shoot brief.

## Rules and why

- **Formats are production styles.** Urgency, discount and testimonial are angles. Mixing the two lists produces briefs like "do a discount ad" that leave the crew with no idea what to shoot.
- **Mark anything unverified as unverified.** A made-up reference wastes a shoot day when the crew tries to copy something that does not exist, and it costs the brand's trust in every other reference you send.
- **One reference per format.** Two or three references for one format give the editor mixed instructions. Choose the clearest one.
- **Re-check the AI and trend sections each season.** They change fastest. A trend format from six months ago may now look dated in the feed.
- **Fit beats novelty.** A format that cannot show the product's main proof is a weak pick even if no competitor uses it.

## Common traps

- Listing formats the brand already runs because the audit was skipped.
- Picking five versions of the same format family.
- Quoting a reference from a trend article without watching the ad.
- Briefing AI-made people for a product whose proof depends on real results (skin, hair, fit). Buyers spot it and it can break platform rules on claims.
- Treating the catalogue as a menu to run all of. A small account can test two or three new formats a month at most.

## Worked example

Example brand: a premium handmade leather bag maker, ads mostly creator try-ons.

- Audit: 18 ads; 14 creator try-on videos, 4 product-on-white statics.
- White space and fit (top picks):
  1. "How it's made" process film. Shows the stitching that justifies the price. Reference to find in the category; if none runs, use a furniture or knife maker's process ad.
  2. Slow-motion macro of grain, stitching and hardware. Reference: a jewellery brand's rotating macro ad, watched, 3 frames noted.
  3. Magazine editorial spread static. No press needed; a lookbook-style cover with one headline.
  4. ASMR unboxing of the gift box. Answers "does it look cheap in person?".
  5. One test: FOOH-style giant bag in a city square, made with CGI. Marked as a test, outside the main line.
- Hand-over: five concept blocks, each with its reference, crew needs and angle.

## What good output looks like

- A before count of formats the account runs.
- 5 to 8 picks across at least three sections, tiered, each with a one-line reason tied to the product.
- One watched reference per pick, or a clear `unverified` flag.
- A short concept block per pick that a producer can cost and schedule.
