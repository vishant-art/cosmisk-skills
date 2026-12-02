---
name: client-whatsapp-drafts
description: Draft WhatsApp (or Slack, SMS) replies to a client after checking every fact the message relies on: live site offer, live ad copy, orders, stock, who else changed the ad account, and every link. Answers the question asked first, in plain spoken English, and hands the draft over in a plain code block so it pastes clean. Use for "draft a reply to the client", "WhatsApp update for the brand", "how do I answer this message", "send the client an update".
---

# Client WhatsApp drafts

A method for writing short messages to a client that an account manager or founder sends from their own phone. The message must sound like that person talking, and every fact in it must have been checked in this session.

## When to use

- A client asked a question on WhatsApp and you need a reply.
- You owe a client an update after an ad round, a launch, or a problem.
- You need to ask the client for something (assets, approval, access, stock dates).

Do not use it for decks or audits read aloud on a call. Use the [`spoken-client-report`](https://github.com/vishant-art/spoken-client-report) skill for those. Use the [`plain-english-copy-gate`](https://github.com/vishant-art/plain-english-copy-gate) skill as the final language check on any draft.

## Inputs you need

- The client's exact message, copied word for word, with the time it was sent.
- The earlier thread, or at least the last few messages, so you do not repeat or contradict what was already said.
- Access to the sources the message will touch: the live website, the ad account (and its activity log), the store's orders and stock.
- The running ask-list for this client (see step 6). If there is none, start one.

## Method

### 1. Restate the question in one line

Write down what the client actually asked, in one sentence. "Why did sales drop on Tuesday?" is a different message from "Are the ads running?".

Why: the most common failure is answering a question nobody asked. A long update that skips the client's one question reads as dodging it.

### 2. Verify before you write a single sentence

List every fact the reply will lean on, then check each one now. Do not draft first and check later.

| Fact type | Where to check | What goes wrong if you skip it |
|---|---|---|
| Offer, price, discount code | The live website in a real browser (many store sites block scripts with a bot check) | You promise a discount that ended yesterday |
| What the ads say | The live ad copy in the ad account | You tell the client "the sale ads are off" while two still run |
| Sales and orders | The store's own orders for the same dates (Shopify or similar) | You quote the ad platform's number, the client opens their store, and the two differ |
| Stock | Inventory of the exact product in each ad | You plan to push a product that is sold out in core sizes |
| Who changed what | The ad account's activity log for the last few days | You take credit for, or blame, a change someone on the client's team made |
| Costs and account health | Spend, billing, rejected ads, payment problems | You say "all good" while ads are stopped for a failed payment |
| Links | Open every link you paste | You send a link to a draft, a private file, or a 404 |

Why: in one real case, three wrong claims nearly reached a client because the draft was written before the website, the live ad copy and the order data were opened. Each claim sounded right. None was.

If you cannot check something, say so plainly in the draft ("I'll confirm the stock date by 5 pm") or leave it out.

### 3. Answer first, then stop

Structure:
1. The answer to the question, with the number and the name of the thing.
2. One or two sentences on why, if the client will want it.
3. What happens next, as "we're planning to..." with a time.
4. An open door: "Let me know if you have doubts on this."

Do not add topics the client did not raise. If you have other news, send it as a separate message later, or save it for the next scheduled update.

For long updates that the client asked for, split into short blocks in this order: what we found, what we plan, links, what we need from you.

### 4. Write it the way the sender talks

- Full spoken sentences. No fragments ("Budget flat, sales up"), no bullet-point shorthand unless it is a list of asks.
- Plain names for things: the product name, the campaign as the client knows it, the city.
- Round numbers in sentences ("about ₹58,000 in sales yesterday"); exact figures only when the client asked for them.
- Explain any jargon once in brackets, or leave it out.
- "We're planning to..." for anything not yet done. Never present a plan as done.

### 5. Keep the tone confident where it is your call

- During scaling, cost per sale often rises for a few days while the platform learns. Say that plainly as what you expect and what you are watching. Example: "Sales per ₹1 spent may dip for 3-4 days while we raise budgets. That's normal while Meta learns. We'll know by Friday if it settles."
- Never ask the client "are you okay with break-even?" or "are you fine with lower profit?". It hands them your job and reads as if you do not know what you are doing.
- Do not commit your team's time (new videos, designs, site work) in a WhatsApp reply. Say you will check and come back.
- Legal and claims questions (can we say "clinically proven", can we use this creator's video) go to the account owner and the client. Do not answer them in a draft.

### 6. Keep one running ask-list

Every draft that asks the client for something adds it to one list for that client: what was asked, when, and whether it came. The next draft re-asks only the open items, in one block at the end.

Why: asks scattered across ten messages get lost, and the client feels nagged by repeats of things they already sent.

### 7. Strip internal language

Remove any label you invented while working: test names, angle names ("original vs fake angle"), internal campaign codes, column names from your sheet. Use only words the client has used or approved.

Why: a working label in a client message reads as if it was agreed with them. It was not.

### 8. Hand over the draft in a plain code block

Give the draft inside a fenced code block with no language tag. Never inside a `>` quote.

Why: when the sender copies a quoted block from some chat windows, the quote bar can come along as a stray "▎" character in WhatsApp. A code block copies as plain text.

Under the code block, list the facts you checked and when, so the sender can trust it without redoing the work. List anything you could not check.

## Rules (short form)

1. Check first, draft second.
2. Answer the question asked, in the first line.
3. No new topics.
4. "We're planning to..." plus a time; invite doubts.
5. Confident on expected dips; never ask about break-even.
6. No team time promised, no legal answers.
7. No internal labels.
8. One running ask-list.
9. Plain code block, never a quote.
10. Run the [`plain-english-copy-gate`](https://github.com/vishant-art/plain-english-copy-gate) skill on the draft before handing it over.

## Common traps

- Quoting the ad platform's ROAS when the client watches their store dashboard. Lead with store sales.
- Saying "the ads are paused" when only one ad set is paused. Name what is paused.
- Pasting a link from your own drive that the client cannot open.
- Writing "as discussed" about something that was discussed only inside your team.
- Explaining the whole account when the client asked one yes-or-no question.
- Reusing a figure from yesterday's draft without re-pulling it.

## Worked example

All names and numbers are examples.

Client message (9:40 am): "Sales look low since Monday. Is something wrong with the ads?"

Checks done before drafting (10:05 am):
- Store orders, Mon-Wed: ₹1.62 lakh, 141 orders. Previous Mon-Wed: ₹2.05 lakh, 176 orders.
- Ad spend same days: ₹48,000, against ₹47,500 the week before. No ad stopped. No payment issue.
- Activity log: the client's in-house team paused the retargeting campaign on Monday at 11 am.
- Live site: the 20% sitewide offer ended Sunday night. Two ads still say "20% off".
- Stock: the best-selling serum is in stock.
- Last 30 days: the retargeting campaign brought in about 20% of sales (store orders tagged by UTM).

Draft handed over:

```
Hi Riya, yes, sales are down about 20% since Monday. The ads are running and spend is the same as last week. Two things changed on Monday. The 20% offer ended on Sunday night, and the retargeting campaign was paused on Monday morning from your team's side. Retargeting usually brings in about a fifth of our sales, so most of the drop comes from that.

We're planning to switch retargeting back on today with the new offer line, and we'll take down the two ads that still say 20% off. Let me know if your team paused it for a reason, or if you have doubts on this.
```

Checked: store orders and ad spend Mon-Wed (10:05), activity log (10:07), live site offer (10:08), live ad copy (10:10), stock (10:11), retargeting share of sales (10:13). Not checked: why the client's team paused retargeting.

## What good output looks like

- The first sentence answers the client's question with a number.
- Every fact in the draft appears in the "checked" list under it, with a time.
- No topic the client did not raise.
- A next step with a time, written as a plan.
- One code block, ready to paste, and nothing in it the sender would not say out loud.
