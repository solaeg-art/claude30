# Review - design pass 035

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 035
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v036
Candidate-hash: sha256:3f59b8495b28ead50af50093644ee3bef0bd5dd7fba05301056cde6fc5be9838
Inputs: .discovery/I-002/baselines/design/v036/. I read MANIFEST.md in full. In 04-system-design.md I read lines 1-45, 1245-1284 (picture state list and the whole failure table), 2125-2154 (the design-019 to design-032 findings tables, including the new "Review design-034 findings") and 2399-2470 ("Readiness for design review"), and searched for "pass 037", "F-093", "Unknown cost" (lines 898-907), "nothing recorded" and "unless a picture came back". To find what changed, I compared the v036 manifest fingerprints with the v035 MANIFEST.md only, and read nothing else from v035. From the approved requirements v041 (cited by the v036 manifest), I searched 02-requirements.md for FR-025's failed-request assumption (line 2811). I also read .discovery/_toolkit/roles/architecture-reviewer.md, CLAUDE.md, .discovery/pex.config and .discovery/I-002/reviews/design-034.md in full; design-034 was used for its finding and closure table. The Candidate-hash comes from the lead's dispatch. I had no shell and could not recompute it. The v036 manifest gives Previous v035 sha256:d94dd79d..., which matches design-034's Candidate-hash, and Parent-requirements v041 sha256:4119337e..., unchanged.
Verdict: PASS
Residual-risks: this review accepts none. RISK-217 (pass-035 wording) and RISK-228 still await komy's decision as risk-owner.

## Summary for the lead

**What v036 is.** Compared with v035, only `04-system-design.md` changed. Every other artifact, `05-data-and-risk.md` and every ADR included, is byte-identical. The parent requirements are still v041. This is designer pass 037, the rework after design-034 (F-093).

**What is right.**
- **F-093 is fixed.** The failure table's picture-request rows now carry the "Unknown cost" rule word for word: nothing recorded unless the answer's `usage` shows a charge, which is recorded as its real cost and settled like any picture, under the one rule if the rest falls short. This now applies to:
  - HTTP 429 and 5xx (line 1267)
  - the lasting refusals, 401, 403, billing, quota, usage limit and unknown status (line 1268), which design-034 did not ask for but which the same rule covers
  - content refusal (line 1269)
- The bad-bytes row (line 1270) now says its billed cost is settled like any picture, under the one rule.
- These rows now agree with FR-025 v041's assumption ("refused, timed out or unusable"), 04 "Unknown cost" (lines 898-904), ADR-019 (5) and VER-216 (9). My search found no "unless a picture came back" left anywhere in the candidate.
- The no-answer row (most-cost hold recorded as estimated), the picture-answer row (excess, overrun, missing `usage`) and the admission row (no hold, nothing recorded) are unchanged and consistent with "Money rules".

**New findings:** none.

**Observations (not defects):**
- "Readiness for design review" (04 lines 2465-2469) ends at pass 036 and does not mention pass 037. The header and the "Review design-034 findings" table record pass 037, so nothing is lost. The lead can have it added in any later pass.
- The release-checklist note from design-032 to design-034 still stands. The production release must carry komy's confirmed KES hold and limit, not the pre-SPIKE USD 0.043 or KES 6.
- RISK-217's title and Statement still lead with the pre-pass-035 framing ("the third picture no longer fits"). The Treatment is current. komy should read the Treatment when he decides.
- design-030's optional VER-003 observation is still optional and has not been taken up.

**Items for the lead, not design defects.** Before design approval:
- komy answers Q-197.
- komy, as risk-owner, accepts RISK-012 and RISK-003 in their pass-031 wording.
- komy approves the two drawing lines.
- komy, as risk-owner, decides on RISK-217 (pass-035 wording) and RISK-228.

Before the first real sending, komy confirms the KES picture hold and the per-plan limit (Q-219, Q-220).

A PASS here means only that this reviewer found no open design defect. It approves nothing and accepts no risk. Design approval and the risk decisions remain komy's.

## Findings

None new in this pass.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; v036 changes only 04's failure rows, header and findings table, and does not reopen it. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; v036 does not reopen it. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; v036 does not reopen it. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; v036 does not reopen it. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; v036 does not reopen it. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; v036 does not reopen it. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; v036 does not reopen it. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; v036 does not reopen it. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; v036 does not reopen it. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; v036 does not reopen it. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; v036 does not reopen it. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; v036 does not reopen it. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; v036 does not reopen it. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; v036 does not reopen it. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v036 does not reopen it. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v036 does not reopen it. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v036 does not reopen it. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v036 does not reopen it. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v036 does not reopen it. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v036 does not reopen it. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v036 does not reopen it. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v036 does not reopen it. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v036 does not reopen it. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; v036 does not reopen it. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; v036 does not reopen it. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; v036 does not reopen it. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; v036 does not reopen it. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; v036 does not reopen it. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; v036 does not reopen it. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; v036 does not reopen it. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; v036 does not reopen it. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; v036 does not reopen it. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; v036 does not reopen it. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; v036 does not reopen it. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; v036 does not reopen it. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; v036 does not reopen it. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; v036 does not reopen it. |
| F-050 | 009 | withdrawn | Closed this way in design-010 to design-034; v036 does not reopen it. |
| F-051 | 009 | withdrawn | Closed this way in design-010 to design-034; v036 does not reopen it. |
| F-052 | 009 | withdrawn | Closed this way in design-010 to design-034; v036 does not reopen it. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 are byte-identical in v036. Not reopened. |
| F-054 | 010 | fixed | ADR-019 and ADR-021 are byte-identical in v036. Not reopened. |
| F-055 | 010 | fixed | ADR-017 is byte-identical in v036. Not reopened. |
| F-056 | 010 | fixed | ADR-019 is byte-identical in v036. Not reopened. |
| F-057 | 010 | fixed | ADR-020 is byte-identical; the picture state list (04 lines 1247-1254) is unchanged. Not reopened. |
| F-058 | 010 | fixed | ADR-022 is byte-identical in v036. Not reopened. |
| F-059 | 010 | fixed | ADR-021 is byte-identical in v036. Not reopened. |
| F-060 | 010 | fixed | ADR-020 is byte-identical in v036. Not reopened. |
| F-061 | 010 | fixed | ADR-020 is byte-identical in v036. Not reopened. |
| F-062 | 010 | fixed | ADR-023 is byte-identical in v036. Not reopened. |
| F-063 | 011 | fixed | ADR-019 is byte-identical; the 7-day release rows (04 lines 1283-1284) are unchanged. Not reopened. |
| F-064 | 011 | fixed | The admission row (04 line 1274) and ADR-019 (5) are unchanged. Not reopened. |
| F-065 | 011 | fixed | ADR-019 and ADR-007 are byte-identical in v036. Not reopened. |
| F-066 | 011 | fixed | ADR-021 is byte-identical in v036. Not reopened. |
| F-067 | 011 | fixed | The loop-hang row (04 line 1275) is unchanged; ADR-020 is byte-identical. Not reopened. |
| F-068 | 011 | fixed | ADR-014 is byte-identical in v036. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 are byte-identical in v036. Not reopened. |
| F-070 | 012 | fixed | ADR-019 is byte-identical in v036. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 are byte-identical in v036. Not reopened. |
| F-072 | 016 | fixed | ADR-004 is byte-identical in v036. Not reopened. |
| F-073 | 018 | fixed | ADR-011 is byte-identical in v036. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 are byte-identical in v036. Not reopened. |
| F-075 | 022 | fixed | ADR-018 is byte-identical; 04 "Rollback" is outside the pass-037 change list. Not reopened. |
| F-076 | 024 | fixed | ADR-004 is byte-identical in v036. Not reopened. |
| F-077 | 024 | fixed | ADR-004 is byte-identical in v036. Not reopened. |
| F-078 | 024 | fixed | ADR-004 is byte-identical in v036. Not reopened. |
| F-079 | 025 | fixed | ADR-004 is byte-identical in v036. Not reopened. |
| F-080 | 026 | fixed | ADR-004 is byte-identical in v036. Not reopened. |
| F-081 | 027 | fixed | ADR-004 is byte-identical in v036. Not reopened. |
| F-082 | 028 | fixed | ADR-004 is byte-identical in v036. Not reopened. |
| F-083 | 028 | fixed | ADR-004 and 05 are byte-identical in v036. Not reopened. |
| F-084 | 029 | fixed | ADR-004 is byte-identical in v036. Not reopened. |
| F-085 | 031 | fixed | 04 "Unknown cost" (lines 898-907) and the picture-answer row (line 1272) are unchanged; ADR-019 is byte-identical. Not reopened. |
| F-086 | 031 | fixed | 05 is byte-identical, so VER-216 (8) is unchanged. Not reopened. |
| F-087 | 032 | fixed | ADR-020 is byte-identical in v036. Not reopened. |
| F-088 | 032 | fixed | The "Money settings" row and flow 17 are outside the pass-037 change list. Not reopened. |
| F-089 | 032 | fixed | ADR-019 and 05 are byte-identical in v036. Not reopened. |
| F-090 | 033 | fixed | ADR-019 and 05 (VER-220) are byte-identical in v036. Not reopened. |
| F-091 | 033 | fixed | The picture state list (04 lines 1247-1254) is unchanged; flows 3 and 11 are outside the pass-037 change list. Not reopened. |
| F-092 | 033 | fixed | 05 is byte-identical, so VER-216 (3), VER-210 and the failure-mode row are unchanged. Not reopened. |
| F-093 | 034 | fixed | 04 failure-table rows for 429/5xx (line 1267) and content refusal (line 1269) now say nothing is recorded unless the answer's `usage` shows a charge, which is recorded as its real cost and settled like any picture, under the one rule if the rest falls short. This matches FR-025 v041's assumption, "Unknown cost", ADR-019 (5) and VER-216 (9). The lasting-refusal row (line 1268) gets the same clause, and the bad-bytes row (line 1270) now settles its billed cost like any picture. "Review design-034 findings" records the resolution. |
