---
name: revenue-target-growth-plan
description: Build a month-by-month plan to take a D2C brand from its current monthly store sales to a revenue target. Starts from real store and ad numbers, works out the spend, orders, stock, new ads and creators the target needs, checks it against break-even, sets month targets with an events calendar, gates and stop rules, and ends with the list of decisions the brand must make. Use for "plan to reach X a month", "growth plan", "how do we get to 1 crore", "scale plan for next quarter".
---

# Revenue target growth plan

A target like "1 crore a month" is a promise about stock, money, ads and margin all at once. Most growth plans list tactics and skip the arithmetic, so the plan breaks the first week stock runs out or the ratio slips under break-even. This method starts with the numbers the target needs, checks each against what the account has already proved, and only then lists the work.

## When to use

- A founder names a revenue target and a date.
- Quarterly planning for a brand you run ads for.
- A new brand with a messy account, before any forecast (use the "audit first" variant below).

Pair with: [`offer-break-even-per-order`](https://github.com/vishant-art/offer-break-even-per-order) for the break-even ratio, [`creator-program-builder`](https://github.com/vishant-art/creator-program-builder) for creator volume, [`d2c-site-cro-plan`](https://github.com/vishant-art/d2c-site-cro-plan) when the site is the leak, [`meta-ad-round`](https://github.com/vishant-art/meta-ad-round) for the daily running, [`shopify-sales-and-stock`](https://github.com/vishant-art/shopify-sales-and-stock) for the sales and stock pulls.

## Inputs you need

- Store sales, orders and ad spend by month for the last 3-6 months, and by day for the last 30. Store numbers (Shopify or similar) are the judge; the ad platform's own revenue is a second view.
- Sales by product for the last month. One product is often most of the business.
- Stock on hand, confirmed arrivals with dates, and supplier lead time.
- Live offers on the site and in the ads, checked today.
- Costs per order and per unit, or the brand's own break-even ratios.
- Ad account facts: live daily budget, recent rejections, how long a winning ad lasts at the current spend.
- The calendar for the plan window: sales events, festivals, wedding or holiday seasons, quiet periods in your market.

## Method

### 1. Where the account is today

A table by month: store sales, orders, ad spend, store sales / spend. Then four short bullets:
- **The best sustained run.** For example: "A 10-day run at about 70k a day of spend made 1.9 lakh a day of sales (2.7). That pace is 57 lakh a month." This shows the target is (or is not) within reach of something already done.
- **What broke since then**, with dates and causes: stock ran out, ads rejected, budget cut.
- **Concentration.** "Product A was 70% of last month's sales." A plan that ignores this has one point of failure.
- **Today's live state**: budget, which ads are paused, which copy no longer matches the site.

### 2. What the target needs

Run `scripts/target_math.py` and write each answer as one bullet with its arithmetic:
- **Spend.** Daily sales = target / days. Spend at two or three ratios (for example 3.0 and 3.5).
- **Profit check.** Compare those ratios with the blended break-even. If the best proven ratio sits at break-even, the target at that ratio makes no profit, and the plan must name how the ratio rises (bigger orders, better ads).
- **Stock.** Orders = target / average order; units = orders x units per order. Compare with stock and lead time, and give the date each reorder must be placed. This is usually the binding constraint.
- **New ads.** Winners live / (days a winner lasts / 7) / hit rate = new ads a week. At high spend an ad can tire in 2-3 weeks.

### 3. Month-by-month targets

Columns: period, offer, daily spend, daily sales target, month target. Split a month when the offer or stock changes inside it. Say plainly which month cannot hit the target and why ("half of December has no stock for the main offer"), and name the first month you expect to hit it, with its conditions.

### 4. Events and the message for each

Columns: dates, event, message. Include quiet windows and what to say instead (for example, "no wedding dates this month: push self-care and new-year goals"). Draw it as a timeline when there are more than four windows.

### 5. How we get there

Short blocks, each with its own numbers:
- **A. Fix the base this week.** Copy that matches the live offer, spend held at a level judged against break-even, ads built ahead of the stock date, only own or creator-licensed footage.
- **B. Raise order value.** Packs, gifts on bigger orders, cart add-ons. Show the effect: "a 1,250 average on last month's 3,300 orders is 41 lakh, against 36 lakh."
- **C. Reduce concentration.** Test each second product at a small daily budget for 5 days as stock lands; scale the one that clears break-even. Give a share-of-sales goal.
- **D. Budget split at target spend.** Proven winners, creator ads, new ad tests, retargeting, second products, as % and per day. State the raise rule: for example +20% at a time while the 3-day and 7-day store ratio stay above the target ratio.
- **E. New ads every week.** By type, with counts that add up to step 2's number.
- **F. Creators.** How many per month and why (see [`creator-program-builder`](https://github.com/vishant-art/creator-program-builder)), plus a competitor scan of creator-ad share if you have one.

### 6. Gates and stop rules

Each phase opens only when the one before passes a numeric gate. Example gates: "page visits at least 80% of ad clicks and add-to-cart back to its normal rate", then "one ad at or under the target cost per kept order", then "two ads at or under target, each on enough spend to trust (say 15-20 orders)". Add one stop rule: "if no ad reaches the target cost per kept order by week 6, the problem is the product, price or page; pause creator spend and fix that first." Cost per kept order means cost per order that was paid and not cancelled or returned.

### 7. What we need from the brand

A numbered list of decisions and facts, each phrased so the answer is a number, a date or yes/no: stock arrival date, reorder approval, the price and the hour the site changes, creator budget and who signs, real costs, stock dates for second products, the profit target.

### Audit-first variant (small or broken accounts)

When the account has little data or obvious setup errors, do not forecast. Lead with what a year of spend bought: spend by objective (awareness and page-like ads that brought no sales), by gender and age, by location (a "national" campaign set to three cities), the checkout funnel (sessions, checkouts started, paid), and the best two ads. Then a 30-day plan: one product, three offers to test, a few creators, week 1 at zero spend to fix tracking and the page, then a fixed daily budget. Say: "We will give a sales forecast after 30 days of clean data."

## Rules, with the reason for each

- **Store sales are the judge.** Ad platforms over-claim on some days and lag on others; the store is what the business banks.
- **Every target gets its arithmetic next to it.** A founder who can check the sum trusts the plan; one who cannot will argue with it.
- **Stock before spend.** A plan that scales ads into a stockout spends the most money on the days nobody can buy.
- **Name the month you will miss.** Promising the target in a month that cannot reach it costs more trust than saying so up front.
- **Check the ratio against break-even.** Revenue at break-even is busy work, and the brand will notice on its bank statement.
- **Every claim about the account is checked today**: live offers, live ad copy, orders, stock, who else changed the account. Plans built on last week's facts fail in the meeting.
- **Mark estimates.** Cost lines, creator fees and page fees you have not confirmed say "estimate" and sit in the asks list.

## Common traps

- Planning from one great week that ran on an offer that is no longer live.
- Counting the same spend twice across the budget split and the creator line.
- Ignoring ad fatigue: a plan with six live ads and no weekly production stalls in week three.
- Using foreign brands' videos as ads. They can be rejected for copyright mid-scale, which took out a whole batch of ads in one account we ran.
- A budget split that does not add up to the daily spend in step 2.

## Worked example

Example brand (made up): a packaged snacks brand at 36 lakh last month, target 75 lakh a month within three months.
- Best run: 10 days at 70k spend a day, 1.9 lakh sales a day (2.7), a 57 lakh pace.
- Needs: 2.5 lakh sales a day. At 3.0 that is 83k spend a day. Break-even on the main offer is 2.6, so 2.7 makes almost nothing; the plan lifts the ratio to 3.0+ through packs and creator ads.
- Stock: at an 1,100 average order that is 6,800 orders, and at 1.6 units per order about 10,900 units a month. 8,000 units land in week 2 of month one; with a 40-day lead time the next order goes in this week.
- New ads: 6 winners live, 18-day life, 1 in 5 hit rate = about 12 new ads a week.
- Months: month one 30-35 lakh (two weeks with low stock), month two 55-60 lakh, month three 75 lakh if stock and creators are in place.

## What good output looks like

A page the founder can follow in a 30-minute call: key figures at the top (best month, best proven daily pace, spend needed, units needed), a bar chart of monthly sales with actual and target months styled differently, then one band per section above, and the asks list last. `templates/growth-plan.html` is a starting layout with placeholder data. Keep headings plain ("What the target needs", "Month by month targets").
