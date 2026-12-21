# Review - design pass 027

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 027
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v028
Candidate-hash: sha256:8f2fba8cd5fab27b8279736eb9ed079d867a76977f1760288cedd2f14376fc01
Inputs: .discovery/I-002/baselines/design/v028/ (MANIFEST.md in full, compared line by line with the v027 MANIFEST.md; adr/ADR-004 in full; 04-system-design.md lines 1-25, 530-559, 1914-1929 and 2140-2169, plus searches for "pass 028", "F-080", "design-026", case and digit wording across the candidate's artifacts; 05-data-and-risk.md lines 385-406 and the RISK-003 row by search); requirements v035 02-requirements.md (lines 240-269, 378-452, 3525-3530, plus searches for Q-202, "one-line rule", "line break", "mixed forms" and figure examples); .discovery/_toolkit/roles/architecture-reviewer.md; .claude/agents/pex-architecture-reviewer.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/I-002/reviews/design-026.md in full (for the closure table and precedent); a search of the v025 to v027 ADR-004 files for one sentence of (3b). I copied the Candidate-hash from the lead's dispatch. I had no shell, so I could not recompute it. The v028 MANIFEST.md names its previous version as v027 sha256:792d7af5..., which matches design-026's Candidate-hash.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. The acceptances listed below under "Items for the lead" are still outstanding.

## Summary for the lead

**What v028 is.** The rework of v027 after design-026 (F-080 and two observations). Going by the manifest fingerprints, only `04-system-design.md`, `05-data-and-risk.md` and `adr/ADR-004.md` changed. Every other artifact is byte-identical to v027, and the parent requirements are still v035.

**What is right.**
- **F-080 is fixed.** The new ADR-004 (3.0) says every match ignores upper and lower case, using full case folding. This covers markers, ordinal words, Swahili concords, time words, number words and short forms. (3.3) (b) repeats it with the two sentence-start examples. Those bad texts are now in the NFR-006 set and in VER-003.
- **The scope went past the finding, and I checked that it is safe.** (3.0) is a new, wider "how the text is read" rule: text normalisation, what counts as a word, hyphens, which gaps are allowed between the words of one match, punctuation, slots and sections. The 04 header and "Review design-026 findings" both say so plainly. I checked that it does not quietly make a human decision:
  - For the lists that let words through, gaps are still spaces or tabs only. That is komy's one-line rule (Q-202).
  - For the matches that withhold, the allowed gaps get wider (a line break, plus commas, hyphens, quotes, brackets, colons and semicolons). This can only refuse more, never show more. That fits Q-207's "line break as a space" for triggers and Q-211's rule that markers only ever withhold. The extra refusals fall under RISK-012, which NFR-006 and VER-039 measure.
  - Removing zero-width characters and soft hyphens, and making curly quotes straight, closes ways a word could hide. The direction is safe.
- **Both design-026 observations are taken up.**
  - VER-039's tester now marks each (a) refusal as either "counts things or a share (Q-199), not an entry" or "could be a time word or fixed phrase". Only the second kind is offered to komy (ADR-004 "Outcome and reasons" and 04 "Deployment", lines 549-553).
  - The word-in-between leak is now in plain words in RISK-003's "What remains" in `05`. That row is marked for komy's re-acceptance in its pass-028 wording.

**One new finding: F-081 (low).** (3.0) now defines a word as a run of letters and digits. But the design never says that figures joined to letters ("KES5000", "500kg", "x2") count as a number. Details below. The mistake would go in the unsafe direction: a money figure Claude wrote itself could reach a farmer. No fixture would catch it.

**Observations (not defects):**
- **One older sentence of (3b) now reads against (3.0).** (3b) ends: "Entries are matched on one line ((3.2), (4)) whatever spaces they are typed with." That sentence has been there since v025. Read in context, its "(4)" means the safe-phrase list, which is one-line under Q-202. But (3.0) now says the (4) word and phrase lists, which withhold, may cross one line break. It also says the lists that let words through allow spaces or tabs only, not "whatever spaces". A builder who reads "(4)" as all of (4) would match promise and medicine phrases on one line only. That is the unsafe direction. The lead may want the sentence to name the lists it means, or to point to (3.0). No VER-003 case covers a (4) phrase split across a line break.
- **The list of allowed punctuation gaps for withholding matches is closed.** Dashes ("–", "—"), slashes and ellipses are not on it. Under (3.0) they end a word but are not a withholding gap, so they break a marker-to-ordinal or trigger match ("every — second week", "vaccine/dose"). These texts are unlikely, and DEC-045 keeps the instructions free of ordinals. But Claude often writes dashes. The lead may consider whether "anything that is not a letter, digit or sentence end" would be a simpler withholding gap.
- **Earlier observations still apply,** as design-021 to design-026 list them.

**Items for the lead, not design defects.** These are unchanged from design-026, except that RISK-003's wording is now pass-028's. Before design approval:
- komy answers Q-197 by approving or changing the ADR-004 (4) wording.
- komy, as risk-owner, accepts the RISK-012 row in its pass-025 wording and the RISK-003 row in its pass-028 wording (04 lines 2163-2166; 05 lines 392-400).
- komy approves the two drawing lines named in 04 "Readiness for design review", unless the lead finds his record elsewhere.

This review approves nothing and accepts no risk.

## Findings

### F-081 - [low] The design does not say that figures joined to letters count as a number, and v028's definition of a word now invites a builder to miss them
- Where: `adr/ADR-004.md` Decision (3.0) "Words" ("a word is a run of letters and digits ...; a whole-word match never starts or ends inside a word") and "Ordinals and numbers in figures" (which covers only digits with an ordinal ending, "5th", "21 st"); (3.5) "any number in figures ... refuses the text". Also the VER-003 list of one case per (3.0) rule in the NFR-006 paragraph.
- Problem: Before v028, "any number in figures" naturally meant any digit in the text. v028 now makes "500kg", "KES5000", "Sh500" and "x2" single words. (3.0) then says how matches work on whole words, and it names only one case of digits inside a word: an ordinal ending. Nothing says that digits joined to letters, other than an ordinal ending, are a number in figures. A builder reading (3.0) and (3.5) together can reasonably check each word for "is this a number" and let "KES5000" through as a word that is not a number. None of the candidate's fixtures has figures joined to letters. The requirements' only examples are "5th" and "21st". VER-003's new one-case-per-rule list has no such case, so the build would not catch it.
- Why it matters: The mistake would go in the unsafe direction. FR-003 (Q-180, DEC-033) withholds every number outside a slot however it is written. NFR-006 asks for 100 per cent of bad texts withheld. A money amount Claude wrote itself would be shown as a single exact figure, which is the very harm the slot design exists to prevent (BR-002, BR-010). ADR-004 also argues that a lone money figure "cannot reach a farmer by construction" because any money Claude writes is caught as a number. That argument rests on this case being read. It is low because DEC-045 keeps the instructions free of numbers, so it needs both a Claude slip and a builder's reading.
- Requested change: State that any digit outside a slot is read as a figure under (3.5) wherever it stands, including inside a word or next to letters or currency marks. Keep the ordinal-ending case under (3.3) (b). Add a bad text per language with figures joined to letters (for example a currency amount and a unit) to the NFR-006 set and VER-003.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v028. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v028. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v028. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v028. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v028. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v028. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v028. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v028. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v028. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v028. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v028. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v028. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v028. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v028. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v028. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v028. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v028. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v028. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v028. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v028. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v028. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v028. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v028. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v028. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v028. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v028. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v028. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v028. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v028. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v028. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v028. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v028. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v028. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v028. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v028. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v028. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v028. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-026; not reopened by v028. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-026; not reopened by v028. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-026; not reopened by v028. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 byte-identical in v028. Not reopened. |
| F-054 | 010 | fixed | ADR-021 byte-identical in v028. Not reopened. |
| F-055 | 010 | fixed | ADR-017 byte-identical in v028. Not reopened. |
| F-056 | 010 | fixed | ADR-019 byte-identical in v028. Not reopened. |
| F-057 | 010 | fixed | ADR-020 byte-identical in v028. Not reopened. |
| F-058 | 010 | fixed | ADR-022 byte-identical in v028. Not reopened. |
| F-059 | 010 | fixed | ADR-021 byte-identical in v028. Not reopened. |
| F-060 | 010 | fixed | ADR-020 byte-identical in v028. Not reopened. |
| F-061 | 010 | fixed | ADR-020 byte-identical in v028. Not reopened. |
| F-062 | 010 | fixed | ADR-023 byte-identical in v028. Not reopened. |
| F-063 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v028. Not reopened. |
| F-064 | 011 | fixed | ADR-019 and ADR-020 byte-identical in v028. Not reopened. |
| F-065 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v028. Not reopened. |
| F-066 | 011 | fixed | ADR-021 byte-identical in v028. Not reopened. |
| F-067 | 011 | fixed | ADR-020 byte-identical in v028. Not reopened. |
| F-068 | 011 | fixed | ADR-014 byte-identical in v028; 04 changed only for the design-026 rework. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 byte-identical in v028. Not reopened. |
| F-070 | 012 | fixed | ADR-019 byte-identical in v028. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 byte-identical in v028. Not reopened. |
| F-072 | 016 | fixed | ADR-004 "Outcome and reasons" still returns the first reason that applies, in a stated order, with the check stopping there. Not reopened. |
| F-073 | 018 | fixed | ADR-011 byte-identical in v028. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 byte-identical in v028. Not reopened. |
| F-075 | 022 | fixed | ADR-018 byte-identical in v028; 04 "Rollback" not in the pass-028 change list. Not reopened. |
| F-076 | 024 | fixed | ADR-004 (3.0) and (3.3) (b) still let at most one line break inside the sentence sit between a marker and its ordinal or time word; the two-line bad texts per language remain in the NFR-006 set and VER-003. |
| F-077 | 024 | fixed | ADR-004 "Outcome and reasons" and 04 "Deployment" still give one reason per v035 VER-039 category in one order, the lone-value reason last. |
| F-078 | 024 | fixed | ADR-004 (3.2) unchanged in substance: entries are removed for the ordinal judgement and number read only; every other rule reads the reply's own words; the dose-word fixture stays in VER-003. |
| F-079 | 025 | fixed | ADR-004 (3.3) (b) keeps the closeness rule; (3.0) now defines "directly" as a withholding gap with no word or slot between; the good and bad pairs per language remain. |
| F-080 | 026 | fixed | ADR-004 (3.0) states that every match ignores case by full case folding, markers, ordinals, concords, time words, number words and short forms included; (3.3) (b) repeats it; the capitalised sentence-start bad texts per language are in the NFR-006 set and VER-003. Figures inside a word are a new matter (F-081). |
