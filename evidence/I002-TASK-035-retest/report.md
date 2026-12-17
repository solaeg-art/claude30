# TASK-035 re-test (T-062) / SPIKE-011 report: real Claude step 2 and step 1 time and cost

## How time and cost were measured

- Model: `claude-sonnet-5-5` (Claude Sonnet 5.5, komy's choice). The release's own request builder, instructions, slot list and
  check were used unchanged (kenya-poultry main 3fe19b6); the real path was switched on in memory
  only by the run script (no repository change). Library retries off, 90-second budget, at most 4 at once (the release's own rules).
- Time: from the moment the release's `ask` was called to the moment it returned or failed (send to settled reply), per request.
- Word-pieces: read and written, from the reply's own usage. A late reply after a missed budget is read for its usage too.
- Cost: read x USD 2 per million + written x USD 10 per million (design prices, SRC-038). KES shown at 130 per USD (the design's rate; komy's own replaces it).
- Step 1 within-limit means 60 seconds; step 2 means 90 seconds. `cut_short` means the reply stopped at the release's `max_tokens`.
- Reply caps used: the release's `REPLY_CAPS` read from its `apps/planner/client.py` at report time: step 1 2500, step 2 5000 word-pieces written. Each request's `max_tokens` is recorded from the request the release built (`requests.jsonl`), not assumed.
- The release's `ask` never retries (its own docstring); this script adds no retry, so ADR-006's optional one retry for a short failure is not exercised.
- Per-request data: `requests.jsonl` (numbers and classes only; no key, no text of any reply).

## Step 2 (AC1)

- Planned 100, recorded 100; accounted for: finished (shown) 0, refused by the check 100, no reply 0; sum 100.
- Reply settled within 90 seconds (any outcome, a reply arrived): 100 of 100.
- Finished within 90 seconds (reply arrived in time and passed the check): 0 of 100.
- **At least 95 of 100 finished within 90 seconds? NO** (by the strict reading, shown and in time; by the loose reading, a reply in time: YES).
- `max_tokens` the release sent: 5000 (release's cap for this step: 5000); replies cut short at it: 0 of 100.
- Time of requests that got a reply (seconds): fastest 16.177, median 24.284, 95th percentile 34.337, slowest 38.15.
- Highest cost of one request: USD 0.045126 (KES 5.87) beside the design's estimated most-cost USD 0.07. Typical (mean): USD 0.028572; total USD 2.8572.
- Not finished, by outcome and class: refused_by_check / layout:layout: 100.

| fixture | lang | n | shown | refused | no reply | median s | slowest s | highest USD |
|---|---|---|---|---|---|---|---|---|
| broilers-only | en | 9 | 0 | 9 | 0 | 18.797 | 21.516 | 0.023572 |
| broilers-only | sw | 9 | 0 | 9 | 0 | 26.903 | 36.086 | 0.041384 |
| far-too-small | en | 8 | 0 | 8 | 0 | 23.633 | 28.093 | 0.031784 |
| far-too-small | sw | 8 | 0 | 8 | 0 | 31.116 | 38.15 | 0.045126 |
| kienyeji-only | en | 8 | 0 | 8 | 0 | 21.819 | 23.64 | 0.026768 |
| kienyeji-only | sw | 8 | 0 | 8 | 0 | 25.843 | 29.476 | 0.031970 |
| large-flock | en | 8 | 0 | 8 | 0 | 20.493 | 25.744 | 0.030188 |
| large-flock | sw | 8 | 0 | 8 | 0 | 31.75 | 32.549 | 0.035630 |
| layers-only | en | 9 | 0 | 9 | 0 | 18.533 | 22.588 | 0.025692 |
| layers-only | sw | 9 | 0 | 9 | 0 | 26.046 | 28.801 | 0.035044 |
| mix | en | 8 | 0 | 8 | 0 | 23.603 | 26.941 | 0.032298 |
| mix | sw | 8 | 0 | 8 | 0 | 34.111 | 37.142 | 0.044540 |

## Step 1 (AC2)

- Planned 60, recorded 60; accounted for: finished (shown) 0, refused by the check 60, no reply 0; sum 60.
- Reply settled within 60 seconds (any outcome, a reply arrived): 60 of 60.
- Finished within 60 seconds (reply arrived in time and passed the check): 0 of 60.
- Share within 60 seconds: 0 of 60 finished (0.0 percent); 60 of 60 with any reply in time.
- `max_tokens` the release sent: 2500 (release's cap for this step: 2500); replies cut short at it: 3 of 60.
- Time of requests that got a reply (seconds): fastest 10.438, median 16.45, 95th percentile 22.567, slowest 24.517.
- Highest cost of one request: USD 0.025850 (KES 3.36) beside the design's estimated most-cost USD 0.037. Typical (mean): USD 0.019006; total USD 1.1404.
- Not finished, by outcome and class: refused_by_check / layout:layout: 60.

| fixture | lang | n | shown | refused | no reply | median s | slowest s | highest USD |
|---|---|---|---|---|---|---|---|---|
| broilers-only | en | 5 | 0 | 5 | 0 | 15.189 | 16.478 | 0.018012 |
| broilers-only | sw | 5 | 0 | 5 | 0 | 17.173 | 17.655 | 0.019844 |
| far-too-small | en | 5 | 0 | 5 | 0 | 14.637 | 17.365 | 0.020214 |
| far-too-small | sw | 5 | 0 | 5 | 0 | 19.73 | 22.567 | 0.025576 |
| kienyeji-only | en | 5 | 0 | 5 | 0 | 14.025 | 15.454 | 0.017108 |
| kienyeji-only | sw | 5 | 0 | 5 | 0 | 16.597 | 22.177 | 0.024580 |
| large-flock | en | 5 | 0 | 5 | 0 | 12.769 | 17.29 | 0.019608 |
| large-flock | sw | 5 | 0 | 5 | 0 | 19.937 | 22.462 | 0.024480 |
| layers-only | en | 5 | 0 | 5 | 0 | 14.927 | 17.342 | 0.018752 |
| layers-only | sw | 5 | 0 | 5 | 0 | 22.23 | 24.517 | 0.025704 |
| mix | en | 5 | 0 | 5 | 0 | 16.285 | 16.872 | 0.020478 |
| mix | sw | 5 | 0 | 5 | 0 | 20.238 | 23.467 | 0.025850 |

## Spend

- Total of the recorded requests: USD 3.9976 (KES 520); probe requests (not counted above): 1.

## Not part of this file

The 95-of-100 answer and the other findings are the tester's and lead's to record; komy's key creation, deletion and
the string search result are in `key-record.md`. This task changes no money setting.
