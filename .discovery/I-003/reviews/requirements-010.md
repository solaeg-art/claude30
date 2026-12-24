# Review - requirements pass 010

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 010
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v013
Candidate-hash: sha256:dfe1fc0720445ac79c088f43e23a09d73e357bcffd3bbbc3d395a4b164d03855
Inputs: .discovery/I-003/baselines/requirements/v013/. I read MANIFEST.md in full. In artifacts/02-requirements.md I read the header rework notes (lines 60 to 89), "Hold end states" rules 1 to 10 (lines 395 to 514), the "extends" rows E11 to E23, BR-008, FR-020, NFR-001, VER-019 and the PQ-80 list around item (6), after searching the file for "extends", "Q-103", "F-050", "NFR-001" and "VER-019". In artifacts/00-brief.md I read the Money bullet and the no-show wait paragraph (lines 165 to 229) and searched for Q-103. In artifacts/01-stakeholders.md I read the glossary rows from "Check-in" to "Kenya build" and the whole source register (lines 55 to 109). I only listed the evidence files and did not open them. I also used .discovery/_toolkit/roles/independent-challenger.md, .discovery/_toolkit/templates/initiative/REVIEW.md and CLAUDE.md. Of the earlier reviews I used reviews/requirements-009.md, which raised F-050 and records how F-001 to F-049 were closed. The dispatch context included copies of the owner's messages to the coordinator ("Approve all") and a memory index about standing approvals for another initiative (I-002). I did not use them, and they do not approve this candidate. I did not read drafts/, git history or the initiative-level MANIFEST.md. I have no Bash tool, so I could not recompute the aggregate hash (the value above is the one the dispatch gave) and could not run verify-evidence.sh. Because I worked from the parts of v013 that changed and the nodes that cite the wait, this pass judges the whole candidate on that basis. It does not re-read every node line by line again.
Verdict: PASS
Residual-risks: none

## Findings

No new findings.

## Notes (not findings)
- F-050 is fixed in every place it named. Rule 3 now lists the 24-hour no-show wait next to the "extends" rows and says it "counts as an extension for every 'only' list". NFR-001's Measure, VER-019 items (2), (3) and (5), FR-020's Statement, the brief's "in these cases only" list and the "Hold" glossary row all name the wait, and so does PQ-80 item (6), which covers how extensions combine. A build that keeps the home held through the wait now passes NFR-001 and VER-019.
- FR-020 oracle (5) names E23 and E22 as periods when no other renter can reserve, but not the wait. Oracle (3) and the reference to rule 3 already cover the wait, and BR-008 oracle (1) and VER-019 (2) state it outright, so I did not raise this as a finding. Naming the wait there too would keep the oracles parallel.
- Carried from pass 009 and still true: BR-008 cites Q-103 and SRC-036 in its oracle (1) and Assumptions, but its Source line still stops at SRC-035. The E5 landlord money timing still needs R-32 to show that both 24-hour periods are the same moment.
- Carried and still true: SRC-036 records only "Approve all" as komy's own words, plus a "framing kept as is" clause that the question did not ask. The register row says so. This review cannot see whether verify-evidence.sh has been run for SRC-035 or SRC-036. R-20, R-30 and R-31 still sit under "Readings awaiting komy's confirmation", and PQ-81 is still worded as a question. The register rows Q-029, Q-043, Q-055, Q-080 and Q-085 are still open although they are settled in substance. These are for the lead to tidy up.
- PASS means only that no finding blocks komy's decision. It is not an approval, and komy must still approve the requirements themselves.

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
| F-026 | 004 | fixed | Closed in pass 005. Not reopened; PQ-80 item (6) now also covers the no-show wait. |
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
| F-048 | 008 | fixed | Closed in pass 009. The leftover "only" list in the brief is now fixed under F-050. |
| F-049 | 008 | fixed | Closed in pass 009. Not reopened. |
| F-050 | 009 | fixed | Rule 3 adds the 24-hour no-show wait to what moves the hold end and says it counts as an extension for every "only" list. NFR-001's Measure, VER-019 (2), (3) and (5), FR-020's Statement, the brief's "in these cases only" list and the "Hold" glossary row now include the wait, and the home stays held for the renter past 72 hours while the wait runs. |
