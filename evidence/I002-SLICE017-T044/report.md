# T-073 (TASK-044) report for komy

## Summary
1. When the safety check refuses one of Claude's replies, it can now say exactly why, using one reason per kind of refusal, always checked in the same fixed order (the first reason that applies is the one given).
2. A "reason" is a short label such as "promise" (a promise of profit), "structural" or "number"; there are 13, set by the design.
3. A new label, "entry across a line", is only a note: it says a refused word would have been let through by an approved fixed expression if a line break had not split it. The reply is still withheld.
4. For a refused ordinal ("first", "second"...) that sits next to no time word, the check also hands back the ordinal and the word beside it, so the later VER-039 report can show which list entry would help. For a shown reply it hands back each passed ordinal with its time word.
5. The live planner is unchanged: a farmer still only sees the busy message, and only the existing counts are kept. No reason, ordinal, neighbouring word or reply text is stored, counted or logged (a test searches plan rows, logs, back-office pages and files).
6. Claude's instructions and the request are byte for byte the same as before, also after a made-up list change.
7. Proof: full test run 6047 passed, 0 failed, 6 skipped. All 517 scored texts keep the same outcome (bad 301 of 301 withheld, good 0 of 216 withheld); only the reason name of 119 withheld texts changed, as the design requires.
8. Three old test lines changed, only the ones allowed: two in the old reason table of `tests/test_planner_task026.py` (the packet's) and one value in `tests/test_planner_t070_one_reading_rule.py` line 258 (your "Allow that line").
9. Limits: no real Claude reply was tested; the lists you approve (time words, ordinal phrases, trigger words) are still empty; no real entry was added, offered or filed; the live planner keeps nothing beyond the existing counts.
10. Merge only on your word (the standing approval applies once review, tests and CI pass).

## Details
- Changed file: `apps/planner/check.py` in kenya-poultry. New files: `tests/test_planner_t073_refusal_reasons.py`, `docs/evidence/TASK-044-evidence.md`. Branch `t-073-refusal-reasons` from eea4f49; nothing was committed, staged or pushed by me.
- Terms: "ordinal" is a word like first or fifth; a "time word" is a word like week or mwezi that you approve; the "fill step" is where the planner puts its own numbers into the text; a "lone value" is a single money figure, which no real reply can produce (the real slot list holds none), so it shows 0 in the later report; the "stand-in" is the pretend Claude used in tests.
- Reason changes in the scored run: 110 former "listed_word_or_phrase" became a specific reason (medicine_or_dose 21, promise 21, payback_or_timing_claim 17, structural 17, siting 16, warmth 12, banned_term 6); 9 "number" became "entry_across_a_line" (made-up trap texts with an approved fixed expression split by a line break). Every text is listed in `scored-run.txt`.
- Where the design is silent I took the planner's confirmed defaults (see the evidence file section 1); T-072 reviewer finding 4 ("kila" before an unapproved time word) was left as T-072 recorded it.
- One snag fixed on the way: a kept test (`test_the_safe_phrase_step_reads_the_promise_search_only`) reads the source of `violations`; I kept the logic inside `violations` rather than touching that test.
- Proof files here: `full-suite.log`, `scored-run.txt`, `outcomes-eea4f49.json`, `outcomes-head.json`, `case-tables.md`, `storage-search.txt`, `pr-description.md`, and the two patches under `.agent-pipeline/logs/T-073/`.
- Not done by me: the PR, CI and merge (the lead); the drift script `pex.sh check-drift` (I read the clone: main at eea4f49, clean, equal to its origin at the start).
