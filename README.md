# cosmisk-skills

Claude Code skills for running Meta ads for D2C brands and the agency work around them: ad rounds and API work, Shopify numbers and growth plans, research, creative planning, creators, ad production, client reporting, and habits for working with Claude Code.

They come from Smashed, our performance marketing agency, which runs Meta ads for D2C brands and makes the ads too. Each rule in these skills was learned on a live account, and most say why. Client names and real figures have been removed. Every number in an example is labelled as an example.

Published by [Cosmisk](https://cosmisk.com).

## The skills (51)

Every skill also has its own repo, so you can send or install just one.


### Meta ads: running and changing accounts

| Skill | What it does | Own link |
|---|---|---|
| [meta-ad-round](skills/meta-ad-round) | A daily optimisation round. Judges each ad set on store sales divided by Meta spend over 3 and 7 days, scores the last round's changes first, and raises or cuts budgets only under set rules. Includes a trend reader script. | [github.com/vishant-art/meta-ad-round](https://github.com/vishant-art/meta-ad-round) |
| [meta-campaign-proposal-check](skills/meta-campaign-proposal-check) | Four questions to answer before launching any new campaign or ad set, plus pacing rules for sale weeks. | [github.com/vishant-art/meta-campaign-proposal-check](https://github.com/vishant-art/meta-campaign-proposal-check) |
| [meta-api-safe-ops](skills/meta-api-safe-ops) | How to read and change a Meta ad account through the API without mistakes: bulk report jobs, budget units, ROAS floor scaling, error codes, and a change script that does a dry run, checks the live value, applies and reads back. | [github.com/vishant-art/meta-api-safe-ops](https://github.com/vishant-art/meta-api-safe-ops) |
| [meta-ad-hygiene](skills/meta-ad-hygiene) | What to check on every ad before it goes live: Advantage+ AI creative features off, partnership ads, music, and what to do when many ads are rejected at once. Includes a checker script. | [github.com/vishant-art/meta-ad-hygiene](https://github.com/vishant-art/meta-ad-hygiene) |
| [d2c-meta-account-audit](skills/d2c-meta-account-audit) | Audits a brand's Meta account and Shopify store. Each finding names the ad or product, gives the number and says what to do within 48 hours. | [github.com/vishant-art/d2c-meta-account-audit](https://github.com/vishant-art/d2c-meta-account-audit) |
| [local-lead-gen-meta-plan](skills/local-lead-gen-meta-plan) | Plans Meta ads for brands that sell in stores or by appointment: WhatsApp, booking, store-visit and lead-form campaigns, budget split, store overlap check and claim rules. | [github.com/vishant-art/local-lead-gen-meta-plan](https://github.com/vishant-art/local-lead-gen-meta-plan) |


### Store numbers, offers and growth plans

| Skill | What it does | Own link |
|---|---|---|
| [shopify-sales-and-stock](skills/shopify-sales-and-stock) | Connect a Shopify store with the Shopify CLI, pull sales with ShopifyQL, compare sales with ad spend, and check stock for the exact product an ad links to. | [github.com/vishant-art/shopify-sales-and-stock](https://github.com/vishant-art/shopify-sales-and-stock) |
| [offer-break-even-per-order](skills/offer-break-even-per-order) | Works out what each offer leaves per order after costs, and the sales-to-ad-spend ratio it needs to break even. | [github.com/vishant-art/offer-break-even-per-order](https://github.com/vishant-art/offer-break-even-per-order) |
| [revenue-target-growth-plan](skills/revenue-target-growth-plan) | Plans the monthly spend, stock, new ads and checks a brand needs to reach a revenue target, tested against break-even. | [github.com/vishant-art/revenue-target-growth-plan](https://github.com/vishant-art/revenue-target-growth-plan) |
| [d2c-launch-plan](skills/d2c-launch-plan) | A Meta launch plan for a small D2C budget: hero products, offers that protect margin, test and scale campaigns, budget maths, launch week. | [github.com/vishant-art/d2c-launch-plan](https://github.com/vishant-art/d2c-launch-plan) |
| [d2c-site-cro-plan](skills/d2c-site-cro-plan) | Writes a phone-first, page-by-page website change list with trust fixes, competitor comparisons, tracking and a priority order. | [github.com/vishant-art/d2c-site-cro-plan](https://github.com/vishant-art/d2c-site-cro-plan) |
| [amazon-beauty-playbook](skills/amazon-beauty-playbook) | Grows a beauty brand on Amazon India: listing fixes, reviews, ads set from unit costs, weekly routine. | [github.com/vishant-art/amazon-beauty-playbook](https://github.com/vishant-art/amazon-beauty-playbook) |


### Research

| Skill | What it does | Own link |
|---|---|---|
| [competitor-ad-research](skills/competitor-ad-research) | Research competitor ads in the Meta Ad Library: search all countries, rank by days live, download and watch the videos before quoting them, and record what each ad says and offers. | [github.com/vishant-art/competitor-ad-research](https://github.com/vishant-art/competitor-ad-research) |
| [reference-deck](skills/reference-deck) | Turns long-running competitor ads from several countries, each watched, into a shot-by-shot PDF brief for a shoot crew. | [github.com/vishant-art/reference-deck](https://github.com/vishant-art/reference-deck) |
| [ad-format-library](skills/ad-format-library) | A list of about 150 ad formats, and a method to find the ones a brand has never tried and source one watched reference for each. | [github.com/vishant-art/ad-format-library](https://github.com/vishant-art/ad-format-library) |
| [agency-positioning-research](skills/agency-positioning-research) | Researches peer sites, ads, landing pages and claims before you rewrite a service business's homepage and offer. | [github.com/vishant-art/agency-positioning-research](https://github.com/vishant-art/agency-positioning-research) |
| [buyer-voice-mining](skills/buyer-voice-mining) | Collects buyer quotes word for word and counts them by quote and by person. | [github.com/vishant-art/buyer-voice-mining](https://github.com/vishant-art/buyer-voice-mining) |
| [evidence-labelled-research-memo](skills/evidence-labelled-research-memo) | A research memo with every claim labelled, estimates as ranges, the gaps listed and a ranked decision at the end. | [github.com/vishant-art/evidence-labelled-research-memo](https://github.com/vishant-art/evidence-labelled-research-memo) |


### Creative planning

| Skill | What it does | Own link |
|---|---|---|
| [creative-concept-brief](skills/creative-concept-brief) | Write ad concepts a crew can shoot: a watched reference ad, hooks in quotes, a timed shot table and an editing brief. Includes scripts that check every price, product and link against the live store. | [github.com/vishant-art/creative-concept-brief](https://github.com/vishant-art/creative-concept-brief) |
| [creative-test-plan](skills/creative-test-plan) | Plans a first round of about 10 video ad tests, from the main buyer problem to the shot list and launch, then says what weak results mean. | [github.com/vishant-art/creative-test-plan](https://github.com/vishant-art/creative-test-plan) |
| [content-production-plan](skills/content-production-plan) | Turns a few creator shoots into many finished ads with shoot kits, a one-row-per-ad build list, a dated schedule and cost per ad. | [github.com/vishant-art/content-production-plan](https://github.com/vishant-art/content-production-plan) |
| [hook-options-board](skills/hook-options-board) | A one-page board of 3 or 4 options for a hook, name reveal, end card or caption style, each shown as real frames at the real voice-over timings, with a stated pick. | [github.com/vishant-art/hook-options-board](https://github.com/vishant-art/hook-options-board) |
| [ad-storyboard-page](skills/ad-storyboard-page) | A storyboard an editor builds from: real 9:16 frames tagged footage, graphic or 3D, a frame-accurate beat sheet, a timeline strip and a build plan. | [github.com/vishant-art/ad-storyboard-page](https://github.com/vishant-art/ad-storyboard-page) |
| [india-d2c-creative](skills/india-d2c-creative) | Writes ad scripts and prompts for Indian D2C brands: festivals, trust signals, rupee prices, scripts that sound spoken. | [github.com/vishant-art/india-d2c-creative](https://github.com/vishant-art/india-d2c-creative) |


### Creators and UGC

| Skill | What it does | Own link |
|---|---|---|
| [creator-program-builder](skills/creator-program-builder) | Sets up paid creators, affiliates and ambassadors with commission checked against margin and a weekly winners loop. | [github.com/vishant-art/creator-program-builder](https://github.com/vishant-art/creator-program-builder) |
| [ugc-creator-shortlist](skills/ugc-creator-shortlist) | Build a list of creators with 5k-50k followers who speak on camera, with exact links and city sources, plus a script that checks the list. | [github.com/vishant-art/ugc-creator-shortlist](https://github.com/vishant-art/ugc-creator-shortlist) |
| [creator-capture-kit](skills/creator-capture-kit) | A shoot brief for a creator: looks, 6 hooks, standalone lines, the unbroken demo, a shot list and file naming, so the footage cuts into many ads. | [github.com/vishant-art/creator-capture-kit](https://github.com/vishant-art/creator-capture-kit) |
| [ugc-footage-sorter](skills/ugc-footage-sorter) | Sort raw shoot clips into folders by script or product using transcripts, with a hand-checked plan before any file moves. | [github.com/vishant-art/ugc-footage-sorter](https://github.com/vishant-art/ugc-footage-sorter) |


### Making the ads

| Skill | What it does | Own link |
|---|---|---|
| [static-ad-studio](skills/static-ad-studio) | Static image ads from real photos, laid out in HTML and checked at full size against one mirrored reference ad, with no paid image credits. | [github.com/vishant-art/static-ad-studio](https://github.com/vishant-art/static-ad-studio) |
| [talking-head-ad-edit](skills/talking-head-ad-edit) | Turn a phone recording into a finished talking-head ad: find retakes, cut, caption, add a music bed under the voice and master the sound to -14 LUFS. Includes ffmpeg scripts. | [github.com/vishant-art/talking-head-ad-edit](https://github.com/vishant-art/talking-head-ad-edit) |
| [reel-from-reference](skills/reel-from-reference) | Measures a reference reel frame by frame, then builds a new reel on your topic in the same edit style. | [github.com/vishant-art/reel-from-reference](https://github.com/vishant-art/reel-from-reference) |
| [editing-style-guide](skills/editing-style-guide) | Measures an old ad against a reference, ranks the gaps, and writes the brand's editing rules as numbers, with build steps and a QC checklist. | [github.com/vishant-art/editing-style-guide](https://github.com/vishant-art/editing-style-guide) |
| [live-page-screen-recording](skills/live-page-screen-recording) | Records a web page frame by frame for ads, with smooth scrolling and a countdown that shows real time. | [github.com/vishant-art/live-page-screen-recording](https://github.com/vishant-art/live-page-screen-recording) |
| [ai-story-ad-studio](skills/ai-story-ad-studio) | Makes an AI-animated story ad in Higgsfield that keeps the real product label. Needs a paid Higgsfield account. | [github.com/vishant-art/ai-story-ad-studio](https://github.com/vishant-art/ai-story-ad-studio) |


### Writing and design checks

| Skill | What it does | Own link |
|---|---|---|
| [plain-english-copy-gate](skills/plain-english-copy-gate) | Check ad copy, decks and client messages for vague, AI-sounding writing before anyone sees them. Includes slopcheck, a script that scores a file and lists the lines to fix. | [github.com/vishant-art/plain-english-copy-gate](https://github.com/vishant-art/plain-english-copy-gate) |
| [ai-design-tells-gate](skills/ai-design-tells-gate) | Twenty signs that a page looks AI-made, with a score before and after, and a rule to check every screenshot at full size on desktop and mobile. | [github.com/vishant-art/ai-design-tells-gate](https://github.com/vishant-art/ai-design-tells-gate) |
| [ui-change-pipeline](skills/ui-change-pipeline) | The order of steps for any UI change, from planning the user's questions to the owner's sign-off. Includes a Claude Code hook and a git pre-commit gate that enforce it. | [github.com/vishant-art/ui-change-pipeline](https://github.com/vishant-art/ui-change-pipeline) |
| [fresh-account-release-gate](skills/fresh-account-release-gate) | Before a release, take a new account through every screen of the exact build, show a contact sheet, then deploy safely and say what changes for whom. | [github.com/vishant-art/fresh-account-release-gate](https://github.com/vishant-art/fresh-account-release-gate) |


### Clients and agency operations

| Skill | What it does | Own link |
|---|---|---|
| [client-whatsapp-drafts](skills/client-whatsapp-drafts) | Checks every fact first, then drafts a client WhatsApp reply that answers the question asked, ready to paste. | [github.com/vishant-art/client-whatsapp-drafts](https://github.com/vishant-art/client-whatsapp-drafts) |
| [spoken-client-report](skills/spoken-client-report) | Builds an audit or monthly deck that is read aloud on a call, with five tests every finding must pass and a text check. | [github.com/vishant-art/spoken-client-report](https://github.com/vishant-art/spoken-client-report) |
| [client-state-file](skills/client-state-file) | Keeps one short state file per client that is read first and rewritten last in every session, with a checker. | [github.com/vishant-art/client-state-file](https://github.com/vishant-art/client-state-file) |
| [client-onboarding-roadmap](skills/client-onboarding-roadmap) | Builds a 6-month client roadmap and sets up call notes and a short client profile on signing day. | [github.com/vishant-art/client-onboarding-roadmap](https://github.com/vishant-art/client-onboarding-roadmap) |
| [agency-hiring-sop](skills/agency-hiring-sop) | Runs a hire from post to offer in about 3 weeks with score bars, a paid task, message templates and a tracker checker. | [github.com/vishant-art/agency-hiring-sop](https://github.com/vishant-art/agency-hiring-sop) |
| [delegated-decision-protocol](skills/delegated-decision-protocol) | Which calls the agent makes alone and which go to the owner, recorded per client with a stop limit, plus a report format for changes made. | [github.com/vishant-art/delegated-decision-protocol](https://github.com/vishant-art/delegated-decision-protocol) |


### Working well with Claude Code

| Skill | What it does | Own link |
|---|---|---|
| [verify-before-claim](skills/verify-before-claim) | Before saying anything is done, link each claim to proof from this session and mark the rest "not checked". | [github.com/vishant-art/verify-before-claim](https://github.com/vishant-art/verify-before-claim) |
| [knowledge-base-discipline](skills/knowledge-base-discipline) | Keep a markdown wiki and short memory index that sessions can use: a task-to-page table, how-to pages, short state files, findings saved as they appear. | [github.com/vishant-art/knowledge-base-discipline](https://github.com/vishant-art/knowledge-base-discipline) |
| [token-efficient-agent-work](skills/token-efficient-agent-work) | Cut token use with scripts that print pass/fail, cropped screenshots, bulk API jobs, fewer agents and fresh chats. | [github.com/vishant-art/token-efficient-agent-work](https://github.com/vishant-art/token-efficient-agent-work) |
| [client-data-leak-scan](skills/client-data-leak-scan) | Scan files, diffs and commit messages for client names, ids, tokens, emails, phone numbers and home paths before a push. Includes a script that fails when it finds any. | [github.com/vishant-art/client-data-leak-scan](https://github.com/vishant-art/client-data-leak-scan) |
| [vetted-skill-install](skills/vetted-skill-install) | Install someone else's skill safely: quarantine it, scan and read every script, refuse curl-to-shell installers, swap paid APIs for local tools, record what it is for. Includes a scanner script. | [github.com/vishant-art/vetted-skill-install](https://github.com/vishant-art/vetted-skill-install) |
| [council](skills/council) | Five advisors give short views on a decision question, then one verdict and one next step. | [github.com/vishant-art/council](https://github.com/vishant-art/council) |
| [handoff](skills/handoff) | Saves a long session for a fresh chat: a paste-in prompt, an overwritten state file and a RESUME FROM HERE marker. | [github.com/vishant-art/handoff](https://github.com/vishant-art/handoff) |

## Install

Each skill has its own repo, so you can install just the one you want:

```bash
git clone https://github.com/vishant-art/meta-ad-round ~/.claude/skills/meta-ad-round
```

Or take all of them:

```bash
git clone https://github.com/vishant-art/cosmisk-skills.git
cp -r cosmisk-skills/skills/* ~/.claude/skills/
```

Claude Code loads new skills the next time a session starts. Scripts need Node 18+ or Python 3.9+, and the video scripts need ffmpeg.

## Credentials

No script stores a token. Meta scripts read `META_ACCESS_TOKEN` from the environment. Shopify scripts use the login of the Shopify CLI. Scripts that change an ad account run as a dry run unless you pass the flag that applies changes.

## Use with care

These skills tell Claude how to change budgets and ads on real accounts. Read the rules in each skill before you let it apply anything, start with dry runs, and check every change it reports. Results depend on your account, products and market. Nothing here promises a result.

## Licence

MIT. See [LICENSE](LICENSE). Credits for any third-party material are in [CREDITS.md](CREDITS.md).
