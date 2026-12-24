# Review - requirements pass 012

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 012
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v015
Candidate-hash: sha256:e72e646e204bcc05a6f2181d30dfdcdb6b88a89d340563cdab1b42ab8d937535
Inputs: .discovery/I-003/baselines/requirements/v015/. I compared its MANIFEST.md with the v014 MANIFEST.md: every evidence file has the same hash, and only artifacts/00-brief.md, artifacts/01-stakeholders.md and artifacts/02-requirements.md changed. I read evidence/SRC-039.md in full. In artifacts/02-requirements.md I read the header amendment notes (lines 1 to 131), the owner time limits table, rules 1 to 14 and every row of "Hold end states" with its ordering notes (lines 380 to 679), the R-30 to R-33 readings, FR-020, FR-029, NFR-001, VER-019 and VER-020. I also searched the whole candidate for C24, PQ-113, "dispute", "both were present", "stands when" and "05-data-and-risk". In artifacts/00-brief.md I read lines 20 to 80 and 185 to 214. In artifacts/01-stakeholders.md I read the "Hold" glossary row and the SRC-039 register row. I also used .discovery/_toolkit/roles/independent-challenger.md, .discovery/_toolkit/templates/initiative/REVIEW.md and CLAUDE.md. Of the earlier reviews I used reviews/requirements-011.md, which records how F-001 to F-050 were closed, and the finding headings and verdict lines of requirements-001 to requirements-010. The dispatch context included copies of the owner's messages to the coordinator ("Keep them", "Approve all", "Later release") and a memory index about standing approvals for another initiative (I-002). I did not use them, and they do not approve this candidate. I did not read drafts/, git history, the initiative-level MANIFEST.md or the design's 05-data-and-risk.md. I have no Bash tool, so I could not recompute the aggregate hash (the value above is the one the dispatch gave) or run verify-evidence.sh. The unchanged nodes were judged in earlier passes. This pass re-checks the whole candidate through the changed text and every node that lists hold extensions.
Verdict: PASS
Residual-risks: none

## Findings

### F-054 - [low] The "normal hold end stands when later" part of C24 cites approved text that the evidence does not contain
- Where: artifacts/02-requirements.md, rule 3 (ii) closing sentences and the owner time limits row for C24, against evidence/SRC-039.md (PQ-113 lines) and the SRC-039 row in artifacts/01-stakeholders.md.
- Problem: F-052 asked for the "later of" wording to be named as a reading of Q-113. Instead, rule 3 says "the PQ-113 (a) text komy approved (05-data-and-risk) adds that the normal hold end stands when it is later". SRC-039 quotes the PQ-113 question and komy's approved answer, and neither has that clause. Both say only "the hold ends 3 hours after that decision". SRC-039 also says komy approved C24 "as worded in the answer cell", and that it does not show the content of 05-data-and-risk. The register row does say that the requirements take the PQ-113 text from 05-data-and-risk, so the gap is disclosed. But rule 3 still states it as approved, not as a reading.
- Why it matters: The clause decides a real outcome. If support finds both present early in a hold, it is the difference between a hold that runs to its normal end and one that ends 3 hours later. The clause fits Q-103, where a viewing found to be done carries on as a normal viewed hold, so the reading is sensible. It is still the one place where the candidate claims an owner approval its own evidence does not show.
- Requested change: Do one of two things. Either add the PQ-113 (a) text from 05-data-and-risk as quoted evidence, or name the clause as a reading of Q-113 that is consistent with Q-103 and let komy confirm it when approving. This does not block komy's decision, because the clause is visible to komy in rule 3 and in the time limits row.

## Notes (not findings)
- F-051 is fixed. FR-029 now says that a dispute holds the home only as rule 3 says, and that a dispute about any other record does not. Rule 3, FR-020, NFR-001, VER-019 (4) (with the E12 (a) example), the brief and the glossary all say the same. FR-029 repeats only (i) and (ii), not (iii). That is harmless because it points to rule 3, and (iii) is about restored records, not FR-029's records.
- F-052 is fixed on its substance. The time limits row, rule 3 (ii), FR-020, FR-029, NFR-001, VER-019 (4), the brief and the glossary all limit C24 to a hold still running and say that a hold that has already ended is never restarted. Rule 3 says that a "both present" decision made after the hold ended (for example during the Q-090 money wait in E5 or E13) starts no new hold, and that rule 11 and that wait settle its money. The "later of" sourcing is carried as F-054.
- Rule 3 defines "still running" for (ii) as a decision made during the no-show wait or under (i). It does not say whether C24 applies to a "both present" finding in the C25 restore case (iii). Rule 3 leaves "how two or more extensions, these included, combine in one hold" to the design (CON-007, PQ-80), so the design can settle it. It is not raised as a finding.
- F-053 is fixed. The glossary now puts "within 48 hours, or the renter is refunded" on the support-decision case and on the restore case only, which matches rule 3 (i) and (iii).
- Carried from pass 011 and still true: the BR-008 Source line does not cite SRC-036; CON-007's closing list of "extends" rows leaves out E21, which is covered earlier in the node; R-30 and R-31 (PQ-81) are still waiting for komy's confirmation; this review cannot see whether verify-evidence.sh has been run for SRC-039.
- PASS means only that no finding blocks komy's decision. komy must still approve the requirements, and this review does not do that for komy.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-002 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-003 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-004 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-005 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-006 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-007 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-008 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-009 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-010 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-011 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-012 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-013 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-014 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-015 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-016 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-017 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-018 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-019 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-020 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-021 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-022 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-023 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-024 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-025 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-026 | 004 | fixed | Closed in pass 005. Not reopened; every "only" list still names all extensions, C24 and C25 included. |
| F-027 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-028 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-029 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-030 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-031 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-032 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-033 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-034 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-035 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-036 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-037 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-038 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-039 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-040 | 006 | withdrawn | Withdrawn in pass 007 because F-042 carried it; the substance is fixed (brief Money bullet). Not reopened. |
| F-041 | 006 | fixed | Closed in pass 007 and confirmed in pass 008. Not reopened. |
| F-042 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-043 | 007 | fixed | Closed in pass 008 (Q-101, option A). Not reopened. |
| F-044 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-045 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-046 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-047 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-048 | 008 | fixed | Closed in pass 009. Not reopened. |
| F-049 | 008 | fixed | Closed in pass 009. Not reopened. |
| F-050 | 009 | fixed | Closed in pass 010. Not reopened. |
| F-051 | 011 | fixed | FR-029 now defers to rule 3 and says that a dispute about any other record does not hold the home. FR-020, NFR-001, VER-019 (4), the brief and the glossary agree. |
| F-052 | 011 | fixed | C24 is limited to a hold still running, a hold that has ended is never restarted, and a late "both present" decision settles money only. The "later of" sourcing is carried as F-054. |
| F-053 | 011 | fixed | The glossary now gives the 48-hour limit to the support-decision case and the restore case, matching rule 3 (i) and (iii). |
