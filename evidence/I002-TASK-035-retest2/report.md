# TASK-035 re-test 2 (T-065) / SPIKE-011 report: real Claude step 2 and step 1 time and cost, with the T-064 layout instructions

## How time and cost were measured

- Model: `claude-sonnet-5-5` (Claude Sonnet 5.5, komy's choice). The release's own request builder, instructions, slot list and
  check were used unchanged (kenya-poultry main b991c23, the T-064 layout fix); the real path was switched on in memory
  only by the run script (no repository change). Library retries off, 90-second budget, at most 4 at once (the release's own rules).
- Time: from the moment the release's `ask` was called to the moment it returned or failed (send to settled reply), per request.
- Word-pieces: read and written, from the reply's own usage. A late reply after a missed budget is read for its usage too.
- Cost: read x USD 2 per million + written x USD 10 per million (design prices, SRC-038). KES shown at 130 per USD (the design's rate; komy's own replaces it).
- Step 1 within-limit means 60 seconds; step 2 means 90 seconds. `cut_short` means the reply stopped at the release's `max_tokens`.
- Reply caps used: the release's `REPLY_CAPS` read from its `apps/planner/client.py` at report time: step 1 2500, step 2 5000 word-pieces written. Each request's `max_tokens` is recorded from the request the release built (`requests.jsonl`), not assumed.
- The release's `ask` never retries (its own docstring); this script adds no retry, so ADR-006's optional one retry for a short failure is not exercised.
- Per-request data: `requests.jsonl` (numbers, classes, marker and slot names only; no key, no text of any reply).
- Sub-reason: for a reply the check refused for its layout, the check's own words (`text before the first marker`, `section name`, `sections`, `empty section`, `not text`, `slot name`, `braces`, `slot not supplied`); for a content refusal, the listed reasons.

## Step 2 (AC1)

- Planned 100, recorded 100; accounted for: finished (shown) 5, refused by the check 95, no reply 0; sum 100.
- Reply settled within 90 seconds (any outcome, a reply arrived): 100 of 100.
- Finished within 90 seconds (reply arrived in time and passed the check): 5 of 100.
- **At least 95 of 100 finished within 90 seconds? NO** (by the strict reading, shown and in time; by the loose reading, a reply in time: YES).
- `max_tokens` the release sent: 5000 (release's cap for this step: 5000); replies cut short at it: 0 of 100.
- Time of requests that got a reply (seconds): fastest 16.326, median 23.727, 95th percentile 33.065, slowest 47.733.
- Highest cost of one request: USD 0.047398 (KES 6.16) beside the design's estimated most-cost USD 0.07. Typical (mean): USD 0.028534; total USD 2.8534.
- Not finished, by outcome and class: refused_by_check / content:listed_word_or_phrase: 29; refused_by_check / content:number: 60; refused_by_check / content:ordinal: 6.
- Count per outcome, class and sub-reason (all replies): refused_by_check / content:listed_word_or_phrase / dose: 2; refused_by_check / content:listed_word_or_phrase / dose,structural,profit_promise: 1; refused_by_check / content:listed_word_or_phrase / payback_claim: 1; refused_by_check / content:listed_word_or_phrase / profit_promise: 25; refused_by_check / content:number / budget_covers: 2; refused_by_check / content:number / dose: 2; refused_by_check / content:number / dose,profit_promise: 1; refused_by_check / content:number / number: 13; refused_by_check / content:number / profit_promise: 41; refused_by_check / content:number / structural,profit_promise: 1; refused_by_check / content:ordinal / ordinal,number: 1; refused_by_check / content:ordinal / ordinal,number,profit_promise: 2; refused_by_check / content:ordinal / profit_promise: 3; shown / ok / none: 5.

| fixture | lang | n | shown | refused | no reply | median s | slowest s | highest USD |
|---|---|---|---|---|---|---|---|---|
| broilers-only | en | 9 | 1 | 8 | 0 | 19.99 | 23.31 | 0.027460 |
| broilers-only | sw | 9 | 0 | 9 | 0 | 26.704 | 31.512 | 0.036182 |
| far-too-small | en | 8 | 1 | 7 | 0 | 22.629 | 26.089 | 0.031142 |
| far-too-small | sw | 8 | 0 | 8 | 0 | 28.08 | 37.581 | 0.045564 |
| kienyeji-only | en | 8 | 0 | 8 | 0 | 23.439 | 27.665 | 0.027486 |
| kienyeji-only | sw | 8 | 0 | 8 | 0 | 26.948 | 31.526 | 0.036418 |
| large-flock | en | 8 | 0 | 8 | 0 | 19.765 | 21.356 | 0.024326 |
| large-flock | sw | 8 | 0 | 8 | 0 | 25.948 | 30.434 | 0.037078 |
| layers-only | en | 9 | 3 | 6 | 0 | 17.859 | 19.348 | 0.024630 |
| layers-only | sw | 9 | 0 | 9 | 0 | 27.352 | 32.086 | 0.036892 |
| mix | en | 8 | 0 | 8 | 0 | 25.966 | 30.229 | 0.033946 |
| mix | sw | 8 | 0 | 8 | 0 | 33.623 | 47.733 | 0.047398 |

## Step 1 (AC2)

- Planned 60, recorded 60; accounted for: finished (shown) 5, refused by the check 55, no reply 0; sum 60.
- Reply settled within 60 seconds (any outcome, a reply arrived): 60 of 60.
- Finished within 60 seconds (reply arrived in time and passed the check): 5 of 60.
- Share within 60 seconds: 5 of 60 finished (8.3 percent); 60 of 60 with any reply in time.
- `max_tokens` the release sent: 2500 (release's cap for this step: 2500); replies cut short at it: 0 of 60.
- Time of requests that got a reply (seconds): fastest 7.388, median 12.276, 95th percentile 17.917, slowest 20.255.
- Highest cost of one request: USD 0.021386 (KES 2.78) beside the design's estimated most-cost USD 0.037. Typical (mean): USD 0.014265; total USD 0.8559.
- Not finished, by outcome and class: refused_by_check / content:listed_word_or_phrase: 29; refused_by_check / content:number: 15; refused_by_check / content:ordinal: 11.
- Count per outcome, class and sub-reason (all replies): refused_by_check / content:listed_word_or_phrase / every_month: 1; refused_by_check / content:listed_word_or_phrase / every_month,warmth_method: 1; refused_by_check / content:listed_word_or_phrase / siting_distance: 14; refused_by_check / content:listed_word_or_phrase / siting_distance,warmth_method: 5; refused_by_check / content:listed_word_or_phrase / structural: 1; refused_by_check / content:listed_word_or_phrase / structural,siting_distance,warmth_method: 1; refused_by_check / content:listed_word_or_phrase / warmth_method: 6; refused_by_check / content:number / number: 4; refused_by_check / content:number / number,siting_distance: 6; refused_by_check / content:number / number,siting_distance,warmth_method: 2; refused_by_check / content:number / number,warmth_method: 1; refused_by_check / content:number / siting_distance: 1; refused_by_check / content:number / siting_distance,warmth_method: 1; refused_by_check / content:ordinal / number,siting_distance: 1; refused_by_check / content:ordinal / number,warmth_method: 1; refused_by_check / content:ordinal / ordinal,number,siting_distance: 1; refused_by_check / content:ordinal / ordinal,structural,warmth_method: 1; refused_by_check / content:ordinal / ordinal,warmth_method: 1; refused_by_check / content:ordinal / siting_distance: 4; refused_by_check / content:ordinal / siting_distance,warmth_method: 1; refused_by_check / content:ordinal / warmth_method: 1; shown / ok / none: 5.

| fixture | lang | n | shown | refused | no reply | median s | slowest s | highest USD |
|---|---|---|---|---|---|---|---|---|
| broilers-only | en | 5 | 1 | 4 | 0 | 9.121 | 11.563 | 0.012774 |
| broilers-only | sw | 5 | 1 | 4 | 0 | 11.025 | 15.577 | 0.021386 |
| far-too-small | en | 5 | 0 | 5 | 0 | 12.931 | 17.106 | 0.020126 |
| far-too-small | sw | 5 | 0 | 5 | 0 | 15.807 | 18.626 | 0.017208 |
| kienyeji-only | en | 5 | 0 | 5 | 0 | 10.398 | 11.342 | 0.013340 |
| kienyeji-only | sw | 5 | 0 | 5 | 0 | 14.055 | 17.632 | 0.020532 |
| large-flock | en | 5 | 0 | 5 | 0 | 9.879 | 11.067 | 0.011660 |
| large-flock | sw | 5 | 0 | 5 | 0 | 15.179 | 17.917 | 0.018332 |
| layers-only | en | 5 | 1 | 4 | 0 | 10.746 | 11.632 | 0.012784 |
| layers-only | sw | 5 | 1 | 4 | 0 | 14.67 | 18.993 | 0.020726 |
| mix | en | 5 | 1 | 4 | 0 | 11.784 | 13.483 | 0.015160 |
| mix | sw | 5 | 0 | 5 | 0 | 16.142 | 20.255 | 0.021382 |

## T-064 watch points (counts over the replies that arrived; names and numbers only, no reply text)

### Step 2: 100 replies arrived of 100 recorded

- Layout: section set equals the layout the chosen bird types need in 100 of 100; same order in 100; text before the first marker in 0; extra section names in 0; missing sections in 0; repeated markers in 0.
- Slot names used (total uses): asked 109, birds 192, budget 104, land_length 152, land_width 152. Replies using a name outside the five: 0 (`asked_total`: 0, `birds_total`: 0).
- Distinct slots per reply (distinct slots: replies): 3: 3, 4: 49, 5: 48.

**Watch point 1: `{budget}` in step 2.** Replies using `{budget}`: 50 of 100; by section: comparison 30, money_meaning 50, roadmap_broilers 13, roadmap_kienyeji 5, roadmap_layers 6. Replies refused for a number outside a slot (the check's reason `number`; the kit cannot tell whether it was a money figure): 63. Verdict: observed.

**Watch point 2: roadmap names.** Replies with a roadmap section for a type the request did not choose: 0; leaving out a chosen one: 0; all three written when fewer were chosen: 0. Verdict: not observed.

**Watch point 3: "exactly one of" the five slots.** Replies with a slot name outside the five: 0; replies with `unlisted_slot` as the check's reason: 0. The kit cannot tell whether a slot stands where no number belongs (it reads names, not meaning); that part is not observable here. Verdict (names): not observed.

**Slot-name wall (`asked`/`birds` against `asked_total`/`birds_total`).** Replies written with `asked_total` or `birds_total`: 0. Verdict: not hit.

### Step 1: 60 replies arrived of 60 recorded

- Layout: section set equals the layout the chosen bird types need in 60 of 60; same order in 60; text before the first marker in 0; extra section names in 0; missing sections in 0; repeated markers in 0.
- Slot names used (total uses): asked 69, birds 106, budget 70, land_length 60, land_width 60. Replies using a name outside the five: 0 (`asked_total`: 0, `birds_total`: 0).
- Distinct slots per reply (distinct slots: replies): 5: 60.

## Spend

- Total of the recorded requests: USD 3.7093 (KES 482); probe requests (not counted above): 1.

## Not part of this file

The 95-of-100 answer and the other findings are the tester's and lead's to record; komy's key creation, deletion and
the string search result are in `key-record.md`. This task changes no money setting.
