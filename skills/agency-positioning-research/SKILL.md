---
name: agency-positioning-research
description: A repeatable method to reposition a service business website (agency, studio, consultancy). Audits your own copy against your own proof, reads 10-15 peer sites across countries, their ads and ad landing pages on desktop and phone, checks their claims, then drafts headlines and an offer. Use for "reposition our agency site", "rewrite our homepage", "how do other agencies sell this", "competitor website research", "what should our offer be".
---

# Agency positioning research

Use this before rewriting a service business's homepage or offer. It turns "what should we say?" into a file of checked facts: what your own site proves today, what peers say and show, which of their claims hold up, what buyers say (via the [`buyer-voice-mining`](https://github.com/vishant-art/buyer-voice-mining) skill), and then the draft headlines and offer.

## When to use

- The business has changed what it sells (for example from a creative studio to a performance agency that also makes the ads) and the site still says the old thing.
- Leads are coming in for the wrong service, or not at all.
- You are about to write a guarantee, a pricing section or a new hero.

## Inputs you need

- Your own live site, and the real fee model and terms (from contracts or the founder, not from the site).
- Your own client results you are allowed to show, with dates, and the list of clients you must not use as proof.
- A browser that can take full-page screenshots, and Node with Puppeteer for `scripts/page_facts.cjs`.
- Access to the public Meta Ad Library (and, if relevant, the LinkedIn Ad Library and Google Ads Transparency Center).

## Method

Save each step to its own dated file as you go (see step 8). Each step can take an hour or more.

### 1. Audit your own site against your own proof

Go section by section down the live homepage. For each section write: what it says, and what kind of business it proves you are. Example (illustrative lines):

| Section | What it says | What it proves |
|---|---|---|
| Hero | "Performance marketing for D2C brands" | Performance agency |
| Numbers | "10,000+ videos delivered", "first batch in 2 weeks" | Creative studio |
| Testimonials | All about the quality of the videos | Creative studio |
| CTA | Books a "free creative strategy session" | Creative studio |

Then check:
- Does the pricing FAQ match the real fee model? (A site saying "a percentage of ad spend" while contracts use fixed fees by sales band is a contradiction a buyer will find on the first call.)
- Where does each CTA actually go, and what is that booking page called?
- Are case studies linked from the homepage at all?
- Are there uncommitted or unpublished pages that already fix part of this?

Why: the headline is the easiest line to change, so it often moves first while every proof block still describes the old business. Buyers trust the proof over the headline.

### 2. Read 10-15 peer sites in several countries

Pick peers that sell what you want to sell, not what you sell today. Cover your home market and at least two others (for an Indian agency: India, US, UK, Australia), because overseas agencies often show patterns local ones have not adopted yet.

For each peer, record in one block:
- **Serves:** who, and any stated size band or minimum spend.
- **Hero:** the H1 and sub-line, quoted exactly as fetched.
- **CTA:** button text and where it really goes.
- **Creative:** where ads or creative work appear, and whether they sit next to results.
- **Proof:** every number, with "their own claim" next to it.
- **Pricing:** what is shown, and what is hidden.
- **Section order.**
- **Verdict:** one or two sentences on what works and what is weak.

Rules for this step:
- Quote exactly as the page or tool returned it. If a reading tool cut a line off, write "(cut off)" rather than finishing it.
- Label every number as the agency's own claim until step 5 checks it.
- Note the fetch date. Sites change weekly.

### 3. Read their ads

Use the [`competitor-ad-research`](https://github.com/vishant-art/competitor-ad-research) skill to find each peer's active ads in the Meta Ad Library, ranked by days live, and to download and transcribe the videos before citing them.

Days live means the advertiser kept paying. It is a good sign, not proof that the ad wins clients.

Write down three things per strong ad: the hook (first line or first 3 seconds), the proof it uses, and the next step it asks for (WhatsApp, call, audit, download).

Public examples (Meta Ad Library, late 2026):
- An Indian agency (SocioNinja) ran a 90-second founder video for about 349 days: the founder names himself, names the buyer ("fashion and lifestyle brand founders"), lists what other agencies get wrong, gives a named method and one small-brand result, then offers a call on WhatsApp.
- The same agency ran a short text-led ad aimed at brands below a stated monthly sales band, offering a free diagnosis call.
- Peers also ran named client case studies as downloadable lead magnets, and long story-style text ads.

### 4. Read their ad landing pages on desktop and phone

Ad landing pages are often different from the homepage and closer to what converts. Open each page the ads link to.

Run the layout script on each:

```
node scripts/page_facts.cjs https://peer-landing-page.example --out peer.json --shots shots/
```

It records, for 1440x900 desktop and 390x844 phone: page height, whether the page scrolls sideways, H1 and headings with their y position, CTAs with y positions, sticky and fixed elements, forms and their fields, WhatsApp links, and every short line containing a number. It also saves first-screen and full-page screenshots.

Then look at the screenshots, and correct the DOM facts with what a visitor actually sees.

Why both: the DOM gives exact positions you cannot eyeball (first CTA at y=136, a sticky bottom bar on phone only). But it also reports things nobody sees. In one case the DOM found a lead form at the top of a page; the screenshots showed no form on the first screen, because it was a hidden pop-up. Write "Seen in screenshots:" lines separately from DOM facts.

Patterns worth recording (public examples, late 2026):
- A New York agency (RCKSTR Media) put its creative section second, right under the hero stats, with the ads playing next to its results.
- A UK agency (Webtopia) showed results as photo cards, each with the brand name and one result, which ties creative and outcome in one card.
- An Indian agency (The Brand Hawk) gave case studies with spend, sales and the date range together, the most checkable proof format in that set.

Also run the script on your own site. One overflow check found a phone page that scrolled sideways because of hidden screen-reader labels in a testimonial strip.

### 5. Check their claims

Rate each important claim:

| Rating | Meaning |
|---|---|
| Supported | An independent source confirms the number or the status |
| Plausible, partly supported | An outside source confirms the relationship, not the number |
| Plausible but unverified | Only on the agency's own pages |
| Contradicted | An outside source or the agency's own page disagrees |

Checks that found problems in practice:
- Partner badges: look the agency up in the official partner directory with the tier filter on. One "Premier Partner" claim returned no result with the Premier filter, only as a regular Partner.
- Internal consistency: one page showed three different total ad spend figures that could not all be true.
- Dates: read the caption on the screenshot, not just the copy. Our own first notes dated a case to the wrong year until the screenshot was read.
- Case study links: open "see full case study" links. One went to a page that did not contain the case it advertised.
- Named brands: search for the brand plus the agency. A large brand's growth may be real while nothing independent credits the agency.

Keep negative findings in your private notes. The point is to learn which proof formats buyers can check, and to make yours checkable.

### 6. Hear the buyer side

Run the [`buyer-voice-mining`](https://github.com/vishant-art/buyer-voice-mining) skill on the category: why buyers hire, why they leave, how they want to pay, which numbers they trust. Positioning built only from peers copies the peers.

### 7. Draft headlines and an offer

Write three to five headline options. Each must say plainly who it is for and what changes for them, with a number or a named thing where possible. Run the [`plain-english-copy-gate`](https://github.com/vishant-art/plain-english-copy-gate) skill on every option.

Example options (illustrative):
- "Performance marketing agency for D2C brands in India"
- "Grow your Shopify sales without your cost per order going up"
- "For D2C brands selling ₹10 lakh to ₹1 crore a month"

For the offer and pricing section:
- State the fee model, what it covers, the notice period and any setup fee. Hidden pricing was the norm among peers; buyers name it as a reason for distrust.
- Test any guarantee against your own client results before writing it. If fewer than most of your current clients would have met it, it is a promise you will break.
- Buyer research in this category found that buyers distrust guarantees. Lead with checkable proof; put a guarantee, if any, in the pricing section.

Rules for every number you show on your own site:
- Name the client, or say why the name is hidden.
- Give a date range.
- Show the source (a store or ad account screenshot).
- Use one figure for total ad spend across the whole site.
- Get the client's written permission before publishing their numbers.
- Never use a client you do not directly serve as your proof.

### 8. Save as you go, with a resume marker

Write each step to a dated file (`positioning-own-site-<date>.md`, `positioning-peer-sites-<date>.md`, and so on) and a short index file listing what is done, what is decided and the open questions for the founder.

If a step stops part way, end its file with a line `RESUME FROM HERE:` and what is left. A fresh session (or a fresh agent) is told to read the file and continue from that line, not to start over.

Why: this research runs across several sessions and agents. Without the marker, the next session redoes the first half and never finishes the second.

## Common traps

- Researching peers who sell what you sell today instead of what you want to sell.
- Paraphrasing a peer's headline and then quoting your paraphrase as theirs.
- Treating "live 300 days" as "this ad works".
- Writing layout findings from the DOM data without looking at the screenshots.
- Copying a peer's guarantee without testing it on your own clients.
- Using a big-brand result from a client you do not directly serve.
- Leaving the booking link named after the old service.

## What good output looks like

- An own-site audit table showing which sections prove which positioning.
- 10-15 peer blocks with exact quotes, fetch dates and verdicts.
- Ad and landing page notes with DOM facts and "Seen in screenshots" lines.
- A claim-check table with ratings and sources.
- A buyer summary from [`buyer-voice-mining`](https://github.com/vishant-art/buyer-voice-mining).
- Three to five headline options that passed the copy gate, a draft offer with the fee model stated, and the guarantee (if any) tested against real client results.
- An index file with decisions, open questions and any `RESUME FROM HERE` markers.
