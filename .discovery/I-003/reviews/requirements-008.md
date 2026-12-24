# Review - requirements pass 008

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 008
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v011
Candidate-hash: sha256:bb88ff5b8f7f85e9e66fa49454325197ad52cc6a37eed85005bceea7de1649df
Inputs: .discovery/I-003/baselines/requirements/v011/. I read MANIFEST.md, artifacts/02-requirements.md and artifacts/00-brief.md in full, and artifacts/evidence/SRC-035.md in full. In artifacts/01-stakeholders.md I read the glossary and source register (lines 55 to 106) after searching it for SRC-032, SRC-034, SRC-035 and Q-100 to Q-102. The other evidence files I only listed. I also used .discovery/_toolkit/roles/independent-challenger.md, .discovery/_toolkit/templates/initiative/REVIEW.md and CLAUDE.md. Of the earlier reviews, I used reviews/requirements-007.md (the source of F-042 to F-047 and of the closure state of F-001 to F-041) and the header of reviews/requirements-006.md. The dispatch context included copies of the owner's messages to the coordinator ("Approve all") and a memory index about standing approvals for another initiative (I-002). I did not use them, and they do not approve this candidate. I did not read drafts/, git history or the initiative-level MANIFEST.md. I have no Bash tool. So I could not recompute the aggregate hash (the value above is the one the dispatch gave), and I could not run verify-evidence.sh, which SRC-035 asks the lead to run.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-048 - [medium] The brief still says Q-100, Q-101 and Q-102 are open, but the requirements apply komy's answers to them
- Where: artifacts/00-brief.md. In the Money bullet: "reading R-32, awaiting komy's confirmation in Q-100" and "Waiting for komy (Q-101, blocking): ... either (A) ... or (B) ...". In the "Service targets and phones" bullet: "what share of plays must meet that, and what 'typical 4G' is, are still to be asked (PQ-102)". In the Question status table: the Q-101 row ("open, blocking") and the Q-100 row ("open, non-blocking"). In the paragraph under that table: "One new non-blocking question is proposed ...: PQ-102". The list of source answers at the top also stops at SRC-034. Compare 02-requirements.md: the header note, rules 4 and 9, rows E5 and E7, FR-029, NFR-012, VER-060, PQ-100 and PQ-102 Status, and "Proposed questions" ("Q-100, Q-101 and Q-102 ... are answered and applied"). Compare also 01-stakeholders.md: the Check-in glossary row and source register row SRC-035, both already updated.
- Problem: F-042 asked for the brief to be updated for the amendment, and that has been done. But SRC-035 (answers of 2026-12-24) was applied to 02-requirements.md and 01-stakeholders.md and not to the brief. So the brief still offers komy a choice between options A and B, which komy has already made, and calls the NFR-012 pass line unasked.
- Why it matters: komy is non-technical and re-approves from the brief. As written, the brief tells komy that a blocking question is still open, and that the outcome of a late check-in made without signal is undecided. That contradicts the requirements komy is asked to approve, and it repeats the drift F-042 was raised to stop.
- Requested change: Bring the brief in line with SRC-035. State option A as decided: E5 and E7 are not final, and no money or strike moves, until the 24-hour window closes. Mark R-32 and R-33 as confirmed, and give the NFR-012 pass line (9 of 10 plays, mid-range Android phone, about 5 megabits per second). Update the Question status table and the paragraph under it for Q-100, Q-101 and Q-102, and add SRC-035 to the list of sources.

### F-049 - [low] Option A (Q-101) does not say whether the home stays held during the 24-hour wait, or which row applies when a late record shows both people were present
- Where: 02-requirements.md "Hold end states" rule 4 (the Q-101 paragraph), rule 9, and rows E5 and E7 ("Hold ends: 30 minutes after the confirmed time"). Also BR-008 oracle (1) ("A reserved home cannot be reserved by anyone else while its hold runs"), the Owner time limits row "Refund sent: 3 days from the outcome being recorded", FR-029 oracle (3), VER-044 (2), CON-007 and VER-056.
- Problem: Under option A, E5 and E7 are not final for 24 hours. During that time a late check-in or "I'm here" "still decides which row applies". The candidate does not say three things. (a) Whether the hold, and the block on new reservations, carries on through those 24 hours. The "Hold ends" cell still reads "30 minutes after the confirmed time". (b) Which row applies when the late record shows that both people were present. That would be neither E5 nor E7, so it could be E13 at the hold end, or the renter's verdict row, and the hold end may already have passed. (c) Whether "recorded", for the 3-day refund in E7, means the provisional moment at 30 minutes or the final moment 24 hours later.
- Why it matters: Suppose the home is freed at 30 minutes and a second renter reserves it. If a late record then revives the first renter's case, the home is held for two renters at once and two fees are tied to it. Nothing in the table settles that. CON-007 and VER-056 would send such a path back to komy before design approval, which is why this is low rather than medium. But it is cheaper to state now whether the home stays held.
- Requested change: State whether the home stays held, with no new reservations, until E5 or E7 is final, and what row applies when a late record shows both were present. If you treat this as timing mechanics, mark it explicitly as a design input (CON-007 or PQ-80), and make clear that a double hold is not an allowed outcome. Say which moment the 3-day refund in E7 counts from.

## Notes (not findings)
- The R-20, R-32 and R-33 tables still sit under the heading "Readings awaiting komy's confirmation", although the text says they are confirmed. The PQ-100 question text also points to that heading. Moving them to the confirmed section would read more cleanly.
- The "Hold" glossary row in 01-stakeholders.md lists only some of the "extends" rows. It leaves out E21 (24-hour extension), E22 (open report) and E16 (c) (outage). This is cosmetic, because the table is the authority, but the row could point to rule 3.
- SRC-035 notes that the Q-101 question said "no money moves", while the approved answer says "no money or strike moves". The candidate applies the answer wording, which is correct. As in earlier rounds, three answers were approved in one bundled "Approve all" of the lead's wording.
- The register rows Q-029, Q-043, Q-055, Q-080 and Q-085 are still open although later answers settle them in substance. The candidate says so plainly, for the lead to close.
- NFR-011 now gives 3 hours 36 minutes for a 30-day month and 3 hours 43 minutes for a 31-day month. Both figures are correct.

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
| F-026 | 004 | fixed | Closed in pass 005. Not reopened. |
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
| F-040 | 006 | withdrawn | Withdrawn in pass 007 because F-042 carried it. The substance is now fixed: the brief's Money bullet says the landlord gets the fee after a match on both signatures, at the end of the 5 signing days with only the landlord signed, or when a report the renter made is found false, and that the landlord gets it 24 hours later in E5 and E13. |
| F-041 | 006 | fixed | Closed in pass 007 in substance. The "six review passes" remainder is now fixed: CON-007 and RISK-020 count five passes, requirements-001 to requirements-005. |
| F-042 | 007 | fixed | The brief now states the amendment's scope and the two changed outcomes, the 10-minute confirmation, the reversal, the outage shift, the grace and the new deletion clock, E24, the wider E15, the 24-hour landlord-money wait, NFR-011 to NFR-013, CON-008, and an updated Question status table. The F-040 sentence is fixed. The brief has not taken in the later SRC-035 answers; that is raised separately as F-048. |
| F-043 | 007 | fixed | komy answered Q-101, option A (SRC-035). The answer is applied in rules 4 and 9, E5, E7, FR-029 and its oracle (3), R-32 and VER-044 (2), and rule 4's exception list names it. A smaller gap left by option A is raised as F-049. |
| F-044 | 007 | fixed | FR-020 now lists E16 (c) and cites SRC-032 (Q-093), and its oracle (2) starts the hold only on payment confirmed within 10 minutes. Rule 2 names the "no hold" kind for E16 (a). |
| F-045 | 007 | fixed | All listed places are updated. FR-022 cites Q-092 for R-20. FR-035 points to E24. FR-005 treats Q-029 as settled by Q-095. PQ-80 has a status that cites Q-088, Q-089 and Q-091. RISK-019 cites Q-088. BR-014 has the post-grace clock. CON-007 lists the 10 minutes and both 24-hour limits. BR-007 oracle (1) and FR-003 oracle (3) take in the grace. The pass count is corrected. |
| F-046 | 007 | fixed | The header note and the "Hold end states" text now say that the amendment is wider than Q-099, and they name the two changed outcomes (Q-090 and Q-098). They also say that no recorded answer shows komy agreeing to the wider scope as such. The brief and SRC-034's register row say the same. |
| F-047 | 007 | fixed | NFR-011 gives 3 h 36 min for 30 days and 3 h 43 min for 31 days. NFR-012 has a pass share and a definition of "typical 4G" from Q-102 (SRC-035). VER-060 covers Qatar before its launch, marked pending RN-05. |
