# T-072 (TASK-043) report for komy

## Summary
1. The safety check can now show a few harmless "first, second, fifth" style words, but only once you approve the words that let them through. Today the lists are still empty, so a farmer sees no change.
2. A "time word" is a word like "week" or "mwezi" (month). Next to one, an ordinal such as "the fourth week" is shown, for example "Sell your broilers in the fourth week".
3. A fixed phrase ("first aid", "huduma ya kwanza") is shown anywhere; a step opener ("First,", "Kwanza,") is shown only at the start of a sentence or line.
4. Everything else with an ordinal stays out: an unclear one ("any third party"), one that counts something ("a second drinker", "every second week", "the 5th week"), and any timing in a sentence about health, money, restocking or how long hens lay.
5. "Trigger words" are the words you approve that mark those sentences (vaccine, price, new chicks, keep laying). A time word works in a language only while you have approved at least one trigger word in each of the four groups for that language.
6. A "money slot" is a named gap the planner fills with a money figure; a sentence holding one also keeps its timing out.
7. The check also works out which of five reasons applies to each refused ordinal, so later tests can say why.
8. Proof: full test run 5970 passed, 0 failed, 6 skipped. All 517 scored texts give the same result as before this change.
9. Limits: no real Claude reply was tested; the lists are still empty; no real entry was added, offered or filed; the rules were proven only with a made-up test list that exists only in the tests.
10. Merge only on your word (standing approval for TASK-043 applies once review, tests and CI pass).

## Details
- Changed file: `apps/planner/check.py` in kenya-poultry. New files: `tests/test_planner_t072_ordinal_timings.py` (see the full-suite log for the count), `tests/planner_t072_madeup_lists.py` (the made-up list), `docs/evidence/TASK-043-evidence.md`. No existing test line, list file or fingerprint pin changed. Both instruction texts are untouched.
- Added to the fixed refusing words (never removed): "nth", "umpteenth", and the Swahili number words "laki", "mbili", "moja" after a concord such as "wa".
- Choices where the design is silent, for the lead to check: lists are read again at every check (cost about 0.5 ms); a list file that is missing or damaged counts as empty; a trigger entry without your approval reference still withholds but does not open the gate; "kila" before an unapproved time word is reported as reason (a) instead of (b) (withheld either way); ordinals only visible after joining hyphens ("sec-ond") are refused under (a).
- Open design gap for you (not built, not needed by any acceptance criterion): a combining accent mark put inside a trigger word ("vacci" + accent + "ne") makes the check not see the word, so a timing next to it would be shown once lists hold entries. Made-up case in `case-tables.txt`.
- Proof files here: `full-suite.log`, `scored-run.txt`, `outcomes-c737d0b.json` and `outcomes-head.json` (same 517 outcomes), `case-tables.txt`, `pr-description.md`, and the two patches under `.agent-pipeline/logs/T-072/`.
- Review loop 1: fixed a Swahili ordinal split by a line break (now judged as Swahili), judged hyphen-joined ordinals at their real place, pinned the sentence split to the same reading as the search. Carried: the added Swahili number words may withhold "kwa moja"-style phrases that were shown before, and the allow-list guard in `list_review` must use the same ordinal set when real entries are filed (TASK-046); "kila" before an unapproved time word is labelled (a), not (b), both withheld (TASK-044).
- Not done by me: the PR, CI and merge (the lead). The Python drift script `pex.sh check-drift` could not be run (blocked by the tool guard); I read origin/main directly: c737d0b, no drift. Nothing was committed, staged or pushed.
