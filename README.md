# cosmisk-skills

Claude Code skills for running Meta ads for D2C brands: daily optimisation rounds, safe Marketing API work, Shopify sales and stock checks, competitor ad research, ad concepts, video edits and copy checks.

They come from Smashed, our performance marketing agency, which runs Meta ads for D2C brands and makes the ads too. Each rule in these skills was learned on a live account, and most say why. Client names and real figures have been removed. Every number in an example is labelled as an example.

Published by [Cosmisk](https://cosmisk.com).

## The skills

| Skill | What it does | Own link |
|---|---|---|
| [meta-ad-round](skills/meta-ad-round) | A daily optimisation round. Judges each ad set on store sales divided by Meta spend over 3 and 7 days, scores the last round's changes first, and raises or cuts budgets only under set rules. Includes a trend reader script. | [github.com/vishant-art/meta-ad-round](https://github.com/vishant-art/meta-ad-round) |
| [meta-campaign-proposal-check](skills/meta-campaign-proposal-check) | Four questions to answer before launching any new campaign or ad set, plus pacing rules for sale weeks. | [github.com/vishant-art/meta-campaign-proposal-check](https://github.com/vishant-art/meta-campaign-proposal-check) |
| [meta-api-safe-ops](skills/meta-api-safe-ops) | How to read and change a Meta ad account through the API without mistakes: bulk report jobs, budget units, ROAS floor scaling, error codes, and a change script that does a dry run, checks the live value, applies and reads back. | [github.com/vishant-art/meta-api-safe-ops](https://github.com/vishant-art/meta-api-safe-ops) |
| [meta-ad-hygiene](skills/meta-ad-hygiene) | What to check on every ad before it goes live: Advantage+ AI creative features off, partnership ads, music, and what to do when many ads are rejected at once. Includes a checker script. | [github.com/vishant-art/meta-ad-hygiene](https://github.com/vishant-art/meta-ad-hygiene) |
| [shopify-sales-and-stock](skills/shopify-sales-and-stock) | Connect a Shopify store with the Shopify CLI, pull sales with ShopifyQL, compare sales with ad spend, and check stock for the exact product an ad links to. | [github.com/vishant-art/shopify-sales-and-stock](https://github.com/vishant-art/shopify-sales-and-stock) |
| [competitor-ad-research](skills/competitor-ad-research) | Research competitor ads in the Meta Ad Library: search all countries, rank by days live, download and watch the videos before quoting them, and record what each ad says and offers. | [github.com/vishant-art/competitor-ad-research](https://github.com/vishant-art/competitor-ad-research) |
| [creative-concept-brief](skills/creative-concept-brief) | Write ad concepts a crew can shoot: a watched reference ad, hooks in quotes, a timed shot table and an editing brief. Includes scripts that check every price, product and link against the live store. | [github.com/vishant-art/creative-concept-brief](https://github.com/vishant-art/creative-concept-brief) |
| [talking-head-ad-edit](skills/talking-head-ad-edit) | Turn a phone recording into a finished talking-head ad: find retakes, cut, caption, add a music bed under the voice and master the sound to -14 LUFS. Includes ffmpeg scripts. | [github.com/vishant-art/talking-head-ad-edit](https://github.com/vishant-art/talking-head-ad-edit) |
| [plain-english-copy-gate](skills/plain-english-copy-gate) | Check ad copy, decks and client messages for vague, AI-sounding writing before anyone sees them. Includes slopcheck, a script that scores a file and lists the lines to fix. | [github.com/vishant-art/plain-english-copy-gate](https://github.com/vishant-art/plain-english-copy-gate) |
| [ai-design-tells-gate](skills/ai-design-tells-gate) | Twenty signs that a page looks AI-made, with a score before and after, and a rule to check every screenshot at full size on desktop and mobile. | [github.com/vishant-art/ai-design-tells-gate](https://github.com/vishant-art/ai-design-tells-gate) |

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
