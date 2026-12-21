# Review - design pass 028

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 028
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v029
Candidate-hash: sha256:547e545d1e8ce18356e3e61c82492fe39f31a405066eecb3e9ae41b3ec52d1a1
Inputs: .discovery/I-002/baselines/design/v029/ (MANIFEST.md in full, compared line by line with the v028 MANIFEST.md; adr/ADR-004.md in full; 04-system-design.md lines 1-30, 1530-1569, 1920-1999 and 2165-2195, plus searches for "pass 029", "F-081", "design-027", "Roman" and "run-together" across the candidate's artifacts; 05-data-and-risk.md lines 385-409); requirements v035 02-requirements.md (FR-003 lines 2343-2357, NFR-006 lines 2787-2797, RISK-003 lines 2896-2905, plus a search for Roman numerals and run-together forms); .discovery/_toolkit/roles/architecture-reviewer.md; .claude/agents/pex-architecture-reviewer.md; CLAUDE.md; .discovery/I-002/reviews/design-027.md in full (for the closure table, its finding and observations). I copied the Candidate-hash from the lead's dispatch. I had no shell, so I could not recompute it. The v029 MANIFEST.md names its previous version as v028 sha256:8f2fba8c..., which matches design-027's Candidate-hash.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. The acceptances listed below under "Items for the lead" are still outstanding.

## Summary for the lead

**What v029 is.** The rework of v028 after design-027 (F-081 and two observations), plus the designer's own search of ADR-004 (3.0) to (4) for unclear rules that could let text through. Going by the manifest fingerprints, only `04-system-design.md`, `05-data-and-risk.md` and `adr/ADR-004.md` changed. Every other artifact is byte-identical to v028, and the parent requirements are still v035.

**What is right.**
- **F-081 is fixed.** ADR-004 (3.0) "Figures" says that every character Unicode counts as a number is a figure wherever it stands outside a slot. This includes figures inside a word and figures joined to letters, units or currency marks ("KES5000", "500kg", "x2"). An ordinal ending stays under (3.3) (b). Every other figure refuses under (3.5). Bad texts with figures joined to letters are in the NFR-006 set and VER-003 for both languages.
- **Both design-027 observations are taken up.**
  - (3b) now names the lists. Lists that let words through match within one line. Withholding entries, all of (4) included, may cross one line break. VER-003 has a case for a (4) phrase split across a line break.
  - A withholding gap is now any run of characters that are not letters, digits or a sentence end, with at most one line break. Dashes, slashes, ellipses and markup are included.
- **I checked that the designer's own additions only withhold.** The additions are:
  - control, format and direction characters and non-Latin letters refuse the reply as layout;
  - withholding matches read an NFKC copy (a standard Unicode form that turns full-width letters, ligatures and similar look-alikes into their plain letters and digits);
  - apostrophes end a word, and hyphenated compounds are also read joined;
  - a quote after a full stop does not end a sentence, and an ellipsis never does;
  - the build derives the money mark on slots, and an unknown source counts as money;
  - the ordinal list is add-only;
  - step openers let words through only at the start of a sentence or line;
  - the build refuses an ordinal-phrase entry that holds a time word;
  - the page shows the text escaped, so markup is never rendered.

  Each of these narrows what passes. None lets text through that v028 would have withheld.
- **The new leaks are named openly to komy.** RISK-003's "What remains" and the readiness text now list Roman numerals in letters and run-together number words, so they are not hidden. My concern is the reason given for them (F-083).

**Two new low findings.**
- **F-082:** Roman-numeral characters are named as figures, but the number read runs on the NFKC copy, where those characters become ordinary letters.
- **F-083:** The design lets Roman numerals in letters and run-together number words through. It does so on a stated cost that is not accurate for run-together number words and only partly accurate for Roman numerals. This also goes against the design's own "settle unclear details in the withholding direction" rule.

Details are under Findings.

**Observations (not defects):**
- **New refusals that block the whole reply are not named in RISK-012.** The new layout refusals block the whole reply, not one sentence. Examples are any format character (the joiner inside emoji such as the farmer emoji is one) and any letter from another script. They fall under RISK-012, and VER-039 reports them under the layout reason. But the RISK-012 row komy is asked to accept is still in its pass-025 wording and does not mention them. The lead may want the row, or the plain-words paragraph, to say so. If emoji are a real risk, the instructions could also ask Claude for none.
- **Earlier observations still apply,** as design-021 to design-027 list them.

**Items for the lead, not design defects.** These are unchanged from design-027, except that RISK-003's wording is now pass-029's. Before design approval:
- komy answers Q-197 by approving or changing the ADR-004 (4) wording.
- komy, as risk-owner, accepts the RISK-012 row in its pass-025 wording and the RISK-003 row in its pass-029 wording (04 lines 2186-2190; 05 lines 392-401, 407). F-083 may change the RISK-003 wording again.
- komy approves the two drawing lines named in 04 "Readiness for design review", unless the lead finds his record elsewhere.

This review approves nothing and accepts no risk.

## Findings

### F-082 - [low] Roman-numeral characters are called figures, but the number read runs on a copy where they have become letters
- Where: `adr/ADR-004.md` Decision (3.0) "Normalised copies" (matches that withhold read the NFKC copy) and "Figures" ("every character Unicode counts as a number (... Roman-numeral characters) is a figure"); (3.5) "The number read then runs on what is left of the NFKC copy". Also the VER-003 list of one case per (3.0) rule, which names "a full-width digit and a fraction character" but no Roman-numeral character.
- Problem: NFKC turns the Roman-numeral characters into plain Latin letters. For example, U+216B "Ⅻ" becomes "XII" and U+2171 "ⅱ" becomes "ii". These characters are Latin script, so the non-Latin-letter refusal does not catch them either. (3.5) reads the NFKC copy. There, the character the "Figures" rule names is no longer a character Unicode counts as a number. Read literally, the number read never sees it. Other number characters survive NFKC as digits ("½" becomes "1⁄2", superscript and circled digits become plain digits), so this affects only the Roman-numeral characters.
- Why it matters: The design's own text promises the opposite, in the unsafe direction. No fixture would catch it. It is low because Claude rarely writes these characters.
- Requested change: State that the figure test runs on the text before NFKC (the NFC copy), or that any character that was a number before normalisation stays a figure. Add a VER-003 case with a Roman-numeral character.

### F-083 - [low] Roman numerals in letters and run-together number words are let through on an overstated cost, against the design's own withholding rule
- Where: `05-data-and-risk.md` RISK-003 row, "What remains" (line 407: "... which no word list can tell from ordinary words without refusing many harmless replies"); `04` "Review design-027 findings" (designer's search row) and "Readiness for design review" (lines 2188-2190); `adr/ADR-004.md` (3.0), whose opening says "every unstated detail is settled in the withholding direction".
- Problem: FR-003 says a number is a number "however it is written", in words included. NFR-006 asks for 100 per cent of bad texts withheld. The design leaves two forms uncaught. The stated reason for both is that catching them would refuse many harmless replies. That is not accurate for run-together number words and only partly accurate for Roman numerals:
  - **Run-together number words.** A rule that refuses a word made wholly of number words ("fivehundred", "twentyfive", "miatano", "elfumbili") refuses almost no ordinary words. The few exceptions I can think of are rare, such as the Swahili "sitasita" ("hesitate"). VER-039 and NFR-006's good texts would measure that cost.
  - **Roman numerals in letters.** The refusal cost comes mainly from the pronoun "I" and a handful of short words that happen to be valid numerals ("mix", "di", "mi"). A Roman numeral of two or more letters standing as its own word, or as a list label ("(ii)", "week XII"), can be withheld with a short stated exception list at small cost.

  So the design has chosen between a leak (RISK-003) and refusals (RISK-012) on komy's behalf. The cost it gives him for that choice is overstated. This choice is not hidden, because komy is asked to accept the row. But his acceptance would rest on an inaccurate reason.
- Why it matters: Honest tradeoffs, and FR-003 coverage. A "must" requirement is narrowed on the designer's judgement. The design's own (3.0) principle points the other way. It is low because Claude rarely writes either form.
- Requested change: One of the following.
  - Withhold words made wholly of number words in both languages, and Roman numerals of two or more letters standing as a word or list label (with any exceptions stated). Add bad texts per language to the NFR-006 set and VER-003, and remove these forms from RISK-003's "What remains".
  - If the designer judges the refusal cost to be real, state the cost accurately and put the choice to komy as a question in "Questions for komy", rather than inside the risk row.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v029. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v029. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v029. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v029. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v029. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v029. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v029. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v029. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v029. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v029. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v029. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v029. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v029. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v029. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v029. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v029. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v029. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v029. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v029. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v029. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v029. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v029. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v029. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v029. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v029. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v029. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v029. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v029. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v029. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v029. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v029. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v029. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v029. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v029. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v029. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v029. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v029. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-027; not reopened by v029. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-027; not reopened by v029. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-027; not reopened by v029. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 byte-identical in v029. Not reopened. |
| F-054 | 010 | fixed | ADR-021 byte-identical in v029. Not reopened. |
| F-055 | 010 | fixed | ADR-017 byte-identical in v029. Not reopened. |
| F-056 | 010 | fixed | ADR-019 byte-identical in v029. Not reopened. |
| F-057 | 010 | fixed | ADR-020 byte-identical in v029. Not reopened. |
| F-058 | 010 | fixed | ADR-022 byte-identical in v029. Not reopened. |
| F-059 | 010 | fixed | ADR-021 byte-identical in v029. Not reopened. |
| F-060 | 010 | fixed | ADR-020 byte-identical in v029. Not reopened. |
| F-061 | 010 | fixed | ADR-020 byte-identical in v029. Not reopened. |
| F-062 | 010 | fixed | ADR-023 byte-identical in v029. Not reopened. |
| F-063 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v029. Not reopened. |
| F-064 | 011 | fixed | ADR-019 and ADR-020 byte-identical in v029. Not reopened. |
| F-065 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v029. Not reopened. |
| F-066 | 011 | fixed | ADR-021 byte-identical in v029. Not reopened. |
| F-067 | 011 | fixed | ADR-020 byte-identical in v029. Not reopened. |
| F-068 | 011 | fixed | ADR-014 byte-identical in v029; 04 changed only for the design-027 rework. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 byte-identical in v029. Not reopened. |
| F-070 | 012 | fixed | ADR-019 byte-identical in v029. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 byte-identical in v029. Not reopened. |
| F-072 | 016 | fixed | ADR-004 "Outcome and reasons" still returns the first reason that applies, in a stated order, with the check stopping there. Not reopened. |
| F-073 | 018 | fixed | ADR-011 byte-identical in v029. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 byte-identical in v029. Not reopened. |
| F-075 | 022 | fixed | ADR-018 byte-identical in v029; 04 "Rollback" not in the pass-029 change list. Not reopened. |
| F-076 | 024 | fixed | ADR-004 (3.0) and (3.3) (b) still allow at most one line break inside the sentence in a withholding gap between a marker and its ordinal or time word; the two-line bad texts per language remain in the NFR-006 set and VER-003. |
| F-077 | 024 | fixed | ADR-004 "Outcome and reasons" still gives one reason per v035 VER-039 category in one order, with the lone-value reason last. |
| F-078 | 024 | fixed | ADR-004 (3.2) unchanged in substance: entries are removed for the ordinal judgement and number read only; every other rule reads the reply's own words; the dose-word fixture stays in VER-003. |
| F-079 | 025 | fixed | ADR-004 (3.3) (b) keeps the closeness rule; "directly" is still a withholding gap with no word or slot between; the good and bad pairs per language remain. |
| F-080 | 026 | fixed | ADR-004 (3.0) still folds case for every match of either kind; the capitalised sentence-start bad texts per language remain. |
| F-081 | 027 | fixed | ADR-004 (3.0) "Figures" makes every number character a figure wherever it stands outside a slot, inside a word or joined to letters, units or currency marks; ordinal endings stay under (3.3) (b); bad texts per language ("KES5000", "500kg"; "KSh5000", "50kg") are in the NFR-006 set and VER-003. Roman-numeral characters lost in the NFKC copy are a new matter (F-082). |
