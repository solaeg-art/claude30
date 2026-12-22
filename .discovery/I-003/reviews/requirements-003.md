# Review - requirements pass 003

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 003
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v005
Candidate-hash: sha256:337c0557110cb1b4b6d7a9c505929176527b6a207ad04fa418f3c9c997d4ff6a
Inputs: .discovery/I-003/baselines/requirements/v005/ (MANIFEST.md, artifacts/00-brief.md, artifacts/01-stakeholders.md, artifacts/02-requirements.md read in full; artifacts/evidence/SRC-016.md, SRC-017.md, SRC-018.md read in full; other evidence files listed only), .discovery/_toolkit/roles/independent-challenger.md, .discovery/_toolkit/templates/initiative/REVIEW.md, CLAUDE.md, .discovery/pex.config, .discovery/I-003/reviews/requirements-001.md, .discovery/I-003/reviews/requirements-002.md. The dispatch context also carried copies of the owner's chat messages to the lead ("Approve all", "No, give a strike") and a memory index about standing approvals for another initiative. None of these were used. The drafts/ folder, the git history and the initiative-level MANIFEST.md (Questions register) are outside the frozen candidate and were not read. So the confirmed-readings table was checked only against the frozen quotations in SRC-016 Source B and SRC-017. I had no Bash tool, so I could not recompute the aggregate hash (the value above is the one in the dispatch) or run git show 6b6403c to check SRC-016 Source B against the commit. SRC-016 itself marks that check as still to be done.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-020 - [medium] When a viewing is requested or offered close to the end of the hold, the end state is unclear, and one gap lets a renter who changed their mind get a refund
- Where: artifacts/02-requirements.md Hold end states E6, E12, E14; FR-029 (Statement, Acceptance-oracle 4); FR-031 (oracle 2); VER-044
- Problem: E12 (the renter never asks for a viewing, so the landlord gets the fee) and E6 (the lister "never confirmed any time before the hold ended", so the renter is refunded and the lister gets a strike) depend only on whether a request exists. Three cases are not defined. (a) A renter who has changed their mind asks for a viewing an hour before the hold ends. The lister cannot use its 12 hours, the hold ends with no confirmed time, and E6 applies as written: the renter gets a refund and the lister gets a strike, though the lister broke no rule. That is the outcome E12 exists to prevent, and the candidate says the end state is decided "not by the renter's word". (b) The lister offers a different time inside the hold and the renter turns it down. The candidate does not say whether an offered time counts as a confirmation, so it is unclear whether the result is E6 (refund and strike) or something else. E14 covers only offers after the hold. (c) The renter asks for a time after the hold ends. Nothing covers this.
- Why it matters: Each case decides who gets the money and whether someone gets a strike, and three strikes mean removal. The builder would have to invent the rule. Case (a) is an easy way to dodge the no-refund rule for a change of mind.
- Requested change: Ask komy (product-owner) what happens when the 12-hour confirmation window runs past the hold end (for example, a latest time to ask, or the hold extends, or no strike), whether a counter-offered time inside the hold counts as a confirmation, and what applies when the renter declines one or asks for a time after the hold ends. Then update E6, E12, E14, FR-029 oracle (4), FR-031 oracle (2) and VER-044.

### F-021 - [medium] A landlord who rents the home to someone else after a match fits both E8 (strike) and E9 (no strike)
- Where: artifacts/02-requirements.md Hold end states E8, E9, E17 (a); FR-031 (Statement, Acceptance-oracle 1); BR-008 (Acceptance-oracle 4); VER-045
- Problem: E9 now explicitly covers the landlord renting elsewhere "during the hold, including the signing days after a match (Q-056)". It refunds the renter and gives no strike. E8 (the landlord refuses to rent after a match) and E17 (a) (the landlord does not sign within 5 days) both refund the renter and give the landlord a strike. A landlord who takes another tenant during the signing days has refused to rent to the matched renter and has not signed. That one set of facts fits E8, E9 and E17 (a), and they give different strike outcomes. BR-008 oracle (4) only checks that the fee goes to the same party, so this conflict passes it. The candidate also does not say how the app learns that the home was rented elsewhere, since that happens off the app.
- Why it matters: Strikes lead to removal. As written, the cheapest way for a landlord to back out after a match is to rent elsewhere, the one route with no strike. That works against RISK-002 and the purpose of FR-031.
- Requested change: Ask komy whether renting elsewhere gives a strike, at least after a match. Give E8, E9 and E17 (a) a clear order of precedence, so that any one set of facts leads to only one end state. Say how E9 gets recorded (for example, the renter reports it and it is handled as a disagreement), and update FR-031 oracle (1) and VER-045 to match.

### F-022 - [low] The rule of one strike for a landlord who listed their own home is stated as settled, but the evidence says the count still needs confirming
- Where: artifacts/02-requirements.md R-21 row, E6, E7, FR-031 (oracle 2), VER-045; 01-stakeholders.md Glossary "Strike"; artifacts/evidence/SRC-018.md (Analysis)
- Problem: SRC-018 says komy's answer "No, give a strike ... the same as an agent" does not settle whether a landlord who listed their own home gets one strike or two for each E6 or E7. Under R-21, an agent's failure gives one strike to the agent and one to the landlord. The record asks the analyst or lead to "confirm the count rather than infer it". The candidate uses one strike throughout and does not mark it as a reading. "A strike" most likely means one, but the frozen evidence says this is not confirmed.
- Why it matters: One strike or two per missed viewing changes how fast a landlord who lists their own home reaches removal.
- Requested change: Either get komy to confirm the count, or mark "one strike" as a reading next to the other readings, with the oracles that depend on it flagged.

### F-023 - [low] FR-034 oracle (2) contradicts oracle (5) when a country has fewer than 20 viewings in a month
- Where: artifacts/02-requirements.md FR-034 (Acceptance-oracle 2 and 5)
- Problem: Oracle (2) says that at 1 or more confirmed mismatches per 20 in-person viewings, no new listing is published in that country, with no minimum number of viewings. Oracle (5) says there is no pause below 20 viewings. With 1 mismatch in 15 viewings, oracle (2) requires a pause and oracle (5) forbids one. The statement, BR-002 oracle (5) and VER-049 all include the minimum of 20.
- Why it matters: Two oracles that cannot both pass. A tester reading oracle (2) alone would test the wrong rule.
- Requested change: Add the minimum of 20 viewings to FR-034 oracle (2).

### F-024 - [low] The brief and the question status do not reflect Q-064 or SRC-018
- Where: artifacts/00-brief.md (Recorded answers list, "Who lists" paragraph, Question status table, the note after the table)
- Problem: The brief lists answered questions up to Q-063 and sources up to SRC-017. Its "Who lists" paragraph gives strikes only to the agent or caretaker and the landlord "if the agent or caretaker fails". It leaves out the Q-064 rule that a landlord who lists their own home also gets a strike in E6 and E7. Q-064 is a blocking Gate 2 answer (SRC-018), and 02-requirements.md and 01-stakeholders.md already apply it.
- Why it matters: The brief is the summary komy reads when approving. A missing owner decision makes it disagree with the requirements it summarises.
- Requested change: Add Q-064 and SRC-018 to the brief's answered-questions list, sources and strike summary.

### F-025 - [low] Nothing says what happens to an active hold when the lister's subscription lapses and the listing stops being shown
- Where: artifacts/02-requirements.md BR-007, FR-003 (oracle 1), Exceptions row "Subscription not paid", Hold end states, BR-001 (oracle 2)
- Problem: An unpaid subscription stops the lister's listings from being shown. A renter may already hold one of those homes, may be waiting for a viewing, or may be in the signing days. The candidate does not say whether the hold, the viewing and the signing go on, or whether this is a new end state with a refund. The grace period is open (Q-043), but this effect on holds is not asked in Q-043 or Q-055.
- Why it matters: A renter's fee would be tied to a listing that has disappeared, with no rule for what happens next.
- Requested change: Add this case to an open question (Q-043 or Q-055) and mark it as open in the Hold end states, as was done for E16 and the removed agent in E15. Or ask komy for the rule.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. Not reopened. New gaps in the hold end states are raised as F-020 and F-021. |
| F-002 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-003 | 001 | fixed | Closed in pass 002. The contract-handler term is now consistent (Q-059: the agent or caretaker attaches the contract and the landlord signs it, in FR-023, BR-013 and Target step 6). |
| F-004 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-005 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-006 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-007 | 001 | fixed | Closed in pass 002. The reference-point part was carried as F-016 and is fixed below. |
| F-008 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-009 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-010 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-011 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-012 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-013 | 002 | fixed | Q-057 adds the lister's "I'm here" check-in with phone location and a 30-minute window. R-22 (Q-062) sends "neither checked in" to E5. The records decide by default and either side may dispute them. FR-029 oracle (4), E5, E7, E13 and VER-044 agree, and RISK-018 covers location failure and faking. |
| F-014 | 002 | fixed | Q-056 keeps the home held through the signing days. BR-008 oracle (2), FR-020 oracle (5), NFR-001, E9 and E17 now agree, and nobody else can reserve during that time. A remaining conflict between E8, E9 and E17 (a) over strikes is raised as F-021. |
| F-015 | 002 | fixed | Q-058 keeps only a scrambled marker of the removed person's ID number for 5 years from removal (R-23, Q-063), used only by the automatic sign-up check. FR-025 oracle (6), BR-006 oracle (7), FR-031 oracle (7), BR-014 and VER-041 agree. The lawyer's confirmation of the period is tracked under Q-015. |
| F-016 | 002 | fixed | Q-060 measures the 5% against the tape area. The BR-010 example, BR-010 oracle (5), NFR-005 and VER-007 now give the same boundary cases (tape area 12.0: shown 12.6 and 11.4 pass, 12.7 and 11.3 fail; exactly 5% is not a breach). |
| F-017 | 002 | fixed | Q-059 gives the agent or caretaker who listed the home the job of confirming times, attending, answering questions and attaching the contract. The landlord approves, signs and is paid. R-21 (Q-062) and Q-064 set the strikes. FR-016, FR-023, FR-029 and the definition of "lister" in the hold end states use the right party. The strike count for a landlord who listed their own home is raised as F-022. |
| F-018 | 002 | fixed | Q-060 sets a minimum of 20 viewings a month before a pause, with each mismatch reviewed one by one below that. This is in OUTCOME-001, BR-002, FR-034 and VER-049. One FR-034 oracle that leaves out the minimum is raised as F-023. |
| F-019 | 002 | fixed | The table now gives the 6b6403c draft wording for R-01 to R-14, with R-08 as corrected. I checked each row against the frozen SRC-016 Source B quotation and they match. Later changes are traced to named answers, and R-24 is confirmed in Q-063 (SRC-017). Not verified: that the Source B export matches commit 6b6403c, which SRC-016 says the lead or the reviewer still needs to check and which I could not do without a shell. |
