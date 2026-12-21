# TASK-035 / SPIKE-011 report: real Claude step 2 and step 1 time and cost

## How time and cost were measured

- Model: `claude-sonnet-5-5` (Claude Sonnet 5.5, komy's choice). The release's own request builder, instructions, slot list and
  check were used unchanged (kenya-poultry main e08a873); the real path was switched on in memory
  only by the run script (no repository change). Library retries off, 90-second budget, at most 4 at once (the release's own rules).
- Time: from the moment the release's `ask` was called to the moment it returned or failed (send to settled reply), per request.
- Word-pieces: read and written, from the reply's own usage. A late reply after a missed budget is read for its usage too.
- Cost: read x USD 2 per million + written x USD 10 per million (design prices, SRC-038). KES shown at 130 per USD (the design's rate; komy's own replaces it).
- Step 1 within-limit means 60 seconds; step 2 means 90 seconds. `cut_short` means the reply stopped at the release's `max_tokens` (1024).
- The release's `ask` never retries (its own docstring); this script adds no retry, so ADR-006's optional one retry for a short failure is not exercised.
- Per-request data: `requests.jsonl` (numbers and classes only; no key, no text of any reply).

## Step 2 (AC1)

- Planned 100, recorded 100; accounted for: finished (shown) 0, refused by the check 0, no reply 100; sum 100.
- Reply settled within 90 seconds (any outcome, a reply arrived): 0 of 100.
- Finished within 90 seconds (reply arrived in time and passed the check): 0 of 100.
- **At least 95 of 100 finished within 90 seconds? NO** (by the strict reading, shown and in time; by the loose reading, a reply in time: NO).
- Replies cut short at max_tokens: 100 of 100.
- Highest cost of one request: USD 0.011400 (KES 1.48) beside the design's estimated most-cost USD 0.07. Typical (mean): USD 0.011280; total USD 1.1280.
- Not finished, by outcome and class: no_reply / no_answer: 100.

| fixture | lang | n | shown | refused | no reply | median s | slowest s | highest USD |
|---|---|---|---|---|---|---|---|---|
| broilers-only | en | 9 | 0 | 0 | 9 | - | - | 0.011222 |
| broilers-only | sw | 9 | 0 | 0 | 9 | - | - | 0.011224 |
| far-too-small | en | 8 | 0 | 0 | 8 | - | - | 0.011284 |
| far-too-small | sw | 8 | 0 | 0 | 8 | - | - | 0.011286 |
| kienyeji-only | en | 8 | 0 | 0 | 8 | - | - | 0.011268 |
| kienyeji-only | sw | 8 | 0 | 0 | 8 | - | - | 0.011270 |
| large-flock | en | 8 | 0 | 0 | 8 | - | - | 0.011258 |
| large-flock | sw | 8 | 0 | 0 | 8 | - | - | 0.011260 |
| layers-only | en | 9 | 0 | 0 | 9 | - | - | 0.011252 |
| layers-only | sw | 9 | 0 | 0 | 9 | - | - | 0.011254 |
| mix | en | 8 | 0 | 0 | 8 | - | - | 0.011398 |
| mix | sw | 8 | 0 | 0 | 8 | - | - | 0.011400 |

## Step 1 (AC2)

- Planned 60, recorded 60; accounted for: finished (shown) 0, refused by the check 30, no reply 30; sum 60.
- Reply settled within 60 seconds (any outcome, a reply arrived): 30 of 60.
- Finished within 60 seconds (reply arrived in time and passed the check): 0 of 60.
- Share within 60 seconds: 0 of 60 finished (0.0 percent); 30 of 60 with any reply in time.
- Replies cut short at max_tokens: 60 of 60.
- Time of requests that got a reply (seconds): fastest 8.413, median 9.497, 95th percentile 10.038, slowest 10.129.
- Highest cost of one request: USD 0.011090 (KES 1.44) beside the design's estimated most-cost USD 0.037. Typical (mean): USD 0.010971; total USD 0.6583.
- Not finished, by outcome and class: no_reply / no_answer: 30; refused_by_check / layout:layout: 30.

| fixture | lang | n | shown | refused | no reply | median s | slowest s | highest USD |
|---|---|---|---|---|---|---|---|---|
| broilers-only | en | 5 | 0 | 4 | 1 | 9.332 | 9.48 | 0.010912 |
| broilers-only | sw | 5 | 0 | 0 | 5 | - | - | 0.010914 |
| far-too-small | en | 5 | 0 | 5 | 0 | 9.578 | 9.924 | 0.010974 |
| far-too-small | sw | 5 | 0 | 0 | 5 | - | - | 0.010976 |
| kienyeji-only | en | 5 | 0 | 2 | 3 | 9.79 | 10.129 | 0.010958 |
| kienyeji-only | sw | 5 | 0 | 3 | 2 | 9.532 | 9.795 | 0.010960 |
| large-flock | en | 5 | 0 | 4 | 1 | 9.534 | 10.038 | 0.010948 |
| large-flock | sw | 5 | 0 | 1 | 4 | 9.497 | 9.497 | 0.010950 |
| layers-only | en | 5 | 0 | 3 | 2 | 9.004 | 9.614 | 0.010942 |
| layers-only | sw | 5 | 0 | 1 | 4 | 9.789 | 9.789 | 0.010944 |
| mix | en | 5 | 0 | 4 | 1 | 9.349 | 9.355 | 0.011088 |
| mix | sw | 5 | 0 | 3 | 2 | 9.788 | 9.788 | 0.011090 |

## Spend

- Total of the recorded requests: USD 1.7862 (KES 232); probe requests (not counted above): 1.

## Not part of this file

The 95-of-100 answer and the other findings are the tester's and lead's to record; komy's key creation, deletion and
the string search result are in `key-record.md`. This task changes no money setting.

## Lead note (2026-12-16, not part of the generated figures)

- Every one of the 160 requests got an HTTP reply from Claude Sonnet 5.5 in 8.2 to 10.8 seconds
  (step 2: median 9.5 s, slowest 10.8 s; step 1: median 9.5 s, slowest 10.4 s). The tables above show
  "-" for time only because a reply the release treats as "no answer" is not counted as settled.
- Every reply stopped at the release's `max_tokens` of 1024 written word-pieces (`stop_reason` max_tokens,
  160 of 160), so none passed the release's check. The 95-of-100 answer is therefore NO, but the cause is
  the release's reply-length cap, not Claude's speed. This is the finding the spec foresaw (open question 5);
  no code was changed. S13 applies: the lead takes it to komy; no fallback is chosen here.
- Because replies were cut at 1024, the costs measured (highest step 2 USD 0.0114, step 1 USD 0.0111) are
  what the release spends as it stands, not the cost of a full-length reply.

## Seen by komy

komy wrote "I HAVE SEE THE REPORT" on 2026-12-16 at about 17:13Z (AC4).

## komy's choice after the result (2026-12-16)

The release caps every reply at 1,024 written word-pieces, below the approved design's step limits (step 1: 2,500; step 2: 5,000). komy chose: fix the cap to the design's limits, then run this trial again with a new key. No design fallback (splitting step 2 or a longer timeout) is chosen yet; that waits for the re-test figures.
