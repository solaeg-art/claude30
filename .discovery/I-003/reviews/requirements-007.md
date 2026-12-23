# Review - requirements pass 007

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 007
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v010
Candidate-hash: sha256:c0947400dd7a74e975d15e0f7f5343404b7705d47d509bccd0ba6460ed734608
Inputs: .discovery/I-003/baselines/requirements/v010/ (MANIFEST.md; artifacts/02-requirements.md read in full; artifacts/00-brief.md lines 80 to 359 read; artifacts/01-stakeholders.md searched for the amendment terms only; artifacts/evidence/SRC-032.md and SRC-034.md read in full; other evidence files listed only). For comparison only: baselines/requirements/v008/MANIFEST.md (file hashes) and the v008 02-requirements.md rows E5 and "Subscription not paid", found by search. Also .discovery/_toolkit/roles/independent-challenger.md, .discovery/_toolkit/templates/initiative/REVIEW.md, CLAUDE.md, and .discovery/I-003/reviews/requirements-006.md (the closure state of F-001 to F-039 and the source of F-040 and F-041). The dispatch carried copies of the owner's messages to the coordinator ("Approve all") and a memory index about standing approvals for another initiative (I-002). I did not use them, and they do not approve this candidate. I did not read drafts/, git history or the initiative-level MANIFEST.md. I have no Bash tool, so I could not recompute the aggregate hash (the value above is the one the dispatch gave) or run verify-evidence.sh, which SRC-034 asks the lead to run.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-042 - [medium] The brief was not updated for the amendment, so it now contradicts the requirements
- Where: artifacts/00-brief.md. Its file hash in v010 (7fe0034e...) is the same as in v008. Money bullet ("Still open: failed payments and outages (Q-043)"); Accounts and data bullet ("unrented listings are deleted 6 months after they are removed or stop being paid for"); the Question status table (Q-029 and Q-043 listed as open, "subscription grace period" listed as open, the answered list ends at Q-079); the opening Money sentence that F-040 raised. Compare 02-requirements.md: rows E16 (a), (b) and (c), rule 12, FR-025, and the Owner time limits rows for the 10 minutes, the 7-day grace and the deletion clock.
- Problem: The amendment settles failed payments, payment reversals, outages, the 7-day grace and the deletion clock. The brief still calls all of them open, and it still gives the old deletion rule. It also says nothing about the other amended outcomes: E24 (tour removed during a hold), E15 now covering the removal of the listing agent or caretaker, the 24-hour wait for landlord money in E5 and E13, the check-in made without signal, NFR-011 to NFR-013, and CON-008 (Android first). The F-040 sentence ("paid to the landlord only when both ... have signed") is also unchanged.
- Why it matters: komy is non-technical and re-approves this reopened baseline from the brief. As written, the brief tells komy that the things this amendment decides are still undecided, and it misstates when the landlord is paid in E5 and E13.
- Requested change: Update the brief so it agrees with the amended table and nodes: what is now settled, the new deletion clock, the 24-hour landlord-money wait, E24 and the wider E15, the new NFRs and CON-008, and the Question status table. Fix the F-040 sentence as well.

### F-043 - [medium] A check-in made without signal that arrives late has no stated effect on a row already recorded
- Where: 02-requirements.md "Hold end states" rule 9 and its Owner time limits row "A check-in or 'I'm here' made without signal reaches the server: 24 hours ... from the close of the 30-minute check-in window"; rule 4 ("no later fact changes the fee or the strikes of a hold that has ended", whose only exception is E24); rows E5 and E7 ("Hold ends: 30 minutes after the confirmed time"); FR-029 oracle (3); reading R-32; NFR-006.
- Problem: Rule 9 says a check-in made without signal counts if it arrives within 24 hours after the window closes. Rows E5 and E7, however, end the hold when the window closes, 30 minutes after the confirmed time. Take E7: the renter checked in and the lister's "I'm here" was made offline. E7 is recorded at the window close, so the renter is due a refund and the lister and landlord get strikes. Then the lister's record arrives, for example 10 hours later, and under rule 9 it counts. Under rule 4 it cannot change the ended hold. E5 has the same problem when the renter's offline check-in arrives late. The 24-hour wait for landlord money (Q-090) covers only the landlord's payout in E5 and E13, and only "so a disagreement can still change it". It does not cover the E7 refund, the E7 strikes, or a late record that arrives with no disagreement raised. R-32 lines up the two 24-hour periods but does not say which outcome stands.
- Why it matters: This decides who gets the fee and who gets strikes, which are binding outcomes under Q-078. Two rules in the candidate contradict each other here. Left open, the builder or designer would have to invent the outcome, or a refund already sent within 3 days would have to be clawed back.
- Requested change: State the outcome. One way is to say that E5 and E7 are not recorded until the offline arrival window has closed. Another is to say that a late record changes the row within the 24 hours, and then say what happens to a refund already sent and to strikes already given. Alternatively, mark it explicitly as a design input and add it to PQ-100 or PQ-80, naming its money and strike consequence so komy decides it at approval. Make rule 4's exception list match.

### F-044 - [low] FR-020 and rule 2 were not brought into line with E16 (a) and E16 (c)
- Where: 02-requirements.md FR-020 Statement ("the hold end time moves only as the 'extends' rows ... say (E11, E14 (a), E21, E22, E23)"), FR-020 oracle (2) ("Payment starts the hold"), FR-020 Source (no SRC-032); "Hold end states" rule 2 ("Each row is of one kind. An 'ends' row ... An 'extends' row ...").
- Problem: Rule 3, NFR-001, CON-007 and VER-019 all list E16 (c) (outage) as an "extends" row. FR-020's "moves only" list leaves it out. FR-020 oracle (2) says payment starts the hold, but E16 (a) says the hold starts only when the provider confirms payment within 10 minutes. Rule 2 defines two kinds of row, but E16 (a) has a third kind, "no hold".
- Why it matters: FR-020 is the node a builder reads for the hold. Its "only" wording rules out the outage shift, and its oracle would pass a hold started before confirmation.
- Requested change: Add E16 (c) to FR-020's list, make oracle (2) say the hold starts on payment confirmed within 10 minutes, cite SRC-032 (Q-093), and either let rule 2 name the "no hold" kind or explain E16 (a)'s status.

### F-045 - [low] Statements the amendment made stale, and new limits missing from lists
- Where: 02-requirements.md: FR-022 Assumptions (R-20 "komy to confirm (Q-055)"; R-20 is answered by Q-092); FR-035 Assumptions ("what happens to a renter's hold on a home whose tour is removed are open (Q-055)"; settled by E24), and FR-035 does not mention E24; Q-029 (weak signal) still open in FR-005 and in "Proposed questions", although SRC-032 records Q-095 as answering Q-029; PQ-80 still shown as wholly open, although SRC-032 records Q-088 and Q-089 as settling corners 3 and 5 and Q-091 as accepting the design's answers to the others, and Q-091 is not cited anywhere; RISK-019 Treatment ("by when the support team must ask the lister ... is a design input (F-035 ...)", settled by Q-088); BR-014 Statement ("deleted 6 months after it is removed or stops being paid for", against FR-025 and Q-098); CON-007's list of time limits, which lacks the 10 minutes, the 24-hour landlord-money wait and the 24-hour offline arrival; BR-007 oracle (1) ("No listing is published unless the subscription ... is paid for the current month") and FR-003 oracle (3) ("A failed subscription payment leaves listings unpublished"), both read against the 7-day grace; RISK-020 Statement and CON-007 Rationale, which still count "six" review passes (the remainder of F-041).
- Problem: Each of these contradicts or lags behind the amended table or a receipt the candidate itself carries.
- Why it matters: Each one is small, but together they are the kind of drift the single table (Q-075) was meant to stop. A planner reading FR-035 or FR-022 would think an answered question is still open.
- Requested change: Update each place to the amended rule and its receipt. Record PQ-80's status, including Q-091, or say why the candidate does not take Q-091 in.

### F-046 - [low] The amendment goes beyond what Q-099 reopened, and says it changes no earlier outcome when it does
- Where: 02-requirements.md header note and "Hold end states" paragraph ("adds komy's later outcomes without changing any earlier one"); SRC-034 (Q-099: "a small amendment adding the Q-092, Q-093 and Q-097 rows ... gate 3 decisions unchanged"); v008 row E5 ("landlord, when the missed viewing is recorded") against v010 E5 ("24 hours after"); the v008 "Subscription not paid" row ("6 months after it stops being paid for") against v010 (after the 7-day grace).
- Problem: Q-099 reopened the baseline to add the Q-092, Q-093 and Q-097 rows. The candidate also takes in Q-088, Q-089, Q-090, Q-095, Q-096 and Q-098, adding three NFRs and CON-008. SRC-032 records these as approved as design-stage (gate 4) questions, in one bundled "Approve all" of the lead's wording. Each item is traceable to a receipt, which I checked against SRC-032 and SRC-034. But the claim that no earlier outcome changes is wrong: Q-090 moves the landlord's payment in E5 and E13, and Q-098 moves the deletion clock.
- Why it matters: komy should re-approve knowing that the amendment is wider than the reopening asked for, and that two earlier outcomes changed.
- Requested change: Correct the claim, name the changed outcomes, and state that the scope goes beyond Q-099 (or record komy's agreement to the wider scope).

### F-047 - [low] NFR-011's arithmetic is off and NFR-012 has no pass share
- Where: NFR-011 Measure ("about 3 hours 39 minutes of downtime in a 30-day month"); NFR-012 Measure and VER-060.
- Problem: 0.5% of a 30-day month is 3 hours 36 minutes. 3 hours 39 minutes fits an average month of about 30.4 days. NFR-012 leaves "typical 4G" and the share of plays that must start within 5 seconds to design, so no one can tell whether it passes. VER-060 tests only in Kenya, although the NFR applies to both countries.
- Why it matters: As written, an NFR without a pass rule cannot be verified (charter: NFRs need a measurable scenario).
- Requested change: Fix the figure. Give NFR-012 a pass share, or route that number to komy explicitly as a question. Cover Qatar in VER-060, or mark Qatar as pending.

## Notes (not findings)
- Traceability of the amendment to owner receipts is good. Every changed and new node cites SRC-032 or SRC-034 and the right Q id. The bracketed wording in those receipts is the lead's, approved by one bundled "Approve all" each time (SRC-032 and SRC-034, Analysis). R-32 and R-33 are correctly put to komy as readings (PQ-100) rather than presented as decided.
- R-33 as worded (only the lister gets the E24 fraud strike, not also the landlord) differs from the design's earlier draft. PQ-100 says so plainly, which is the right place for it.
- SRC-032 notes that Q-096 answers Q-085 while the Q-085 row is still open in the register. CON-008 cites both. The lead may want to close Q-085.
- Rule 10's additions (E16 (b) and E24 end a hold "at any time", also while a report is open) rest on "during a hold" in Q-092 and Q-093. That is a fair reading but not stated as one.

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
| F-040 | 006 | withdrawn | Withdrawn only as a separate finding, because F-042 now carries it. The problem is not fixed: the brief is unchanged since v008, and the sentence still says "only when both ... have signed". Close it through F-042. |
| F-041 | 006 | fixed | In substance: Q-088 and Q-089 (SRC-032) settle PQ-80 corners 3 and 5, so the claim that no money or strike outcome is left open now holds. The "six review passes" remainder is carried into F-045. |
