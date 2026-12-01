# Client memory pipeline: prompts and templates

Tool names are examples. Any notetaker with transcripts and an automation trigger, any automation tool (Zapier, Make, n8n or a script), any shared drive whose documents an AI project can sync, and any team chat will do.

## Constraint that shapes the design

Many AI project spaces have no public upload API, so no automation can push a file straight into a project. Many of them can, however, keep a shared-drive document synced as project knowledge. So the automation writes to drive documents and the project reads them. The team chat is the notification layer for people.

## Client registry columns

`code, client, channel_id, call_log_doc_id, transcripts_folder_id, profile_doc_id, project_link, owner`

The code is short, uppercase and unique. It is the routing key.

## Automation steps

1. Trigger: notetaker, new transcript ready.
2. Extract the code from the meeting title with the pattern `\[([A-Z0-9-]+)\]`.
3. Look up the registry row where `code` matches.
4. Not found: post title and recording link to an "unsorted calls" channel. Stop.
5. Fetch the full transcript with speaker names.
6. Run the call-notes prompt below with the transcript as input.
7. Create a document from the full transcript titled `YYYY-MM-DD | CODE | meeting title` in the client's transcripts folder.
8. Append the call notes to the client's call-log document. Always append; never create a new call log.
9. Post to the client channel: the five-line summary, action items with owners, links to the recording, the transcript document and the call log.

## Call-notes prompt

```
You are the account memory for an agency. Below is a call transcript with client {{client}}. Speakers from the agency: {{agency_speakers}}. Everyone else is the client side.

Write call notes in exactly this format. Only include what was actually said. Quote the client's own words where they reveal taste. Skip any section with nothing in it.

### {{date}} | {{meeting title}}
**Attendees:**
**5-line summary:**
**Decisions made:** (what changed, who decided)
**Client feedback on our work:** (script, hook or video; what they liked, what they rejected, their exact reason)
**Taste signals:** (words, formats, tones, references they love or hate)
**Personality and communication notes:** (how they give feedback, what frustrates them, how they decide)
**Business context:** (offers, launches, numbers, audience details mentioned)
**Action items:** (task | owner | due date if stated)
**Open questions:**
```

## Client profile template

```
# [Client]: client profile
Last updated: YYYY-MM-DD from calls up to YYYY-MM-DD

## Snapshot
Who they are, what they sell, who they sell to, current goal, current offer.

## Personality and how to work with them
How they give feedback. What earns trust. What irritates them. Decision speed. Who else influences decisions.

## Voice
Words and phrases they use. Words they banned. Energy on camera. Language mix.

## Taste: yes
Hooks, formats, references, topics they approved. One line each, with the date and their reason.

## Taste: no
What they rejected and why, in their words. Never pitch these again without a new angle.

## Standing decisions
Positioning, content pillars, posting cadence, call to action, anything agreed that still holds. Date each one.

## Open threads
Unresolved questions and pending approvals.
```

## Weekly update prompt

```
For each active client in the registry: read the call-log entries dated since the "Last updated" date in that client's profile. Update the profile using only what those entries say. Add new taste signals, decisions and personality notes. When a new decision replaces an old one, replace the line and note "(changed YYYY-MM-DD, was: ...)". Never invent anything. Keep the profile under 3 pages by merging duplicates. Update the Last updated line. Then post a 3-line "what changed this week" note in that client's channel.
```

## Project instructions template

```
This project is for [CLIENT NAME]. Client code: [CODE].

Before writing anything for this client:
1. Read "[Client]: client profile" in project knowledge. Treat its Voice, Taste: no and Standing decisions sections as hard rules.
2. Check "[Client]: call log" for the 3 most recent calls.
3. If a question needs exact wording from a call, search the notetaker for meetings titled "[CODE]" and read the transcript, or open the transcript documents in the client's transcripts folder.
4. For anything discussed outside calls, search the client's team channel.

Rules:
- Never pitch an idea listed under Taste: no unless you name the rejection and explain the new angle.
- When the call log and the profile disagree, the newer dated entry wins. Flag the conflict.
- When you reference something the client said, give the date of the call it came from.
- If you do not have enough context, ask instead of guessing.

[Paste your standard writing instructions below this line.]
```

Note: some AI project spaces only allow synced drive documents in private projects. If teammates need their own access in a shared project, skip the sync and let steps 1-3 fetch the documents through a drive connector at the start of each chat. Slower, same result.

## Owners

| What | Owner | How often |
|---|---|---|
| Automation, notetaker, registry health | Ops owner | Check the unsorted channel daily |
| Correct call notes | Whoever ran the call | Same day |
| Profile review | Strategist on the account | Weekly |
| New client checklist | Account owner | Day of signing |

## When something breaks

| Symptom | Likely cause | Fix |
|---|---|---|
| Call lands in unsorted | Title missing the code, or code not in the registry | Fix the row or title, re-run the automation |
| No recording | Invite not on a connected calendar, or the bot was removed | Invite the notetaker manually; upload local audio |
| AI does not know last week's call | Call log not synced, or replaced instead of appended | Re-add the document; always append |
| AI gives outdated advice | Profile stale | Run the weekly update now |
| Call log very long (50+ calls) | Normal | Start a new yearly call log and swap it in; the profile carries the history |
