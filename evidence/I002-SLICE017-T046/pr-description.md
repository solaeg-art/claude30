# TASK-046 (T-075): file the entries komy approved in the first reviewed lists

Files the 249 entries komy approved by group (answers recorded 2026-12-20, none struck) into `time_words.json` (4), `ordinal_phrases.json` (9) and `trigger_list.json` (236), each with komy's words and receipt as the approval reference. `allow_list.json` and `safe_phrases.json` are unchanged.

- Pins updated to the new fingerprints; lists stay `unchecked`.
- 19 v029 ordinal texts moved to the must-show side, 19 pending texts joined the scored set, 3 made-up bad texts added (komy's answers).
- Old-test lines changed only as komy allowed (Q-2, Q-3, Q-7, Q-9, packet list); each listed with old and new text in `docs/evidence/TASK-046-evidence.md`.
- New test `tests/test_planner_t075_filed_entries.py`: filed entries equal the recorded answers copied into `tests/planner_t075_komy_answers.json`, guard, pins, moved texts, scored run, finding 11 pin.
- Scored run: bad withheld en 185/185, sw 172/172; good withheld 0 percent. Full suite: 6253 passed, 6 skipped, 0 failed.
- Open and stated: the combining-accent gap (a mark inside a trigger word hides it) is not closed here.
- No change to `apps/` beyond the three list files. Hosted copy untouched. Merge needs komy's word.

Closes I-002 TASK-046, last task of SLICE-017.
