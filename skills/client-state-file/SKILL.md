---
name: client-state-file
description: Keep one short current-state file per client account (about 50 lines) that an agent or a person reads at the start of every session and overwrites at the end. Holds scope, access, targets, live setup, last changes and what to check next; long history goes into separate history and change-log files. Use for "start work on client X", "save where we are", "update the client state", "set up a new client", or before handing an account to someone else.
---

# Client state file

A one-page file per client that answers: what is ours to touch, what is live, what changed last, and what to check next. It is read first and rewritten last in every working session, by a person or by an AI agent.

## When to use

- Starting any session of work on a client account.
- Ending a session, even a short one.
- Onboarding a new client, or handing an account to a colleague or a fresh agent chat.

It pairs with the [`meta-ad-round`](https://github.com/vishant-art/meta-ad-round) skill (whose last step writes to this file) and the [`client-whatsapp-drafts`](https://github.com/vishant-art/client-whatsapp-drafts) skill (which keeps its ask-list here).

## The file set per client

| File | Length | Changes how | Holds |
|---|---|---|---|
| `<client>-STATE.md` | about 50 lines, hard ceiling about 80 | Overwritten every session | The current picture only |
| `<client>-history-<period>.md` | any | Appended, then closed per month or quarter | What happened and why, by date |
| `<client>-changes` (sheet, JSON lines or a build sheet) | any | One row per change | Every budget, status or setting change with before, after and reason |
| `<client>-round-<date>` folders | any | One per round | Raw pulls and scripts for that round |

The state file links to the others. It never copies them in.

Why: long history in the state file pushes the current facts below the fold, and the reader (human or agent) stops reading before they reach them. In one real case, work kept being appended to a 4,444-line sprint log instead of a state file, and the next session acted on old facts because the current ones were buried. A separate change log keeps every move auditable without bloating the file everyone reads.

## What goes in the state file

Use `references/state-template.md`. The sections, in order:

1. **Header**: client name, "updated <date> <time>", and one line saying "read this first; overwrite at session end".
2. **Scope**: which campaigns, ad accounts, stores and channels are yours to change. In a shared account, a **Never touch** list: the client's in-house campaigns, another agency's campaigns, app-install campaigns judged on installs rather than sales.
3. **Access**: which credentials to use (by env var name, never the secret itself), which tools, any access that has expired.
4. **Targets and rules**: the agreed judge (for example store sales divided by ad spend), the target and the break-even if known, who can approve what, and rules learned the hard way for this account.
5. **Live now**: what is running, at what budget, with the latest 7-day and 3-day numbers.
6. **Site, offer and stock**: the current offer on the live site, products out of stock, anything that makes a live ad wrong.
7. **Last changes**: the last session's moves in one line each, with a pointer to the change log.
8. **Open asks**: what you are waiting on from the client, since when.
9. **Next**: what to check at the start of the next session, with times if they matter.

## Method

### At the start of a session

1. Open the state file before anything else. Read all of it.
2. Check its "updated" time. If it is older than the last known change (for example the ad account's activity log shows changes after it), treat the file as stale and re-pull before acting.
3. Read the "Never touch" list and the rules before planning any change.
4. Do the "Next" items first.

Why: the most repeated agent mistake is acting before reading what was already decided. The file exists so that a fresh session starts where the last one stopped.

### During the session

- Save findings to the history file or the change log as they happen, not at the end. Long sessions get cut off.
- Record every change in the change log at the time you make it.

### At the end of a session

1. Rewrite the state file in full. Do not append a dated section under the old ones.
2. Move anything that is now history (old rounds, closed issues, superseded plans) into the history file.
3. Update "updated <date> <time>".
4. Run `scripts/state_check.py` on it.

Why rewrite instead of append: a state file that grows by one dated block per session becomes a history file within a week. Overwriting forces you to decide what is still true.

### When the account is shared

Identify each Never touch item by id, not by name, and say whose it is. If the state file may be shared, keep the ids in the private change log or config and point to them from here; `state_check.py` flags ids written into the state file.

Why: names change and can be duplicated, and a name lookup can hit an old paused copy. An agent once changed a campaign that belonged to another team because the scope was only described in words.

Also note which numbers include other people's spend. A store ratio that mixes your campaigns with the client's own is not your result alone, and anyone quoting it later needs to know.

## Using the check script

```
python3 scripts/state_check.py clients/acme-STATE.md --max-lines 80 --max-age-days 3
```

It checks:
- line count against the ceiling;
- an "updated" date exists and is not older than the limit;
- the required sections are present (Scope, Live, Last changes, Next by default; change with `--require`);
- no dated session blocks piling up (more than three `## <date>` headings suggests appending instead of overwriting);
- nothing that looks like a secret or a private id (access tokens, long numeric ids, ad account ids, store admin domains, email addresses). Secrets belong in env vars; ids belong in the change log or a private config, never in a file that may be shared.

Exit code 1 means fix something. Try it on `examples/sample-STATE.md` with `--today 2026-01-16`; the sample is dated 15 Jan 2026, so without `--today` it is reported as STALE.

## Common traps

- Keeping a full round report in the state file. Put a one-line summary and a link.
- A Never touch list that says "client's campaigns" without ids.
- "Live now" numbers copied from three sessions ago. Re-pull or mark the date next to them.
- Rules that live only in someone's head ("don't touch retargeting on weekends"). If it was said, it goes in Targets and rules.
- Writing tokens or passwords in the file because it was quick.
- Forgetting the file when the session ends abruptly. Update it at natural breaks, not only at the end.

## Worked example

See `examples/sample-STATE.md` for a full example. A short extract, all names and numbers examples:

```
## Scope
- Ours: the two prospecting campaigns and the catalogue campaign in the main ad account.
- Never touch: the client's retargeting campaign (in-house team), the app-install campaign (judged on installs).
- Store ratio below includes in-house retargeting spend.

## Next
- 10:00: score yesterday's two raises against 3-day trend; undo if 3-day ratio is under 4.0.
- Ask client again for restock date of the blue tee (asked Mon).
```

## What good output looks like

- One file per client, under about 80 lines, rewritten today.
- Anyone new can read it in three minutes and know what they may change and what to check first.
- No secrets and no private ids in it.
- History and change logs exist and are linked, so nothing was lost by keeping the file short.
