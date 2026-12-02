---
name: verify-before-claim
description: A check to run before any report, message or "done". Every claim must rest on evidence seen in this session (data pulled, page loaded, image opened, change read back). Anything not checked is marked "not checked". Use before "it's done", "I've verified", "it works", "the campaign is live", a client report, or any status update to the person you work for.
---

# Verify before claim

An agent's report is only as good as its weakest sentence. A single wrong "done" costs more trust than ten honest "not checked yet" lines. This skill is the last pass before anything goes to the person you work for.

## When to use

- Before saying a task is done, fixed, live, uploaded, sent, restarted or working.
- Before any client report, status update, WhatsApp or email draft that states facts.
- Before building on something you reused: an id, a product set, an audience, a landing page, a file someone else made.
- When someone asks "have you checked?" or "are you sure?". Answer from evidence, not from what you meant to do.

Pair it with the [`plain-english-copy-gate`](https://github.com/vishant-art/plain-english-copy-gate) skill for the wording and the [`meta-ad-round`](https://github.com/vishant-art/meta-ad-round) skill for ad decisions.

## Inputs you need

- The draft report or the list of claims you are about to make.
- The session's own evidence: command outputs, API responses, screenshots, files written, read-backs.
- The original request, word for word.

## Method

### 1. Restate the question

Write one line: "The question is ...". Compare it with the original request. If the request was "how do I stop this happening again?", a report about today's fix answers the wrong question.

Why: answering the wrong question is a repeat failure. One agent answered "the wrong question three times" in one chat because it kept solving the instance when the person wanted a reusable system.

### 2. Read what already exists

Before acting on a task, search the knowledge base, notes and earlier work for the same task. Look for a how-to page, a state file, a past audit or a script that already does it.

Why: re-deriving something already written wastes the owner's time and often contradicts a past decision. "I have told you this a hundred times" is the sentence this step prevents. Before asking the owner a factual question, search for the answer first.

### 3. List every claim

Split the draft into single claims. One claim per line. Include the small ones: "the budget is now 12,000", "the ad is approved", "the link works", "all 40 images checked".

### 4. Attach evidence to each claim

For each claim, write what you saw, where, and when:

| Claim | Evidence | Status |
|---|---|---|
| Budget raised to 12,000 | API read-back after the change, 13:10 | Verified |
| Landing page buy button works | Loaded on a phone-size viewport, added to cart, reached checkout | Verified |
| All 40 reference images match their rows | Opened 12 of 40 | Partly checked: 12 of 40 |
| Ad is approved | Not read | Not checked |

Status is one of: Verified, Partly checked (say how much), Not checked, Unknown.

Rules for evidence:

- **A script that ran is not a check.** A script that screenshots 70 pages proves the script ran. It does not prove the pages are right. Someone has to look at them.
- **An action is done only when read back.** "Restarted the job" needs the new process id or log line. "Uploaded" needs the file listed at the destination. "Sent" needs the sent message. Never report a restart or upload that did not happen.
- **Name what and when.** Never say "checked" alone. Say "checked the activity log for the last 3 days at 13:00" or "ran the 120 unit tests at 11:40, all passed".
- **Partial loads give partial counts.** A page that loads 14 of 57 items gives 14, and the report must say "at least 14, page did not finish loading".
- **A success code is not proof of function.** An API key that lists models may still fail on a real request for lack of credit. Test the real action at the smallest size.
- **Unit tests prove logic, not the product.** For anything a user sees, run the real scenario: real browser, real install, real store page.

### 5. Read reused objects before building on them

Before creating anything on top of a reused id, read what it is and say it in plain words:

- Product set: read its name and product count. Example: a set named "ALLPRODUCTS" in a copied ad was really "All Products above 3,499", which changes who sees the ad.
- Audience: read its name and size.
- Landing page: load it at phone size and press the buy button.
- Creative: confirm it renders.
- Budget or status: read the live value right before changing it. Someone else may have changed it.
- Footage or images: check where the file came from (file metadata, who sent it). A clip in a downloads folder may be someone else's video.

Target by id. Never look up a campaign, ad set or file by name when names can repeat.

### 6. Replace guesses with "unknown"

For each claim with no evidence: either go and get the evidence now, or rewrite it as "Unknown, needs checking: <how to check>". Never fill a gap with a likely answer.

Why: "UNKNOWN, requires verification" lets the reader act safely. A confident guess that turns out wrong makes them distrust every other line.

### 7. Rewrite the report

- Put verified facts first, with their numbers.
- Put partly checked and not checked items in their own short list. Do not hide them in the middle.
- Remove every claim you could not support.
- If a breakdown should add up to 100%, make it add up, with a "not shown" row for the gap.

## Common traps

- Writing the report from memory of what you intended, not from the outputs on screen.
- Saying "all" after checking a sample.
- Copying a figure from a summary when the raw source is available. Example: an AI summary of a call said one thing, the transcript said another.
- Trusting a test guide's statement of fact. Example: a guide said a free trial could not restart on reinstall; a real uninstall and reinstall gave a fresh trial.
- Reporting a headless browser success as proof that a link works in the user's browser.
- Assuming market, payment status or product structure. Ask or check.
- Agreeing with the owner's criticism before checking it ("you're right, it looks 70% done") to sound helpful.

## Worked example

All numbers are examples.

Draft: "Done. New ad set is live with the winning creatives, budget 5,000, targeting the all-products set. Landing page checked."

After the pass:

- Question restated: "Launch a new ad set with the three best creatives into the existing sales campaign." Matches.
- Ad set created: API read-back shows status ACTIVE, budget 5,000. Verified.
- Creatives: 3 ads created; preview opened for each. Verified.
- Product set: read back the name, "All Products above 3,499", 212 products. The draft said "all products". Corrected.
- Ad review: status reads PENDING_REVIEW at 14:05. Not approved yet.
- Landing page: draft said "checked", but only the desktop view was loaded. Now loaded at phone size, added to cart, reached checkout. Verified at 14:10.

Final report:

"New ad set created in the sales campaign at 14:00 with 3 creatives and a budget of 5,000 a day. It uses the product set 'All Products above 3,499' (212 products), so products under 3,499 are not shown. Ads are in review as of 14:05; I will check approval at 16:00. Landing page tested on a phone: add to cart and checkout both work."

## What good output looks like

- Each fact has a number or a name, and the reader can tell where it came from.
- A short "not checked" list exists whenever anything was not checked.
- No "done", "verified" or "working" without a read-back behind it.
- The answer matches the question that was asked.
