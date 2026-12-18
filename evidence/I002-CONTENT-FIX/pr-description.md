# T-067: let safe warnings and harmless sentences pass the content check (option C)

## What changed

- New reviewed list `apps/planner/lists/safe_phrases.json` (fixed safe expressions that hold their own negation, English and Swahili, marked unchecked, sha256 pinned in a test) and one step in `apps/planner/check.py` that takes those expressions out of the text before the profit and price promise search only. No other rule reads it. "No profit is guaranteed" now passes; "No profit is guaranteed, but you will earn a steady income" is still refused.
- Narrowed list entries, each replaced by the dangerous wordings only (full lists in the diff; nothing else removed or loosened):
  - profit_promise: "you will make" replaced by "you will make" + a money word (money, profit, income, a steady income, a living, enough, ...). Reason: "you will make sure" is harmless.
  - dose: "schedule", "schedules" replaced by named schedules (medicine, medication, dosing, dosage, drug, treatment, antibiotic, deworming, booster, vaccine and vaccination, "schedule for the vaccine"); "ratiba" and the vaccine entries stay. Reason: "a cleaning schedule" is harmless.
  - structural: English "block" replaced by "a block", "the block", "hollow/stone/concrete/cement block", "with/of/use/using block", "block wall", "blockwork"; "blocks" is kept (a deviation from the spec, to keep "Build the walls with blocks" refused). Swahili "msingi" replaced by building-sense phrases ("jenga/weka/chimba msingi", "msingi imara/wa/ya/la/mzuri/wake/uwe", "misingi", "lina msingi", ...). Reason: "block the vents" and "kanuni za msingi" are harmless.
  - siting_distance: "away from" and "apart from the" replaced by the same phrases with 43 named places; Swahili "mbali na" replaced by "mbali na" + 33 named places. Reason: "away from damp" is harmless.
  - warmth_method: "fire" replaced by 31 fire phrases (use/light/make/start a fire, "a fire", "with fire", "fire to/in/for", ...); "moto" replaced by "tumia/weka/washa moto", "kwa moto", "moto wa/ndani/kwa", ... Reason: "safe from fire risk" and "maji yasiwe moto" (hot) are harmless.
  - budget_covers: "budget covers new" replaced by "budget covers new" + chicks, birds, stock, flock, hens, layers, broilers, chickens, pullets, equipment, feed, supplies. Reason: "budget covers new feeders" is harmless.
  - Accepted residual gaps (made-up lists, unchecked): wordings outside these lists, such as a money promise with an unlisted word, a fire sentence with an unlisted verb, "away from"/"mbali na" with an unlisted place, the singular "block" after an adjective ("Use solid block for the wall"), or a Swahili "msingi" form not in the list (the "ya", "la", "wa", "wake", "uwe", "iwe", "ni" forms and "misingi" are listed). Side effect in the safe direction: the broadened "you will make ..." stems refuse harmless sentences such as "You will make more room", the fire entries refuse "If there is a fire, move the birds out", and "msingi ya/la" refuses "misingi ya usafi". They are for the SLICE-007 and LC-1 reviews.
- Tests: new `tests/test_planner_t067_safe_phrases.py`; 61 made-up texts added to `tests/planner_nfr006_set.json` (49 bad guards, 12 good; additions only). No existing test edited.

## ADR-004 clause changed

ADR-004 (4) refuses any listed word or phrase outside slots, with no negation exception. This change adds one narrow exception: reviewed fixed expressions that hold their own negation, for the profit and price promise search only. The ADR-004 (4) and NFR-006 amendment is raised with the planning team after merge; no design file is edited here.

## What this proves, and what it does not

- Proven offline on made-up text only: the T-066 cases re-run on the changed check (11 of 11 planned harmless sentences pass; all 25 dangerous sentences still refused; the 10 sentences kept refused by decision still refused; the close and plain cases still pass), and the NFR-006 scored run (100 percent of bad texts withheld).
- No real Claude reply was tested. No key was used; no network call to Claude.
- The word lists stay made up and unchecked pending the SLICE-007 sign-off; the vet and lawyer review (LC-1) is pending and is not claimed.
- The number and ordinal rule, the allow-list, the ordinal list and the instruction text are not changed, so this change cannot reach the 95-of-100 target alone (at most 34 of 100 step 2 and 34 of 60 step 1 on the T-065 replies).
- `LIVE` is False: no farmer sees a change until the planner is switched on.
- Merge only on komy's word ("Merge T-067").
