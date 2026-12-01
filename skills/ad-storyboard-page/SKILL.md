---
name: ad-storyboard-page
description: Turn a short video ad (a script plus voice-over, or shot footage) into a one-page storyboard an editor builds from without a call. Real 9:16 frames at the real word timings, each tagged footage, motion graphic or 3D, a frame-accurate beat sheet (timecode, what is said, what is on screen, motion and sound), a timeline strip, and a build plan when the deadline is tight. Use for "make a storyboard", "storyboard this hook", "how should this reel play", "beat sheet for the editor".
---

# Ad storyboard page

A storyboard is the editor's build sheet. Every frame on it is a decision already made: what is on screen, on which spoken word, how it moves in and what it sounds like. If the editor has to guess any of those, the storyboard is not done.

This skill covers the edit stage: a voice-over or footage exists and you are deciding how the ad plays second by second. For the pre-shoot concept and script, use the creative-concept-brief skill. For choosing between 3 or 4 looks for one small piece (a hook, a reveal, an end card), use hook-options-board.

## When to use

- A script is recorded or a creator's clip is in, and the editor needs a plan.
- A client wants to see the ad before it is built.
- An ad mixes footage with motion graphics or 3D, and the hand-offs between them need planning.
- The deadline is hours, not days, and the build order matters.

## Inputs you need

1. The exact spoken line or script, as recorded.
2. The voice-over or clip, with word timestamps (any transcriber that gives word times). Note the frame rate of the source: 24, 25 or 30 fps.
3. The footage list if the ad uses existing footage: file name and source timecode for each clip you plan to use.
4. Brand rules: fonts, colours sampled from the product or site, logo files, any competitor label that must be blurred.
5. Earlier ads in the same series, if any, so the board reuses their pieces (background loop, cursor, button style, end card).

## Method

### 1. Lock the timeline from the audio

Transcribe with word timestamps, check by ear, and write the timeline in the source's frame rate. For a creator clip, timecodes as `seconds:frames` (00:16 to 01:09 at 24 fps) let the editor land on the exact frame.

Mark:
- where each spoken phrase starts and ends;
- the music drop or big hit, if there is music (everything after it cuts on the beat);
- any line that runs past the end of its clip (flag it: "the last word falls after the cut; extend the clip to 3.8 s or land the word on the first frame of the next shot").

Why: frames planned on guessed timings move once the audio is in. Frame-accurate times also stop the "text before the word" problem.

### 2. Split the ad into beats and tag each one

One frame per beat. A beat is one thing the viewer should take in: a phrase, a reveal, a transition. A 5 second hook has 6 to 8 beats; a 38 second promo has about 11 scenes.

Tag each beat with its type, in a colour that stays the same across the page:
- **Footage**: real camera footage, with the source file and timecode.
- **Motion graphic**: type and drawn elements only.
- **Footage inside a graphic**: a clip shown inside a shape, window or panel.
- **3D**: a rendered scene.
- **Transition**: the frames that carry one type into the next (a phone flying to camera until its screen fills the frame and dissolves into the graphic background).

Why: the tag tells the editor which tool and which file each beat needs, and makes the balance of the ad visible at a glance.

### 3. Write each frame card

Each card has:
- the frame itself at 9:16 (a real render or a real still from the clip, scaled down);
- the tag and the timecode range;
- the words spoken in that range, in quotes;
- two or three sentences of what happens on screen, written as instructions: what enters, from where, how long it takes, what it lands next to.

Write the motion in frames or seconds: "line draws out over 8 frames, label fades up from 12 px below". Write the sound: "soft glass tink as the shine passes". A card that says "elegant reveal" is a mood, not an instruction.

### 4. Add the beat sheet

Under the frames, a table with these columns:

| Timecode | Said | On screen | Motion and sound |
|---|---|---|---|

One row per beat, frame-accurate. This is what the editor keeps open beside the timeline.

### 5. Add the timeline strip and the opening breakdown (longer ads)

For ads over about 15 seconds:
- A horizontal strip at the top, one segment per scene, width in proportion to its length, coloured by tag, with tick marks every 10 seconds. It shows the rhythm of the whole ad in one look.
- A second-by-second breakdown of the first 8 to 10 seconds in its own section, since the opening decides whether anyone watches the rest.
- When chapters repeat (five points, each a number card then content), say so: "build chapter 1 once and duplicate it".

### 6. Add the design notes

Three to six short notes that apply across frames:
- **Continuity**: which pieces come from earlier ads in the series.
- **The mirror** or the device that links the two halves of the ad, if there is one.
- **Claims**: which numbers appear and where they come from. If one half of the ad shows the "old way", keep rates and prices off it so it makes no claim you cannot back.
- **Safe zones**: all text clear of the top 14% and the bottom 20% of the frame and the right-side buttons, and never over the face.
- **Type and colour**: fonts and hex values, and what stands in for a font you do not have.
- **Blur list**: any competitor or third-party label in shot stays blurred for the whole clip.

### 7. Add the build plan if the deadline is short

When the ad is due the same day, add a 4 or 5 step plan with clock times: music cut and beat markers, footage pull (only the clips on the cards, 2 to 3 seconds each), graphics (build each repeated piece once), assembly (snap every cut to a beat), changes and export. Name the export sizes: 9:16 first, 4:5 only if asked.

### 8. Check before sending

- Every frame has a tag, a timecode and the words spoken.
- Spoken words on the page match the recording word for word.
- The beat sheet's timecodes add up to the ad's length with no gaps.
- Every footage card names its source and timecode.
- Text in every frame sits inside the safe zones and off the face.
- Run your plain-language check on the page text (plain-english-copy-gate).
- Look at every frame at full size.

## Page layout

See `templates/storyboard.html`. Structure, top to bottom:

1. Kicker: brand, ad code, size (1080x1920), length, frame rate.
2. Title that says what the board shows, then the spoken line in full and one paragraph on the approach.
3. Optional: timeline strip with a legend for the tags.
4. Optional: the opening breakdown (first 8 to 10 seconds).
5. The frame grid, in story order, 4 columns on desktop and 2 on a phone.
6. The beat sheet table.
7. Design notes in 3 columns.
8. Optional: the build plan.

## Common traps

- **Mood words on cards.** "Premium", "magical", "smooth" tell the editor nothing. Name the move, the time and the sound.
- **Frames drawn on a grey box.** Use real stills; text that reads on grey often fails on the actual footage.
- **Missing the transition frames.** The hand-off between footage and graphics is where edits look cheap. Give it its own card.
- **Colour changes that confuse.** Greying out the products the speaker rejects can look like a defect. Fade their labels instead and leave the footage as filmed.
- **Two halves that make different claims.** If the "after" side shows rates, the "before" side should not show invented ones.
- **Long holds on the end card.** On a full ad, hold the final frame at least 2 seconds so details can be read, and no longer than 4. A hook that hands straight into the body (like the worked example below) can hold for a fraction of a second.

## Worked example (made-up brand, shortened)

Example brand: Brightpath Loans, a loan comparison app. Line (5.3 s): "The old way, you visit one lender at a time. With Brightpath, see every offer first, then choose."

| Timecode | Tag | Said | On screen | Motion and sound |
|---|---|---|---|---|
| 0.0-0.8 s | 3D | "The old way, you visit..." | Miniature street with three banks. A man leaves Bank A; its "1 offer" chip greys out. Dark pill: "OLD WAY: one lender at a time" | Slow push-in starts; footsteps |
| 0.8-1.6 s | 3D | "...one lender at a time." | He reaches Bank B; another "1 offer" chip pops | Chip pop with a soft click |
| 1.6-2.4 s | 3D to MG | "With Brightpath," | He lifts his phone; it flies to camera until its screen fills the frame | Whoosh; screen colour matches the next background so there is no cut |
| 2.4-3.6 s | MG | "see every offer first," | White pill: "BRIGHTPATH WAY: every offer first". Five lender rows cascade in | Rows 4 frames apart, light tick each |
| 3.6-4.9 s | MG | "then choose." | Cursor taps Lender A; row fills with brand colour and a tick; others soften | Tap sound |
| 4.9-5.3 s | MG | (hold) | "Choose Lender A" button | Hold 0.4 s |

Design note (example): rates appear only on the Brightpath side and match the live app on the day of the edit. The old-way side shows "1 offer" chips with no numbers.

## What good output looks like

- An editor can build the ad from the page with no questions.
- Every frame is real, tagged, timed to the frame and paired with its words.
- The beat sheet covers the full length with no gaps.
- Notes cover continuity, claims, safe zones, type and colour.
- The client can see how the ad plays before anyone opens the edit software.
