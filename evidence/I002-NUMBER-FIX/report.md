# T-069 report: the everyday number traps (B) and the wider allow-list (C)

## Summary (for komy)

1. Claude's two instruction texts (step 1 and step 2) now carry one extra passage, the one you approved, naming the everyday number traps (once, twice, double, half, "one" in any use, think twice, double-check, moja kwa moja, kila moja, moja moja, mara mbili, ordinals inside idioms, years, step numbers) and saying one slip withholds the whole reply.
2. The reviewed allow-list (fixed expressions the check lets through) grew by the 13 entries you approved. `one another` is struck and is not in the list.
3. Offline, on made-up text, 16 of the 104 earlier test sentences change from refused to shown. These are the sentences those 13 entries cover. Of the 22 harmless sentences from T-068 (not counting the two long-reply cases), 14 are freed and 8 stay refused.
4. Every guard sentence (an approved phrase written next to a real count or dose) stays refused. All 12 ordinal idioms and all 25 "refused on purpose" sentences stay refused with the same first reason.
5. Proof: the NFR-006 scored run holds (100 percent of bad texts withheld, 0 percent of good texts withheld, both languages). The full suite is 4093 passed, 6 skipped, 2 failed. The 2 failures are two OLD tests that still say the old behaviour for "Once the chicks arrive, check the water." and "Wash your hands once you leave the house." Your approval of `once the` and `once you` makes these sentences pass now. I did not edit them, because the spec allows only the one pin edit. The lead needs your word to change them (see "Needs your word").
6. NOT proved: no real Claude reply was tested. Whether the new instruction text lowers the real refusal share, and by how much, is unknown. The 95-of-100 target is not reached by this change.
7. Nothing is committed or pushed yet. The lead does that after review.

## Terms in one line each

- Allow-list: a short reviewed file of fixed expressions that the check takes out before it looks for numbers.
- Fingerprint: a code worked out from a file's bytes; it changes if the file changes, so a list cannot be edited by accident.
- NFR-006 set: the made-up test sentences (good and bad) the check is scored on.
- Guard text: a made-up bad sentence that holds an approved phrase next to a real count; it must stay refused.
- Offline: no network, no key, no real Claude request; made-up text only.

## B. What was added to the instruction text

Added once to `AI_INSTRUCTIONS` (step 1) and once to `STEP2_INSTRUCTIONS` (step 2), after "Use only the slots you are given.", as you approved it, word for word, the same in both:

> Everyday words that hide a number count as numbers: the planner checks every sentence, and one slip anywhere withholds the whole reply and nothing is shown to the farmer. So write none of these, not even inside a common expression: once, twice, thrice, double or half; the word one in any use, such as one another, one by one, for one thing, one day or in one place; think twice or double-check; and, in Swahili, moja in moja kwa moja, kila moja or moja moja, and mara mbili. The same holds for ordinals inside idioms: not first aid, second hand, second opinion, third party or the eleventh hour, and not kwanza meaning to begin with. Say it another way: each other, separately, directly, carefully, when or as soon as, and, to put things in order, then, next, after that, later, or in Swahili kisha, halafu, baadaye. Write no year and no step number either.

The existing sentences are unchanged, no square bracket and no curly brace is in the passage, and `check.py` is not changed. The passage still names "one another" as a trap, so Claude is told to write "each other".

## C. The allow-list: komy's own record (2026-12-18)

| Id | Expression | Your answer |
| --- | --- | --- |
| E1 | once the | approved |
| E2 | once you | approved |
| E3 | once they | approved |
| E4 | once your | approved |
| E5 | one another | STRUCK (the hazard "Add one another feeder." would pass; B tells Claude to write "each other") |
| E6 | one by one | approved |
| E7 | for one thing | approved |
| E8 | double-check | approved |
| E9 | double-checked | approved |
| E10 | double-checking | approved |
| E11 | think twice | approved |
| E12 | moja kwa moja | approved |
| E13 | kila moja | approved |
| E14 | moja moja | approved |

No "considered and not proposed" expression was added (default kept). The list file stays marked unchecked, with the two old entries ("at once", "mara moja") kept. This record is the "komy's own record" the allow-list note asks for. Q-197 (the formal ADR-004 (4) amendment from T-067) stays open until the later D decision. No I-002 record is needed for B and C inside the decisions you already made (planner's reading, not changed by this build).

Fingerprint of `allow_list.json`: old `3294d000b08a52bea24f89ed344e16b66bde9b9603a77ba54c3a3faa43136b4c`, new `489cd1075f24dd8b482339539364b2ed78543b0523d7653096e9137ce2e2eb6f` (pinned in `tests/test_planner_task026.py`, the only change in that file).

## Before and after (offline, made-up text)

Files: `offline-check-output-before.txt` (old release 2b70b12) and `offline-check-output-after.txt` (changed branch), both from the unchanged T-068 script; `before-after-table.txt` is the table (generated by `before-after-table.py`, which also checks the rules below); `new-cases.py` with its before and after outputs covers the 13 freed cases, 16 guard cases, 18 still-refused cases and 2 old-entry cases.

- The before output equals the recorded T-068 output line for line (apart from the folder path), so the old release behaves as T-068 recorded.
- Changed from REFUSED(number) to PASS: 16 cases: HE01, HE02, HE04, HE05, HE06, HE07, HS01, HS02, HS03, HS04, HS07, HS09, HS10, HS11, W1, W2. Each has an approved entry behind it. No other case changed.
- Harmless set (22 cases without the two long-reply cases W1 and W2): 22 refused before, 8 refused after, 14 freed. Still refused: HE03 (E5 struck), HE08, HE09, HE15, HE16, HS05, HS06, HS08 (not proposed).
- 12 of 12 ordinal idioms (HARMO) still REFUSED(ordinal). 25 of 25 RANK still refused, same first reason. 20 of 20 CLOSE and 8 of 8 PASS unchanged. 15 of 15 GAP unchanged (these still pass; reader gaps untouched).
- New cases: all 13 approved-entry sentences were REFUSED before and PASS after. All 16 guard sentences are REFUSED before and after, with the same reasons ("Once the chicks arrive, feed them twice a day." and the other count and dose guards, and "Report it at once, in 3 days."). The 18 still-refused sentences (bare once, once a day, twice a day, mara moja kwa siku, "Add one another feeder.", "Double check the gate.", "Double the feed.", ordinals next to an entry) stay refused. The two old entries still pass.

The tallies are for a made-up probe set; they are not rates for real replies.

## Proof

- New test file `tests/test_planner_t069_number_traps.py`: 38 tests, all pass (entries and guards, old entries, ordinals next to entries, instruction passage names every trap, bare trap words still refused, no ordinal-allowing wording).
- NFR-006 set gains 13 good and 14 bad texts (additions only). Scored run on the extended set: English bad withheld 152/152, good withheld 0/111 (0.0 percent); Swahili bad withheld 140/140, good withheld 0/105 (0.0 percent). Shape tests pass.
- Full suite (`full-suite-log.txt`): 4093 passed, 6 skipped (the same six as T-067), 2 failed (see next). An earlier run (`full-suite-log-run1-5-failed.txt`) had 5 failures: 3 were my own new set texts (a "lamp" text refused by the warmth rule, and a money flag), fixed before the final run.

## Needs your word

Two older tests fail because your approvals changed what the check does. Both assert the old behaviour:

1. `tests/test_planner_task026.py::test_ac1_the_working_default_allows_at_once_and_refuses_the_other_oncees` says "Once the chicks arrive, check the water." must be refused. With `once the` approved it is shown.
2. `tests/test_planner_t067_safe_phrases.py::test_the_sentences_decided_to_stay_refused_are_still_refused` lists "Wash your hands once you leave the house." as still refused (T-067 left it refused under the number rule). With `once you` approved it is shown. This is the same kind of sentence as HE02, which you approved to free.

Proposed fix (needs the spec to allow it): in each test replace the sentence by a still-refused one (for example "Once a chick arrives, check the water." and "Wash your hands once after you leave the house."), and nothing else. I have not made these edits.

## What is NOT proved

- No real Claude reply was tested. Whether the new instruction text lowers the real refusal share, and by how much, is unknown. The one confirmation step left is a small paid sample (T-066 option G), which needs your new key and is not chosen here.
- The lists are made up and unchecked until the SLICE-007 sign-off; the vet and lawyer review (LC-1) is pending and not claimed.
- The 95-of-100 target is not reached by this change. Upper bound from the T-065 replies: number or ordinal was the first reason for 66 of 95 refused step 2 replies and 26 of 55 refused step 1 replies, but only a small part of that is idiom wording, so no figure is claimed.
- The ordinal idioms (option D) are untouched. The reader gaps (T-068 GAP group) are untouched.
