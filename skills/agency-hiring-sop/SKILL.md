---
name: agency-hiring-sop
description: Run a hire for a small marketing agency from post to offer in about three weeks, with one tracker, fixed score bars per stage (screen, call, paid task), a weekly time-block rhythm, a five-question call, a paid task with the same brief for everyone, message templates, and a freelance variant priced per deliverable. Includes a tracker checker that applies the bars and flags stuck candidates. Use for "hire a copywriter", "hiring process", "write a job post", "score candidates", "freelance editor post".
---

# Agency hiring SOP

A small agency usually hires while also running client work, so hiring drifts: candidates wait two weeks, the founder judges on gut after a good call, and the person hired cannot do the actual work. This SOP fixes the stages, the bars and the calendar so a hire takes about three weeks and the decision rests on a paid sample of real work.

It is written for roles where the work can be sampled: copywriter, video editor, media buyer, strategist, sales closer. One full worked role (ad copywriter) is described; a table at the end shows what to swap for other roles. A short freelance variant covers per-deliverable roles.

## When to use

- You are about to post a role.
- A hiring round is under way and candidates are stuck or scored inconsistently.
- You want to reuse a past hiring round for a new role.
- You need a freelance post that sets rate and scope up front.

## Inputs you need

- The outcome the hire owns, in one sentence with a measurable result.
- Pay range, place (remote, hybrid, which city, how many office days) and probation length.
- Deal-breakers you will not compromise on.
- A fictional client brief for the paid task, close to your real work.
- A budget for paid tasks (every candidate who reaches that stage is paid).
- Four weekly time blocks you can protect.

## The rules

1. **One role at a time.** Two parallel hires halve the attention each gets and double the scoring drift.
2. **Same questions, task brief, deadline and rubric for every candidate.** Otherwise scores are not comparable.
3. **Score each stage in the tracker right after it happens.** Scores written a day later are memories of a feeling.
4. **Everyone hears back within 5 days**, with a next step or a pass. Good candidates take other offers while you wait.
5. **Pay for the task whether or not you hire.** A paid task gets serious work and respects the candidate's time.
6. **No offer on a call.** Offer within 48 hours of the reference check, after the scores are in.

## Score bars

Each stage is scored 1-5 on 3-5 criteria. The bars decide who moves on.

| Stage | Bar to move on | Next step |
|---|---|---|
| Screen | Average 3.5 or more | Book a call |
| Call | Average 4 or more | Send the paid task |
| Task | Average 4 or more, no criterion below 3 | Debrief, then reference |

Why "none below 3" on the task: an average can hide one serious gap (great copy, no idea how to test it). A gap in a core skill is expensive to train out.

Write a rubric tab: each criterion with what a 1 and a 5 look like. Example criterion for a copywriter task: "Angles differ". 1 = three versions of one idea. 5 = three distinct buyer reasons, each with its own hook.

## The tracker

One sheet runs everything:
- **Candidates:** one row per person with an ID (C001, C002), source, applied date, stage, next action and next-action date. A flag turns red when the date passes.
- **Pipeline:** counts per stage and the number of flags.
- **Screen, Call, Task:** scores by candidate ID.
- **Rubric:** the bars and criteria.

`templates/tracker.csv` is a flat version. `scripts/hiring_tracker.py templates/tracker.csv --today 2026-11-20` averages scores, applies the bars, says who moves on, who to pass, and who is overdue or past the 5-day reply rule.

## Role brief

A five-row table, written before the post:

| Item | What to write |
|---|---|
| Outcome | What the hire owns and the number that should move (example: cost per lead falls, qualified applications rise) |
| Core work | The real tasks, most frequent first |
| Must have | Experience in your client type, a result with a number, specific skills |
| Deal-breakers | What ends the process at once |
| Pay and place | Range, probation, office days, city |

## Pipeline and targets

Post to offer takes about three weeks. A candidate sitting in a stage past its target means something is stuck.

| Stage | What happens | Target | Move on when |
|---|---|---|---|
| Source | Job post plus 3-5 direct outreach messages a day | Ongoing | Applications arriving |
| Screen | Score the application form answers | 48 hours after applying | Average 3.5+ |
| Outreach and call | Three-question message, then a 20-minute call | Call within 3 days | Average 4+ |
| Paid task | Same brief for all, 48-72 hours to deliver | Sent within 24 hours of the call | Average 4+, none below 3 |
| Debrief | 20-minute call on their choices | Within 2 days of submission | Defends choices clearly |
| Reference | One 10-minute call | 24 hours | Would hire again |
| Offer | Verbal, then written | Within 48 hours | Accepted |

## Weekly rhythm

Do hiring only inside four fixed blocks:
- Monday, 45 minutes: review new applications.
- Tuesday and Wednesday, 1 hour each: calls.
- Thursday, 45 minutes: score tasks.
- Friday, 30 minutes: debriefs, decisions, offers and passes.

Why: hiring done in gaps between client work never gets done. Fixed blocks make the 5-day reply rule possible.

## Stage steps

**Screen.** Everyone gets the same form. Pass at once on deal-breakers (wrong city, cannot do office days, pay expectation above the range ceiling, names no clients or results). Score the rest.

**Outreach and call.** Send a three-question message first (template below); short written answers show how they think. On the 20-minute call: 2 minutes intro, 3 minutes on you and the role, 12 minutes on your questions, 3 on theirs. Ask about pay and office days last. Score within 10 minutes of hanging up.

Five call questions for a copywriter (swap per role):
1. What do you do now, and what made you open to a change?
2. A client's ads get clicks but poor leads. What do you check first?
3. Which line from a client or buyer ended up in your copy, and why did it work?
4. Rank yourself across ads, landing pages, email, scripts and social posts. Where are you strongest and weakest?
5. Take an ad you have seen lately in our niche. One thing it does well, one thing you would change.

**Paid task.** One brief for a fictional client close to your real work. For a copywriter: three ad variations on different angles, one landing page, a note on colour, banner and type choices, a one-page test plan, and a note on how they used AI. Pay a fixed fee on submission.

**Debrief.** Ask them to explain one design choice and one headline, and what they would change with two more days. People who made the choices answer at once.

**Reference.** One call, two questions: would you hire them again, and what do they need from a manager?

**Offer.** Verbal first: role, pay, start date, probation. Ask if anything would stop a yes. Written offer within 24 hours of the yes. Keep the runner-up warm until the first choice has started.

Ask every candidate for numbers at every stage: spend managed, cost per lead, close rate, deal size. If they cannot give one, they probably did not own the result.

## Message templates

See `templates/messages.md`: outreach with three questions, paid task offer, pass (one specific strength, one specific gap), and verbal offer. A pass message that names one real strength and one real gap takes a minute and keeps your name good in a small market.

## Reusing the SOP for another role

Keep the stages, rhythm, tracker and templates. Change the role brief, the screen questions, the paid task and the rubric criteria.

| Role | Screen for | Paid task |
|---|---|---|
| Sales closer | Closing high-ticket offers by phone, close rate, deal sizes | Live role-play plus review of a recorded call |
| Media buyer | Accounts managed, spend levels | Audit of an anonymised account plus a test plan |
| Performance marketing manager | Strategy across channels, decisions from data, managing buyers | A 30-day plan for a sample client with budget and KPIs |
| Business development | Outbound and pipeline ownership in your niche | A 20-lead list with a sample outreach sequence |
| Content strategist | Founder or brand accounts, hooks, audience filtering | Three scripts for a fictional founder with a positioning note |
| Video editor | Short-form ad edits, turnaround | Edit one supplied raw set into an ad with 3 hook versions |

## Freelance variant (per-deliverable roles)

For editors, designers and other project-based roles, a shorter post works better than the full SOP. Five sections:

1. **Who you are** in two sentences: what you do, for which kinds of brands, at what spend level. Name clients only with their permission.
2. **What they will do**: the real tasks (example for an editor: edit from script, shot list and raw footage; 3 hook variations per ad; captions, music, sound, b-roll; basic colour and audio cleanup; take feedback; use AI tools to speed up without dropping quality).
3. **What you are looking for**: years of relevant work, main tool, working style, nice-to-haves.
4. **Deliverables and pay**: a fixed rate per deliverable, exactly what it includes (full edit, 3 hooks, captions, music, one export spec, up to 2 revision rounds, organised project files), what is priced separately (heavy motion graphics, extra ratios, extra hooks), and the usual starting batch size and value. Say the rate is the same for everyone.
5. **How to apply**: links to 3 relevant samples, tools used, and weekly capacity.

Why spell out what one deliverable includes: most freelance disputes are about revision rounds and extra versions. Naming them in the post settles it before the first invoice. The capacity question tells you at once whether they can handle your volume.

Then run a shortened pipeline: screen samples, one paid test edit on your own raw footage, then a first small batch as the trial.

## Common traps

- Judging on the call. A good talker can be a weak writer; the paid task is the decision.
- Different task briefs for different candidates, which makes scores meaningless.
- Unpaid tasks. Strong candidates decline them.
- Leaving passes unsent. Silence costs more goodwill than a clear no.
- Making an offer on the debrief call because it went well.
- Letting the runner-up go before the first choice has started.
- A freelance rate with no definition of what it includes.

## Worked example

Made-up agency hiring an ad copywriter. Example numbers only.

- Pay range 40,000-55,000 a month, 3-month probation, hybrid, 2 office days a week. Deal-breakers: no direct-response work, no named result, pay expectation above 60,000.
- Week 1: post plus 4 outreach messages a day; 38 applications; 9 pass the screen at 3.5+.
- Week 2: 9 calls; 4 reach 4+; 4 paid tasks sent at a fixed fee each. Task brief: a fictional fitness coach selling an 8-week online programme to new parents.
- Week 3: C007 averages 4.4 with no criterion under 3; C012 averages 4.2 with a 2 on "test plan", so does not pass. Debrief and reference for C007 on Tuesday, verbal offer Thursday, written offer Friday. C004 (4.0) kept warm as runner-up.

The checker on the tracker that week flagged C015 (no reply for 6 days) and C009 (next action two days overdue); both got a message that afternoon.

## What good output looks like

- A five-row role brief written before the post.
- A tracker where every candidate has an ID, a stage, a next action and a date, and no flag is red for more than a day.
- Scores entered the same day for every stage, against a written rubric.
- Every candidate answered within 5 days.
- Paid task fees paid on submission.
- An offer made within 48 hours of the reference, in writing within 24 hours of the yes, with a runner-up kept warm.
