---
name: ai-story-ad-studio
description: Make an AI-animated story ad for a D2C product (3D-animated villain and mechanism ads, ingredient-hero ads, talking-object ads, AI UGC) in Higgsfield, step by step. Proven reference ad, villain-to-product script, storyboard sheet, character sheets and Elements, the real product label kept exact, model choice by credit cost, voice and lip-sync, edit, QA, Hinglish dialogue. Needs a paid Higgsfield account. Use for "make an AI animation ad", "Pixar-style ad", "ingredient hero ad", "story ad", "AI UGC video".
---

# AI story ad studio

The goal is an animated story ad that explains the problem and how the product works in a way people watch to the end, and that shows the **real** product with its **real** label.

## Requirements

- **A paid Higgsfield account** (higgsfield.ai). Video generation, Elements and voice tools use credits, and the free tier is not enough for a full ad. The method also works in other tools that have character references and image-to-video (Kling, Seedance, Veo directly), but the steps below name Higgsfield features.
- An editor: CapCut desktop, Premiere Pro or DaVinci Resolve.
- The brand's real pack shots (front, back, one hand-held), or the product itself to photograph.
- Optional: yt-dlp and Whisper to download and transcribe reference ads.

## Hard rules

- Show the concept and storyboard to the brand owner before spending credits.
- Do not generate video until the stills are approved. Images are cheap; video is expensive.
- Never let AI draw the product label.
- Never claim results the brand cannot prove.

## Step 1. Research and pick a proven reference ad

1. **Pull the brand facts.** Read the live product page: product name, exact pack, key ingredients with percentages, claims the brand makes, price and offer, and reviews (buyer words and objections). Write a one-page brief.
2. **Find a proven reference.** Choose one of these:
   - A competitor ad running 30 or more days with several variants in Meta Ad Library. Long-running ads with variants are ads the advertiser keeps paying for.
   - A winning **structure** from another category, adapted. Borrow the frame of the ad, not the ad itself.
   See [`competitor-ad-research`](https://github.com/vishant-art/competitor-ad-research) for how to find and log these.
3. **Break the reference down.** Download it, transcribe it, and pull frames every 2-5 seconds. Write down its beats in seconds, who speaks, the visual metaphor, how the product appears, and the call to action.
4. **Pick one angle** for this ad: one problem, one villain, one mechanism. Do not stack three problems into a 30-second ad unless the reference does it, and then only in 45 seconds or more.

## Step 2. Script structure

Use this order. Each beat is one to three short spoken lines.

| Beat | What happens | Example (body care, made up) |
|---|---|---|
| 1. Villain hook (0-3 s) | The problem as a character talks first, smug, to camera | Bumpy-skin villain on a leg: "Shaving kar lo jitna, main wapas aa jaunga." |
| 2. Failed fixes (3-10 s) | What she already tried and why it failed. The villain mocks each one | "Loofah? Scrub? Sab try kiya. Main pores ke andar hoon, upar se kuch nahi hota." |
| 3. Mechanism as heroes (10-25 s) | The product arrives; each ingredient is a hero doing one visible action, named exactly as on the pack | "Main 2% Salicylic Acid hoon. Pores ke andar jaake clean karta hoon." |
| 4. Product reveal (about 20 s) | The real pack, label readable, hero lighting | Real bottle, slow push-in |
| 5. After | Her skin after use, same set, same character. No exaggerated result | Smooth leg, relaxed smile |
| 6. Call to action (last 3 s) | Offer and action, spoken and on screen | "Link pe tap karo, aaj 20% off hai." (only if true) |

Rules:
- **Claims:** "helps", "reduces the look of". No "cures" or "permanent". Only claims and numbers that are on the brand's own site.
- **Ingredient names** stay in English, exactly as printed on the pack.
- **Length:** 30-45 seconds for most ads. One spoken line is about 2-4 seconds.
- **Hooks:** write 3 to 5 alternative hooks on the same body for testing.
- **Spoken flow:** lines must sound like characters talking, not slide bullets. Run the script through [`plain-english-copy-gate`](https://github.com/vishant-art/plain-english-copy-gate).

A prompt that works once you have the brief and the reference transcript:

> "Here is my brief on the product, offer and buyer, and the transcript and beat notes of a proven reference ad. Rewrite it for [product] in this order: villain hook, failed fixes, ingredient heroes, product reveal, after, call to action. Hinglish dialogue, each line under 12 words. Use only these claims: [list]. Give 3 alternative hooks."

## Step 3. Storyboard sheet (the most important step)

Cut the script into clips. One clip = one line or one action. Set each generated clip to **4-8 seconds**: the line length plus about 1 second. Longer settings (10-15 s) give slow, padded clips.

| Clip | Time | Gen length | Beat | Dialogue (who, exact words) | Start-frame image prompt | Video prompt (motion + lip-sync line) | Camera | Voice and SFX | Elements | Notes (risks, text, label) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0:00-0:03 | 4 s | Villain hook | VILLAIN: "..." | style block + scene + subject + expression + light, 9:16 | "@villain speaks to camera, mouth syncing to: '...', [gesture], slow push-in" | slow push-in, eye level | "low gravelly male voice, smug. SFX: low drone" | @villain, @leg-set | no text on screen |

Sheet rules:
- Mark clips that share one spoken line. A line can span two clips.
- Add a director's note when a detail carries the joke or the logic ("his hands must be empty when the fridge closes").
- The brand owner approves the sheet before any generation.

## Step 4. Characters, locations, props and Elements (make these first)

Order: characters, character sheets, locations, props and product, Elements, then stills.

1. **Style block.** Write it once and paste it into every prompt, for example:
   `3D animated feature-film style, high-end render, soft ambient light, cinematic depth of field, rounded soft shapes, warm palette, subtle subsurface scattering on skin, vertical 9:16.`
   Leaving it out of even one prompt mixes realistic people into the 3D scene.
2. **Character image.** Generate 2-4 options and pick the least posed.
   - Villain example: "a small round reddish-brown bumpy creature shaped like a clogged pore, smug grin, tiny arms".
   - Human example: "Indian woman, 28, warm brown skin, long black hair in a low bun, cotton kurta".
3. **Character sheet.** Ask for a turnaround sheet built from the chosen image. Our wording:
   > Make a character reference sheet from the attached image, in exactly its style. Plain flat mid-grey background. Top row: four full-body views side by side (front, left profile, right profile, back), relaxed A-pose, same scale and head height. Bottom row: three close-up portraits (front, left profile, right profile). Same identity, outfit and lighting in every panel. Clean separation between panels, sharp detail.

   Use 16:9 and pick the output with the larger face. For talking characters, add an expression sheet: neutral, happy, sad, surprised, angry, talking. For an outfit change, ask for the same sheet with only the outfit changed.
4. **Locations.** Generate empty plates: "An empty location from a 3D animated feature film, no people or characters in frame. [Place]." A three-quarter angle gives the video model depth. Keep one palette for every location.
5. **Elements.** In Higgsfield, assign each sheet, location and the product as an Element with an @name (`@villain`, `@hero-sa`, `@riya`, `@bathroom`, `@pack`).
   - Use the same names in your prompts so they attach automatically.
   - Attach the sheet to every image and video generation, even when a start frame is already attached.
   - Anything that appears more than once gets its own Element, including groups (an army of small ingredient clones). Otherwise the model invents random extras.
6. **Stills.** Generate one start frame per clip.
   - The first approved still sets the world. Feed it as a reference into every later still in the same set.
   - Generate 2-3 variants and pick one. If it is wrong, write exactly what is wrong and change the prompt; do not re-roll blindly.
   - Lay all stills in order on a contact sheet and check the story reads with the sound off before any video.

## Step 5. Keep the real product label exact

This is where most AI ads fail: the pack close-up ends up with gibberish small print.

1. **Start from the real pack.** Use the brand's pack shot, or photograph the pack front and back on plain white plus one hand-held photo. Save it as `@pack`.
2. **Product hero shot.** Composite the real photo; do not regenerate it. Either use an image-edit model with "use the product from the attached image exactly as shown: keep shape, label, text and proportions; do not redesign or re-letter it", or layer the real photo over the animated background in the edit.
3. **Product as a character** (face, arms): the face and limbs go around the label, never over it. Check every letter at full size. If small print is wrong, overlay the real label in the edit or keep the label side away from camera.
4. **Video.** Start from the approved still with the real pack, keep pack motion small (a few degrees of turn, a push-in), and check the label in the last frame too.
5. **On-screen text** (ingredient names, percentages, price) is added in the edit, not generated.

## Step 6. Choose the model per shot, by cost

Credit prices change often. Read the current price shown in Higgsfield before each generation and keep a running total against the budget the brand agreed. `references/model-costs.md` has a snapshot of relative costs from November 2026 and what each model was good for.

The budget method:
- Stills on the cheapest image model that holds the character.
- Most clips on a low-cost model that accepts several references (sheet, still, pack). Allow two takes per clip.
- A higher-cost model only for clips with two characters talking, or where the cheap model failed twice.
- Draft long or expensive takes at low resolution first.

Example: a 35-second ad with 9 clips, two takes each on a model costing about 6 credits a clip, is about 110 credits for video. Stills and sheets add more if your image model is not free on your plan.

Higgsfield's Marketing Studio (avatar plus product plus a short prompt, 9:16, up to 15 seconds when we used it in November 2026) is fast for realistic AI UGC variants. It does not suit animated story ads.

## Step 7. Video prompt anatomy

```
LANGUAGE: all dialogue is in Hinglish (Hindi with English words) with a natural Indian accent. No other language.
[REFERENCES]
@villain - [one-line look]. @riya - [one-line look]. @pack - the real product; the label stays exactly as in the image.
[STYLE] (style block)
[SHOT] Start frame attached. @villain sits on Riya's knee and speaks to camera, mouth syncing to: "Shaving kar lo jitna, main wapas aa jaunga." Smug, slow, taps its chest with a tiny arm. Slow push-in.
[VOICE] VILLAIN: low gravelly male voice, smug and theatrical, slow delivery.
[SFX] low drone, soft squelch.
[AVOID] no text on screen, no extra characters, label unchanged, nobody else speaks.
```

- One spoken line per clip, written as `mouth syncing to: "..."`.
- 9:16 with sound on.
- Blended shots (advanced): use the next clip's start frame as this clip's end frame. Use hard cuts for your first ads.
- When words do not get the motion: add a wide establishing shot first, attach a rough staging sketch, or attach a phone video of the movement labelled "movement only, take nothing else from it".
- After each take, watch it and write exactly what is wrong. Rewrite that prompt and regenerate one clip.

## Step 8. Voice and lip-sync

1. **Simplest:** the model's own audio, with the voice described in words in every prompt.
2. **Voices drift between clips.** Lock one voice per character:
   - A voice-change tool (Higgsfield has one under Audio): run each finished clip through the same voice per character. It re-syncs the lips.
   - On models that accept a voice reference: cut about 30 seconds of one character's voice, export it as a video on a black screen, and attach it labelled "audio reference for X's lines only".
   - Do not use "extend" for a scene where a different character speaks next; it carries over the last speaker's voice.
3. **Voice first:** generate the voiceover first (use `...` for pauses and capitals for emphasis), then lip-sync the clips to it.
4. **Edit fix:** if lips lag, slide the audio 2-4 frames earlier.

## Step 9. Edit

1. Lay clips in storyboard order. Cut the slow first 0.5-1 second of each clip and every dead gap.
2. Build each scene from the best parts of several takes.
3. Captions inside Meta's safe zones, Hinglish in Roman script. A name card when each ingredient hero first appears.
4. Real sound effects on every action (whoosh, zap, scrub, pop) and a low licensed music bed ducked under the voice. See [`talking-head-ad-edit`](https://github.com/vishant-art/talking-head-ad-edit) for mixing levels.
5. Real pack overlay on any label shot.
6. End card: real pack shot, the offer, "Shop now", and a disclaimer if needed. 2-3 seconds.
7. Export 1080x1920. Upscale 720p clips.
8. Variants: 3-5 hooks on the same body.

## Step 10. QA checklist (before anyone sees it)

- [ ] Built on a named reference ad or structure.
- [ ] The villain speaks in the first 2 seconds, and the problem is clear with the sound off.
- [ ] Every claim and percentage matches the brand site. No cure or permanent claims.
- [ ] Storyboard approved before generation.
- [ ] Each character looks the same in every clip, checked against its sheet.
- [ ] Each character has the same voice in every clip. No wrong-language lines.
- [ ] The product label is real and readable at full size in every frame it appears. No invented text anywhere.
- [ ] No mixed styles; light and palette match across clips.
- [ ] Lip-sync on the beat; no frozen mouths or extra speakers.
- [ ] No melting hands or objects; the last frame of every clip checked.
- [ ] Captions and ingredient names spelled exactly.
- [ ] Music does not bury the voice; end card has the offer.
- [ ] Checked at phone size and full size. Credits used logged against the budget.

## Hinglish dialogue

See `references/hinglish-dialogue.md` for character voices, phrasing and what to avoid.

## Worked example

All brand details are made up. "Example Brand: Kesar Body Co." is not a real client.

Brief: a 2% salicylic acid body wash, ₹449. Site claims: "helps clear clogged pores on arms and legs", "for bumpy skin". Offer on site: 20% off this week. Reference: a long-running ingredient-hero ad from another skincare brand, 40 seconds, villain opens, three heroes, pack at 22 seconds.

Script (Hinglish, 32 seconds):
1. Villain on a leg: "Shaving kar lo jitna, main wapas aa jaunga."
2. Villain: "Loofah try kiya? Scrub bhi? Main pores ke andar hoon, upar se kuch nahi hota."
3. Hero 1 drops in: "Main 2% Salicylic Acid hoon. Pores ke andar jaake saaf karta hoon."
4. Hero 2: "Aur main Lactic Acid hoon, upar ki dead skin hata deta hoon, isliye skin smooth lagti hai."
5. Real pack, slow push-in, no dialogue.
6. Riya, relaxed: "Do hafte se use kar rahi hoon, aur farak dikh raha hai."
7. End card voice: "Link pe tap karo. Is hafte 20% off hai."

Storyboard: 9 clips of 4-6 seconds. Elements: `@pore-villain`, `@sa-hero`, `@la-hero`, `@riya`, `@bathroom`, `@pack`. Clip 5 is the real pack photo composited over the animated bathroom, not generated.

Budget (example numbers): 9 clips x 2 takes x about 6 credits = about 110 credits; one two-character clip on a higher-cost model, about 36 credits; total about 150 credits for video.

## What good output looks like

- A one-page brief with the claims list copied from the live site, and the reference ad named.
- The storyboard sheet, approved.
- Character sheets and a contact sheet of stills that tells the story with the sound off.
- A 30-45 second 9:16 file with a real, readable label in every product shot.
- A QA note with the checklist ticked and credits used against budget.
