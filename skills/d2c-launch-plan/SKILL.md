---
name: d2c-launch-plan
description: Write a Meta launch plan for a small D2C brand or a new collection on a tight budget (for example under Rs 1 lakh or about USD 1,200 a month). Covers hero product choice, offers that protect margin, audiences, a video-led creative plan, a test and scale campaign setup with naming and UTM, budget maths, launch week day by day, product page readiness, retention, 30/60/90-day targets and a checked competitor section. Use for "launch plan", "go-to-market for a new collection", "how should we launch on Meta", "new brand ads plan".
---

# D2C launch plan

A launch plan for a brand that has more products than budget. The main job of the plan is to concentrate: a few hero products, one lead collection, few ad sets, and a clear rule for what earns more money. Spreading a small budget across a whole catalogue gives every ad too few orders to judge, and the launch ends with no clear winner.

## When to use

- A new D2C brand's first paid launch.
- An existing brand launching a new collection or category.
- Restarting an account that has been paused for weeks.

For the daily optimisation after launch, use the [`meta-ad-round`](https://github.com/vishant-art/meta-ad-round) skill. Before adding any campaign later, run [`meta-campaign-proposal-check`](https://github.com/vishant-art/meta-campaign-proposal-check). For ad-level settings (AI creative features, partnership ads), see [`meta-ad-hygiene`](https://github.com/vishant-art/meta-ad-hygiene). For the creative concepts, see [`creative-concept-brief`](https://github.com/vishant-art/creative-concept-brief) and [`ad-format-library`](https://github.com/vishant-art/ad-format-library).

## Inputs you need

Ask for these on day one. The plan has a hole wherever one is missing, and the plan should say so.

- Catalogue: product, price, stock for every product being launched.
- **Product cost (COGS) or gross margin.** Without it you cannot set offers or a target cost per order.
- Monthly ad budget, and the launch date.
- Past account data if any: which formats sold, which flopped, the old cost per order and average order value.
- Store data: repeat rate, out-of-stock products still live, product page quality.
- What creative exists or can be made before launch (photos, videos, creators, founder on camera).
- The 3-6 brands buyers compare this one with.

## Method

### 1. Make the core call: what leads

If the brand wants to launch two collections or many categories at once, pick one to lead paid spend. Launch the others on site and on organic channels the same week, with at most a small test budget. Add the second to paid once the first has a winner.

How to pick the lead:
- **Fewer products** are easier to merchandise and give each one more orders.
- **A wider audience** (national rather than regional) is cheaper to find buyers in.
- **Higher order value** gives a small budget more room per order.
- **Creative readiness beats theory.** If the other collection's videos are ready and the lead's are not, flip the order.

### 2. Choose hero products

Per collection, pick 4-6 products on a price ladder:

| Role | Job |
|---|---|
| Anchor | The most impressive piece. Sets the tone and makes the workhorse look reasonable. |
| Workhorse | Mid-price. Most likely to convert cold traffic. Gets most of the spend. |
| Entry | Low price, low risk first order. |
| Novelty hook | Something unusual that stops the scroll and earns cheap reach. |
| Bridge (if the brand already sells) | The new product closest to what already sells. Lowest-risk new item. |

Every hero must be in stock in the main sizes or variants. Hide out-of-stock products on the site before launch.

### 3. Run the launch maths

```
python3 scripts/launch_math.py --monthly-budget 90000 --aov 2400 --margin 0.55 --other-costs 250 --currency Rs
```

It prints break-even and target ratio (store sales / ad spend), the most you can pay per order, the daily budget, orders a day at target cost, and how many ad sets the budget can feed while each still gets 8+ orders in 3 days.

Why 8 orders in 3 days: below that, an ad set's daily numbers swing too much to judge. Small ad sets with 1-3 orders a day can read 1.5 one day and 20 the next. A plan with more ad sets than the budget can feed never produces a clear signal.

### 4. Set offers that protect margin

If margin is unknown, do not lead with a percentage discount. Use offers that cost a known, small amount:

1. **Launch framing:** "first drop", "founding collection". No margin cost.
2. **Free add-on above a threshold:** a matching small item free on orders above a set value. Raises order value at a fixed cost.
3. **Free shipping**, and cash on delivery in markets where buyers expect it. Both remove trust friction on higher prices.
4. **Real scarcity:** "limited first batch" only if stock really is limited.
5. **Complete-the-look bundle** at a small saving.

Once the margin is known: above about 60%, a 10-15% launch discount is affordable. Under about 40%, stay with gifts, bundles and thresholds.

Every offer in an ad must match the live site on the day the ad runs.

### 5. Plan audiences

Small budgets work best broad. Start with one broad ad set (country or regions, age band, gender only if the product demands it) and let the creative find the buyer. Add a lookalike or interest ad set only when the launch maths says the budget can feed it.

Retargeting (site visitors, add to cart, video viewers) is worth a separate small campaign only once there is enough traffic to fill it. Until then, broad delivery already reaches warm people.

### 6. Plan creative: video first

Launch with at least 3-4 videos for the lead collection, plus a catalogue ad once the pixel has data. Typical first set:
1. Hero product on a person, close detail, slow turn.
2. The novelty product in use.
3. A "complete the look" or get-ready-with-me video (lifts bundle orders).
4. An offer reveal.

Do not launch on statics alone unless the account's own history shows statics selling. If time is short, a motion slideshow of product photos with text and a beat still beats a bare static. Statics can join as a second wave (see [`static-ad-studio`](https://github.com/vishant-art/static-ad-studio)).

Copy angles come from the product's real story and the occasion. Every line goes through [`plain-english-copy-gate`](https://github.com/vishant-art/plain-english-copy-gate).

### 7. Set up the account: two campaigns, names, one UTM

Two permanent campaigns: **TEST** (every new ad starts here) and **SCALE** (only ads that beat the graduation bar). Names carry format, angle and concept so 100+ ads stay searchable, and one UTM string goes on every ad so store reports match Ads Manager. Details and examples: `references/naming-and-utm.md`.

Before publishing, turn off the Advantage+ AI creative features on every ad (see [`meta-ad-hygiene`](https://github.com/vishant-art/meta-ad-hygiene)).

### 8. Set the decision rules

Write these into the plan so nobody improvises in week one:

- **The judge is store sales for the same days divided by Meta spend.** Meta's reported ROAS is a second view.
- **Give the pixel 3-5 days** after launch or reactivation before judging anything.
- **Pause an ad** only after it has spent at least 2-3x the target cost per order with no orders, or when its 7-day trend sits well under break-even. Never on one bad day.
- **Raise a winner about 20%** only when its 3-day and 7-day ratio are both above target, it spent its full budget yesterday, and it has 8+ orders in 3 days.
- **Do not touch an ad set in its first days of learning** unless it is clearly broken (wrong link, sold-out product, wrong offer).

These are starting rules. After launch, decide each move on the trend, as described in [`meta-ad-round`](https://github.com/vishant-art/meta-ad-round).

### 9. Write launch week day by day

| Day | Actions |
|---|---|
| 1 | Lock heroes and offer. Confirm stock; hide out-of-stock. Reactivate the account if needed. Sync catalogue. Check pixel and server events. Get COGS. |
| 2 | Finish 3-4 videos. Write copy. Build both campaigns as drafts with names and UTM. Build collection pages. |
| 3 | Launch TEST. Organic launch of all collections (feed, stories, WhatsApp or email list). |
| 4-7 | Daily check. Pause only by the rules. Note winning products and ads. Start the small second-collection test. |
| Week 2 | First ads graduate to SCALE. Second collection's heroes join paid if the first has a winner. Bundles live. |

### 10. Check the product pages

Before launch, each hero product page needs: several clear photos, what is included, price and any offer matching the ads, shipping time, returns policy, payment options (cash on delivery if the market expects it), care or quality notes for materials buyers may doubt, and a "complete the look" block linking matching items. Two collection landing pages if two collections launch.

Why: at higher prices, buyers decide on trust. Competitors usually show warranty, return window, fast shipping and payment options up front. A page without them loses the order after the ad has already paid for the click.

### 11. Plan retention

- Post-purchase messages: order updates, then care instructions, then a cross-sell of matching items 15-30 days later.
- A bundle offer at checkout.
- Season and occasion messages to past buyers.

Existing buyers cost almost nothing to reach. For a brand with a low repeat rate, this is often the cheapest revenue in the whole plan.

### 12. Set 30/60/90-day targets

| When | Success looks like |
|---|---|
| Week 1 | Campaigns live, first orders on new products, at least one ad with click-through clearly above the account's old average |
| 30 days | Lead collection's 2-3 winning products and 2-3 winning ads found; blended ratio at or above break-even |
| 60 days | Winners scaled; more depth in the winning style; bundles live |
| 90 days | Repeat purchases flowing; second collection profitable; ratio at target |

Track: store sales / ad spend, cost per order against order value, click-through, order value (bundle lift), repeat rate.

### 13. Add a competitor section, checked

Look up each competitor in the Meta Ad Library on the day you write the plan. For each: number of active ads (scroll to the end before counting, or say "at least N loaded"), main call to action, the offer running now, and the position they hold (price-led, everyday, premium, heritage). End with what this means for the brand: which lane is crowded, which is open, and which trust signals are standard. Use [`competitor-ad-research`](https://github.com/vishant-art/competitor-ad-research) for the method. Date the section; it goes stale in weeks.

## Common traps

- Launching the whole catalogue "to see what sells". Nothing gets enough orders to tell.
- Six ad sets on a budget that can feed one.
- A 30% discount before anyone knows the margin.
- Pause rules based on one day's numbers.
- Offers in the ads that differ from the site by launch day.
- Counting a competitor's ads from a half-loaded Ad Library page.
- Product pages with no returns policy or shipping time on a high-price item.

## Worked example (all numbers are examples)

Brand: handmade jewellery, two new collections (60 and 20 products), budget Rs 90,000 a month, margin unknown on day one.

- Core call: the 20-product collection leads (national appeal, higher order value). The 60-product collection launches organically with a Rs 300/day test.
- Heroes: anchor at Rs 8,000, workhorse at Rs 4,500, two entry pieces at Rs 900-1,400, one novelty piece at Rs 1,200.
- Launch maths at an assumed 55% margin, Rs 3,200 order value, Rs 250 other costs: break-even ratio 2.12, target 2.75, Rs 3,000 a day, about 7.7 orders in 3 days. That is under one ad set's worth, so one broad ad set, judged on 7 days.
- Offer: "first drop" framing, free matching earrings above Rs 4,500, free shipping, cash on delivery. No discount until COGS arrives.
- Structure: `BR_TEST_Sales_Cold` with `BR_Broad_Purchase` and 4 videos; `BR_SCALE_Sales_Cold` empty.
- Competitors: four affordable brands running 10-40 ads each, all discount-led; one heritage brand, aimed at buyers abroad. The open lane is premium heritage at home, if the product pages match the competitors on returns, warranty and cash on delivery.

## What good output looks like

- One lead collection and 4-6 heroes per collection, each with a role and a reason.
- Launch maths printed, and the number of ad sets matches it.
- Offers tied to the margin, or clearly marked "pending COGS".
- Two campaigns, names and UTM written out.
- Decision rules written before launch.
- A day-by-day launch week.
- A dated competitor section where every count says whether the page was fully loaded.
- A list of open questions for the brand, each with the decision it blocks.
