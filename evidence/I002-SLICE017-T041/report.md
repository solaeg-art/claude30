# T-070 (TASK-041) report for komy: one reading rule for Claude's explaining words

Summary (what you need to know):

1. The safety check that reads Claude's words now reads every word list the same way. (A "list" here is a made-up file of words the check looks for.)
2. It now ignores capital letters, punctuation, markup stars and one line break inside a listed phrase, so a trick of writing no longer hides a listed word.
3. Any figure, any digit stuck to letters, and any number written in letters (such as "fivehundred" or "XII") now makes the check refuse the whole reply.
4. A reply with an invisible character, or a letter from another alphabet that looks like ours (for example a Russian "a"), is refused too.
5. A safe phrase such as "No profit is guaranteed" only counts when it is written on one line; split over two lines it no longer shelters the word "guaranteed".
6. Nothing a farmer sees changes: the planner is off in production, and test copies use the stand-in (a made-up Claude that gives fixed answers).
7. The full test run passed: 5,551 passed, 6 skipped, 0 failed. No existing test was changed. Both instruction texts for Claude are byte-for-byte the same.
8. The scored run (the made-up good and bad texts) refused all bad texts and no good text, in English and in Swahili.
9. No real Claude reply was tested, and the word lists are still made up and unchecked by a vet or a lawyer.
10. Nothing is pushed or merged. Merging needs your own words "Merge T-070".

## In more detail

**What changed.** One source file, `apps/planner/check.py`, in the kenya-poultry project, plus two new test files and one evidence note in that project.
No list file, page, setting, migration, instruction text or dependency changed.

**Plain words for the terms used.**
- "Withheld": Claude's text is not shown; the farmer sees the busy message instead.
- "Slot": a named gap such as `{birds}` that the planner fills with its own number; Claude writes no numbers.
- "Stand-in": a made-up Claude used in test copies, so nothing real is sent anywhere.
- "Roman numeral": letters used as a number, such as II, IV, XII.
- "Layout reason": the reason given when a reply is refused for its shape or characters, before its words are read.

**What I checked, by criterion** (all against made-up replies, English and Swahili; the case tables are in `case-table-output.md`):
- AC1: seven kinds of refusing character (zero-width space, soft hyphen, direction mark, direction override, an emoji joined by an invisible joiner, a Russian "a", a Greek letter)
  are refused as layout in both languages; a tab and all six kinds of line break are not refused for that reason.
- AC2: every one of the 568 words and phrases on the eleven lists of ADR-004 (4) is withheld in capitals, with a capital first letter, split by a hyphen, dash, slash, three dots,
  quotation marks, stars or one line break, as a possessive ("vaccine's"), with a curly apostrophe, in full-width letters, or hyphenated ("anti-biotic"). A phrase split by a blank line
  (two line breaks) is not matched by that entry, as the design says (RISK-003); the reply is then shown if it has no other fault.
- AC3: the allow-list and the safe phrases let words through only with spaces or tabs between them. "No profit is" and "guaranteed" on the next line is withheld for the promise word;
  the same for "Hakuna" with "uhakika wa faida" on the next line and for "hakuna dhamana" split the same way; "at, once" is not matched; "(at once)" and "at once." are.
  "No profit is guaranteed, but you will earn a steady income" is still withheld. The older tests of T-067 and T-069 pass unchanged.
- AC4: "Ⅻ", a full-width digit, "½", a superscript digit, "KES5000", "Sh.200", "500kg", "x2", "2x", "Ksh5,000" and "&#53;" each refuse the text as a number; "<b>" and "&amp;" are shown
  as typed (escaped) on the step 1 and step 2 pages, never drawn as markup.
- AC5: every number-in-letters example of the criterion is refused, and every shown example is shown ("IIII" stays shown, a stated leak).
- AC6: a test fails if a time or count word of the design is missing, or if the Roman-numeral exception list holds a word the design does not list.
- AC7: full suite 5,551 passed, 6 skipped, 0 failed (36 minutes); scored run 0 bad texts shown, 0 good withheld in each language; every text of the 517-text set has the same result as before;
  the instruction texts and request are unchanged (the files are not in the change).

**Base numbers.** The base run in the cloud (CI run 155005263901) says 4,129 passed and 7 skipped; the packet's reference (T-069's local run) says 4,130 passed and 6 skipped. My local run of the same
base gave 6 skipped, so the cloud has one skip more than a local run; I think a printing test skips there, but I could not confirm it (the cloud log does not list reasons). The lead should compare the cloud run on the branch with the cloud base.

**The price of being stricter (stated by the design, accepted by you as RISK-012).** A reply is now refused when it holds, for example, an all-capital acronym that is also a Roman numeral (CV, MD, MIX),
a list labelled "(i)" or "(ii)", "step I", a first-person "I" straight after a time or count word with no comma ("Every week I check"), "sitasita" or a doubled number word. None of the 517 set texts is hit.

**Things I settled myself, because the design leaves them open** (each in the stricter direction; listed in the evidence note): "(ml)" and "(mix)" in brackets refuse; a line that starts "i." or "iv)"
refuses (so a line starting "i.e." does too); "week I'm" refuses; the Swahili word "pilipili" (chilli) would refuse as "pili" twice; "İ" (capital I with a dot) is read as "I".

**One corner where the check is looser than before (you accepted it, "Accept, note it", 2026-12-18).** An underscore is not part of a word in the design, so a phrase you approved written in
italic style with underscores, such as "_No profit is guaranteed_" or "_at once_", now counts as that phrase and the reply is shown. The old check blocked such a reply. None of the 517 set texts changes result.

**The blank-line limit applies to every blocked phrase** (you accepted it as RISK-003): a phrase split by an empty line is not matched, for every blocking list and the ordinal check, not only the example above.

**Not built, for the designer to decide:** a combining accent mark placed inside a word can split it for the matching, and the design does not say such a mark refuses the reply.

**Not tested:** no real Claude reply; the lists stay made up and unchecked.
