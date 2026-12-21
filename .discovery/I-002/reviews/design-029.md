# Review - design pass 029

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 029
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v030
Candidate-hash: sha256:95a68a3fd73d25ab0260f18c8fc360b35be9fb53c2dc30bbc168245aaffd7e2b
Inputs: .discovery/I-002/baselines/design/v030/ (MANIFEST.md in full; adr/ADR-004.md in full; 04-system-design.md lines 1-25, 1930-1954 and 2170-2209, plus a search for "Roman", "run-together", "sitasita", "F-082", "F-083", "design-028" and "pass 030" across the candidate's artifacts; 05-data-and-risk.md lines 380-424). To find which artifacts changed, I compared the v030 manifest fingerprints with the v029 MANIFEST.md, as design-028 did with v028; I read nothing else from v029. Also .discovery/_toolkit/roles/architecture-reviewer.md; .claude/agents/pex-architecture-reviewer.md; .discovery/_toolkit/SYSTEM.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/I-002/reviews/design-028.md in full, used for its closure table, findings and observations. The initiative MANIFEST.md was too large to read whole, and this pass did not need it. I did not reread requirements v035 because design-028 had already checked the FR-003, NFR-006 and RISK-003 passages this pass relies on, and the candidate's parent is still v035 sha256:9b298bf9.... I took the Candidate-hash from the lead's dispatch. I had no shell, so I could not recompute it. The v030 manifest gives its previous version as v029 sha256:547e545d..., which matches design-028's Candidate-hash.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. The acceptances listed below under "Items for the lead" are still outstanding.

## Summary for the lead

**What v030 is.** The rework of v029 after design-028 (F-082, F-083). Going by the manifest fingerprints, only `04-system-design.md`, `05-data-and-risk.md` and `adr/ADR-004.md` changed. Every other artifact is byte-identical to v029, and the parent requirements are still v035.

**What is right.**
- **F-082 is fixed.** ADR-004 (3.0) "Figures" now applies the figure test to the reply as received, before any normalisation, and every character that was a number stays a figure in every copy. VER-003 holds "Sell in week Ⅻ.".
- **F-083 is fixed.** The designer took the first option design-028 offered and withholds both forms:
  - a word made wholly of two or more number words of one language;
  - a standard-form Roman numeral of two or more letters written in capitals, or in lower or mixed case unless it is on a fixed list of 26 exception words;
  - a single "I", "V" or "X" directly after a fixed time or count word;
  - any numeral used as a list label.

  Both fixed sets can change only in the withholding direction. The narrower forms still let through are named in RISK-003, and the refusal cost is named in ADR-004 and RISK-012. Good and bad texts are added for each language. I checked the exception list against everyday English and Swahili words made only of the letters I, V, X, L, C, D and M. I found no common word missing from it that is a standard numeral, apart from the rare Swahili "mvi" ("grey hair") and lower-case "cv". Neither needs a finding.
- **design-028's RISK-012 observation is taken up.** The RISK-012 row now states the whole-reply refusals of passes 029 and 030 in plain words, the emoji joiner included. 04 "Readiness for design review" and 05 now ask komy to accept RISK-012 and RISK-003 in their pass-030 wording.

**One new low finding.**
- **F-084:** rule (c) for a single "I" lets any withholding gap, a comma included, stand between the time or count word and the "I". So it also refuses everyday first-person sentences such as "For a small flock, I suggest ..." and "Every few days, I would check ...". The stated refusal cost names only "step I", so the RISK-012 cost komy is asked to accept is incomplete.

Details are under Findings.

**Observations (not defects):**
- **Case wording.** (3.0) "Case" still says that *every* match ignores upper and lower case. Rules (ii) (a) and (b) deliberately depend on case ("written all in capitals" against "lower or mixed case"). The intent is clear from (ii), but a builder reading (3.0) literally would find the two in conflict. A short "except (ii) (a) and (b)" would remove the doubt. The same sentence could also say that the exception list is matched after case folding, so "Mix" at a sentence start counts as "mix".
- **Lettered lists.** Rule (ii) (d) also refuses a list lettered a, b, c ... once it reaches "i." or "v." at a line start. This sits within the stated "(i)" cost and is unlikely in short replies. It is mentioned only so the tester recognises it in VER-039.
- **Earlier observations still apply,** as design-021 to design-028 list them.

**Items for the lead, not design defects.** These are as 04 lines 2200-2208 list them. Before design approval:
- komy answers Q-197 by approving or changing the ADR-004 (4) wording.
- komy, as risk-owner, accepts the RISK-012 and RISK-003 rows in their pass-030 wording (05 lines 397-401, 408, 417). F-084 may change the RISK-012 wording again.
- komy approves the two drawing lines named in 04 "Readiness for design review", unless the lead finds his record elsewhere.

This review approves nothing and accepts no risk.

## Findings

### F-084 - [low] The single-"I" rule refuses ordinary first-person sentences after a time or count word, a cost that is not stated
- Where: `adr/ADR-004.md` Decision (3.0) "Numbers in letters that are not number words" (ii) (c): a single "I", "V" or "X" "standing directly (a withholding gap only) after a time or count word", including the fixed words "week", "weeks", "day", "days", "month", "months", "year", "years", "step", "flock", "batch", "house", "part" and others. Also (3.0) "Gaps between the words of one match", where a withholding gap includes "commas, colons and semicolons" and one line break. Also (3.0) "Refusal cost, stated for RISK-012" and its closing sentence, "None of these is expected in an explanation Claude writes in plain words". Also the `05` RISK-012 row, "What remains" (line 417), which lists "step I" and no other case.
- Problem: Case folding applies, and the gap may hold a comma, so rule (c) refuses every sentence in which first-person "I" follows one of those words. Examples:
  - "For a small flock, I suggest ..."
  - "Every few days, I would check the drinkers."
  - "Each week I check ..."
  - "In your house, I recommend ..."
  - "Over the years, I ..."

  In none of these is "I" a numeral. The design itself expects Claude to write first-person "I": its own good text is "I suggest you mix the feed well.". But the stated cost names only "step I", and the claim that none of these refusals is expected in a plain-words explanation does not hold for this construction. No good text tests it.
- Why it matters: This is an honest-tradeoffs and RISK-012 issue. komy is asked to accept the RISK-012 row on a cost list that leaves out its most likely new refusal. It is the same kind of problem as F-083, pointing the other way. It is low because the reply is withheld, not wrongly shown, and VER-039 would report each case.
- Requested change: One of the following.
  - Narrow rule (c) for the letter "I" so that a numeral label after a time or count word still refuses, while first-person "I" after a comma, or when used as the subject of a sentence, does not. For example, allow only spaces or tabs between the word and the "I", and do not refuse the "I" when it begins a clause. Add, for each language where it applies, a good text that must be shown ("For a small flock, I suggest you clean the drinkers.") beside a bad text ("Sell in week I.").
  - Or keep the rule as it is, and state this cost accurately in ADR-004's "Refusal cost" and in the RISK-012 row, with the good text above recorded as a text the check refuses, so that VER-039 and komy see it.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v030. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v030. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v030. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v030. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v030. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v030. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v030. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v030. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v030. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v030. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v030. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v030. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v030. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v030. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v030. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v030. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v030. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v030. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v030. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v030. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v030. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v030. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v030. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v030. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v030. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v030. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v030. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v030. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v030. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v030. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v030. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v030. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v030. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v030. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v030. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v030. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v030. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-028; not reopened by v030. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-028; not reopened by v030. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-028; not reopened by v030. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 byte-identical in v030. Not reopened. |
| F-054 | 010 | fixed | ADR-021 byte-identical in v030. Not reopened. |
| F-055 | 010 | fixed | ADR-017 byte-identical in v030. Not reopened. |
| F-056 | 010 | fixed | ADR-019 byte-identical in v030. Not reopened. |
| F-057 | 010 | fixed | ADR-020 byte-identical in v030. Not reopened. |
| F-058 | 010 | fixed | ADR-022 byte-identical in v030. Not reopened. |
| F-059 | 010 | fixed | ADR-021 byte-identical in v030. Not reopened. |
| F-060 | 010 | fixed | ADR-020 byte-identical in v030. Not reopened. |
| F-061 | 010 | fixed | ADR-020 byte-identical in v030. Not reopened. |
| F-062 | 010 | fixed | ADR-023 byte-identical in v030. Not reopened. |
| F-063 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v030. Not reopened. |
| F-064 | 011 | fixed | ADR-019 and ADR-020 byte-identical in v030. Not reopened. |
| F-065 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v030. Not reopened. |
| F-066 | 011 | fixed | ADR-021 byte-identical in v030. Not reopened. |
| F-067 | 011 | fixed | ADR-020 byte-identical in v030. Not reopened. |
| F-068 | 011 | fixed | ADR-014 byte-identical in v030; 04 changed only for the design-028 rework. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 byte-identical in v030. Not reopened. |
| F-070 | 012 | fixed | ADR-019 byte-identical in v030. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 byte-identical in v030. Not reopened. |
| F-072 | 016 | fixed | ADR-004 "Outcome and reasons" still returns the first reason that applies, in a stated order, and the check stops there. Not reopened. |
| F-073 | 018 | fixed | ADR-011 byte-identical in v030. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 byte-identical in v030. Not reopened. |
| F-075 | 022 | fixed | ADR-018 byte-identical in v030; 04 "Rollback" not in the pass-030 change list. Not reopened. |
| F-076 | 024 | fixed | ADR-004 (3.0) and (3.3) (b) still allow at most one line break in a withholding gap between a marker and its ordinal or time word; the two-line bad texts per language remain in the NFR-006 set and VER-003. |
| F-077 | 024 | fixed | ADR-004 "Outcome and reasons" still gives one reason per v035 VER-039 category in one order, with the lone-value reason last. |
| F-078 | 024 | fixed | ADR-004 (3.2) unchanged in substance; the dose-word fixture stays in VER-003. |
| F-079 | 025 | fixed | ADR-004 (3.3) (b) keeps the closeness rule; the good and bad pairs per language remain. |
| F-080 | 026 | fixed | ADR-004 (3.0) still folds case for every match except, by implication, the new Roman-numeral case rules (see observation); the capitalised sentence-start bad texts per language remain. |
| F-081 | 027 | fixed | ADR-004 (3.0) "Figures" unchanged in substance for joined figures; the "KES5000" and "500kg" bad texts per language remain. |
| F-082 | 028 | fixed | ADR-004 (3.0) "Figures": the figure test runs on the reply as received, before normalisation, and a number character stays a figure in every copy; VER-003 holds "Sell in week Ⅻ.". |
| F-083 | 028 | fixed | ADR-004 (3.0) "Numbers in letters that are not number words" withholds run-together number words and standard Roman numerals in letters, with a fixed exception list that can only shrink and a fixed time and count word list that can only grow; the remaining forms are named in RISK-003 (05 line 408); the refusal cost is stated in ADR-004 and RISK-012 (05 line 417); bad and good texts per language are in the NFR-006 set and VER-003. One unstated part of the cost is a new matter (F-084). |
