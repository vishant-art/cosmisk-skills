---
name: meta-campaign-proposal-check
description: Check any proposed new Meta campaign, ad set or test before it is built. Answers four questions (why, expected result, failure plan with kill and scale rules set in advance, and whether a budget change or new ad set would do instead), plus pacing rules for short sale weeks. Use for "should we launch a new campaign", "plan a test", "Black Friday setup", "add a CBO for winners", "push spend for the sale".
---

# Meta campaign proposal check

Before building anything new in a Meta account, write four answers down. If a proposal cannot answer them, it is not ready.

## When to use

- Someone proposes a new campaign, ad set, test, or structure (cost cap, ASC, winners CBO, catalogue copy).
- A short sale (Black Friday, a festival, an end-of-season sale) and the team wants to "push spend".
- A senior person suggests a structure. Treat it as a direction to check before anything is built. Change the plan when the reasoning says so. Criticism alone is no reason to change it.

For daily budget moves on existing ad sets, use [`meta-ad-round`](https://github.com/vishant-art/meta-ad-round) instead.

## Inputs you need

- Last 7 and 3 days of ad set spend, purchases and store ratio (store sales / Meta spend) for the campaigns it would sit beside.
- Which existing campaigns target the same people (audience, catalogue, creatives).
- The business target (example: store ratio 5.0, or cost per purchase 1,800) and the budget available.
- How many days the window lasts (a 3-day sale behaves very differently from a month).

## The four questions

### 1. Why build it?

Name the problem it solves, with numbers. "Scale" is not a problem.

Good: "The two best ad sets spent 100% of budget for 3 days at 5.6 and 5.9 on 40 purchases. A raise is the obvious move, but they are inside a capped campaign that underspends; a new uncapped ad set would let them run."

Weak: "We should try ASC."

### 2. What do we expect?

Spend per day, cost per purchase, purchases, and ratio. Base each on an existing ad set that is closest to it.

Example: "Expect 40,000-60,000 a day at cost per purchase 1,500-1,800, so about 22-40 purchases a day (40,000 / 1,800 to 60,000 / 1,500)."

### 3. If it goes wrong, what exactly happens next?

Write the kill rule and the scale rule before launch, with numbers and check times.

Example:
- KILL: after 12,000 spend, if cost per purchase is above 2,100, or if the original ad sets for the same ads lose as many purchases as this one gains: pause it and put the budget back where it came from.
- SCALE: if cost per purchase is under 1,600 with 15+ purchases by 17:00, raise to 1,20,000 for tomorrow.
- Check times: 14:00 and 17:00 today, 10:00 tomorrow.

Why in advance: once money is spent, people argue for "one more day". A rule set before launch removes the argument.

### 4. Is it needed at all?

Check these in order, cheapest first:
1. **Budget change.** Would raising an existing ad set do the same job? If an ad set is strong and budget-limited, raise it instead.
2. **Cap change.** If the existing campaign is capped (cost cap, bid cap, minimum ROAS) and underspending, the cap is the limit. Loosening it is cheaper than a new campaign.
3. **New ad set inside an existing campaign.** It inherits the campaign's history and keeps the account simple. Prefer this, especially in a short sale window.
4. **New campaign.** Only when the objective, optimisation event or budget type must differ. Say why an existing campaign cannot hold it.

Also check overlap: does it target the same people, the same catalogue or the same posts as something already live? If yes, it will mostly move sales from one line to another.

Why: every extra campaign splits learning and makes the account harder to read. Simple accounts are easier to optimise.

## Lessons that fail proposals

From one sale week where four structures were proposed and three failed the checks:

- **A bid cap on a pool that already underdelivers restricts it further.** If the existing capped campaigns spend under budget, a new cap buys even less.
- **An Advantage+ shopping campaign cannot learn in 2-3 sale days**, and with no existing-customer cap it takes retargeting sales that other campaigns were already getting. Test it in a normal week with an existing-customer budget cap.
- **An "in-stock only" catalogue copy is usually redundant.** Most catalogue feeds already hide out-of-stock items. Check the feed before building.
- **The same winning ads copied into a big CBO bought dearer buyers.** Example: six ads at 3d ratio 4.5+ each, moved into a large CBO, spent 18,000 for 4 purchases (cost per purchase 4,500) and were killed by the pre-set rule. Their small ad sets were their right size. Measure a creative across all its copies, including the original ad sets.

## Sale-week pacing

Short sales move fast and money is lost by the hour. These are the lessons that cost the most to learn.

**A lifetime budget is a pacing instruction.** Meta spreads what is left over the days left, so raising it also raises the daily pace. Example: raising a lifetime budget from 8,00,000 to 16,00,000 with 2 days left and 4,00,000 already spent told Meta to spend about 6,00,000 a day, and it kept spending at a poor ratio even after the cap was tightened. Raise a lifetime budget only when you want the daily pace it implies. Do the sum first: (budget left) / (days left).

**Big money goes behind a bid guard.** Large budgets sit in campaigns with a cost cap or minimum ROAS. Uncapped ad sets keep the normal +20% step rules.

**On a capped campaign, the cap limits spend.** Raising the budget of an underspending capped campaign does nothing. To buy more, loosen the cap. To save money, lower the cap or cut budget somewhere else.

**Loosening bids buys weaker traffic, worst in the morning.** Example: floors loosened overnight became the top spenders by 11:00 at a store ratio of 3.5, while the same settings in the evening ran at 5.2. Loosen for the hours that convert (often evening), and put the values back before the next morning.

**Judge cuts on the coming hours.** The whole-day number misleads. Morning overspend is already spent. If the ratio since the last check is good, a cut made because the day total looks weak will only lose the evening. Compare "since last check" ratio and the same hours on the previous day.

**Big CBOs back-load.** A large campaign budget may show 40-50% spent at 17:00 and finish the day near 100%. Do not raise it in the afternoon because it looks behind.

**Put every revert on a timer.** A temporary push ("loosen until 23:30") needs a scheduled job or alarm that puts the old values back. Example: a late-night revert was missed and the push values ran for several more hours. Write the revert list with exact old values at the moment you apply the push.

**Forecast from the previous day's curve.** If yesterday had 60% of its sales by 18:00, today's total is roughly (sales so far) / 0.6. Tell the owner early when a target is out of reach, with the sum.

**After the sale:** turn off every ad whose copy, name or creative mentions the sale, put caps and budgets back to pre-sale values, and judge on 3d and 7d again.

## Method

1. Read the proposal. Write it as one line: what, where, how much.
2. Pull 7d and 3d numbers for the campaigns it would sit beside, plus budget use and caps.
3. Answer the four questions in writing.
4. Decide: build as proposed, build as a smaller change (budget, cap, or ad set), or drop. Give the reason.
5. If building: verify every reused object first (product set name and item count, audience size, landing page loads on mobile and its buy button works, creatives render). Turn off Advantage+ creative AI features on each ad.
6. Set the check times and the revert timer before launch.
7. On each check, apply the pre-set rule. Do not rewrite it mid-flight unless new facts change the reasoning, and say so when you do.

## Common traps

- Building because someone asked, without the four answers.
- Expected numbers with no base ("should do 5x").
- A kill rule with no check time.
- A new campaign when a raise or a cap change would do.
- Judging the new ad set alone while the original ad sets for the same ads lose sales.
- Raising a lifetime budget to "give room".
- Loosening a cap at night and forgetting it until the morning.

## Worked example

All numbers are examples.

Proposal: "Make a new CBO with our 6 best ads for the sale weekend, 1,00,000 a day."

1. Why: the 6 ads have 3d ratio 4.5+ and 8+ purchases each. But 4 of them did not spend their full budget yesterday. Problem is only partly real.
2. Expected: 40,000-60,000 a day at cost per purchase 1,500-1,800.
3. Failure plan: KILL after 12,000 if cost per purchase over 2,100, or original ad sets lose as many purchases as this gains. SCALE if under 1,600 with 15+ purchases by 17:00. Checks 14:00, 17:00.
4. Needed? Two of the six are budget-limited: raise those +20% instead. For the rest, a new ad set inside an existing uncapped CBO with history.

Decision: raise the two budget-limited ad sets; build one new ad set in the existing CBO with the other four; kill and scale rules as above.

Result after one day (example): 18,000 spent, 4 purchases, cost per purchase 4,500. Kill rule met at the 17:00 check; paused, budget returned. Lesson logged: these ads were already at their right size.

## What good output looks like

A one-screen proposal note:
- One line: what is being built, where, how much.
- Why, with the numbers that prove the problem.
- Expected spend, cost per purchase and purchases, with the base used.
- Kill rule, scale rule, check times, and revert timer.
- Why a budget change, cap change or new ad set would not do instead.
- The decision, and who will check it at each time.
