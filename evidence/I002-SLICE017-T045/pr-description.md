TASK-045 (T-074): the NFR-006 test set and the VER-003 tests meet requirements v035, and the slice is proven end to end

What changes (tests and evidence only; no file under `apps/` changes)
- `tests/planner_nfr006_set.json`: 78 made-up texts added (English 35 bad and 6 good, Swahili 35 bad and 2 good), additions only; the 517 old entries are byte for byte as before and no key was added. Kinds added per language: ordinals not next to a time word, unlisted step openers, ordinals with an amount or count, vaccination/medicine/money timings, sale and restock timings, timings next to a money slot, inflected triggers, loss timings, triggers split across a line break, laying-end timings, a promise beside a safe phrase split across a line, the two-line and capitalised marker texts and the marker-next-to-the-time-word bad half of the pair, figures joined to letters, run-together number words, Roman numerals, a single numeral letter after a time word, and the good partners of the named pairs. The T-067 and T-069 guard kinds were already in the set in both languages.
- New data files: `tests/planner_nfr006_pending.json` (19 texts that wait for entries komy has not approved, each naming them; outside the scored set), `tests/planner_t074_v029_marks.json` (every v029 ordinal-timing text of the set marked `may_move` with the entry that moves it, or `stays_bad` with a reason; 101 marked, 15 may move: 9 by an approved time word, 6 by an approved phrase or step opener, as komy chose), `tests/planner_t074_ver003_map.json` (93 VER-003 cases, each mapped to the tests that prove it).
- New tests: `test_planner_t074_nfr006_v035_shape.py` (AC1: per language every count and kind of v035 NFR-006 and each named pair), `test_planner_t074_nfr006_runs.py` (AC2 and AC3: pending texts, marks, run one with the shipped lists, run two with T-072's made-up list imported and never edited), `test_planner_t074_coverage_map.py` (AC4: fails on an unmapped case or a test that does not exist), `test_planner_t074_ver003_cases.py` (the one case no earlier test proved by name: "every second day").
- `docs/evidence/TASK-045-evidence.md`: counts, pending texts, marks, both scored runs, the outcome comparison, the full-suite result, the key-form search.

Not changed: every file under `apps/`, every list file and pin, the instruction texts and the request, every migration, every existing test line (`git diff 59fcd5f -- apps/` is empty; the only existing file edited is the set, additions only).

Proof
- Full suite at the head: see `docs/evidence/TASK-045-evidence.md` (0 failed).
- Run one (shipped lists): English bad 193 of 193 withheld, good 0 of 117 withheld; Swahili bad 178 of 178, good 0 of 107; money texts reported separately.
- Run two (made-up list, pending texts included, may-move texts on the must-show side): 0 bad shown, 15 of 15 may-move texts shown, 0 good withheld.
- The 517 old texts keep the same outcome and the same reason as at 59fcd5f (text by text, 0 differences).
- No key-form string, no real reply text; offline; made-up text only.

Not proven here: real Claude replies (VER-039, SLICE-015). komy's own dated record that the report was read (AC6) is still to come; do not merge before it (or komy's own word to merge first).
