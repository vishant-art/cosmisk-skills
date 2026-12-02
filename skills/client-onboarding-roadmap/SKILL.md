---
name: client-onboarding-roadmap
description: Onboard a new marketing client with a 6-month roadmap they can read in five minutes (phases, month table of what we do, what the client does and the result, a day-by-day month 1, targets in writing) and set up their client memory the day they sign (call recording, notes per call, a short client profile updated weekly, an AI project that reads both). Includes a month-1 date calculator and an HTML roadmap template. Use for "onboard a new client", "client roadmap", "first 90 days plan", "set up client notes".
---

# Client onboarding roadmap

Two things decide whether a new client relationship starts well: the client knows exactly what happens each month and what they must do, and the agency remembers everything the client says. This skill produces both on the day the client signs.

The month table here comes from content-led lead generation for personal brands, coaches and consultants (organic content first, then a funnel, then paid ads). For a product brand selling online, keep the structure (phases, month table, month 1 by day, targets, per-client sheet, client memory) and replace the month rows with your D2C plan; [`d2c-launch-plan`](https://github.com/vishant-art/d2c-launch-plan) covers that side.

## When to use

- A client has signed or is about to sign.
- A client keeps asking "what are you doing this month?"
- The team keeps re-asking a client things they already said on a call.
- You are standardising onboarding across several clients.

## Inputs you need

- The client's intake form or onboarding call notes: offer, buyer, price points, current audience size, goals.
- The scope you sold: months, deliverables per month, billing terms.
- Who on your side runs calls, writes, edits and runs ads.
- A notetaker that records calls (any tool with transcripts and an export or automation trigger), shared storage (for example Google Drive), a team chat channel per client, and an AI project space that can read synced documents.

## Part 1: the roadmap

### 1. Set the phases and the working rules

Three phases. Example: **Foundation** (months 1-2), **Growth** (month 3), **Scale** (months 4-6). Organic content runs from the start; paid ads come once there is content and a funnel to send traffic to.

Then write five short working rules at the top of the roadmap. Examples:
- Six months, billed quarterly. Next month's assets are prepared while this month's content is being edited.
- Invoicing starts on the first shoot day.
- The strategy and positioning stay the same for the six months. Scripts, hooks and formats change based on what the numbers show.
- The offer leads with what the buyer wants (money, health, relationships). Your method is how you deliver it and stays out of the hook.
- Division of work: the agency brings the offer, content, funnel and leads; the client's own sales calls close them.

Why: clients judge an agency in the first month by whether the promised things arrive when promised. Rules written on page one prevent the arguments that otherwise come in month two (when billing starts, why scripts changed, who closes the sale).

### 2. Write the month table

One row per month, five columns. Every cell is a short phrase.

| Month | Phase | We do | Client does | Result |
|---|---|---|---|---|
| 1 | Foundation | Offer and messaging, 15 scripts, first shoot, content posted | Fill the form, approve scripts, attend the shoot | Content live |
| 2 | Foundation | 15 more scripts, landing page, video sales letter, ad copy, DM and booking setup, photoshoot | Approve copy, attend shoots | Assets live by about day 45, first organic calls |
| 3 | Growth | New content batch, small ad test, pixel training | Confirm ad budget, quick feedback, take calls | First paid leads, cost per lead, winning angle |
| 4 | Scale | Low-price entry product with the main pitch inside it, webinar, scale winning ads | Approve the product, report call feedback | Funnel connected |
| 5 | Scale | Scale ads, retargeting, DM setters at volume | Take calls (set a daily cap) | Predictable weekly leads |
| 6 | Scale | Optimise, testimonials, plan months 7-12 | Share results, join the review | Review against targets |

Below the table, one paragraph on why the order is what it is. Example: organic warms the audience all six months; ads scale lead volume; from month 4 there are several entry points (DMs, lead magnet, entry product, webinar), so income does not depend on one funnel; higher-tier programmes come only once leads are predictable.

Why the "client does" column matters: most delays in agency work are waiting on the client. Naming their job per month, in the plan they approved, makes the dependency visible before it causes a delay.

### 3. Write month 1 day by day

Month 1 is where trust is won or lost. Write it as dated steps:

1. **Day 0:** onboarding call, recorded and shared.
2. **2-3 days later:** 3 sample scripts to check tone and direction.
3. **About 7 days after their feedback:** the full batch approved.
4. **3-4 days later:** shoot day. Invoicing starts.
5. **Next 10 days:** editing and posting. The rest of the month builds month 2.

`scripts/month1_dates.py --onboard 2026-11-03 --feedback-days 2` turns these into real dates and prints the six month start dates and quarterly billing dates.

Why sample scripts first: three samples catch a wrong tone in two days. A full batch in the wrong tone costs a week and the client's confidence.

### 4. Coach the client's sales calls (if they close by phone)

When the client closes leads on calls, most of the conversion happens outside your work. Give them four short points:
- **Energy:** take calls only when rested and alert.
- **Confidence:** know your own results and say them plainly.
- **Conviction:** practise your own one-line belief in what you sell.
- **Logic:** walk the buyer through the process month by month so they trust the path.

Qualify leads by profile and business level. Never qualify by asking whether they can pay a set amount. If price is the barrier, offer a smaller first step.

### 5. Agree the working terms

- **Targets in writing, per client.** Examples: followers by day 60 and day 90, leads in the first 3 months. Targets that were only said on a call get remembered differently by each side.
- **Review flow:** sample first, then the full batch, with approval dates fixed on the call.
- **Updates:** say what is coming each month before it starts.
- **Access:** what logins you need and when (often none in month 1).
- **Extra ideas** from the client (new programmes, communities) are noted and revisited at a set month. This keeps month 1 focused without saying no.

### 6. Fill the per-client sheet

The last section of the roadmap is a blank two-column table you fill with the client on the call:

| Field | Answer |
|---|---|
| Core offer (one line, the buyer's language) | |
| Buyer's main desire | |
| Ideal buyer, and who to avoid | |
| Entry product and price | |
| Discovery call and main programme | |
| Script approval deadline and shoot date | |
| Ad test budget and launch date | |
| Targets: followers, leads, return | |

`templates/roadmap.html` is a page with all six sections and placeholder data for a made-up client. Send it as a page link or PDF, never as a chat message.

## Part 2: client memory, set up the day they sign

Every client call is recorded, transcribed, turned into structured notes, posted to that client's team channel, and written into documents an AI project reads. Nobody uploads anything by hand after setup. Full prompts and templates are in `references/client-memory-pipeline.md`.

### Three layers of memory per client

1. **Raw transcript.** Everything said. Kept in the notetaker and as a document in the client's folder. Read only when exact wording matters.
2. **Call log.** Structured notes per call: decisions, feedback on your work, taste signals, personality notes, business context, action items. Appended automatically after each call.
3. **Client profile.** Two to three pages: who they are, how they give feedback, their voice, what they approved, what they rejected and why, standing decisions, open threads. Rewritten weekly from the call log.

Why three layers: a 60-minute call is about 9,000 words. After ten calls an AI reading raw transcripts wades through 90,000 words of small talk to find that the client dislikes one word. Short, current notes beat volume.

### The setup, once (about half a day)

1. Notetaker on the agency account, connected to the calendars of everyone who takes client calls. Auto-join only meetings with external guests.
2. A client registry sheet: one row per client with a short uppercase code (the routing key), channel id, call-log document id, transcripts folder id, profile document id, AI project link and owner. Adding a client means adding a row.
3. One automation: new transcript, extract the code from the meeting title (`[CODE] Script review`), look up the row, then: if no row, post to an "unsorted calls" channel and stop; else fetch the transcript, run the call-notes prompt, save the transcript document, append the notes to the call log, and post a five-line summary with action items and links to the client channel.
4. Test it with one internal call titled `[TEST] Pipeline check` and a TEST row.

Why route by a code in the title: it is the only manual step, and it is a habit a whole team can keep. Anything cleverer (matching guest emails) breaks when a client brings a colleague.

### New client checklist (10 minutes, day of signing)

- Pick the client code.
- Create the client channel and copy its id.
- Create the client folder with a `Transcripts` subfolder, a call-log document and a profile document from the template.
- Add the registry row.
- Create the AI project, paste the project instructions template, add the call log and profile from the shared drive so they stay synced.
- Tell the client calls are recorded for notes and get a written yes.
- Rename every recurring invite with the client to start with `[CODE]`.

### Every call

Before: title starts with the code; invite sent from a connected calendar; agenda in the description.
During: say once that the notetaker is on. Say decisions out loud ("So we're dropping the podcast format, agreed?"). Repeat back any sharp taste comment so it gets quoted.
After (automatic): summary in the channel, notes in the call log, transcript filed.
After (2 minutes, call owner): read the summary, correct anything wrong in the thread and in the call log, turn action items into tasks.

### Weekly profile update

A scheduled job (or a person, for the first month) reads the call-log entries since the profile's "last updated" date and rewrites the profile: adds new taste signals and decisions, replaces superseded decisions with a dated note of what changed, never invents, merges duplicates to stay under three pages, and posts a three-line "what changed this week" note to the channel.

### Consent

Add a line to every client agreement that calls are recorded and transcribed for internal notes. Get a written yes at onboarding. Offer to pause the recorder when a client shares personal material. Check your country's data-protection rules with a lawyer.

## Common traps

- A roadmap with no "client does" column, so delays look like agency delays.
- Targets agreed verbally and remembered differently at month 3.
- Sending the full script batch before a sample.
- Billing that starts on signing while the first deliverable is three weeks away. Tie billing to the first shoot or first delivery and say so on page one.
- Dumping raw transcripts into the AI project.
- A call titled without the code, so it lands in unsorted and nobody notices. Check the unsorted channel daily.
- Replacing the call log instead of appending, which drops history from the synced project.
- A profile that only grows. Cap it and merge.

## Worked example

Made-up client: a career coach selling a 10-week programme to mid-level managers. Dates are examples.

- Onboarding call 3 Nov. Sample scripts 6 Nov. Feedback by 8 Nov, full batch approved 15 Nov. Shoot 19 Nov, invoicing starts that day. Editing and posting to 29 Nov. Next invoice (months 4-6) 19 Feb. These are the dates `month1_dates.py --onboard 2026-11-03 --feedback-days 2` prints.
- Targets in writing: 800 new followers by day 60, 20 qualified leads in the first 3 months.
- Client code `CAREERCO`. First call `[CAREERCO] Script review, week 1` lands in the channel 15 minutes after it ends: summary, three action items, link to the call log.
- Week 2 profile update adds: "Taste: no. Rejected 'hustle' framing on 6 Nov, said it sounds like a crypto ad." The next script batch avoids it.

## What good output looks like

- A roadmap page with working rules, a six-row month table with a "client does" column, month 1 with real dates, sales-call coaching if relevant, working terms with targets in writing, and a filled per-client sheet.
- A registry row, a client channel, a folder with call log and profile, and an AI project reading both, all created on the day of signing.
- Written consent to record.
- After the first call: notes in the channel within about 20 minutes, corrected by the call owner the same day.
