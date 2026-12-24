# Review - requirements pass 009

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 009
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v012
Candidate-hash: sha256:13b51e164c5c874d251261be5644b1fde34f2242a7b0f1dd6c5f967e4823ae4c
Inputs: .discovery/I-003/baselines/requirements/v012/. I read MANIFEST.md, artifacts/00-brief.md and artifacts/evidence/SRC-036.md in full. In artifacts/02-requirements.md I read lines 1 to 880 (header notes, process, exceptions, "Hold end states", readings, BR-001 to BR-010) and the nodes FR-029, NFR-001, CON-007, VER-019, VER-044, VER-045, VER-054 to VER-060 and the "Proposed questions" section, after searching the file for Q-103, SRC-036, "72 hours" and the F-049 wording. In artifacts/01-stakeholders.md I read lines 50 to 109 (glossary and source register). The other evidence files I only listed. I also used .discovery/_toolkit/roles/independent-challenger.md, .discovery/_toolkit/templates/initiative/REVIEW.md and CLAUDE.md. Of the earlier reviews, I used reviews/requirements-008.md, which is the source of F-048 and F-049 and of the closure state of F-001 to F-047. The dispatch context included copies of the owner's messages to the coordinator ("Approve all") and a memory index about standing approvals for another initiative (I-002). I did not use them, and they do not approve this candidate. I did not read drafts/, git history or the initiative-level MANIFEST.md. I have no Bash tool. So I could not recompute the aggregate hash (the value above is the one the dispatch gave), and I could not run verify-evidence.sh, which SRC-036 asks the lead to run.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-050 - [medium] The "hold is longer only in these cases" lists and the 3-day hold checks leave out the 24-hour no-show wait that Q-103 added
- Where: 02-requirements.md "Hold end states" rule 3 ("moved only by the 'extends' rows E11, E14 (a), E16 (c), E21, E22 and E23"). NFR-001 Measure ("with no 'extends' row and no earlier 'ends' row, that moment is 72 hours after payment is confirmed; the end moves only through the 'extends' rows E11, E14 (a), E16 (c), E21, E22 and E23"). VER-019 items (2), (3) and (5) ("no other fact moves the end"). 00-brief.md, Money bullet: "The hold is longer in these cases only: a rejected mismatch alert, or an accepted viewing time after the hold; once by 24 hours ...; while a report of renting elsewhere is being checked; and after a match ...; and any hold deadline that falls while the app or the payment service is down ...". 01-stakeholders.md glossary row "Hold" ("extended only after ..."). Compare rule 4 (Q-103 paragraph), rows E5 and E7 ("Hold ends ... 24 hours after the 30-minute check-in window; the home stays held for the renter until then"), BR-008 oracle (1), FR-029 oracle (3), CON-007 and VER-056 (5).
- Problem: Under Q-103 the home stays held for the renter until E5 or E7 becomes final, which is 24 hours after the check-in window closes. With the 3-hour viewing buffer (Q-091), any viewing in roughly the last day of a hold pushes that moment past the 72-hour end. So this is a common case, not a rare corner. But E5 and E7 are "ends" rows, and rule 3, NFR-001 and VER-019 say that only the listed "extends" rows can move the end later; an "ends" row "can end the hold earlier". VER-019 (2) also lists the reasons a second renter is blocked and does not include this wait. The brief, which komy re-approves from, says the hold is longer "in these cases only" and does not name this one (it states the wait correctly a few lines later). The "Hold" glossary row also omits it.
- Why it matters: NFR-001 is a must-level measure and VER-019 a must-level check. As written, a correct build that keeps the home held through the wait fails NFR-001 ("0 holds end at a moment the state flow does not give" plus "the end moves only through" the listed rows) and VER-019 (5). A build that passes them releases the home at 72 hours, and that brings back the double hold that Q-103 and BR-008 oracle (1) forbid. The tester and the designer would have to guess which rule wins. The brief tells komy two different things in one bullet.
- Requested change: In rule 3, NFR-001's Measure, VER-019 (items 2, 3 and 5), the brief's "in these cases only" list and the "Hold" glossary row, include the 24-hour wait before E5 or E7 is final as something that keeps the home held and can move the hold past its 72-hour end. Either make it a kind of extension or say plainly that it is an exception to the "only" lists. No new owner answer is needed: Q-103 already decides it.

## Notes (not findings)
- F-049 is fully addressed. Rule 4 now says the home stays held during the wait and that no double hold is allowed, it names the row path when a late record shows both were present (a viewed hold, for example E1, E10 or E13), and it makes the 3 days for an E7 refund count from when E7 becomes final. The remaining timing (how long the viewed hold runs when the 3-day end fell inside the wait) is marked as a design input under CON-007 and PQ-80. That is acceptable.
- E5 landlord money: the E5 row says "24 hours after the missed viewing is recorded" (Q-090), and rule 4 says no payment happens before the wait closes. R-32 says these are "the same 24 hours", so both point to one moment, 24 hours after the check-in window closes. Saying that in the E5 row or the owner time limits row would remove the need to read R-32 to see it.
- BR-008 cites Q-103 and SRC-036 in its oracle (1) and Assumptions, but its Source line stops at SRC-035.
- SRC-036 records only "Approve all" as komy's own words, possibly a bundled approval of the lead's wording, plus a "framing kept as is" clause the question did not ask. The candidate states this in the register row. verify-evidence.sh has still not been run for SRC-035 or SRC-036, as far as this review can see.
- Carried from earlier passes, still true: R-20 and R-32 and R-33 are confirmed but R-20 still sits under "Readings awaiting komy's confirmation"; R-30 and R-31 also sit there and PQ-81 is still worded as a question, although the brief lists Q-081 as answered ("approval of version 8 with readings R-30 and R-31"); register rows Q-029, Q-043, Q-055, Q-080 and Q-085 are open in the register but settled in substance, for the lead to close.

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
| F-040 | 006 | withdrawn | Withdrawn in pass 007 because F-042 carried it; the substance is fixed (brief Money bullet). Not reopened. |
| F-041 | 006 | fixed | Closed in pass 007 and confirmed in pass 008. Not reopened. |
| F-042 | 007 | fixed | Closed in pass 008. The brief drift it left was F-048, now fixed. |
| F-043 | 007 | fixed | Closed in pass 008 (Q-101, option A). Not reopened. |
| F-044 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-045 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-046 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-047 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-048 | 008 | fixed | The brief now states Q-100 to Q-103 as answered: option A as decided, R-32 and R-33 confirmed, the NFR-012 pass line (9 of 10 plays, mid-range Android, about 5 megabits per second 4G), the Question status table and the paragraph under it updated, and SRC-035 and SRC-036 added to the source list. One "only" list in the same bullet still omits the Q-103 wait; that is raised as F-050. |
| F-049 | 008 | fixed | komy answered Q-103 (SRC-036). Rule 4, rule 9, E5, E7, the owner time limits rows, BR-008 oracle (1), FR-029 oracle (3), CON-007, R-32, VER-044 (2) and VER-056 (5) now say that the home stays held during the wait with no double hold, that a late record showing both were present leads to a viewed hold, and that the E7 refund's 3 days count from finality. The leftover timing is a stated design input. The rows that still say the end moves "only" through other rows are raised as F-050. |
