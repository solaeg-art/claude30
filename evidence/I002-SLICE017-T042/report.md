# T-071 (TASK-042) report for komy

## Summary
1. The two safe lists (the "allow-list" of fixed expressions like "at once", and the "safe phrases" like "no profit is guaranteed") now record, for each entry, who approved it. No entry's words changed.
2. Three more lists now exist, all empty: time words, ordinal phrases (fixed phrases with "first", "kwanza"), and the trigger list. Nothing reads them yet.
3. The test run now refuses (and names the file and entry): an entry whose approval note is missing, not by komy, has no real date or is a placeholder, an allow-list entry holding "first" or "kwanza", and an ordinal phrase holding a time word.
4. Each of the five files has a fingerprint (a short code computed from the file's exact bytes); changing one byte fails the tests until the pin is updated as a reviewed step.
5. When an entry is offered to you, a helper lists any word of it another list already holds (made-up "first dose" holds "dose").
6. Every slot (a named gap such as the budget figure the planner fills in) carries a money mark worked out from what fills it; an unknown source counts as money. Only the budget slot is money among the real ones.
7. Nothing a farmer sees changes: full suite 5705 passed, 0 failed, 6 skipped; all 517 scored texts give the same result as before.
8. No real Claude reply was tested, no real entry was filed, and the lists stay made up and unchecked. The approval check looks at a note's shape, not whether it is true: you still read each entry yourself.

## Details
- Changed existing test lines (value of the fingerprint only, as you allowed): task026 line 225, t067 line 30, t070 lines 306 and 307.
- Choices I made where the design is silent, for the lead to check: `warmth_method` (a warming way named from a table) is marked not money; a slot filled with the farmer's own typed figure (the budget) is allowed, a single planner price or single case is refused; the ordinal list is not counted as "another list" in the overlap listing.
- Proof files in this folder: `full-suite.log`, `scored-run.txt`, `outcomes-162f377.json` and `outcomes-head.json` (identical), `listings.txt`, `pr-description.md`. Full evidence is in kenya-poultry `docs/evidence/TASK-042-evidence.md`.
- Nothing was committed, staged or pushed. Merge only on your words "Merge T-071".

## CI (lead)
- PR https://github.com/solaeg-art/kenya-poultry/pull/58, head 7da3760: test job success twice, 5704 passed, 7 skipped each (main before: 5550 passed, 7 skipped; the 154 extra are the new tests). Graphify neutral.
