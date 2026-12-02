---
name: amazon-beauty-playbook
description: Step-by-step method to grow an Indian D2C skincare or beauty brand on Amazon India (amazon.in). Covers diagnosis, listing fixes, review velocity, launch Sponsored Products structure with bids set from unit economics, a weekly optimisation routine, Meta-to-Amazon traffic, pricing and bundles against the brand's own site, the festive calendar, and what not to do. Use for "launch on Amazon", "revive our Amazon listing", "run Amazon ads for a beauty brand", "Amazon India PPC plan".
---

# Amazon India beauty playbook

The aim is **organic rank on a few keywords you can actually win**. Lowering ACoS comes later. That rank comes from steady daily sales, a main image that gets clicked, and reviews. Ads are how you buy that sales history early.

Amazon changes fees, programmes and policies often, and several India details below came from sources that disagree. Anything marked **[check]** must be confirmed in Seller Central or on sell.amazon.in before you rely on it.

## When to use

- A beauty or skincare brand is new on amazon.in, or has a listing that sells little.
- Someone wants an Amazon ads plan with budgets and bids.
- A brand asks whether to send Meta traffic to Amazon or to its own site.

## Inputs you need

- Seller Central access, or the brand team willing to pull reports for you. If you are an outside adviser, ask the brand to share screens or exports; avoid logging in to their account yourself unless they have given you a user with the right permissions.
- The product's cost of goods, Amazon fees (referral, closing, fulfilment) and price, so you can compute contribution per unit.
- The brand's own site price and offers for the same pack.
- Review count and rating, Brand Registry status, fulfilment method.

## 1. Diagnosis (do this before spending a rupee)

Answer each with a number, not a feeling.

1. **Reviews and rating.** Under 5 reviews: no aggressive ads yet. Under 15-20 reviews: long-tail terms only.
2. **Brand Registry.** Without it you lose A+ content, Brand Store, Sponsored Brands and Sponsored Brands video, Vine, Brand Analytics (Search Query Performance), Manage Your Experiments and hijacker protection. Fix it first. A pending trademark application with IP India can be enough in some cases [check].
3. **Fulfilment.** FBA, Easy Ship or self ship, and whether the listing carries the Prime badge.
   - Seller-fulfilled listings with no Prime badge compete badly against Prime-badged products.
   - Check late dispatch (target under 4%), cancellation (under 2.5%) and order defect rate (under 1%).
   - Amazon has added charges for seller-side cancellations on self-fulfilled orders [check the current rate].
4. **Price parity.** Compare the Amazon price per unit with the site price per unit, including site offers such as buy-one-get-one. If the site is clearly cheaper, Amazon can drop the Buy Box (Featured Offer). Ask for the Pricing Health page.
5. **Fee map.** Find the exact browse node and its referral fee slab. Many beauty nodes have a low or zero fee below a price threshold and a higher percentage above it [check the current slabs].
   Then compute contribution per unit and **break-even ACoS**:
   ```
   contribution per unit = price - GST - referral fee - closing fee - fulfilment fee - cost of goods
   break-even ACoS = contribution per unit / price
   ```
   Do not set any ACoS target before this.
6. **Search reality.** For each target keyword record who is in the top 10 organic, their price, reviews and "bought in past month", and whether the top results are mostly very cheap clones. If they are, the head term is not your fight.
7. **Main-image test.** Search the main keyword on a phone. Can a stranger tell at thumbnail size what it is, what it does and why it is better? If not, fix the image before ads.

## 2. Listing fixes (in order of impact)

1. **Main image.** The product big and clean, plus one large claim of 2-4 words that matches what people search (for example "Overnight Sleeping Mask"). Design for mobile thumbnails; most Amazon India traffic is mobile. Test two versions with Manage Your Experiments once Brand Registry is live. Sellers in public case studies report click-through gains from this one change.
2. **Image stack of 7-9, one point per image, big text:** texture or before-and-after, how to use in 3 steps, key ingredients with amounts, who it suits (skin types), what it does not contain, results timeline, a comparison against generic alternatives without naming brands, a short customer video.
3. **Write for Rufus**, Amazon's shopping assistant (live in India). Bullets and A+ must answer, in plain words, the questions shoppers actually ask:
   - Does it suit oily, sensitive or acne-prone skin?
   - Does it sting? How often should I use it, and how long before results?
   - Can I use it with retinol or acids?
   - Is it fragrance-free? Vegan? Where is it made?
   Get the questions from 1-3 star competitor reviews and from the suggested questions on competitor pages. Name the weakness honestly; Rufus reads reviews too.
4. **Title.** Brand + product type + 2-3 search terms + size. Natural, no keyword stuffing.
5. **A+ content.** A comparison chart across the brand's products (it cross-sells), the ingredient story and a how-to.
6. **Brand Store.** Home page by concern (glow, pigmentation, acne). It is the landing page for Sponsored Brands and for Meta traffic to a multi-product range.
7. **Backend search terms.** Hindi and Hinglish variants and common misspellings (for example "peel of mask"), so they are indexed.

## 3. Review velocity (legal routes only)

- **Vine**, after Brand Registry. Enrol the hero product first. Check the India Vine fee on the Vine page [check]. Expect reviews in 2-6 weeks. Vine reviewers are blunt, so enrol only a product you trust.
- **"Request a Review" button** on every order, 5-30 days after delivery, or a tool that only calls Amazon's own request.
- **Package insert.** Neutral wording only: "Tell us how it went", with a how-to-use QR. No incentive and no asking for positive reviews.
- **Tell existing fans.** Customers from Meta and the site can be told the product is on Amazon. Never offer anything in return for a review.
- **Targets before scaling:** 5 reviews before ads; 15-20 before bidding on head terms; 50 or more before competing on price-led head terms.
- **Never:** free product for reviews, review groups, refund-after-review schemes, or friends and family buying. These risk suspension.

## 4. Launch ad structure (Sponsored Products first)

### Bids from economics, not from "suggested bid"

```
max CPC = target ACoS x price x conversion rate
```

Example at a ₹600 price with a launch target ACoS of 60% (a planned loss to buy rank):

| Conversion rate | Max CPC |
|---|---|
| 8% | about ₹29 |
| 5% | about ₹18 |

- Start bids at ₹12-25 and let the data move them.
- Suggested bids in India can be far above what the maths allows. Ignore them.
- Use "Dynamic bids - down only" everywhere, and untick "increase bids on high-traffic days".
- **Never stack adjustments blind.** Placement, audience and dynamic adjustments multiply. Test one adjustment per campaign.

### Campaigns at launch

The worked example at the end uses a made-up brand. One portfolio per product.

| Campaign | Targeting | Start bid | Placement | Budget/day |
|---|---|---|---|---|
| SP-AUTO-Close-[product] | auto, close match only | ₹15 | 0% | Example: ₹300 |
| SP-AUTO-Subs-[product] | auto, substitutes only | ₹12 | 0% | Example: ₹200 |
| SP-EX-Rank-[term 1] | 1 exact ranking term | ₹20 | Top of search +25% | Example: ₹250 |
| SP-EX-Rank-[term 2] | 1 exact ranking term | ₹20 | Top of search +25% | Example: ₹250 |
| SP-EX-LongTail-[product] | 3-5 exact long-tail terms | ₹15 | 0% | Example: ₹200 |
| SP-BR-Discovery-[product] | 3-4 broad terms | ₹12 | 0% | Example: ₹150 |
| SP-PAT-Adjacent-[product] | products priced above you with 4.0 stars or less, plus adjacent products | ₹12 | 0% | Example: ₹150 |

Agree the total as a 60-day investment with a monthly loss cap, not as a ROAS test.

### Choosing keywords

- Pick ranking terms where the top 10 are not all very cheap clones. Use amazon.in search data; do not translate US terms.
- Keep a term as primary if most close competitors rank for it (7-9 of 10).
- Do not target the big head term until you have 15-20 or more reviews.
- **Skip product targeting against the cheap leaders.** A shopper comparing your higher-priced product with few reviews against a cheaper one with a thousand reviews buys the cheaper one.
- Target products priced above you, or adjacent premium products.

### Later, after Brand Registry and about 10 reviews

- **Sponsored Brands video:** a 15-30 second demo, keyword-matched, modest bids and budget.
- **Sponsored Brands to Store**, once the range has 3 or more live products.
- **Sponsored Display retargeting:** product viewers in the last 30 days. Match the look-back to the product's repurchase cycle.
- **Defensive ads on your own listings:** put your other products on the hero's page and the reverse, so competitors cannot sit there. These usually run at a low ACoS.

### Dayparting

Not in weeks 1-4; there is too little data. After 30 days, pull hourly performance. Cut bids by 30-50% only in hours whose conversion rate is under half the daily average across two or more weeks. Do not switch hours off fully.

### ACoS and TACoS for a new low-review product

- **Months 1-2:** ACoS of 50-80% is expected, TACoS 30-40%. The goal is a sale every day and rising organic rank on the 2-3 ranking terms.
- **Months 3-5:** ACoS moves toward break-even. TACoS should fall because organic sales grow, not because ads were cut.
- Read TACoS against organic sales and profit after ads, cost of goods and fees.
  - ACoS flat and TACoS rising means organic sales dropped. Fix the listing, stock or price, not the ads.
  - Coupons inflate TACoS by lowering order value.
- **Set a monthly loss cap with the brand owner** ("Amazon may lose up to ₹X a month in months 1-2") and spend toward it.

### How ranking works

Organic rank on a keyword follows sales made through that keyword: clicks and purchases from a search for that term, sustained daily. So choose 2-3 winnable terms, run exact single-keyword campaigns with a top-of-search push, aim for no day without sales (1-3 a day minimum), and track organic position weekly.

## 5. Weekly optimisation (one fixed day a week)

Each threshold is tied to economics, so recompute it if price or break-even changes.

1. **Leave new campaigns alone for 14 days**, unless spend is clearly running away.
2. **Negate a search term** when its clicks reach about **2x the clicks you expect per order** with 0 orders. At an 8% conversion rate one order takes about 12 clicks, so negate at about 25 clicks. Check relevance first: a relevant term with no sales may point to a listing problem. Use negative exact, or negative phrase for clearly wrong intent ("for men", "sheet mask" when yours is not one).
3. **Harvest a term** from auto or broad into its own exact campaign once it has 2 or more orders. Do not negate it in the source campaign straight away; watch it for 2 weeks.
4. **Adjust bids 10-15% per step, at most once a week per target.** ACoS under target with impressions below potential: raise. ACoS over 1.5x target after 2x expected clicks: lower.
5. **Budgets.** A converting campaign should not run out before evening. Move budget from losers to winners; lower bids rather than cap a winner.
6. **Placement.** Raise the top-of-search adjustment only where conversion there is 1.5x or more of the rest of search.
7. **Funnel check.** Low CTR (under about 0.3%) points to image, price or reviews. Good CTR with low conversion points to the wrong traffic or a weak listing.
8. **Weekly log.** Organic rank on the ranking terms, review count, TACoS, Amazon contribution after ads, stock days left, late dispatch and cancellation rates.

## 6. Meta-to-Amazon traffic

- **Do not plan on Brand Referral Bonus or Amazon Attribution for amazon.in.** They were not offered for India when this was written [check]. Without them there is no click tag and no fee credit.
- **Measuring without Attribution:** a dedicated Meta campaign and creative that only points to Amazon; compare daily Amazon sessions and units (Business Reports) and branded search volume (Search Query Performance) against a matched period without it. Better: a 2-week on/off test.
- **When Meta to Amazon beats Meta to the site:**
  - You need sales velocity on a new or low-review product to unlock ranking.
  - The site's COD cancellations and returns make site orders worth less than Amazon orders.
  - The audience is cold, in smaller cities, and trusts Amazon more than an unknown site.
  - The festive window, when Amazon traffic peaks.
- **When it cannibalises:** warm audiences (site visitors, past buyers, email and WhatsApp lists) should go to the site for margin and first-party data. Never send Meta traffic to Amazon at a price below the site price.
- **Test size:** 5-10% of Meta spend, cold or broad audiences only, for 14 days. Success means Amazon contribution per rupee spent is at least the site's contribution per rupee after returns, and organic rank rises on the ranking terms.
- **Landing page:** the product page for a single hero offer (only a product-page sale feeds that product's rank); the Brand Store for multi-product creative. Never use "search-find-buy" URLs; they are a manipulation risk.
- **Creators:** Indian creators with Amazon Influencer storefronts earn commission on Amazon sales. Seed the product so they can list it. Paying for content is fine; paying for reviews is not.

## 7. Pricing and bundles (Amazon against the brand's site)

- **Parity.** Amazon's price per unit should not be visibly higher than the site's for the same pack. If the site runs buy-one-get-one, list an Amazon pack of 2 near the site's two-unit price, as a new product or a variation under the same parent.
- **Amazon-only packs** avoid direct comparison: a different count, a product with a free mini, or a two-product kit with its own barcode. Virtual bundles need Brand Registry and FBA [check India availability].
- **Price and fee slab.** Model a price just under a fee threshold against a higher price on contribution after ads, not on headline price.
- **MRP.** Shoppers read the percentage off MRP. A believable discount works better than an extreme one; a very large discount on a product with few reviews can read as fake. You cannot sell above MRP, and MRP must match the pack.
- **Coupons.** A 10-15% clip coupon shows a green badge in search and usually lifts CTR. Use it in the first 30-60 days and at festive peaks. Expect TACoS to look worse. Check the coupon fee [check].
- **Deals.** Lightning and event deals need stock and usually a rating history. Plan them for the hero after 15 or more reviews and FBA stock.
- **Subscribe & Save.** FBA only in most marketplaces [check for India]. Use it later for repeat-purchase products.
- **Resellers.** Brand Registry plus a regular check of who else sells your product stops hijackers.

## 8. Festive calendar (amazon.in)

Dates move each year. Check Seller Central announcements.

| When | Event | Action |
|---|---|---|
| Jan | Republic Day sale | First deal test for the hero if it has 15+ reviews and FBA |
| Feb-Mar | Valentine's Day and Holi gifting | Kits and bundles |
| May | Summer sale | Coupon, and more Sponsored Products budget |
| Jul | Prime Day | Needs the Prime badge; Prime-only discount |
| Aug | Freedom sale | Mid-size push |
| Late Sep to Diwali | Great Indian Festival | The year's biggest window |

Before any event: raise budgets 2-3 weeks ahead (CPCs rise), hold about 3x normal stock, submit deals 4-6 weeks ahead, keep retargeting on. After it, bring bids back down within 48 hours.

## 9. What not to do

- Ads before about 5 reviews, Brand Registry and a fixed main image. You pay to show a weak listing.
- Fighting the cheap leaders on their head term or their product pages.
- Accepting suggested bids without the max-CPC maths.
- Stacking placement, audience and dynamic adjustments together.
- Cutting ads because TACoS rose, before checking organic sales.
- Planning on Brand Referral Bonus or Amazon Attribution in India.
- Letting late dispatch or cancellations slip on self-fulfilled orders.
- Any review incentive, product-testing scheme or rebate review.
- Site offers that undercut the Amazon price on the same pack.
- Stocking out during a push. Rank built over weeks is lost in days.
- Copying US-only tactics into an amazon.in plan.

## Worked example

All brand details and numbers are made up. "Example Brand: Dewlane" is not a real client.

Product: rice-water overnight sleeping mask, 50 g, ₹600 on Amazon. Site: buy-one-get-one at ₹799 (about ₹400 a unit).

Diagnosis (Example):
- 4 reviews, 4.3 stars. No Brand Registry. Self-fulfilled, no Prime badge.
- Price parity problem: ₹600 on Amazon against about ₹400 a unit on the site.
- Contribution per unit after GST, fees and cost of goods: about ₹270, so break-even ACoS is about 45%.
- "Sleeping mask" top 10 is led by products at ₹199-349 with thousands of reviews. Not winnable yet.
- Long-tail terms like "rice water sleeping mask" and "overnight mask for dull skin" have top results priced ₹500-900 with under 200 reviews. Winnable.

Plan:
1. File Brand Registry; move to FBA for the Prime badge.
2. List a pack of 2 at ₹849 to fix parity; keep the single for entry.
3. New main image with "Overnight Rice-Water Mask" in large type.
4. Reach 5 reviews through Request a Review and Vine once registered.
5. Then launch: two exact ranking campaigns on the long-tail terms at ₹20 with top of search +25%, auto close and substitutes at ₹12-15, one adjacent-products campaign. Total ₹1,150 a day (₹250 + ₹250 + ₹300 + ₹200 + ₹150), loss cap ₹25,000 a month for two months.
6. Weekly: negate at about 25 clicks with no order; harvest terms with 2 or more orders; log organic rank on the two ranking terms.

## What good output looks like

- A diagnosis table with a number against each of the 7 checks, and the break-even ACoS worked out.
- A fix list in order, with what must be done before any ad spend.
- A campaign table with bids, placements and budgets, and an agreed monthly loss cap.
- A weekly log template with organic rank, reviews, TACoS and contribution after ads.
- Every [check] item listed for the brand to confirm in Seller Central.
