TASK-043 (T-072): an ordinal next to an approved time word, or in an approved phrase or step opener, is shown; every other ordinal and every health, money, restocking or laying-end timing is withheld

What changes (`apps/planner/check.py` only, plus new tests and `docs/evidence/TASK-043-evidence.md`)
- The check reads the three lists T-071 created (time words, ordinal phrases, trigger list) at every check. They ship empty, so with the shipped lists every ordinal is still withheld, exactly as at c737d0b.
- New allowances (only with approved list entries):
  - An ordinal directly before an approved English time word ("the fifth week") or after an approved Swahili time word ("mwezi wa tano") is shown.
  - An approved ordinal phrase ("first aid", "huduma ya kwanza") is shown anywhere, on one line.
  - An approved step opener ("First,", "Kwanza,") is shown only at the start of a sentence or line, after any list mark.
- New refusals, each with a sub-reason returned by the new helpers `judge_ordinals` and `ordinal_subreason`:
  - (b) an ordinal with figures ("5th", "21 st"), or with a fixed count or share marker directly next to it: "a", "an", "another", "every", "each", "per" before it, "of" after it, or "kila" before the Swahili time word.
  - (a) any ordinal not next to an approved time word and not in an approved phrase or step opener.
  - (e) a timing whose language lacks an approved trigger entry in any of the four groups (health, money, restocking, laying-end), read at every check.
  - (d) a timing in a sentence holding a laying-end entry.
  - (c) a timing in a sentence holding a health, money or restocking entry, or any money-marked slot (an unclassified slot counts as money).
  - Trigger matching: whole words or word parts, both languages in every sentence, a line break read as a space; sentences end as ADR-004 (3.1) says, with approved short forms not ending one.
- A passed timing is taken out for the number read only; a number next to it is still read.
- The fixed ordinal list only grew ("nth", "umpteenth", Swahili "laki", "mbili", "moja" after a concord).
- Not changed: no list file or pin, no existing test line, both instruction texts, the request, `list_review.py`, `plans.py`, `apps/numreader/`.

Proof (local throwaway PostgreSQL, no key, offline): 5970 passed, 0 failed, 6 skipped (T-071: 5705 passed, 6 skipped locally). Scored NFR-006: all 517 texts have the same outcome as at c737d0b (bad 158/158 and 143/143 withheld, good 0 withheld). The rules are proven with a made-up test list that lives only in tests and is never loaded by the release. No real entry was added, offered or filed.
CI result to be recorded by the lead. Merge by the lead only after review, tester and CI pass.

