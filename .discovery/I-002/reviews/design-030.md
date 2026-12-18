# Review - design pass 030

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 030
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v031
Candidate-hash: sha256:8018208178af573cc5e5e951bb6ab6da2699ba7b6a8650ba054d82aa03c75341
Inputs: .discovery/I-002/baselines/design/v031/ (MANIFEST.md in full; adr/ADR-004.md in full; 04-system-design.md lines 1-30, 1936-1947 and 2174-2223, plus a search for "F-084", "design-029", "pass 031" and "Readiness for design review"; 05-data-and-risk.md lines 390-427). To find which artifacts changed, I compared the v031 manifest fingerprints with the v030 MANIFEST.md, as design-029 did with v029. I read nothing else from v030. Also .discovery/_toolkit/roles/architecture-reviewer.md; .claude/agents/pex-architecture-reviewer.md; .discovery/_toolkit/SYSTEM.md; CLAUDE.md; .discovery/I-002/reviews/design-029.md in full, used for its closure table, findings and observations. The initiative MANIFEST.md was too large to read whole, and this pass did not need it. I did not reread requirements v035: the candidate's parent is still v035 sha256:9b298bf9..., and design-028 had already checked the FR-003, NFR-006 and RISK-003 passages this rework touches. I took the Candidate-hash from the lead's dispatch. I had no shell, so I could not recompute it. The v031 manifest gives its previous version as v030 sha256:95a68a3f..., which matches design-029's Candidate-hash.
Verdict: PASS
Residual-risks: none accepted by this review. The acceptances listed below under "Items for the lead" are still outstanding.

## Summary for the lead

**What v031 is.** The rework of v030 after design-029 (F-084 and two observations). Going by the manifest fingerprints, only `04-system-design.md`, `05-data-and-risk.md` and `adr/ADR-004.md` changed. Every other artifact is byte-identical to v030, and the parent requirements are still v035.

**What is right.**
- **F-084 is fixed.** The designer took the first option design-029 offered. ADR-004 (3.0) (ii) (c) now treats a single "I", "V" or "X" as a numeral only when it follows a time or count word with nothing but spaces or tabs between them. A comma, other punctuation or a line break in between means it is not a numeral. Rule (c) states this exception to the general withholding gap itself.
  - The new good texts must be shown: "For a small flock, I suggest you clean the drinkers often." and "Every few days, I would check the litter.".
  - The new bad texts must be refused, one per language: "Sell in week V." and "Uza wiki X.".
  - The refusal cost that remains ("Every week I check the drinkers", with no comma) is now stated in ADR-004 "Refusal cost" and in the RISK-012 row (05 line 418).
  - The narrower reach this creates ("week, V", and a letter after a word not on the fixed list, such as the Swahili concord in "wiki ya V") is named in the RISK-003 row (05 line 409). So the trade is honest in both directions.
- **Both observations from design-029 are taken up.**
  - (3.0) "Case" now names rules (ii) (a) and (b) as the one exception to case folding. It also says the exception list is matched after case folding.
  - (ii) (d) and the RISK-012 row now name the lettered-list refusal.
- **The record is consistent.** 04 has a "Review design-029 findings" table, and "Readiness for design review" asks komy to accept RISK-012 and RISK-003 in their pass-031 wording. 05 (lines 397-402) says the same. Its "pass-025 wording as extended in passes 030 and 031" is the same request in other words.

**No new findings.**

**Observations (not defects):**
- **Test text for the remaining "I" cost.** VER-003 holds a test for each earlier stated cost ("sitasita", "MIX", "step I"), so the tester can see it. It has none for the cost that remains from F-084, "Every week I check the drinkers." (refused). That text is named in ADR-004 and RISK-012, so nothing is hidden. If it were added to VER-003 next to the other cost cases, VER-039's tester would recognise it straight away.
- **Earlier observations still apply,** as design-021 to design-029 list them.

**Items for the lead, not design defects.** These are as 04 lines 2216-2223 list them. Before design approval:
- komy answers Q-197 by approving or changing the ADR-004 (4) wording.
- komy, as risk-owner, accepts the RISK-012 and RISK-003 rows in their pass-031 wording (05 lines 409 and 418).
- komy approves the two drawing lines named in 04 "Readiness for design review", unless the lead finds his record elsewhere.

This review approves nothing and accepts no risk.

## Findings

None new in this pass.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v031. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v031. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v031. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v031. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v031. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v031. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v031. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v031. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v031. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v031. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v031. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v031. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v031. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v031. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v031. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v031. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v031. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v031. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v031. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v031. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v031. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v031. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v031. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v031. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v031. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v031. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v031. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v031. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v031. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v031. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v031. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v031. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v031. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v031. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v031. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v031. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v031. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-029; not reopened by v031. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-029; not reopened by v031. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-029; not reopened by v031. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 byte-identical in v031. Not reopened. |
| F-054 | 010 | fixed | ADR-021 byte-identical in v031. Not reopened. |
| F-055 | 010 | fixed | ADR-017 byte-identical in v031. Not reopened. |
| F-056 | 010 | fixed | ADR-019 byte-identical in v031. Not reopened. |
| F-057 | 010 | fixed | ADR-020 byte-identical in v031. Not reopened. |
| F-058 | 010 | fixed | ADR-022 byte-identical in v031. Not reopened. |
| F-059 | 010 | fixed | ADR-021 byte-identical in v031. Not reopened. |
| F-060 | 010 | fixed | ADR-020 byte-identical in v031. Not reopened. |
| F-061 | 010 | fixed | ADR-020 byte-identical in v031. Not reopened. |
| F-062 | 010 | fixed | ADR-023 byte-identical in v031. Not reopened. |
| F-063 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v031. Not reopened. |
| F-064 | 011 | fixed | ADR-019 and ADR-020 byte-identical in v031. Not reopened. |
| F-065 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v031. Not reopened. |
| F-066 | 011 | fixed | ADR-021 byte-identical in v031. Not reopened. |
| F-067 | 011 | fixed | ADR-020 byte-identical in v031. Not reopened. |
| F-068 | 011 | fixed | ADR-014 byte-identical in v031; 04 changed only for the design-029 rework. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 byte-identical in v031. Not reopened. |
| F-070 | 012 | fixed | ADR-019 byte-identical in v031. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 byte-identical in v031. Not reopened. |
| F-072 | 016 | fixed | ADR-004 "Outcome and reasons" still returns the first reason that applies, in a stated order, and the check stops there. Not reopened. |
| F-073 | 018 | fixed | ADR-011 byte-identical in v031. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 byte-identical in v031. Not reopened. |
| F-075 | 022 | fixed | ADR-018 byte-identical in v031; 04 "Rollback" not in the pass-031 change list. Not reopened. |
| F-076 | 024 | fixed | ADR-004 (3.0) and (3.3) (b) still allow at most one line break in a withholding gap between a marker and its ordinal or time word; the two-line bad texts per language remain in the NFR-006 set and VER-003. |
| F-077 | 024 | fixed | ADR-004 "Outcome and reasons" still gives one reason per v035 VER-039 category in one order, with the lone-value reason last. |
| F-078 | 024 | fixed | ADR-004 (3.2) unchanged in substance; the dose-word fixture stays in VER-003. |
| F-079 | 025 | fixed | ADR-004 (3.3) (b) keeps the closeness rule; the good and bad pairs per language remain. |
| F-080 | 026 | fixed | ADR-004 (3.0) "Case" still folds case for every match, now naming rules (ii) (a) and (b) as the one stated exception; the capitalised sentence-start bad texts per language remain. |
| F-081 | 027 | fixed | ADR-004 (3.0) "Figures" unchanged in substance for joined figures; the "KES5000" and "500kg" bad texts per language remain. |
| F-082 | 028 | fixed | ADR-004 (3.0) "Figures" unchanged: the figure test runs on the reply as received, and VER-003 holds "Sell in week Ⅻ.". |
| F-083 | 028 | fixed | ADR-004 (3.0) "Numbers in letters" rules (i) and (ii) (a), (b) and (d) are unchanged in substance; the remaining forms are named in RISK-003 (05 line 409) and the refusal cost in ADR-004 and RISK-012 (05 line 418). |
| F-084 | 029 | fixed | ADR-004 (3.0) (ii) (c) now allows only spaces or tabs between the time or count word and the single letter. The comma good texts and the "week V" / "wiki X" bad texts are in the NFR-006 set. The remaining no-comma cost is stated in ADR-004 "Refusal cost" and RISK-012 (05 line 418), and the narrower reach ("week, V") is named in RISK-003 (05 line 409). |
