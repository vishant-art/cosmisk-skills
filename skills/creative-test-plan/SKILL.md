---
name: creative-test-plan
description: Plan a first round of video ad tests for one product: one main pain to attack, product facts a creator can say, a pain-to-angle map, a fixed ad structure, a bank of filmable proof moments, a slate of about 10 concepts split between creator-led and editor-built, a raw shot list, guardrails, a dated timeline and how to read results. Includes a slate checker and a results reader. Use for "creative test plan", "plan our first 10 ads", "testing roadmap", "which ads should we test".
---

# Creative test plan

A test plan answers four questions before anyone shoots: what are we betting on, which ads test that bet, what footage do we need to make them, and how will we know which one won. It is written for one product (or one tight product line) on a new or stale account.

Pair it with:
- [`creative-concept-brief`](https://github.com/vishant-art/creative-concept-brief) to write each concept in full (reference ad, hooks, shot table).
- [`content-production-plan`](https://github.com/vishant-art/content-production-plan) to turn the slate into shoot kits, an assembly map and a delivery schedule.
- [`meta-campaign-proposal-check`](https://github.com/vishant-art/meta-campaign-proposal-check) before the launch structure goes live.

## When to use

- A new client or a new product needs its first round of video ads.
- An account has run out of winners and needs a fresh round with a clear reason behind each ad.
- Someone asks "what should we test next?" and the answer needs to be more than a list of hooks.

Do not use it for a single concept (use [`creative-concept-brief`](https://github.com/vishant-art/creative-concept-brief)) or for static ads only.

## Inputs you need

- The product page, live price and live offer. Check them on the day you write; both move.
- The brand's own guidelines: voice, words they ban, claims they will not make, visual do's and don'ts.
- Customer language: reviews, comments, DMs, support tickets, call notes. You need the buyer's words.
- Who the buyers are: the brand's personas if they have them, or your best read from reviews.
- Budget for the first month and the target cost per purchase.
- Number of creators you can afford and any fixed dates (a festival, a sale, a launch).
- Any past ad results, even weak ones. Real hook rates beat every assumption in this plan.

## The method

### 1. Write the bet in one sentence

Pick one buyer pain the whole slate attacks. Write it as one sentence and one supporting line in the buyer's words.

Good bets are friction or behaviour problems that the product fixes on camera. Example (made-up brand): "People skip conditioner on weekday mornings because it is a second bottle and a second rinse." A friction problem can be shown, talked about honestly, and needs no claim the brand has to defend.

Why: ten ads on ten unrelated ideas teach you nothing about the product. Ten ads on one bet, from different angles, tell you whether the bet is right and which angle carries it.

For a new account, start where the buyer already knows the problem and already buys something for it (solution-aware, problem-solution lead). She is already spending money on the problem, so the ad redirects existing demand instead of creating it.

### 2. Strip the product to what a creator can say out loud

A short table: what it is, how it works in one line, why it does not cause the usual side effect, where it is made (only if on-pack), how it is used, and the proof already on the site (review count, rating). Mark every number "verify the week we launch".

Then copy the brand's own rules into the plan word for word. Use their final filter on every concept. A typical one: "Would a real person say or do this in their own routine?"

### 3. Map pains to angles

List 3-5 pains (P1, P2...) in the buyer's terms. Then build an angle table:

| # | Pain | Persona | Angle: the core line, in her words |
|---|---|---|---|
| A1 | P1 | Working adult, 25-35, long days | "Two bottles every morning is too much, so I skip the conditioner." |
| A2 | P2 | Daily make-up wearer | "If it can't get this off, it isn't doing its job." |

Add seasonal or situational angles (a festival, office life, travel) as their own rows. Keep each angle to one sentence a person would actually say.

When an angle uses something from the brand's own guidelines (for example "office air"), keep the claim to what is visible: what is on her face at 7 pm. Avoid claims about what the environment does to skin. The first can be filmed. The second has to be defended.

### 4. Plan the awareness split

Weight the first round low-to-mid funnel so a winner shows up fast, with one or two cold-traffic swings. Example for 10 concepts: unaware 2, problem-aware 3, solution-aware 3, product-aware 2. Write the split down and tag every concept with its stage.

### 5. Fix the ad structure every concept follows

| Time | Job |
|---|---|
| 0-1 s | Visual hook, spoken hook and on-screen text all at once, each saying something different. Product in frame or implied. No brand name, no logo, no "introducing". |
| 1-3 s | Name her exact situation so she feels seen. |
| 3-8 s | First proof moment starts. If there is no visible proof by second 8, the concept is rejected. |
| 8-20 s | Second proof beat and the payoff. Cut every 2-3 seconds. |
| Last 3 s | Call to action with the offer. Every ad ends with one. |

Length: 20-30 s for talking concepts, 15-20 s for demo-led ones. Shorter for younger audiences.

Why: the first three seconds decide whether the rest is seen, and the proof decides whether it is believed. Fixing the structure lets you compare concepts on their idea, because the shape is the same.

### 6. Build the proof bank

List every honest proof moment the product has that a camera can capture. Each concept picks one hero proof and one backup. Typical entries:

- The one-go demo (the product doing the whole job in one pass).
- The hardest-case test, filmed with no cut through it so nobody can say it was edited.
- The after-check (a white pad, a clean towel, a mirror close-up).
- The texture or sound moment, macro, sound on.
- The "no side effect" moment, shown on the face or body, never stated.
- The shelf swap: removing the 3 products this one replaces.
- A visible timer turning "easy" into a number.

Why: proof that is filmed needs no claim. A demo of a product removing make-up is a product demonstration; a before-and-after of skin is a results claim, and platforms restrict those in many categories.

### 7. Write the slate

About 10 concepts. Split them into two kinds:

- **Creator-led** (about 4): one creator owns the whole video end to end.
- **Editor-built** (about 6): made in-house from the raw footage pool (split screen, mash-up of several creators, text-led, green screen, listicle over macro b-roll).

Each concept block has: number and kind, name, angle, persona, awareness stage, mechanic (reframe, contrast without comment, borrowed enemy, social witness, proof stack), format, length, owner or raw sources, hero proof, and 2-3 hooks each written as spoken line + visual + on-screen text. Write hooks in quotes, as words someone will say.

Rules for the slate:
- One message per concept.
- Comparisons go against the old way or a category ("wipes", "random sellers"), never a named competitor.
- Ingredient or origin talk goes in at most one concept, three facts maximum.
- Anything tied to a date (festival, sale) sits in its own concept, with its capture window written down.
- Add copy-paste rows for the client's concept sheet in the same column order they use.

Run `scripts/slate_check.py slate` on the slate CSV. It flags missing awareness stages, two concepts with the same angle, format and persona, editor-built concepts whose raw sources are not creators in the plan, and creators who feed fewer than two builds.

### 8. Cast creators to angles

One row per creator: who she needs to be (age, life, skin or body type, comfort on camera), the concept she owns, and the editor builds her raw footage also feeds.

Cast for the angle. Follower count matters less than whether she is believably the person in the angle. If two creators read as the same person, one test slot is wasted. For finding real creators, use [`ugc-creator-shortlist`](https://github.com/vishant-art/ugc-creator-shortlist).

### 9. Write the raw shot list

This list is the most important part of the plan. It is what turns 4 shoots into 10 ads. Every creator delivers all of it, on top of her own finished video.

Technical baseline: vertical 9:16, 1080p minimum, no filters or beauty mode, no music or burned-in text on raw files, clean audio, good light, files labelled by letter (`Creator1_A_hook1.mp4`).

Clips, lettered so editors can ask for them by name:

| Clip | What |
|---|---|
| A | Three separate takes of her hook. Lets you swap hooks on a winner without a reshoot. |
| B | Problem state, wide and close, two angles. |
| C | Product dispensed or opened, macro, 5 s or more. |
| D | Texture change or key sensory moment, macro, 8 s or more, sound on, no talking. |
| E | Application, wide and close. |
| F | The proof clip, close-up, no cuts. This clip cannot be edited. |
| G | Rinse or finish. |
| H | After state, natural light, relaxed face, no wince. |
| I | The after-check (pad, towel, mirror). |
| J | Product b-roll: in hand, on shelf, in a bag, label readable, 4-5 angles. |
| K | Her current products together, then being cleared away. |
| L | 5-6 utility lines, each as its own clip, said in her own words. Every creator records the same lines. |
| M | 10 s of reactions with no dialogue. |

The utility lines are what make the multi-creator mash-up possible. Write them as plain sentences ("It goes on like a gel and turns into foam.") and tell creators to paraphrase.

### 10. Write the creator brief template

One page per creator, three variables to fill (concept block, persona and angle, dates). Sections: who the brand is in 3 lines, your concept, who you are talking to, "you write the script in your own words", the four things that are fixed (the approved hook, the proof by second 8 with no cut, all raw clips, the call to action), what the brand wants it to look like, what the brand does not want, deliverables and dates.

### 11. Guardrails

A checklist the plan must pass before it goes to the brand:
- No skin or body before-and-afters. Product demonstrations are fine.
- No treatment or medical claims. Say what the product removes, does and feels like.
- No named competitors.
- Origin and manufacturer facts only if they are on-pack or on the product page.
- Review counts and ratings re-checked the week they go live.
- No clinical or expert language unless the brand supplies documentation.
- The offer line signed off by the brand before any call to action is recorded.

Run the brief and slate through [`plain-english-copy-gate`](https://github.com/vishant-art/plain-english-copy-gate) before sending.

### 12. Timeline

Work backwards from the one date that cannot move. Typical windows: concepts approved and samples shipped (product shipping is usually the longest step, so start it first), briefs out and hooks approved, shoots, raw delivered and checked with a reshoot window, editor builds and brand approval, launch. Write the immovable date in bold with one line on why it cannot slip.

### 13. Launch and read

Structure: put all concepts into one broad ad set. Ten creatives across ten ad sets on a first-month budget gives each one too little data to read. One pool lets delivery find the signal; then read at ad level. Wait at least five days before judging. Delivery will push most spend to a few ads; a concept with too few impressions to read (under about 5,000) has not been tested yet, so move it to a second ad set or the next round rather than calling it a loser.

Read the metrics in this order. Each one points to a different fix.

| Metric | Good | If weak, the problem is |
|---|---|---|
| Hook rate (3 s plays / impressions) | 25-30% or more | The first second. Below 20% is a hook problem; the rest of the ad was never seen. |
| Hold rate (ThruPlays / 3 s plays, or average watch time) | Compare within the slate | Seconds 3-8. The proof came late or did not land. |
| Outbound CTR | Compare within the slate | Offer or call to action. They watched and were not sold. |
| Cost per purchase | Against the brand's target | This one decides whether a concept keeps running. |

`scripts/slate_check.py read results.csv --target-cpp 600` prints these per ad with a one-line diagnosis. Ads under 5,000 impressions are marked "not tested yet". Without `--target-cpp` it reads the funnel only and does not judge cost. The 25-30% and 20% hook-rate lines are rules of thumb; your own account's past hook rates are a better bar once you have them.

Round two: the winner gets about five new hooks on the same body (this is why each creator shot three hook takes). A proven body with a new first second is usually the cheapest next test. A losing angle with a decent hook rate is retired; if people watched and still did not buy, the angle is wrong.

### 14. Open items

End with a numbered list of what you need from the brand to move: concept volume, creator status, the exact offer line, any raw assets they already hold, language approvals, approval of any comparison concept, and past performance data.

## The page

The plan reads best as one long page. `templates/test-plan.html` is a plain HTML skeleton with every section above, placeholder data for a made-up brand, a numbered contents box, concept blocks and tables. Fill it, keep the section order, and check it at phone width.

## Common traps

- Ten concepts that are really one idea with different hooks. Check angle, format and persona per row.
- A shot list that only asks for the finished video. One finished video is one ad.
- Proof in the last third of the ad. By then most viewers have gone.
- A festival concept with no capture plan. Real festival footage only exists on those nights.
- Splitting the first round across many ad sets and reading noise.
- Judging on day two.
- Copying review counts or prices from last month's deck.
- Hooks written as descriptions ("she talks about her routine") instead of lines in quotes.

## Worked example

Made-up brand: Fernbrook, a 2-in-1 shampoo and conditioner bar. All numbers are examples.

- Bet: people skip conditioner on weekday mornings because it is a second product and a second rinse.
- Angles: A1 rushed commuter, A2 swimmer with chlorine-dry hair, A3 traveller with a liquids limit, A4 beginner overwhelmed by hair routines, A5 monsoon humidity (seasonal).
- Split: unaware 2, problem-aware 3, solution-aware 3, product-aware 2.
- Slate: 4 creator-led (one per creator, A1-A4) and 6 editor-built (split screen with two timers, four-person mash-up of utility lines, text-led myth list, travel-bag listicle, swimmer green screen, macro lather with three facts).
- Proof bank: one-wash demo with no cut, comb-through test, travel bag before and after, timer.
- Launch: all 10 in one broad ad set, 5 days, then read. Results after 7 days: A2 swimmer at 31% hook rate and the lowest cost per purchase; A4 beginner at 14% hook rate. Round two: 5 new hooks on the swimmer body; A4 hooks rewritten once, then retired if still under 20%.

## What good output looks like

- One bet sentence a stranger understands.
- An angle table where every angle is a line in quotes.
- A slate where no two concepts share angle, format and persona, and every concept has proof by second 8.
- A raw shot list every creator receives, with lettered clips and shared utility lines.
- A guardrail list checked line by line.
- A timeline with the one immovable date marked.
- A launch structure and a metric ladder that says what each weak number means.
- A short list of open questions for the brand.
