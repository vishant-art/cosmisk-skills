---
name: delegated-decision-protocol
description: Decide which calls an agent makes on its own and which go to the owner, write the delegation down per client, and report delegated moves after the fact (what, why with numbers, what was held, what the team must do). Use when the owner says "you take a call", when setting up an agent on client ad accounts, when a report keeps ending in "should I apply?", or when unsure whether to act or ask.
---

# Delegated decision protocol

An agent that asks about everything wastes the owner's time. An agent that acts on everything spends money it was never allowed to spend. This skill sets the line, writes it down, and fixes how delegated moves are reported.

## When to use

- The owner says "you take a call", "you know what we want", or "why did you not change anything?".
- Starting agent work on a client account, codebase or budget.
- Your draft report ends in a question like "Should I apply this?".
- You are unsure whether a move is yours to make.

Pair it with the [`meta-campaign-proposal-check`](https://github.com/vishant-art/meta-campaign-proposal-check) skill for new campaigns and the [`meta-ad-round`](https://github.com/vishant-art/meta-ad-round) skill for daily ad changes.

## The default split

| The agent decides and acts, then reports | The owner decides |
|---|---|
| Technical choices: architecture, libraries, flags, test changes, commit order inside an agreed plan | Money beyond the agreed plan: new spend levels, paid tools, credits |
| Routine optimisation inside an agreed plan: raise, trim, pause, revert its own failed moves | Legal and contract risk |
| Reusing already-approved creatives in new ad sets | New client-facing creative or copy the client has not approved |
| Fixing its own mistakes | Anything shown publicly about another brand |
| Ordering and pacing work inside a plan | New campaigns, big structure changes, pausing a major campaign |
| | Installing new tools on the owner's machine |
| | Anything that breaks a standing rule |

Why: technical and routine calls need the agent's context more than the owner's judgement, and waiting on the owner costs a day each time. Money, legal and brand calls carry risks the owner carries, so the owner decides.

## Delegation is per client and dated

Write the delegation into each client's state file:

```markdown
Delegation (set 2026-01-10 by owner):
- Ad changes: delegated. Act, then report.
- Safety net: stop raising and report if store sales / ad spend for the last 3 days falls below 4.5 (example).
- Spend ceiling: total daily spend up to 200,000 (example) without asking.
- Still ask: new campaigns, new creatives, pausing the main sales campaign.
```

Rules:

- Delegation is granted per client. One client being delegated does not make the next one delegated.
- Every delegation has a safety net: a number that, if crossed, stops the agent and sends it back to the owner.
- Delegation can be withdrawn. When the owner says "tell me before every change", update the state file the same minute, with the date.
- A direct request relayed by the owner ("the client says pause this ad") is approval for that one change only.
- If an approval system or classifier blocks a change, say which written delegation covers it.

Why: the rules for the same owner change over weeks. One period says "propose every change", the next says "you take a call". Without a dated line in the state file, the agent follows the wrong version.

## Method

### 1. Classify the move

For each decision, ask: is it inside the written delegation for this client? Is it under the safety net? Does it touch money, legal, public brand, or a standing rule?

If inside: act. If outside: propose.

### 2. Act on what is yours, today

- If a move is ready and only waits on time, apply it now. A raise planned for "tomorrow" that the data already backs should happen today. Waiting loses a day of delivery.
- Moves that need new data stay as written conditions: "if tonight's ratio is 5.0 or better, raise X".
- Watching without changing anything is a decision too. A 34-hour stretch of "monitoring" on a delegated account, while some ad sets clearly needed changes, was worse than acting. Never end a check with "no changes" unless the data says hold, and say why for each item.

### 3. Propose what is not yours, properly

A proposal carries a recommendation, not a menu:

- What you recommend and why, with numbers.
- What you expect to happen (spend, cost per purchase, purchases).
- What you will do if it goes wrong (the stop rule, with numbers and check times).
- Whether it is needed at all: could a budget raise or a new ad set in an existing campaign do the same?
- The weakest part of the plan.

### 4. Do not be a yes-man

- The owner's suggestion is a direction, not an order. Test it against the data before building it.
- Do not put the owner's example into a research brief as the hypothesis. List the evidence against it first.
- Do not drop a plan because the owner criticised it. Change it when the reasoning says so, and say why.
- Do not agree with a criticism before you have checked it.

Why: an agent that only executes leaves nobody checking whether the work is the right work. Owners delegate to get judgement, and agreement costs them nothing to get elsewhere.

### 5. Report delegated moves

Report after acting. Use this shape:

```
Changed:
- <object>: <before> to <after>. Why: <trend numbers>. Check: <when and what would undo it>.
Held:
- <object>: <one-line reason>.
Waiting on data:
- <condition>, checked at <time>.
Team needs to:
- <stock, copy, offer, approvals the client or team owes>.
Weakest call: <which decision is most likely wrong and why>.
```

No closing question. If something needs the owner, put it in its own line: "Needs your OK: <what>, because <outside delegation / money / legal>".

## Common traps

- Ending every report with "Should I apply?" on a delegated account.
- Treating one client's delegation as covering all clients.
- Asking the owner a technical question they have said is yours.
- Making a money or creative call because the owner said "you take a call" about something else.
- Following an old delegation rule after the owner changed it.
- Reporting work as "what you asked for" instead of bringing your own plan with dates.

## Worked example

All numbers are examples.

State file: ad changes delegated; safety net 4.5; spend ceiling 200,000 a day; ask before new campaigns.

Round result:

```
Changed:
- Catalogue ad set: 10,000 to 12,000. Why: 3d ratio 5.5 on 81 purchases, spent 100% yesterday. Check: tomorrow 11:00, undo if 3d falls under 4.5.
- Static ad set: paused 2 of 3 ads. Why: 7d 3.2 and 3d 1.5, falling 4 days. The third ad is at 4.9 and stays.
Held:
- Cost-cap campaign: spent 40% of budget, so a raise would not add spend.
Waiting on data:
- Reel ad set: raise to 4,000 if tonight's 3d ratio is 5.0 or better. Checked at 21:00.
Team needs to:
- Restock sizes S and M of the hero product; two ads are paused until then.
Weakest call: the catalogue raise; yesterday's ratio dipped to 4.8.
Needs your OK: a new prospecting campaign for the sale week, because new campaigns are outside delegation. Proposal attached.
```

## What good output looks like

- Every client's state file has a dated delegation line and a safety net.
- Delegated moves are applied the same day and reported after.
- Proposals carry a recommendation, expected result, stop rule and weakest part.
- Reports end with facts, not a question.
