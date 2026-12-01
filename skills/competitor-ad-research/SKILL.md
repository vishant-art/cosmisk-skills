---
name: competitor-ad-research
description: Research competitor and category ads in the public Meta Ad Library across all countries, rank them by days live, download the videos by library ID with yt-dlp, watch and transcribe them before citing, and record ID, days live, hook, offer and destination in a table with a patterns section. Use for "competitor ads", "what ads are working in my category", "Ad Library research", "find winning ads to adapt", or a teardown of one brand's ads.
---

# Competitor ad research in the Meta Ad Library

The Meta Ad Library shows every active ad, its start date and its copy. It does not show spend or results. This skill turns it into evidence you can brief from: the ads that advertisers kept paying for longest, watched in full, with every claim traceable to a library ID.

## When to use

- Before writing a creative brief or script for a new product or category.
- When a brand asks "what are competitors running?"
- To find ad structures from other countries that can be adapted for your market.
- For a teardown of one brand's whole ad account (formats, angles, longest runners, offers).

## Inputs needed

- The category or product, in the words shoppers use (for example "hair growth serum", "linen co-ord set").
- A list of known competitor brands, if any, plus 3 to 5 search phrases.
- The market you sell in, and the language your ads will run in.
- Tools: a browser for the Ad Library, `yt-dlp` and `ffmpeg` (macOS: `brew install yt-dlp ffmpeg`), and a speech-to-text tool such as Whisper (`pip install openai-whisper` inside a virtual environment; the first run downloads the model).

## The method

### 1. Search wider than your own country

Search the Ad Library (facebook.com/ads/library, ad category "All ads", "Active ads") with the country set to **All**, then also **United States, United Kingdom, South Korea, Australia**, and finally your own market.

Why: in many markets the local results for a category are mostly copycat dropshippers recycling the same few videos. The strongest structures (story ads, founder ads, demonstration formats) usually come from established brands abroad. Adapting a foreign structure into your own language and setting often beats copying a local ad.

Search two ways:
- **By keyword:** the category phrase, the main benefit, the main ingredient or material.
- **By advertiser:** open each known competitor's page in the Ad Library and look at all of their ads.

### 2. Rank by days live and number of versions

For each ad, work out days live = today minus the "Started running on" date. Note how many versions or copies the ad has (the Library groups them as "This ad has multiple versions" or shows several ads with the same creative).

Sort by days live, longest first. Then look at versions.

How to read it:
- **A long-running ad means the advertiser kept paying for it.** That is a good sign that it brings in enough. It is not proof that it works: some brands forget ads, some run them on tiny budgets, and some keep them for brand reasons. Say "ran 260 days", never "proven winner".
- **Many versions of one creative** (different first lines, sizes or languages) mean the brand is investing in that idea.
- **Compare within one advertiser.** An ad that has run 2 to 3 times longer than that brand's typical ad says more than a raw day count.
- **Ignore ads under about 14 days for ranking.** They are still in testing. Note them as "new" if the angle is interesting.

### 3. Get library IDs without breaking the browser

Each ad card shows "Library ID: <number>". Collect IDs with short reads of the page: scroll a little, read the IDs and start dates in view, repeat. Open a single ad at `https://www.facebook.com/ads/library/?id=<LIBRARY_ID>`.

Why: long automated scroll-and-read scripts freeze the Ad Library tab, and browsers block bulk downloads from facebook.com and the signed video URLs. Keep browser work to reading IDs and dates.

**Never quote a partial load as a total.** The Library loads ads in batches. If you say "the brand runs 14 creator ads", scroll to the end first, or say "14 of the ads loaded". One teardown quoted 14 creator ads from 11 creators when the full count was 57 from 26.

### 4. Download the videos by library ID

```bash
mkdir -p ads
yt-dlp -o "ads/ad_<LIBRARY_ID>.%(ext)s" "https://www.facebook.com/ads/library/?id=<LIBRARY_ID>"
```

For a list of IDs in `ids.txt`, one per line:

```bash
while read id; do
  yt-dlp -o "ads/ad_${id}.%(ext)s" "https://www.facebook.com/ads/library/?id=${id}"
done < ids.txt
```

yt-dlp has a Facebook ads extractor, and in our runs public ads downloaded without a login. Facebook changes its pages often, so this can break: update yt-dlp first (`yt-dlp -U` or `brew upgrade yt-dlp`), and if a download still fails, record the ad on screen or watch it in the Library and note what it says. Download a few at a time, not hundreds.

### 5. Watch and transcribe before you cite anything

```bash
ffmpeg -i ads/ad_<ID>.mp4 -vn -ac 1 -ar 16000 ads/ad_<ID>.wav
whisper ads/ad_<ID>.wav --model small --output_format txt --output_dir ads/
```

Then watch the video. For each one, write down:
- **Hook:** the first 3 seconds, both what is said and what is shown.
- **Structure:** the order of beats (for example problem, failed fixes, discovery, demo, proof, offer).
- **Proof:** the claims, numbers, reviews or before-and-after shown.
- **Offer:** price, discount, bundle, guarantee, free trial or free call.
- **Call to action and destination:** the button text and the link domain.
- **Format:** talking head, founder, UGC creator, text on video, static, carousel, partnership ad.
- **Length** in seconds.

Why: the ad text in the Library is often different from what is said in the video, and thumbnails mislead. Citing an ad you have not watched leads to briefs built on things the ad never says.

Quote ad copy exactly. Numbers in ads are the advertiser's own claims; label them as claims, not facts.

### 6. Check the landing page

Open the destination link on a phone-sized screen for the top ads and note:
- Product page, collection page, long sales page (VSL or advertorial), quiz, WhatsApp chat or lead form.
- The offer as shown on the page, and whether it matches the ad.
- Price, bundle sizes, guarantee, reviews count.
- How many taps from landing to checkout.

If you did not open a landing page, say so in the notes ("Destination: link domain and button text only, page not opened").

### 7. Record everything in one table

| Advertiser | Library ID | Started (days live) | Versions | Format, length | Hook (exact words) | Offer | CTA and destination |
|---|---|---|---|---|---|---|---|

Every claim in your summary must carry a library ID, so anyone can open `https://www.facebook.com/ads/library/?id=<ID>` and check it.

At the top of the document, state: the date checked, the countries and search phrases used, "active ads only", how days live was worked out, and what was not checked (other ad libraries, landing pages not opened).

### 8. Write the patterns section

After the table, write 5 to 8 numbered patterns. Each pattern is one plain sentence followed by the library IDs that show it. Good pattern topics:
- What the offer usually is, and how specific the longest runners are about it.
- Who speaks (founder, customer, creator, no one).
- What proof is used (one customer's before and after, review counts, named clients, numbers).
- How the ad picks its audience (by problem, by budget band, by category).
- Where the ads send people, and how that differs by country.
- Format and production level of the longest runners.
- What nobody in your market is doing yet that works abroad.

Then a short "your market compared with abroad" section, and 2 or 3 structures worth adapting, each with the source library IDs.

## Rules

- **Adapt the structure, do not run the downloaded ad.** Rebuild the beats with your own product, people and language. Running someone else's footage is a copyright and ad policy problem and gets ads rejected.
- **Every claim carries a library ID.** No ID, no claim.
- **Watch before citing.** A transcript plus a viewing, not the thumbnail and the caption.
- **Days live is a signal, not proof.** Use "ran X days" wording.
- **State what you did not check.** Missing landing pages or countries go in the notes at the top.
- **Check the facts you reuse.** Before a brief cites an ad, open its ID once more to confirm it is still live and still says what you quote.

## Brand teardown variant

For one brand's whole account:
1. Load all of the brand's active ads to the end and record the total count.
2. Count by format (video, static, carousel, partnership), by angle and by creator.
3. List the 10 longest-running ads with the full table above.
4. Describe the offer pattern (always discount, bundles, free gift, none).
5. Note which ads share a structure with different creators. That is usually the brand's main tested idea.

Account-level teardowns (what the brand runs overall) are more useful than a frame-by-frame breakdown of one ad.

## Common traps

- Searching only your own country and briefing from copycats.
- Calling the longest-running ad "the best ad". It is the one the brand kept paying for.
- Quoting counts from a half-loaded page.
- Copying the ad text from the Library when the video says something else.
- Building a brief on a landing page you never opened.
- Bulk-downloading through the browser, or running long scroll scripts that freeze the tab.

## Worked example (example from public Ad Library data)

Research question: which ads do performance marketing agencies run to win D2C clients?

1. Searched "agency ecommerce brands ROAS book a call" with country set to United States, and Indian agency names and keywords with country set to India. Active ads only.
2. Ranked by days live. Top result in India: an Indian agency (agency A) with two founder videos (1:30 and 1:17) live 349 days, hook "ATTN: Fashion & Lifestyle Brand Founders", offer a free training then a booked call, CTA "Send WhatsApp message". In the US: a US agency (agency B) running carousels live 70 days, offer "$100 For 45 Minutes", destination a gift-card page on their own site.
3. Patterns found (in the real table each pattern lists its library IDs; agency names and IDs are left out of this public example): the offer is almost always a free diagnosis with a stated outcome ("where the spend is leaking, what to kill this week, and what to scale next"); the founder speaks; proof is one client's monthly revenue before and after; the ad picks its audience by revenue band ("Stuck Below ₹10L/Month?"); Indian ads go to WhatsApp, US ads to a booking page.
4. Gap noted: in India, nobody was paying for the call or offering a performance guarantee, both of which US agencies were running.

## What good output looks like

- A header with date, countries, search phrases and what was not checked.
- A table where every row has a library ID, start date and days live, versions, format and length, the exact hook, the offer, and the CTA with destination.
- Downloaded videos and transcripts saved next to the table, named by library ID.
- A numbered patterns section where each pattern cites its IDs.
- 2 or 3 structures to adapt, written as beats, with the source IDs and how they would change for your market and language.
