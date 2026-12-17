# TASK-035 re-test 2 (T-065) / SPIKE-011 report: real Claude step 2 and step 1 time and cost, with the T-064 layout instructions

**Status: no run yet.** This file is a skeleton; `run_spike.py report` fills it from
`requests.jsonl`. Nothing below is a result.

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

No requests yet.

## Step 1 (AC2)

No requests yet.

## T-064 watch points (counts over the replies that arrived; names and numbers only, no reply text)

### Step 2: 0 replies arrived of 0 recorded

Nothing to count.

### Step 1: 0 replies arrived of 0 recorded

Nothing to count.

## Spend

- Total of the recorded requests: USD 0.0000 (KES 0); probe requests (not counted above): 0.

## Not part of this file

The 95-of-100 answer and the other findings are the tester's and lead's to record; komy's key creation, deletion and
the string search result are in `key-record.md`. This task changes no money setting.
