TASK-044 (T-073): the check returns its first refusal reason in the fixed order, gives tests and the VER-039 run what they need, keeps nothing in the live planner, and leaves Claude's instructions unchanged

What changes (`apps/planner/check.py` only, plus new tests, `docs/evidence/TASK-044-evidence.md` and three old-test lines)
- `REASONS` is the design's thirteen reasons in order: layout, unlisted_slot, ordinal, entry_across_a_line, number, promise, payback_or_timing_claim, structural, siting, warmth, medicine_or_dose, banned_term, lone_value. The four names older tests read are unchanged.
- `refusal_reason` returns the first that applies; the new `refusal_report` also returns the (a) refusal's ordinal and neighbouring word (English: the word after; Swahili: the word before the concord) and, for a shown reply, each passed ordinal with its time word. Only tests and the later VER-039 run call them.
- "entry across a line" is a reporting label only: a refused ordinal or number that an approved entry would have taken out had a line break not split it. The text stays withheld; a promise split across a line stays "promise".
- The lone-value reason is raised by the fill step for a slot that fills with a single case or price (tested with a made-up slot list; the real list holds none).
- Not changed: the live path (`views.py`, `plans.py`, `backoffice.py`, `jobs.py`, `client.py`), the instruction texts, the request, any list file or pin, `apps/numreader/`, the money step.

Old-test lines changed (listed in the evidence): `tests/test_planner_task026.py` lines 94 to 124 and 205 (the packet's) and `tests/test_planner_t070_one_reading_rule.py` line 258 (komy's allowance, value only). Each text is still withheld.

Proof (local throwaway PostgreSQL, no key, offline): 6047 passed, 0 failed, 6 skipped. Scored NFR-006: all 517 texts keep their outcome (bad 301/301 withheld, good 0/216 withheld); 119 withheld texts changed reason name as required (listed in the claude30 evidence). Nothing is stored, counted or logged beyond the FR-012 counts (storage test). Instructions and request byte-identical to Base-sha 372a70f.
CI result to be recorded by the lead. Merge by the lead only after review, tester and CI pass.
