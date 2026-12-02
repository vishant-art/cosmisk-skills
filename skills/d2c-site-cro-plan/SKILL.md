---
name: d2c-site-cro-plan
description: Write a page-by-page conversion plan for a D2C store that ad traffic lands on, checked on a phone the way an ad visitor sees it. Starts with claims and trust fixes, sets one look for the site, compares each page side by side with reference brands, covers offer, cart, checkout, COD, pop-ups, speed and tracking, and ends with a prioritised change list and a before/after measure. Use for "CRO plan", "why isn't the site converting", "product page audit", "website changes for the developer".
---

# D2C site CRO plan

Ads can only bring people to the page. When add-to-cart is low, checkouts stall or COD orders get cancelled, the fix is on the site, and the person who makes it is usually the brand's developer or designer. This skill produces a document they can work from: what to change, why it matters to a shopper, what a well-run brand does instead, and in what order.

## When to use

- Ad clicks are fine but sales per visit are low.
- Before scaling spend on a new brand (pair with [`revenue-target-growth-plan`](https://github.com/vishant-art/revenue-target-growth-plan); its audit-first variant often finds the page is the leak).
- When the brand asks "what should our developer change?"
- For lead-generation stores (jewellery, furniture, services) where the goal is a booking, chat or call.

## Inputs you need

- The live site on a real phone, or a browser at 390 px wide. Screenshots of every step.
- The ad's landing URL and what the ad promises (offer, product, claim).
- Store data for the last 30-90 days: sessions from ads, add-to-cart, checkouts started, orders, COD share and cancellations, repeat buyers, orders by pack size.
- The checkout tool in use (platform checkout, or a 1-click checkout such as GoKwik or Shopflo in India) and its drop-off report if there is one.
- The review app and its real review count.
- 3-8 reference brands in the same category and price band, opened on a phone the same day.

## Method

### 0. Walk the path from the ad

Open the ad's link on a phone and go to purchase (or booking). Count taps and swipes, and screenshot each screen. "It takes 8 taps and 3 swipes to go from the ad to the booking form" is the opening line of the plan, and it tells the developer where the problem is before any detail.

### 1. Fix first: trust and claims

A table with four columns: **What the site says | Where | The problem | What to do.** Look for:
- Reviews typed into the theme while the review app shows zero. Star counts higher than the number of orders.
- Result percentages with no study behind them, or different numbers on different pages.
- Ingredient-supplier data shown as the product's own result.
- Regulator words that are wrong ("FDA approved" on a cosmetic: cosmetic regulators register products or license makers; they do not approve the product).
- Treatment claims cosmetics cannot make (named skin conditions, "fights acne"), pregnancy-safety claims, "the only".
- Prices that differ between the homepage card, the product page and checkout. Return windows that differ between pages.

Why first: a careful shopper notices, a fake review can be a legal problem, and none of these fixes need design time. Add one line on how to get real reviews fast (message past buyers with a review link and a small thank-you; ask for a photo).

### 2. Start here: one look for the whole site

Count what is there: typefaces, button styles, block styles, photo styles, words on the product page. Compare with the references. Write rules for the designer: keep the brand's strongest colours, two typefaces at most, one main button style, one card style, real text instead of text inside images, one photo style, body text at least 15 px on a phone in dark grey, one floating button at most. Set them in theme settings so every page changes at once. Do this before rebuilding pages so nothing is built twice.

Add a table: **element | how many reference pages have it | the brand today** (how to use, rating near the name, results with a source, FAQ, real review app, sticky add to cart, refund promise, routine with buyable products, before and after). Say the counts come from a scan and are close, not exact.

### 3. Page by page, each with a side-by-side picture

For every section: one picture of phone screens, the brand today labelled red, one or two references labelled green. Below it, a short **Problem / Fix / Reference** list. The order:
1. **Product page, first screen**: price and a buy button visible without scrolling (sticky bar from the first second), one plain "For:" line saying who it is for, a rating with the real count, a second image showing real skin or use.
2. **Offer and packs**: all offers in one box under the button; a pack picker above the button that updates the price; no "Most popular" badge unless it is true; a refund promise or a trial size; a short facts table (for, use, how long it lasts).
3. **What it does, in plain words**: a benefits list (bold result plus one line); one card per key ingredient; full list behind a link. Read every line aloud; rewrite anything that sounds like a lab report.
4. **Proof**: one real before and after, a source line under every percentage (who ran it, how many people, how long), real customer photos.
5. **Reviews and FAQ**: the review app on, the real count, photo reviews first, about 8 FAQ answers from real customer questions. Check each product shows its own FAQ.
6. **Routine block**: only products the shopper can buy today.
7. **Collection page**: products on the first screen; long SEO text below the grid; one copy of each product (duplicate pages without reviews make shoppers think nobody bought it; redirect them).
8. **Cart and checkout**: a side cart that opens fast, a progress bar to a gift or saving, one upsell, "pay online and save X, cash on delivery available" above the button. Place one prepaid and one COD test order and confirm both reach the store. Ask for the checkout's drop-off report (phone and OTP, address, payment).
9. **COD controls** where COD cancels are high: a prepaid discount, a small COD advance, order confirmation by chat within minutes.
10. **Homepage last**: for a one-product brand, the first screen sells the product like a product page.
11. **Pop-ups and speed**: no pop-up on the first screen, cart, checkout or collection pages; once per visitor; compress video and images, stop autoplay of heavy videos, defer scripts, remove unused apps. Note what is already good and say "keep it".

For lead-generation stores, replace 2, 8 and 9 with: a labelled help button ("Talk to us" with chat, book a visit, video call, call, find a store), a fixed bottom bar on product pages (book a visit plus chat), a short booking form (nearest store first, day chips, name and mobile only, confirmation on chat), and a store locator led by city buttons.

### 4. Tracking

Check what the pixel records. Common faults: a registration event fired by a "Continue" button before anything is booked; a page view on every infinite-scroll page or in-page link; nothing at all on the real goal. Give a table: **when the visitor... | fire this event | with these details**, and send the key events from the server too with the same event id. The ads learn from these signals, so wrong events teach them the wrong thing.

### 5. The new product page, block by block

One numbered list, top to bottom, at about half the current length. Then a "remove from today's page" line.

### 6. Change list and how we measure

A table: **# | Change | Section | Who | Effort | Priority (P1 this week, P2 next, P3 after) | Status**. Test orders and trust fixes come first. Then the measure: add-to-cart and checkout rates for the 7 days after each batch against the 7 days before, at the same ad spend.

Before proposing an A/B test, size it:
```
python3 scripts/ab_sample_size.py --base 0.02 --lift 0.5 --daily-visitors 300
```
A small store often cannot prove a lift on purchases inside a month. Run one test at a time, read add-to-cart as the early signal, or ship the obvious fixes without a test.

### 7. Reference pages

List each reference page with one line on what to look at, and the date checked. Sites change often.

## Rules, with the reason for each

- **Check everything on a phone.** Most ad visitors arrive on one; desktop screenshots hide the sticky bar covering the price.
- **Trust fixes before design.** They are cheap, fast and carry legal risk; a redesign can wait a week.
- **Copy the idea, never the design.** References show what works; the brand's own look is what makes it a brand.
- **Every claim on the page needs a document behind it.** If the brand cannot produce the study, the number comes off.
- **Say what is already good.** Developers protect what they are told to keep; it also makes the rest of the list easier to accept.
- **Same words everywhere.** The offer in the ad, the top bar, the product page and the cart should match word for word, so the shopper sees one deal.
- **Prove an order can go through.** A broken checkout makes every other fix worthless, and it happens more often than anyone expects.

## Common traps

- Starting with the homepage. Ad traffic lands on product pages.
- A 40-item list with no order. The developer starts with the easiest, not the most important.
- Plans written as "improve trust" or "optimise the page". Each item names the element, the change and the page.
- Proposing tests the traffic cannot read.
- Forgetting that app scripts and pop-ups from one tool can appear on top of the cart.

## Worked example

Example store (made up): one night cream, ad visitors convert at 0.8%, add-to-cart 5%, half of COD orders cancelled.
- Path: ad to purchase takes 3 swipes before a buy button appears.
- Fix first: 9 typed review cards while the review app shows 0; homepage price 1,299 against 1,049 on the product page; a regulator "approved" badge in a ticker.
- Look: 5 typefaces, 4 button styles, about 1,800 words on the product page; the references use 2 typefaces, 1 button style and about 1,000 words.
- P1 this week: one prepaid and one COD test order, review app on, price fixed, claims rewritten, sticky add to cart from the first second.
- Measure: add-to-cart for 7 days after against 7 days before at the same spend. A purchase-level A/B test for a 50% lift from 0.8% would need about 9,700 visitors per side, about 49 days at 400 visitors a day, so it is not run yet.

## What good output looks like

A shared document the brand's developer and designer can work from: a two-line "how to read it" (red label = the brand today, green = a reference; these are directions, the design team decides the final look), the order of work, what is already good, then the sections above with one picture each, the change list, and the reference pages with dates. `templates/cro-plan.html` gives the structure with placeholder content. Pair with [`ai-design-tells-gate`](https://github.com/vishant-art/ai-design-tells-gate) when the brand is redesigning, and [`plain-english-copy-gate`](https://github.com/vishant-art/plain-english-copy-gate) for the copy you propose.
