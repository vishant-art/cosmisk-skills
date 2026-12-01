# Account structure, naming and UTM for a launch

The aim: anyone can open Ads Manager and, in ten seconds, see what is being tested and what is winning, even after 100+ ads.

## Two permanent campaigns

| Campaign | Job | What lives there |
|---|---|---|
| TEST | Intake. Every new ad starts here. | All new and unproven ads |
| SCALE | Winners only. Gets most of the budget once it has ads. | Ads that beat the graduation bar in TEST |

The rule: a new ad always starts in TEST. When it beats the bar, duplicate it into SCALE. Losers are paused in TEST (paused, never deleted, so the name history stays searchable).

Graduation bar (set it from your own launch maths): cost per order at or under target over a fair sample. Example: at or under target after enough spend for 8+ orders, judged on the 7-day trend, with store sales agreeing.

A duplicated ad starts learning again and can perform differently from the original. Judge it fresh in SCALE.

## Names

Meta lets you filter and search by name, so the metadata goes into the name. Use one prefix for the brand or product line (`BR` below).

Campaign: `BR_<STAGE>_<Objective>_<Temperature>`
- `BR_TEST_Sales_Cold`, `BR_SCALE_Sales_Cold`, later `BR_SCALE_Sales_Warm`

Ad set: `BR_<Audience>_<OptimisationEvent>`
- `BR_Broad_Purchase`, `BR_LAL-Buyers_Purchase`
- Start with Broad only. Add audience ad sets only when there is a reason and enough orders to judge them.

Ad: `BR_<Format>_<Angle>_<Concept>_<AssetID>[_vNN]`
- Example: `BR_VID_PROOF_SevenDayResult_A12_v02`

| Slot | Values | Use |
|---|---|---|
| Format | `STA` static, `VID` video, `UGC` creator, `CAR` carousel | filter by creative type |
| Angle | `PROB` problem, `EMO` emotional, `COMP` comparison, `PROOF` results or ingredient, `TESTI` testimonial, `OFFER` price or deal, `GIFT` gifting | filter by message |
| Concept | short slug, no spaces | human-readable name |
| AssetID | the file or artboard id | trace back to the exact creative file |
| Version | `_v02`, `_v03` | new cut or new first line of the same concept |

One convention for the life of the account. Searching `PROOF` shows every results ad; searching `UGC` shows every creator ad.

## One UTM string for every ad

Put this in the ad's URL parameters field (`url_tags`):

```
utm_source={{site_source_name}}&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}
```

Because the names are structured, the store's UTM report can be sorted by stage, audience, format and angle, and it uses the same names as Ads Manager.

## Weekly routine

1. Launch: new ads go into TEST, named by the rules above.
2. Graduate: any TEST ad past the bar is duplicated into SCALE.
3. Cull: TEST ads clearly below the bar after fair spend are paused.
4. Read: filter by Angle to see which message wins and by Format to see which type wins. That decides the next batch.
