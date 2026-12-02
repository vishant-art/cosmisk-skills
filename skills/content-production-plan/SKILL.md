---
name: content-production-plan
description: Plan how a few creator shoots become many finished video ads. Counts outputs by layer, casts creators to personas, writes short shoot kits and a shared b-roll list, builds the assembly map (one row per finished ad), sets an alignment checklist, and schedules delivery back from the deadline with cost per output. Includes a calculator and map checker. Use for "production plan", "how many ads from these shoots", "assembly map", "shoot kit", "content calendar for ads".
---

# Content production plan

The idea: you stop writing one script per ad. You design what gets captured and how it recombines. A handful of shoots, planned this way, yields several times as many finished ads (the worked example below gets 28 from 4 shoots), because hooks, lines and b-roll are shot as separate pieces that editors reassemble.

This skill covers production. For what to test and why, run [`creative-test-plan`](https://github.com/vishant-art/creative-test-plan) first. For writing a single concept in depth, use [`creative-concept-brief`](https://github.com/vishant-art/creative-concept-brief). For editing a talking-head take, use [`talking-head-ad-edit`](https://github.com/vishant-art/talking-head-ad-edit).

## When to use

- A brand wants a large batch of ads (10 to 40) from a few creators.
- You need to explain to a brand what they will receive, when, and what counts as "one ad".
- A strategist is about to write briefs and needs a structure that keeps creator scope small.
- Shoots keep producing one usable ad each and you want more out of the same spend.

## Inputs you need

- The single message the brand wants every ad to carry, and the one proof moment that shows it.
- Personas, ideally the brand's own persona list, with which products each persona buys.
- A concept bank (from a strategist, past work, or [`creative-test-plan`](https://github.com/vishant-art/creative-test-plan)).
- Creator budget per video, product cost, and whether the brand gives product credit.
- The deadline, and any fixed date the ads must run before (a festival, a sale).
- The brand's claims rules: what they can and cannot say, competitor rules, spelling of the brand name.

## How the old way and this way differ

| | One script per ad | Modular plan |
|---|---|---|
| Strategist writes | One concept, brief and 3 hooks per ad | One shoot kit per creator plus one assembly map |
| Shoots | One per ad | One per creator, plus b-roll |
| Where the ad is made | On the shoot | In the edit |
| A new idea costs | A reshoot | An afternoon of editing |

The craft stays the same: emotion first, the first three seconds decide it, one clear message.

## The method

### 1. Count the outputs by layer

Build a small table and agree it with the brand before anything else.

| Layer | How it is made | Count |
|---|---|---|
| Script A (hero) | creators x 1 script x 3 hooks | |
| Script B | creators x 1 script x 2 hooks | |
| Format ads | built in-house from pooled footage | |
| **Total** | distinct creatives + hook variants | |

Write both numbers: distinct creatives and hook variants. Example: 4 creators, Script A with 3 hooks and Script B with 2 hooks, plus 8 format ads = 12 + 8 + 8 = 28 outputs, of which 16 are distinct creatives and 12 are hook variants.

Why: "28 ads" means different things to different people. Agree in writing that a hook variant counts as an output and runs as its own ad. Settle this early to avoid a dispute at delivery.

`scripts/output_plan.py plan` does the arithmetic and the cost per output (see below).

### 2. One idea, one proof moment

Write one sentence that every output carries, and one proof moment every video lands on by second 8. Supporting points (range, price, delivery) back the idea up and stay secondary.

Why: 28 ads with 28 ideas teach you nothing and confuse the buyer. One idea in many forms lets you learn which form works.

### 3. Cast one persona per creator

| Creator | Persona | What they buy or use on camera |
|---|---|---|
| C1 | Primary persona, the core buyer | Their product set |
| C2 | Second primary persona | Their product set |
| C3-C4 | Secondary audiences | Their product set |
| C5 | An expert (trainer, practitioner) for authority | Their product set |

Give the primary personas the strongest scripts. An expert creator lends authority to the main claim. Let each creator speak in their natural language mix; across five creators the mix covers itself, so you do not shoot two language versions.

### 4. Plan format ads from pooled footage

List the in-house formats, what each is built from, and which selling point it leads with. Common ones:

- Multi-creator mash-up (best lines from all creators).
- Screen zoom on the proof (app or page recording plus creator reactions).
- Split screen (a generic "other way" versus this way).
- Fast-cut range montage (unboxing b-roll from every creator).
- Order-to-use demo with voiceover.
- Offer ad (b-roll plus offer graphics), only when a live offer is confirmed.
- Text-led myth-bust over b-roll.
- Green screen (creator plate over the app, site or a licensed background).
- AI-generated scenes, for concepts no creator can film.

None of these needs a separate shoot or creator fee. That is where the multiplication comes from.

Park the rest in three groups with a reason each: blocked until the brand confirms (celebrity contracts, competitor comparisons that need legal review, filming permissions), needs its own setup, and overlaps with round one.

### 5. Shoot design: the three-looks rule

Split each shoot into three looks. A look is one outfit, one location, one light. Inside a look, any piece can cut against any other piece. Across looks, nothing can.

Two rules follow:
1. **No connector words in any line.** "And then", "after that", "like I said" tie a line to one position. A line without them fits anywhere.
2. **Anything time-bound sits at the edges only.** Festival or sale references go in the first or last shot, never mid-body, and always with a plain alternate shot in the same look. Then the seasonal layer can be removed after the date passes.

Have every creator shoot all three looks. If one creator under-delivers, another's footage covers the gap.

### 6. Write the shoot kits

One kit per creator, three pages at most. A creator on a small fee who receives ten pages assumes the scope grew and asks for more. Six parts, in this order:

1. **The brand in 3 lines.**
2. **Your 2 videos.** For each: the idea in one line, every hook to shoot (each as its own take), 5-6 talking points to say in their own words, and the one must-show moment.
3. **The b-roll list**, the same for everyone (about 12 shots; see `references/shared-broll-list.md`).
4. **Shoot rules.** 9:16 vertical, no filters or beauty mode, daylight or ring light, clean audio, hold 2 seconds before and after each take, the proof shot in one unbroken take.
5. **What to send.** Raw files only, in folders named `Script A`, `Script B`, `B-roll`, hooks labelled `H1`, `H2`, `H3`. We edit.
6. **Timeline and payment.** Shoot within N days of the product arriving; payment within N working days of approved raw files.

Talking points, never a word-for-word script. Read them aloud before sending to catch connector words.

### 7. Be honest in the creator agreement

The creator agrees to "2 videos plus a b-roll list". Alternate hooks are alternate opening lines, which is normal for paid UGC. Add one plain line to the agreement: "Footage may be edited into multiple ad versions for paid use." Agree paid-usage rights for a set number of months.

### 8. Build the assembly map

One row per finished output. This replaces the concept document. It goes to the brand for sign-off and to the editors as their build list.

Columns: `id, type (ugc|format), source (creator or footage pool), concept, look, hook_family, opening_hook, treatment, funnel (tof|mof|bof), body_clips, end_card, editor, status`.

Check it with `scripts/output_plan.py map assembly_map.csv`. It flags:
- Sameness: two rows that share look, hook family and treatment. Fix it in the map, before the edit.
- Hooks missing or written as descriptions.
- The funnel mix. A trust-building launch slate leans cold; example 16 top, 8 middle, 4 bottom of 28.

When a brand asks for scripts, show them the map. Thirty rows stating exactly what each video is gives them more to check than a script would.

### 9. Write the messaging rules once

A short list every script and edit follows. Typical rules:
- Never overstate a claim the brand qualifies ("most products are tested" stays "most"). Creators only show products where the proof exists.
- No "only" or "best" claims. First-person opinion is fine ("where I buy").
- No competitor names, logos or screenshots. The other side stays generic.
- No health or body-result claims, no before-and-after bodies.
- A list of facts you may use, each marked "confirm before the edit locks" if it can change (brand count, live offer, shipping threshold).
- Brand name spelling on screen.

### 10. Get the alignment checklist answered in writing

One call or one email, answered in writing, before creators are booked:
- What counts as an output (distinct creatives plus hook variants, each a separate ad).
- Formats in scope (for example 9:16 video only; statics and carousels out unless added).
- Product credit for creators, so the order and delivery are filmed for real.
- Which products have the proof the ads rely on.
- Facts that vary between sources (the brand's form says one number, the site another).
- The live offer and dates for any offer ad.
- Any celebrity or partner deals a concept depends on.
- Approval speed: hooks approved within 48 hours, one consolidated feedback round per batch within 48 hours.
- Usage rights and duration.

Why: every later expectation rests on these answers. Most delivery disputes trace back to one of them being assumed.

### 11. Hand off to the strategist

Their deliverables: one page of brand context, one shoot kit per creator, the shared b-roll list, and the assembly map extended with body clips, end card, editor and status.

Their checkpoints: hooks to the brand before any shoot, raw-footage check within 24 hours of each delivery (every hook, the proof shot and the b-roll present; ask for reshoots at once), and one editor feedback round on the first batch.

Pay the strategist a flat fee per slate, scaled by distinct creatives, with milestones (example: half on brand context, kits and the assembly map, half after the editor feedback round). Per-script pay stops making sense when several outputs have no script.

### 12. Schedule backwards from the deadline

Start from the deadline and the date the ads must run before. Typical chain:

| Step | Typical gap |
|---|---|
| Alignment call, checklist answered | day 0 |
| Creators confirmed, kits and b-roll list ready | +2 days |
| Hooks approved, products ordered | +1 day |
| All shoots done | product delivery + 5 days |
| Raw checked, reshoots requested | +2 days |
| Batch 1: hero script outputs plus anything date-bound | +5 days |
| Brand feedback, one round | +2 days |
| Batch 2: everything else plus batch 1 fixes | +5 days |

Put date-bound ads (festival, sale) in batch 1 so they run before the date. `scripts/output_plan.py plan --deadline` prints this chain with real dates and tells you if it misses.

### 13. Cost per output

Creator cost = creators x videos each x fee per video. Divide by total outputs for cost per output. Add product cost if there is no brand credit, strategist fee, and generation credits for AI ads. Hook swaps on a finished edit take minutes, so editing cost per output falls as hook variants rise.

### 14. Editor handoff

Editors get the assembly map, the raw folders, and one standards file with the agency's editing rules (cutting, hooks, b-roll, captions, audio, export, plus a section per client). When a review note is a general rule, add it to the standards file only after a person approves it, so the file does not fill with one-off preferences.

## Using the script

```
python3 scripts/output_plan.py plan --creators 4 --hooks-a 3 --hooks-b 2 --formats 8 \
  --fee-min 2500 --fee-max 4000 --product-cost 0 --start 2026-03-02 --delivery-days 2 --deadline 2026-03-27
python3 scripts/output_plan.py map examples/sample_assembly_map.csv
```

Both modes print plain text. Run `--help` for every flag.

## Templates

- `templates/production-plan.html`: the brand-facing page, in this order: plan on one page (layer table, one idea, proof moment), casting, format ads and parked list, assembly map, messaging rules, alignment checklist, timeline, cost. Plain CSS, works at phone width.
- `templates/shoot-kit.md`: the six-part creator kit.
- `references/shared-broll-list.md`: the shared b-roll list to adapt.

## Common traps

- Agreeing "28 ads" without agreeing that hook variants count.
- A ten-page brief for a creator on a small fee.
- Festival lines in the middle of a talking point, which kills the footage after the festival.
- Lines with "and then" that only fit one slot.
- One creator per look, so a weak shoot leaves a hole nothing can fill.
- Raw footage checked a week late, when the creator has moved on.
- Offer ads built before the offer is confirmed.
- Promising statics or extra ratios that were never priced.

## Worked example

Made-up brand: Peakstack, an online store selling sports nutrition from many brands. All numbers are examples.

- One idea: buy supplements where you can see the lab report. Proof moment: scrolling to the report on the product page, one take, by second 8.
- Layers: 4 creators x Script A x 3 hooks = 12; 4 x Script B x 2 hooks = 8; 8 format ads. 28 outputs, 16 distinct.
- Casting: C1 serious lifter, C2 gym beginner, C3 busy professional, C4 certified trainer.
- Cost: 8 creator videos at 2,500-4,000 = 20,000-32,000, which is 714-1,143 per output. Product covered by brand credit.
- Timeline: alignment 2 Mar, kits 4 Mar, hooks approved 5 Mar, shoots done 12 Mar, raw check 14 Mar, batch 1 (14 outputs including the sale ad) 19 Mar, feedback 21 Mar, batch 2 26 Mar against a 27 Mar deadline.
- Map check flagged two Script B rows for C2 with the same look, hook family and treatment; one was moved to the second look.

## What good output looks like

- A layer table with total outputs, distinct creatives and hook variants, agreed by the brand.
- One idea sentence and one proof moment.
- A casting table and a format table with no extra shoots.
- Short shoot kits in the six-part order and one shared b-roll list.
- An assembly map that passes the checker.
- An alignment checklist with written answers.
- A dated schedule that lands date-bound ads first, and a cost per output.
