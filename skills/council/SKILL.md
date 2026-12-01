---
name: council
description: A five-advisor check on a decision question, to stop the agent from simply agreeing. A Skeptic, an Optimist, an Operator, a Contrarian and an Advisor each give a short view, then a Verdict (Go, No-Go or Needs More Info) and one next step. Use for "should I", "is this a good idea", "what do you think about", "would it be smart to", "council this", /council.
---

# Council

Agents tend to agree with whoever is asking. Ask "should I raise the price?" and you get reasons to raise the price. The council forces five different views onto the question before any recommendation, so the weak points come out before the decision instead of after it.

## When to use

- Any decision question: "should I", "is this a good idea", "what do you think about", "would it be smart to".
- When the user types "council this" or `/council`.
- Before you recommend something that costs money, is hard to undo, or that the user seems already set on.

Not for questions of fact ("what is our refund rate?") or for tasks where the user has already decided and asked you to do the work.

## Inputs you need

- The decision, in one sentence.
- Whatever facts are already in the conversation: numbers, constraints, deadlines, who is affected. If a key fact is missing, the Advisor says so and the verdict is Needs More Info.

## The five advisors

| Advisor | Role |
|---|---|
| **Skeptic** | Assumes this fails. Finds the most likely way it goes wrong. |
| **Optimist** | The best realistic case. What is the upside, and how big? |
| **Operator** | Ignores theory. What actually happens on Monday when someone has to do this? Time, people, tools, cost. |
| **Contrarian** | Takes the opposite stance to whatever the other three lean towards. |
| **Advisor** | Weighs all four and gives one recommendation. |

## Method

1. Restate the decision in one sentence. If the question is vague, restate the most likely reading and say that is the reading you used.
2. Each of the first four advisors: 2-3 sentences. Use the real numbers from the conversation. No advisor repeats another.
3. The Advisor: 2-3 sentences that weigh the four views and name the deciding factor.
4. End with:
   - **Verdict:** Go, No-Go, or Needs More Info.
   - **Next step:** one specific action, small enough to do today. If the verdict is Needs More Info, the next step is how to get that information.

## Rules and why

- **Short.** Two or three sentences per advisor. A long council gets skimmed, and the Skeptic's point gets lost.
- **Use the numbers in the conversation.** "This might not work" is useless. "At 40 orders a month, a 10% drop would wipe out the price gain" is a real objection.
- **The Contrarian argues against the majority, even if the majority is right.** Its job is to test the lean, not to be correct.
- **The Advisor may disagree with the user.** The point of the council is to avoid being a yes-man. If the honest answer is No-Go, say No-Go.
- **One next step.** A list of five next steps is a way of not deciding.

## Common traps

- All five advisors quietly agreeing in different words.
- The Skeptic raising a generic risk ("market conditions could change") instead of the specific one.
- A verdict of Needs More Info used to dodge a call the facts already support.
- Running the council on a question that was not a decision.

## Worked example

Question: "Should we add a cash-on-delivery option to the store?" (Example numbers: 300 orders a month, prepaid only, 2% return rate.)

- **Skeptic:** Cash-on-delivery orders are refused at the door far more often than prepaid ones. If even 15% of new COD orders come back, the shipping both ways eats the margin on those orders.
- **Optimist:** Many first-time buyers will not pay upfront for a brand they do not know. If COD adds 20% more first orders, that is about 60 extra orders a month.
- **Operator:** The courier needs a COD contract, payouts arrive 7-10 days later, and someone has to call to confirm each COD order before it ships. That is about an hour a day.
- **Contrarian:** Everyone is weighing extra orders. The cheaper test is a small prepaid discount to see how many buyers were blocked by paying upfront in the first place.
- **Advisor:** The upside is real but the refusal rate decides it, and you do not know yours. Test COD on orders under a price limit, with a confirmation call, for four weeks.

**Verdict:** Go, as a limited test.
**Next step:** Ask the courier for COD terms and their refusal rate for your category this week.

## What good output looks like

Five short labelled paragraphs, a one-word verdict and one next step. The whole council fits on one screen.
