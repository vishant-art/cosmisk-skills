---
name: buyer-voice-mining
description: Collect what real buyers say about a category in their own words (why they hire, why they leave, how they want to pay, which numbers they trust), read word for word on the live page, counted once per quote and once per person, with vendor opinions kept apart and the limits of the evidence written down. Use for "what do customers say about X", "voice of customer research", "why do clients leave agencies", "buyer quotes for our homepage", "objection research".
---

# Buyer voice mining

A method for building a quote bank from what buyers of a service or product actually wrote in public, so positioning, landing pages and sales calls answer the objections buyers have, not the ones sellers imagine.

## When to use

- Before rewriting a homepage, an offer, pricing or a sales script.
- When a business wants to know why customers leave, or why leads do not convert.
- As step 6 of the [`agency-positioning-research`](https://github.com/vishant-art/agency-positioning-research) skill.

It works for any category. The examples below come from research into what D2C brand founders say about performance marketing agencies.

## Inputs you need

- The category and buyer in one line ("D2C founders in India hiring a performance marketing agency").
- The four questions you need answered. Default set: why they hire, why they leave, how they want to pay, which numbers they trust.
- A browser that can read pages that need a login or block scripts (LinkedIn, review sites).
- A target, for example 50+ quotes from 25+ different people, with at least half from the home market.

## Method

### 1. List sources by how close they are to the buyer

| Source type | What it is good for | Its bias |
|---|---|---|
| Buyer's own posts (LinkedIn, X, forums) | Why they leave, how they want to pay | Loud, often written after a bad experience |
| Review sites (Clutch, G2, Google reviews) | What builds trust, what they praise | Almost all 4.5-5 stars; sellers ask happy clients to write them; some are edited transcripts written up by the site |
| Trade press interviews and panels | How larger buyers think | Speakers are often senior people at big companies, not small founders |
| Podcasts and video interviews | Longer reasoning | Slow to transcribe; check timestamps |
| Forums (Reddit and similar) | Unfiltered complaints | Often blocked to automated readers; anonymous |

Write down which sources you will try. Note any that are blocked and why, for the next run.

### 2. Search from the buyer's side

Generic searches ("performance marketing agency India") return sellers talking about themselves. Phrase the search the way a buyer writes:

- "as a D2C founder" agency
- "changed agencies" / "fired our agency" / "our agency" Meta ads
- "skin in the game" agency retainer
- the category plus "regret", "lock-in", "notice period"

Inside a site's own search (LinkedIn content search, for example) these buyer-framed phrases surfaced real founder posts; generic searches surfaced agency posts.

### 3. Read every quote word for word on the live page

Open the page and copy the exact words. Nothing paraphrased goes inside quote marks. If a quote is in a review, read the full review, including any "what could be improved" field; that is where the complaints sit.

Record for each quote: an id, the person (name and role, or a description if anonymous), buyer or vendor side, country, source URL, date, the themes it supports, and whether you read it on the live page this run.

For pages where the date is hidden, note how you worked it out (some platforms encode the posting time in the post id; check it against the "2mo" style label on the page).

Why: summaries, search snippets and AI answers change words. A quote you cannot show on the page is a quote a sceptical reader can dismiss, and you will be the one who changed it.

### 4. Count carefully

- **One quote counts once.** The same words reposted in a second place are one quote.
- **Count people as well as quotes.** Ten quotes from one angry founder is one person's view. Report both numbers for every theme.
- **Vendor opinions go in a separate list and are never counted.** An agency owner saying "clients leave because of the product" is a seller's view, however senior they are.
- **Mark thin themes.** A theme backed by fewer than three people is a lead, not a finding.

`scripts/quote_tally.py` does the counting from a CSV and flags duplicates, unverified rows, vendor rows, missing sources and long quotes:

```
python3 scripts/quote_tally.py quotes.csv --min-people 3 --max-words 15 --md themes.md
```

Try it on `examples/sample_quotes.csv` (invented quotes in the right format).

### 5. Write the limits of the evidence

Before any findings, list what the evidence cannot tell you. From the agency research:
- Review sites skew to 4.5-5 stars and are solicited by the seller. Good evidence for what builds trust; weak evidence for why buyers leave.
- Some reviews are phone interviews written up by the review site, not typed by the client.
- Panel speakers worked at large companies, not small brands.
- Reddit was blocked from the network used, so forum complaints are missing.

Why: a reader who sees the limits first trusts the findings more, and the next researcher knows where the gaps are.

### 6. Turn counts into findings

For each of your four questions, write the top themes ranked by distinct people, each with its counts and the quote ids. Then one paragraph of what it means for the page, offer or script you are building.

Example structure (themes from the agency research; counts are from that run):
- **Why buyers leave:** a fixed fee paid whether or not sales come (13 quotes); the agency's ROAS does not match store sales or profit (8); the founder or an in-house team does as well (8); the small brand gets junior staff and a template (6).
- **What builds trust:** proof from brands like theirs with numbers; being judged on sales and profit, not platform metrics; senior people who reply fast; a weekly view of what was changed and why.
- **How they want to pay:** split. Some founders publicly asked for revenue share; one later accepted a monthly fee once deliverables, billing and a fair exit were clear. Lock-ins and advance fees were named as a cause of anger.
- **Numbers they trust:** store or bank sales and profit over platform ROAS shown alone.

Keep findings in the buyers' terms. If buyers say "my Shopify sales" and "my P&L", write that, not "revenue attribution".

### 7. Handle quotes from public posts with care

- To publish a quote (on a site, in a deck shared outside the team), keep it short (under about 15 words) or paraphrase it outside quote marks, and link the source.
- Do not put a private person's name next to a complaint on your own marketing page without their permission.
- Keep the full quote bank, with names and URLs, in your private research notes.

### 8. Note what to do next run

End the file with blocked sources, tools that failed, searches that worked, and sources not yet tried (podcasts, video interviews, forums from another network). If the run stopped part way, add a `RESUME FROM HERE:` line.

## Common traps

- Counting one prolific poster's ten quotes as ten data points.
- Mixing an agency owner's opinion into buyer findings because they wrote it as "clients tell us...".
- Quoting a search snippet without opening the page.
- Treating 5-star reviews as evidence of why clients stay, when they are evidence of what the seller chose to show.
- Finishing a cut-off sentence from memory.
- Writing findings in seller vocabulary the buyers never used.

## Worked example

Question: why do D2C founders leave performance agencies?

1. Sources tried: LinkedIn founder posts, Clutch reviews of Indian agencies, two trade press articles, one X thread. Reddit blocked; Trustpilot behind a bot check, not bypassed.
2. Search inside LinkedIn: "as a D2C founder" agency ROAS. Generic searches were dropped because they returned agency posts.
3. 63 quotes read on live pages, from 33 people; 43 quotes from 19 people in India. About a dozen agency-side posts kept in a separate list, not counted.
4. Tally: "fixed fee whatever the result" leads on people and quotes. "ROAS does not match store sales" second.
5. Limits written first. Findings written per question.
6. Implication for the homepage: lead with store sales next to ad spend, state the fee model openly, do not lead with a guarantee.

## What good output looks like

- A quote bank (CSV or table) where every row has a source URL, a date, a person and "read on the live page: yes".
- A limits section before the findings.
- Theme counts by quotes and by distinct people, with thin themes marked.
- Vendor opinions in their own uncounted list.
- Findings per question in the buyers' own words, and a short "what this means" for the work at hand.
- Notes for the next run.
