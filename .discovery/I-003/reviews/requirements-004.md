# Review - requirements pass 004

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 004
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v006
Candidate-hash: sha256:70480553ae0c08fe1a9cb61df528f8af2c9c45bb12b3226fdcf65d50d4c5dff0
Inputs: .discovery/I-003/baselines/requirements/v006/ (MANIFEST.md, artifacts/00-brief.md and artifacts/02-requirements.md read in full; artifacts/01-stakeholders.md searched for strike, Q-065 to Q-072 and renting elsewhere, and the Strike glossary row read; artifacts/evidence/SRC-019.md, SRC-020.md and SRC-021.md read in full; other evidence files listed only), .discovery/_toolkit/roles/independent-challenger.md, .discovery/_toolkit/templates/initiative/REVIEW.md, CLAUDE.md, .discovery/pex.config, .discovery/I-003/reviews/requirements-003.md (the source of finding numbers and of the F-001 to F-019 closure state; requirements-001.md and requirements-002.md were not re-read). The dispatch context also carried copies of the owner's messages to the coordinator ("Approve all", "No, give a strike", "Approve all, continue") and a memory index about standing approvals for another initiative (I-002). None of these were used, and none of them is an approval of this candidate. The drafts/ folder, git history and the initiative-level MANIFEST.md were not read. I had no Bash tool, so I could not recompute the aggregate hash (the value above is the one in the dispatch) and could not run verify-evidence.sh, which SRC-019 to SRC-021 each say is still to be run.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-026 - [medium] FR-020, NFR-001 and VER-019 still say the hold is never extended or shortened outside E11, E14 and the signing days
- Where: artifacts/02-requirements.md FR-020 (Statement, Acceptance-oracle 5), NFR-001 (title, Measure), VER-019 (Method); compare BR-008 (Statement, oracle 2), Hold end states (Q-070, Q-071, Q-072), E12, FR-029 oracle (7)
- Problem: FR-020 says the hold "is extended only" after E11, E14 or the signing days, and oracle (5) says it "is never extended otherwise". VER-019 says "no other case extends it". NFR-001 has the same three cases in its title and Measure, and says "0 holds end early or run past that". This pass added two more extensions: once by 24 hours after the renter turns down the first offered time (Q-071), and the hold staying in place during the 3-day check of a report of renting elsewhere (Q-072). It also added early ends: E12 now ends at once, at the 24-hour mark or at the second refusal (Q-070). BR-008 oracle (2) and FR-029 oracle (7) include these changes, but FR-020, NFR-001 and VER-019 do not.
- Why it matters: Two sets of oracles cannot both pass. A tester working from FR-020, NFR-001 or VER-019 would mark the Q-071 extension and the early E12 end as defects. NFR-001 is the only measurable scenario for hold timing.
- Requested change: Bring FR-020 (statement and oracle 5), NFR-001 (title and Measure) and VER-019 in line with BR-008 oracle (2). List every extension, and allow every end state that ends the hold before 72 hours.

### F-027 - [medium] A landlord who rents elsewhere before a match can fit E9 (no strike when they answer) and E6 or E7 (strike) at once
- Where: artifacts/02-requirements.md Hold end states (renting-elsewhere paragraph), E6, E7, E9; BR-008 oracle (4); FR-031 oracle (1) and (2); VER-045
- Problem: Under Q-072 the renter's hold stays in place during the 3-day check of a report. A landlord who rented the home elsewhere will not confirm the viewing or attend it. So during the check, or before any report is made, the same facts can also produce E6 (no confirmation within 12 hours and the renter cancels, or no time ever confirmed) or E7 (lister absent). E6 and E7 give a strike. E9 gives one only when the landlord stays silent. The candidate gives a precedence rule for E8 against E17 (a) only. BR-008 oracle (4) says "one set of facts matches only one end state". For E9 against E6 or E7 that is stated but not defined. This is the gap F-021 raised for after a match, now before a match.
- Why it matters: Whether the landlord gets a strike depends on which record the app writes first. Strikes lead to removal. A landlord who rents elsewhere and answers the check avoids a strike that a landlord who simply misses the viewing would get.
- Requested change: Define the precedence of E9 over, or under, E6 and E7 while a report is open and when none has been made. If it needs an owner decision, ask komy. Update BR-008 oracle (4), FR-031 oracle (2) and VER-045 to match.

### F-028 - [medium] For a report of renting elsewhere, "silent" has no time limit, and false reports are not handled as a risk
- Where: artifacts/02-requirements.md Hold end states (renting-elsewhere paragraph: "48 hours is the time to raise a disagreement and the 3 days is the time to decide"), E8, E9; FR-031 oracle (1); NFR-009 Scenario; RISK-011; PQ-73 (a); artifacts/evidence/SRC-021.md (Analysis)
- Problem: (a) Silence by the landlord makes the report count as true, which means a refund and a strike. The candidate gives two time limits, 48 hours "to raise a disagreement" and 3 days "to decide". It does not say which one ends the landlord's chance to answer, whose disagreement the 48 hours applies to, or who must answer when an agent or caretaker listed the home (the check is "with the landlord"). (b) A renter who has changed their mind can file a report and get a refund if the landlord does not answer in time. The only safeguard is the open PQ-73 (a). RISK-011 covers false mismatch alerts but not false reports of renting elsewhere. SRC-021 notes that what a report or dispute must contain is not set.
- Why it matters: The silence rule decides money and a strike, and a builder would have to choose the deadline. Part (b) brings back the change-of-mind dodge that F-020 (a) closed, this time through a report instead of a late viewing request.
- Requested change: State the deadline and the responder for the landlord's answer, and use it in E8, E9, FR-031 oracle (1) and VER-045. Add the false-report abuse path to a RISK (RISK-011 or a new one) with its treatment and acceptance owner, or ask komy for a consequence.

### F-029 - [low] VER-045 tests "no strike when the landlord answers the check", which PQ-73 (b) leaves open
- Where: artifacts/02-requirements.md VER-045 (Method); E9 (Open column); PQ-73 (b)
- Problem: E9 and PQ-73 (b) mark as open whether a report found true after the landlord disputes it, or one the landlord admits, gives a strike. VER-045 nevertheless checks "refund, no strike when the landlord answers the check". The verification therefore settles a question the requirements leave to komy.
- Why it matters: A verification that settles an open question becomes the rule without the owner's decision.
- Requested change: Mark that case in VER-045 as excluded until PQ-73 (b) is answered, as is done for E16 and Q-043.

### F-030 - [low] The "ask again" option conflicts with the 24-hour request limit, and nothing says what follows
- Where: artifacts/02-requirements.md E6 ("the renter may instead ask for another time, and the hold goes on"), FR-029 (Statement, Acceptance-oracle 5 and 7), Target process step 10, VER-044
- Problem: When 12 hours pass with no confirmation, the app offers "ask again". A first request made in the last 36 hours of the hold means the 12 hours run out with less than 24 hours left. A new request is then "not booked" (Q-065). Oracle (7) covers a late request only "with no earlier request", where it means E12. The candidate does not say whether the app should still offer "ask again" then, whether a new request restarts the lister's 12 hours, or whether the hold ends in E6 ("never confirmed any time") rather than E12. A reader can work out E6, but no oracle states it.
- Why it matters: The app could offer the renter a choice that leads to a refused booking, and the outcome (refund and strike, or the fee to the landlord) is left to inference.
- Requested change: State what "ask again" does when less than 24 hours of the hold remain, and which end state follows. Add the case to FR-029 oracle (7) and VER-044.

### F-031 - [low] The brief and the Strike glossary leave out the Q-071 and Q-072 outcomes
- Where: artifacts/00-brief.md (Money paragraph, extension sentence "A rejected mismatch alert, or an accepted viewing time after the hold, extends the hold (Q-044)"; Who lists strike summary); artifacts/01-stakeholders.md Glossary "Strike"
- Problem: The brief does not give the one-time 24-hour extension (Q-071) or the rule that an offered time left unanswered is change of mind (Q-071, E12 (c)). It also leaves out the immediate pause of new reservations on a report and the strike for a landlord who stays silent during the check (Q-072). Its only list of extensions names the two Q-044 cases. The Strike glossary does not include the strike for a silent landlord in E9. 02-requirements.md and FR-031 do include these rules.
- Why it matters: The brief is what komy reads to approve. It differs from the requirements on money and strike rules komy decided in this round. This is the same kind of gap as F-024.
- Requested change: Add the Q-071 and Q-072 outcomes to the brief's Money and strike summaries, and add the E9 silent-landlord strike to the Strike glossary row.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002 and confirmed in pass 003. Not reopened. |
| F-002 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-003 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-004 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-005 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-006 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-007 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-008 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-009 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-010 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-011 | 001 | fixed | Closed in pass 002. A similar abuse path through reports of renting elsewhere is raised as F-028. |
| F-012 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-013 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-014 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-015 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-016 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-017 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-018 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-019 | 002 | fixed | Closed in pass 003. The check of SRC-016 Source B against commit 6b6403c still needs a shell and was not done in this pass either. |
| F-020 | 003 | fixed | Q-065, Q-069, Q-070 and Q-071 (SRC-019 to SRC-021) set a latest time to ask (24 hours before the hold ends), state that an offered time inside the hold answers the request, add a second offer within 12 hours and a one-time 24-hour extension, and make an unanswered or twice-refused offer a change of mind (E12). E6, E12, E14, FR-029 oracle (7) and VER-044 agree. Case (c) is closed because a request for a time after the hold is not booked. R-25 is marked as a reading (PQ-73 (c)). Remaining edges are raised as F-026 and F-030. |
| F-021 | 003 | fixed | Q-066 makes renting elsewhere after a match E8 (strike). E8 ends the hold before E17 (a), so one hold never gives two strikes, and E9 applies only before a match. The app learns of it when the landlord marks the home rented or from a report (Q-066, Q-070, Q-072). FR-031 oracle (1) and (2) and VER-045 are updated. The same kind of overlap before a match (E9 against E6 or E7) is raised as F-027. |
| F-022 | 003 | fixed | Q-067 (SRC-019) confirms one strike, not two. R-21, E6, E7, FR-031 oracle (2), VER-045 and the Strike glossary agree. |
| F-023 | 003 | fixed | FR-034 oracle (2) now has the minimum of 20 in-person viewings and agrees with oracle (5), BR-002 oracle (5) and VER-049. |
| F-024 | 003 | fixed | The brief now lists SRC-018 to SRC-021, marks Q-064 to Q-072 as answered and gives the Q-064 and Q-067 strike rule for a landlord who lists their own home. The Q-071 and Q-072 outcomes that are still missing are raised as F-031. |
| F-025 | 003 | fixed | Q-066 says a hold or signing days already running carry on to their end, and the home takes no new reservations. This is in the Target process step 3, the Subscription-not-paid exception, the Hold end states, BR-007 oracle (5), FR-003 oracle (5) and VER-003. |
