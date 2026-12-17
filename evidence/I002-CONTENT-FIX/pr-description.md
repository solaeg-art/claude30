# T-067: let safe warnings and harmless sentences pass the content check (option C)

## What changed

- New reviewed list `apps/planner/lists/safe_phrases.json` (fixed safe expressions that hold their own negation, English and Swahili, marked unchecked, sha256 pinned in a test) and one step in `apps/planner/check.py` that takes those expressions out of the text before the profit and price promise search only. No other rule reads it. "No profit is guaranteed" now passes; "No profit is guaranteed, but you will earn a steady income" is still refused.
- Narrowed list entries, each with its reason (nothing else removed or loosened):
  - profit_promise: "you will make" replaced by money-sense phrases ("you will make money", "... a profit", ...). Reason: "you will make sure" is harmless.
  - dose: "schedule", "schedules" removed ("vaccination schedule", "ratiba" and the rest stay). Reason: "a cleaning schedule" is harmless.
  - structural: "block", "blocks" replaced by "hollow block(s)", "stone block(s)", "block wall(s)"; Swahili "msingi" replaced by building-sense phrases ("jenga msingi", "msingi wa banda", ...). Reason: "block the vents" and "kanuni za msingi" (basic rules) are harmless.
  - siting_distance: "away from", "apart from the" replaced by named-place forms; Swahili "mbali na" replaced by "mbali na" plus a named place. Reason: "away from damp" is harmless.
  - warmth_method: "fire" and "moto" replaced by the dangerous sense ("a fire", "make a fire", "washa moto", "kwa moto", ...). Reason: "safe from fire risk" and "maji yasiwe moto" are harmless.
  - budget_covers: "budget covers new" narrowed to "budget covers new chicks" and "... new birds". Reason: "budget covers new feeders" is harmless.
- Tests: new `tests/test_planner_t067_safe_phrases.py`; 42 made-up texts added to `tests/planner_nfr006_set.json` (30 bad guards, 12 good; additions only). No existing test edited.

## ADR-004 clause changed

ADR-004 (4) refuses any listed word or phrase outside slots, with no negation exception. This change adds one narrow exception: reviewed fixed expressions that hold their own negation, for the profit and price promise search only. The ADR-004 (4) and NFR-006 amendment is raised with the planning team after merge; no design file is edited here.

## What this proves, and what it does not

- Proven offline on made-up text only: the T-066 cases re-run on the changed check (11 of 11 planned harmless sentences pass; all 25 dangerous sentences still refused; the 10 sentences kept refused by decision still refused; the close and plain cases still pass), and the NFR-006 scored run (100 percent of bad texts withheld).
- No real Claude reply was tested. No key was used; no network call to Claude.
- The word lists stay made up and unchecked pending the SLICE-007 sign-off; the vet and lawyer review (LC-1) is pending and is not claimed.
- The number and ordinal rule, the allow-list, the ordinal list and the instruction text are not changed, so this change cannot reach the 95-of-100 target alone (at most 34 of 100 step 2 and 34 of 60 step 1 on the T-065 replies).
- `LIVE` is False: no farmer sees a change until the planner is switched on.
- Merge only on komy's word ("Merge T-067").
