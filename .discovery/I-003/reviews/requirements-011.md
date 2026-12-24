# Review - requirements pass 011

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 011
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v014
Candidate-hash: sha256:73d4572280e8a8012c2b45f730f973be39832dabb1de0a85402c7ad4c56902cd
Inputs: .discovery/I-003/baselines/requirements/v014/. I read MANIFEST.md and evidence/SRC-039.md in full. In artifacts/02-requirements.md I read the header amendment notes (lines 55 to 129), the owner time limits table, rules 1 to 14 and every row of "Hold end states" (lines 380 to 679), BR-008, FR-020, FR-021, FR-025, FR-029, NFR-001, NFR-009, CON-007, VER-019, VER-020, VER-054, VER-055, VER-056, PQ-80 and the closing amendment note, after searching for SRC-039, Q-109 to Q-114, C24, C25, C26 and every list of "extends" rows. In artifacts/00-brief.md I read lines 20 to 280 (amendment notes, Checking, Money, Accounts and data). In artifacts/01-stakeholders.md I read the "Hold" glossary row and the SRC-036 and SRC-039 register rows. I did not open the other evidence files. I also used .discovery/_toolkit/roles/independent-challenger.md, .discovery/_toolkit/templates/initiative/REVIEW.md and CLAUDE.md. Of the earlier reviews I used reviews/requirements-010.md, which records how F-001 to F-050 were closed. The dispatch context included copies of the owner's messages to the coordinator ("Keep them", "Approve all", "Later release") and a memory index about standing approvals for another initiative (I-002). I did not use them, and they do not approve this candidate. I did not read drafts/, git history or the initiative-level MANIFEST.md. I have no Bash tool, so I could not recompute the aggregate hash (the value above is the one the dispatch gave) or run verify-evidence.sh. This pass judges the whole candidate from the changed parts and every node that lists hold extensions or support limits. It does not re-read every node line by line again.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-051 - [medium] FR-029 holds the home during any disputed record, which is wider than rule 3 (i)
- Where: artifacts/02-requirements.md, FR-029 Statement (last clause), against "Hold end states" rule 3 (i), NFR-001 Measure and VER-019 (5).
- Problem: FR-029 says "either party may dispute a record, and the support team decides within 48 hours (NFR-009), the home staying held for the renter meanwhile". It sets no condition. FR-029's records decide E5, E6, E7, E12, E13, E14 and E21, so this keeps the home held while any of those records is disputed. Rule 3 (i), FR-020, NFR-001, VER-019 (4) and the "Hold" glossary row add only one case: a disagreement about E5 or E7 that is raised before the no-show wait ends. VER-019 (5) says nothing else moves the end.
- Why it matters: Suppose a builder follows FR-029 and keeps the home held while the renter disputes an E12 (a) record after the hold ended at the 24-hour mark. That build fails NFR-001 and VER-019 (5). It could also hold a home that another renter has since reserved, which rule 4 forbids. The planner would have to choose which node is right.
- Requested change: Narrow FR-029's clause to the case in rule 3 (i), or point to rule 3 instead of restating it. Also say plainly that a dispute about any other record does not hold the home.

### F-052 - [medium] The C24 extension does not say it applies only to a hold that is still running
- Where: artifacts/02-requirements.md, rule 3 (ii), the owner time limits row "Hold after the support team decides that both people were at the viewing (design corner C24)", VER-019 (4), FR-029 and FR-020 Statement.
- Problem: C24 is written for any support decision that both people were at the viewing. It does not require the hold to be running when the decision is made. A disagreement about E5 can be raised after E5 is final, during the 24-hour wait for the landlord's money (Q-090), and E13 is also decided from check-in records with the same 24-hour wait. In both cases the hold has already ended and the home has been released. Read literally, C24 then restarts that hold for 3 hours. That clashes with rule 2 (an "extends" row only moves the end time of a running hold), with rule 4 (a double hold is not allowed), and with SRC-039, where C24 follows the "hold while support decides" case. The candidate also makes C24 "the later of its end and 3 hours after the decision", but komy's wording in SRC-039 is "the hold ends 3 hours after that decision". The change is sensible, because it never shortens a hold, but it is a reading and should be named as one.
- Why it matters: VER-019 (4) cannot pass or fail a decision made after the hold ended, and a design could restart a released hold.
- Requested change: State when C24 applies, for example only to a hold the home is still held for under rule 3 (i) or (iii). State what a "both present" decision does when the hold has already ended (the money outcome only, no new hold). Name the "later of" wording as a reading of Q-113.

### F-053 - [low] The "Hold" glossary row puts the 48-hour limit on the wrong two cases
- Where: artifacts/01-stakeholders.md, glossary row "Hold".
- Problem: The row ends "(the last two within 48 hours, or the renter is refunded)". The last two cases listed are the 3 hours after a "both present" decision (C24) and the restore case (C25). C24 has no 48-hour limit. The case that does have one, a disagreement raised before the no-show wait ends, is listed third from the end. Rule 3 gives the 48 hours or E20 to (i) and (iii).
- Why it matters: The glossary is the plain-language definition komy reads, and it gives the limit to the wrong cases.
- Requested change: Put the 48-hour limit on the support-decision case and the restore case, matching rule 3.

## Notes (not findings)
- The amendment is otherwise consistent. Every list of what moves the hold end names the three new extensions: rule 3, FR-020's Statement and oracle (5), NFR-001's Measure, VER-019 (4) and (5), CON-007, VER-056 (5), BR-008 oracle (1), PQ-80 item (6), the brief's "in these cases only" list and the glossary. E5 and E7 "Hold ends" match rule 3 (i), and E20, rule 11 and NFR-009 cover C25 with a refund and no strike. Q-109 is applied the same way in rule 10, E22, E5, E7, the brief and VER-054 (1). Q-110 is in the brief, CON-004 and VER-048. C26 is in FR-021, VER-020 (2) and the brief.
- Q-111 (support limits count every day, weekends included) appears in the owner time limits note, rule 11, E20, NFR-007, NFR-009, VER-021, VER-052, CON-007 and the brief. NFR-001's Measure lists the C25 case "within 48 hours or E20" but does not say these 48 hours also run every day. Rule 11 covers it.
- FR-025 (a) to (g) now spells out the 05-data-and-risk keeping periods. SRC-039 does not show what 05-data-and-risk proposed, so only the lead or komy can confirm that FR-025 matches it. The register row says so.
- Carried and still true: the BR-008 Source line cites SRC-039 (Q-114) but still not SRC-036, although its oracle (1) and its Assumptions cite Q-103. CON-007's closing list of "extends" rows leaves out E21, which is covered earlier in the same node as "the one-time 24-hour extension". R-30 and R-31 (PQ-81) are still waiting for komy's confirmation. This review cannot see whether verify-evidence.sh has been run for SRC-039.
- CHANGES_REQUESTED is not a rejection of the amendment's substance. PASS would mean only that no finding blocks komy's decision, and komy must still approve the requirements.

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
| F-026 | 004 | fixed | Closed in pass 005. Not reopened; PQ-80 item (6) now also covers the support-decision extensions, C24 and C25. |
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
| F-050 | 009 | fixed | Closed in pass 010. Not reopened; the new extensions are added beside the no-show wait in every list that names it. |
