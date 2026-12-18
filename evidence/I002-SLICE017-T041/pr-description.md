# TASK-041 (T-070): one matching rule for every list, figures and numbers in letters refused, safe phrases set aside on one line only

Branch `t-070-one-reading-rule` from main 372a70f66eef6b96bd83329d5cc5c9f56d9e1f0d. Builds I-002 SLICE-017 TASK-041 as ADR-004 (3.0), (3.1), (3.2), (3.5), (3a), (4) and "Outcome and reasons" (design v031) state it.
Made-up data only; no real Claude reply, no key, no network; both stand-ins on. Planner switch at its default (off).

## What this does

- `apps/planner/check.py` (the only source file): every list is read by one rule. The text is read as two normalised copies (NFC for matches that let words through, NFKC for matches that withhold; line breaks, spaces,
  curly marks, full case folding), a span a letting-through match finds is cut from the NFKC copy at the same characters, a word gap left.
  - Letting-through matches (allow-list, safe phrases): spaces or tabs between the words of an entry only; a line break, comma or slot stops them. So a safe phrase split over two lines no longer hides its promise word.
  - Withholding matches (the eleven (4) lists, warming-way lists, ordinal find, count words, banned terms): any run of punctuation or markup between words, at most one line break, no sentence end; hyphenated compounds read split and joined; possessives and curly apostrophes read.
  - Any number character (any script, fractions, superscripts, Roman-numeral characters, digits joined to letters or currency) refuses the text as a number; so do run-together number words ("fivehundred", "miatano", "sitasita") and Roman numerals by (3.0) (ii) (a) to (d) with the fixed exception list and the fixed time and count words.
  - A control or format character (zero-width, soft hyphen, direction marks, joiners) or a letter of another script refuses the whole reply as `layout`; a tab and every line-break form do not.
- New tests only: `tests/test_planner_t070_one_reading_rule.py` (1,401 cases, no database) and `tests/test_planner_t070_pages.py` (20 cases, step 1 and step 2 pages with the stand-in).
- New evidence note `docs/evidence/TASK-041-evidence.md` (case tables, counts, base state).

## What this does not change

No existing test line (zero lines of the packet's "Planner tests at the base" allowance used), no list file (fingerprints unchanged), `AI_INSTRUCTIONS`, `STEP2_INSTRUCTIONS`, request builder, templates, settings,
migrations, `apps/numreader/` or dependency files. Names the kept tests reach into (`_ALLOW`, `_ALLOWED`, `_SAFE`, `_load`, `LISTS_DIR`, `_ORDINAL`, `_ORDINALS`, `_phrase`) keep working as they did.

## Proof

- Full suite at the branch head (throwaway PostgreSQL 16, stand-ins on): 5551 passed, 6 skipped, 0 failed. Base: 4130 passed, 6 skipped locally; CI run 155005263901 on 372a70f: 4129 passed, 7 skipped (one CI-only skip, reason not listed in its log).
- Scored NFR-006 run: English bad withheld 158/158, good withheld 0/111; Swahili bad withheld 143/143, good withheld 0/105. Every text of the 517-text set has the same result at base and head.
- Stated reach (RISK-003): a phrase split by a blank line is not matched by that entry (a withholding gap holds one line break); this covers every withholding match, including the ordinal find, recorded in the evidence note.
- Word edge (accepted by komy): an underscore is no part of a word, so an allow-list or safe-phrase entry touching an underscore ("_No profit is guaranteed_") is set aside and the reply shown, where 372a70f withheld it. No NFR-006 text changes result.

## Review and tests

- Reviewer (OpenCode minimax-m3): PASS, 2 minor findings (both docs notes, added above) and 6 informational.
- Tester (OpenCode deepseek-v4.1-flash): PASS on AC1 to AC7; 3 low test-coverage notes carried.
- Lead re-run of the kept and new check tests: 2204 passed, 0 failed; no tracked test file changed.

## Merge

Review, tests and CI first; merge only on komy's own words "Merge T-070". The hosted test copy is not touched (hold).
