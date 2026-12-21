TASK-042 (T-071): the reviewed word lists as data, and the money mark on every slot

What changes
- The allow-list and safe-phrase files gain, for every existing entry, its language, match kind and komy's approval reference (an `entries` list beside the old `en`, `sw`, `approval`). No entry's words change; "one another" stays absent.
- Three new list files, empty: `time_words.json`, `ordinal_phrases.json`, `trigger_list.json`.
- New build-side module `apps/planner/list_review.py`: refuses an entry without a full approval reference (approver must be komy, a real date, a record that is not a placeholder), a part-word match in the allow-list or safe-phrase list, an allow-list entry holding an ordinal, an ordinal-phrase entry holding a time word (approved or offered), and a damaged list file; pins each file's fingerprint; lists the words of an offered entry that another list holds; derives each slot's money mark (unknown source counts as money) and refuses a single-case or single-price slot.
- New tests `tests/test_planner_t071_reviewed_lists.py` (154 tests) and `docs/evidence/TASK-042-evidence.md`.
- Existing test lines changed, pin value only, as komy allowed: `test_planner_task026.py` line 225, `test_planner_t067_safe_phrases.py` line 30, `test_planner_t070_one_reading_rule.py` lines 306 and 307.

What does not change
- `check.py`, `plans.py`, `client.py`, both instruction texts and the request are untouched. The new lists are empty and nothing reads them yet (TASK-043), so no text changes outcome: all 517 NFR-006 texts have the same withheld or shown result as at 162f377.

Tests (local, throwaway PostgreSQL, no key): 5705 passed, 0 failed, 6 skipped. CI result to be recorded by the lead.
Merge only on komy's words "Merge T-071".
