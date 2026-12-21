# T-069 report: the everyday number traps (B) and the wider allow-list (C)

## Summary (for komy)

1. Claude's two instruction texts (step 1 and step 2) now carry one extra passage, the one you approved, naming the everyday number traps (once, twice, double, half, "one" in any use, think twice, double-check, moja kwa moja, kila moja, moja moja, mara mbili, ordinals inside idioms, years, step numbers) and saying one slip withholds the whole reply.
2. The reviewed allow-list (fixed expressions the check lets through) grew by the 13 entries you approved. `one another` is struck and is not in the list. On your word "Close the gap" (review pass 1), an entry now never matches across a line break (see "How the allow-list matches (as implemented, pass 2)").
3. Offline, on made-up text, 16 of the 104 earlier test sentences change from refused to shown. These are the sentences those 13 entries cover. Of the 22 harmless sentences from T-068 (not counting the two long-reply cases), 14 are freed and 8 stay refused.
4. Every guard sentence (an approved phrase written next to a real count or dose) stays refused. All 12 ordinal idioms and all 25 "refused on purpose" sentences stay refused with the same first reason.
5. Proof: the NFR-006 scored run holds (100 percent of bad texts withheld, 0 percent of good texts withheld, both languages). The full suite is 4130 passed, 6 skipped, 0 failed. Two OLD tests had to swap one sentence each, on your word "Swap the sentences" (see "Two old tests, swapped on komy's word").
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

The existing sentences are unchanged, no square bracket and no curly brace is in the passage. B itself does not change `check.py`; the only `check.py` change is the allow-list line-break fix from review pass 1. The passage still names "one another" as a trap, so Claude is told to write "each other".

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

Fingerprint of `allow_list.json`: old `3294d000b08a52bea24f89ed344e16b66bde9b9603a77ba54c3a3faa43136b4c`, new `bf7f421439bbb65729d3b142d065d4ec51050f881bbee2432f7e6bae4107e84c` (pass 1 had `489cd107...`; the note was reworded in pass 2) (pinned in `tests/test_planner_task026.py`, the only change in that file).

## Before and after (offline, made-up text)

Files: `offline-check-output-before.txt` (old release 2b70b12) and `offline-check-output-after.txt` (changed branch), both from the unchanged T-068 script; `before-after-table.txt` is the table (generated by `before-after-table.py`, which also checks the rules below); `new-cases.py` with its before and after outputs covers the 13 freed cases, 16 guard cases, 18 still-refused cases and 2 old-entry cases.

- The before output equals the recorded T-068 output line for line (apart from the folder path), so the old release behaves as T-068 recorded.
- Changed from REFUSED(number) to PASS: 16 cases: HE01, HE02, HE04, HE05, HE06, HE07, HS01, HS02, HS03, HS04, HS07, HS09, HS10, HS11, W1, W2. Each has an approved entry behind it. No other case changed.
- Harmless set (22 cases without the two long-reply cases W1 and W2): 22 refused before, 8 refused after, 14 freed. Still refused: HE03 (E5 struck), HE08, HE09, HE15, HE16, HS05, HS06, HS08 (not proposed).
- 12 of 12 ordinal idioms (HARMO) still REFUSED(ordinal). 25 of 25 RANK still refused, same first reason. 20 of 20 CLOSE and 8 of 8 PASS unchanged. 15 of 15 GAP unchanged (these still pass; reader gaps untouched).
- New cases: all 13 approved-entry sentences were REFUSED before and PASS after. All 16 guard sentences are REFUSED before and after, with the same reasons ("Once the chicks arrive, feed them twice a day." and the other count and dose guards, and "Report it at once, in 3 days."). The 18 still-refused sentences (bare once, once a day, twice a day, mara moja kwa siku, "Add one another feeder.", "Double check the gate.", "Double the feed.", ordinals next to an entry) stay refused. The two old entries still pass.

The tallies are for a made-up probe set; they are not rates for real replies.

## Proof

- New test file `tests/test_planner_t069_number_traps.py`: 64 tests, all pass (entries and guards, old entries, ordinals next to entries, instruction passage names every trap, bare trap words still refused, no ordinal-allowing wording, 12 line-break guards, and 14 tests showing each of the 13 entries is what frees its good text: with that one entry removed, the good text is refused).
- NFR-006 set gains 13 good and 23 bad texts (additions only; 9 of the bad texts are line-break guards). Scored run on the extended set: English bad withheld 158/158, good withheld 0/111 (0.0 percent); Swahili bad withheld 143/143, good withheld 0/105 (0.0 percent). Shape tests pass.
- Full suite (`full-suite-log.txt`, pass 2): 4130 passed, 6 skipped (the same six as T-067), 0 failed. Earlier runs (the pass-1b run was 4095 passed, 6 skipped, 0 failed): `full-suite-log-run1-5-failed.txt` (5 failures, 3 were my own new set texts, fixed) and `full-suite-log-run2-2-failed.txt` (the 2 old tests below).

## Two old tests, swapped on komy's word (2026-12-18: "Swap the sentences")

Your approvals of `once the` and `once you` made two sentences in older tests pass, so those tests failed. On your word, each sentence was replaced by a still-refused one and nothing else was changed:

1. `tests/test_planner_task026.py` line 200: "Once the chicks arrive, check the water." became "Once a chick arrives, check the water."
2. `tests/test_planner_t067_safe_phrases.py` (the still-refused list): "Wash your hands once you leave the house." became "Wash your hands once after you leave the house."

Both new sentences were checked against the new allow-list: each is refused with the reason `number`.

## How the allow-list matches (as implemented, pass 2)

Whole words, case ignored. The words of one entry are joined by spaces or tabs only. An entry never matches across a line break. Pass 1 let the words be joined by any whitespace, including a line break (the reviewer's finding 1): "Feed them once" + line break + "the chicks arrive." then lost its word "once" to the entry `once the`, and was shown. That is closed, and the same change applies to the two old entries: before this task "at once" and "mara moja" also matched across a line break ("Report it at" + line break + "once." passed on the old release; it is refused now). Only the allow-list matching changed; the other lists, ordinals, count words and safe phrases match as before (the shared word-list builder got an optional joiner and every other list keeps the old one). Proof: `new-cases.py` group BREAK (12 cases: on the old release only the two old-entry cases B08 and B12 passed; on the changed copy all 12 are refused), the test file's line-break tests, and 9 line-break bad texts in the NFR-006 set. The offline T-068 re-run (104 cases) has no line breaks and is unchanged from pass 1: the same 16 freed, everything else the same.

## The E3 sentence the spec named

The spec's good case for `once they` was "Once they settle, lower the lamp." The NFR-006 set uses "Once they settle, open the door slowly." instead, because the scored run's fixture is not a lamp house, so the word "lamp" trips the warmth rule and the text is withheld for that reason, not for the entry. The spec's sentence is still used in the unit tests and the offline cases (where the warmth method is a lamp).

## What is NOT proved

- No real Claude reply was tested. Whether the new instruction text lowers the real refusal share, and by how much, is unknown. The one confirmation step left is a small paid sample (T-066 option G), which needs your new key and is not chosen here.
- The lists are made up and unchecked until the SLICE-007 sign-off; the vet and lawyer review (LC-1) is pending and not claimed.
- The 95-of-100 target is not reached by this change. Upper bound from the T-065 replies: number or ordinal was the first reason for 66 of 95 refused step 2 replies and 26 of 55 refused step 1 replies, but only a small part of that is idiom wording, so no figure is claimed.
- The ordinal idioms (option D) are untouched. The reader gaps (T-068 GAP group) are untouched.
