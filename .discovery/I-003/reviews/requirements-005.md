# Review - requirements pass 005

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 005
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v007
Candidate-hash: sha256:0dd0efab295f31731968571ac62425b21056ae106ab71899abd320edf726f7f9
Inputs: .discovery/I-003/baselines/requirements/v007/ (MANIFEST.md, artifacts/00-brief.md and artifacts/02-requirements.md read in full; artifacts/01-stakeholders.md searched for strike and the Strike, Lister, Landlord and Hold end state glossary rows read; artifacts/evidence/SRC-022.md and SRC-023.md read in full, SRC-021.md searched; other evidence files listed only), .discovery/_toolkit/roles/independent-challenger.md, .discovery/_toolkit/templates/initiative/REVIEW.md, CLAUDE.md, .discovery/pex.config, .discovery/I-003/reviews/requirements-004.md (the source of finding numbers and of the F-001 to F-025 closure state; requirements-001.md to requirements-003.md were not re-read). The dispatch context also carried copies of the owner's messages to the coordinator ("Approve all", "No, give a strike", "Approve all, continue") and a memory index about standing approvals for another initiative (I-002). None of these were used, and none of them is an approval of this candidate. The drafts/ folder, git history and the initiative-level MANIFEST.md were not read. I had no Bash tool, so I could not recompute the aggregate hash (the value above is the one in the dispatch), could not run verify-evidence.sh, and could not run the `git diff a60c68f HEAD` check that SRC-023 asks the lead to run.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-032 - [medium] After a match, E2 and E3 pay the landlord at once, but three oracles say the landlord gets nothing after a match except through E1, E17 (b) or E19
- Where: artifacts/02-requirements.md Hold end states rows E2 and E3 (no "before a match" limit), E23; BR-008 Acceptance-oracle (7); FR-021 Acceptance-oracle (6); 00-brief.md Money paragraph ("After a match it is paid to the landlord only when both ... have signed")
- Problem: E3 (renter refuses the contract terms shown before paying) has no time limit, and the natural moment to refuse a contract is at signing, which is after the match. E3 then pays the landlord "at once". E2 (renter cancels, no higher row) is also not limited to before a match. BR-008 oracle (7) and FR-021 oracle (6) say that after a match the landlord receives nothing until E1, E17 (b) or E19. The brief says the same and also says refusing the terms gives the landlord the fee at once.
- Why it matters: A tester working from the oracles marks the E3 or E2 payout after a match as a defect, and a tester working from the table marks its absence as one. Which one is right decides who gets the money in the most likely way a deal falls apart at signing.
- Requested change: State whether E2 and E3 apply after a match, and if so how they rank against E17 (b). Then make BR-008 oracle (7), FR-021 oracle (6) and the brief agree with the table. If no answer covers it, ask komy.

### F-033 - [medium] A viewing set at or near the hold end leaves no row that fits, and E14 (a) always does this
- Where: artifacts/02-requirements.md Hold end states rule 8 ("only for a time before the hold ends"), rule 9 (30-minute check-in window), rows E5, E7, E13, E14 (a) ("moves to that viewing time"), E21 with R-25; BR-008 oracle (4); FR-029 oracle (7); NFR-001
- Problem: A confirmed viewing time may fall in the last 30 minutes of the hold. Under E14 (a) it is exactly the hold end. E5 and E7 end the hold 30 minutes after the viewing time, so after the hold has already ended. At the hold end, E13 fits only if both have already checked in, and it then pays the landlord before the renter could record a verdict. If only the renter has checked in and the lister has not yet tapped "I'm here", no "ends" row fits at the hold end. E5, E6, E7 and E13 all need facts that are not yet complete. The same happens when the second offer falls at the end of the E21 extension.
- Why it matters: BR-008 oracle (4) needs every hold to record exactly one row. Here none applies, or E13 wrongly gives the fee to the landlord, and a builder would have to invent the outcome. E14 (a) is a path komy decided on, not a rare edge case.
- Requested change: State how long after the confirmed viewing time the hold must run, or the latest viewing time that can be booked, so that the check-in window and the renter's verdict fit before the hold ends. Apply this to E14 (a), E21 and rule 8. If no recorded answer covers it, ask komy.

### F-034 - [medium] A report the support team made and then finds false costs the renter the fee
- Where: artifacts/02-requirements.md Hold end states rule 10 ("when the renter or the support team reports it"), rows E19, E9 (b) to (d); BR-008 oracle (7); VER-054 (5); RISK-019
- Problem: Rule 10 lets the support team make a report of renting elsewhere. E19 applies whenever "the support team finds a report of renting elsewhere false", and gives the fee to the landlord as a change of mind with no refund. Nothing limits E19 to reports the renter made. Q-074 point 3 and Q-076 deal with renter false reports ("renter gets no refund"; the change-of-mind framing). SRC-023 notes that Q-076 does not say whether the rule changes the outcome of other cases.
- Why it matters: A renter who did nothing wrong would lose the fee because of a check the support team started, and the hold would end against their will. This applies the false-report penalty beyond what komy decided.
- Requested change: Say who the reporter is in E19, and what happens to the hold and fee when a report not made by the renter is found false. Ask komy if the recorded answers do not cover it. Update VER-054 to match.

### F-035 - [low] Nothing says when the support team must ask the lister, so a late request turns the E9 (b) strike into an E20 refund with no strike
- Where: artifacts/02-requirements.md Hold end states rule 10 ("within 48 hours of being asked"), rows E9 (b) and E20 (3 days from the report); RISK-019 Treatment; SRC-022 Conflicts
- Problem: The lister's 48 hours count from being asked, but the support team has no time limit for asking. If it asks more than 24 hours after the report, the 3-day limit in E20 passes before the lister's 48 hours end. The hold then ends in E20 with a refund and no strike, even when the lister stays silent.
- Why it matters: Whether a silent lister gets a strike would depend on how quickly support staff act, not on what the lister did. RISK-019's treatment assumes the 48 hours always fit inside the 3 days.
- Requested change: State the latest time after a report by which the lister is asked, or how E9 (b) and E20 relate when the 48 hours would end after the 3 days.

### F-036 - [low] FR-029 oracle (5) offers "ask again" only before the 24-hour mark, yet E12 (d) needs the renter to ask after it
- Where: artifacts/02-requirements.md FR-029 Acceptance-oracle (4) and (5); Hold end states rule 8, E12 (d), R-28; VER-044 (4); CON-003
- Problem: Oracle (5) says the renter is offered "ask again" only before the mark, and also that asking again after the mark is recorded as E12 (d). Oracle (4) says a request after the mark "is not booked". The candidate does not say whether the app offers anything after the mark that leads to E12 (d), or whether a late request is refused with no other effect or ends the hold with the fee to the landlord. If the renter does nothing, the same facts give a refund (E6 (b)). A renter who tries again after the lister ignored them loses the fee.
- Why it matters: A builder must choose between two readings with opposite money outcomes. Under CON-003, the refund and no-refund rules must not mislead, so a renter needs to know that a late request forfeits the fee.
- Requested change: State what the app shows the renter and does when they try to ask again after the mark, and make FR-029 oracles (4) and (5) and VER-044 (4) agree with E12 (d).

### F-037 - [low] R-27 (d) stops E1 from ending a hold while a report is open, which conflicts with the reason given for E1's rank
- Where: artifacts/02-requirements.md Hold end states rule 10 (last sentence), R-27 (d), the "Why each row sits where it does" list ("E1 next: once both have signed, the deal is done and no later fact applies"), E23
- Problem: R-27 (d) lets only E15, E20 and the report's outcome rows end a hold while a report is open, "before or after a match". So if a report is open during the signing days and both sides sign, E1 cannot end the hold. E1 is ranked second because signing finishes the deal. The candidate does not say what happens to the signed deal if the report is then found true (E8, refund) or false (E19).
- Why it matters: A signed contract could be followed by a refund, or the payout could wait for a report decision. Either way the result is not stated.
- Requested change: State whether E1 can end the hold while a report is open, and fix R-27 (d) or the ranking note to match.

### F-038 - [low] The caretaker is added to the reporting duty and the E9 (b) strike without a named reading
- Where: artifacts/02-requirements.md Hold end states rule 10 ("Whoever listed the home, landlord or agent"), rows E9 (b) and E18, FR-031 oracle (2), VER-054 (2); SRC-023 Analysis ("Q-076 does not say whether the agent strike also applies to a caretaker"); SRC-022 (Q-074 point 2 names "landlord or agent")
- Problem: Q-074 and Q-076 name only "landlord or agent". Rule 10 repeats those words and so leaves out the caretaker as the person who must answer. E9 (b), FR-031 oracle (2) and VER-054 give the caretaker a strike anyway, citing Q-076. Rule 7 and R-21 make the general case, but no reading is named for this extension, as was done for R-25 to R-29.
- Why it matters: The record does not show whether a caretaker must answer a report, and a caretaker strike rests on an owner answer that does not mention caretakers.
- Requested change: Name the extension to caretakers as a reading tied to rule 7 or R-21 (or ask komy), and make rule 10 name the caretaker.

### F-039 - [low] The brief's strike sentence was broken by an insert, and the Strike glossary leaves out the Q-076 outcomes
- Where: artifacts/00-brief.md "Who lists" bullet (the sentence beginning "Before a match, a landlord who rents the home to someone else gets a strike when ..."); artifacts/01-stakeholders.md Glossary "Strike"
- Problem: In the brief, "and the agent or caretaker who listed it gets one too (Q-076)" was put in the middle of the sentence. The next clause, "or is proven true after the lister disputed it", now reads as if it applied to the agent, and the agent does not get a strike in E9 (c). The Strike glossary row does not cite SRC-023. It does not say that the agent or caretaker also gets a strike when a report goes unanswered (E9 (b)) or for renting elsewhere after a missed step (E18), or that an admitted report gives no strike (E9 (d)).
- Why it matters: komy approves from the brief. The broken sentence misstates who is struck in E9 (c), and the glossary falls behind the table. This is the same kind of gap as F-024 and F-031.
- Requested change: Repair the brief sentence so each strike is attached to the right row, and bring the Strike glossary row in line with E9 (b), E9 (d) and E18.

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
| F-011 | 001 | fixed | Closed in pass 002. The report-based abuse path raised as F-028 now has RISK-019. |
| F-012 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-013 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-014 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-015 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-016 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-017 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-018 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-019 | 002 | fixed | Closed in pass 003. The check of SRC-016 Source B against commit 6b6403c still needs a shell and was not done in this pass. |
| F-020 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-021 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-022 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-023 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-024 | 003 | fixed | Closed in pass 004. A similar drift is raised as F-039. |
| F-025 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-026 | 004 | fixed | FR-020, NFR-001 and VER-019 now point to the table and list every extension (E11, E14 (a), E21, E22, E23, rule 3). Early ends are allowed through any "ends" row. VER-019 (6) checks an early end. A gap at the hold end itself is raised as F-033. |
| F-027 | 004 | fixed | Q-074 point 1 sets "whichever happened first decides". It is carried by rule 6, E18 ranked above E9 (a) to (d), and R-27 (a) to (d), confirmed in Q-077. VER-054 (6) and VER-055 (3) test it. |
| F-028 | 004 | fixed | (a) The lister ("whoever listed") answers within 48 hours of being asked, and the support team decides within 3 days of the report (Q-074 point 2). This is used in rule 10, E9 (b) and NFR-009. (b) RISK-019 adds the false-report abuse path, with a treatment and the risk-owner as acceptance owner. Remaining edges are raised as F-034, F-035 and F-038. |
| F-029 | 004 | fixed | Q-073, Q-074 point 3 and Q-076 now decide the E9 (c) and E9 (d) outcomes, so VER-045 (2) and VER-054 (3) and (5) test decided rules. |
| F-030 | 004 | fixed | Rule 8 and E12 (d) (Q-074 point 4, R-28) say "ask again" is allowed only before the 24-hour mark and that asking after it is change of mind. FR-029 oracle (5) and VER-044 (4) cover it. A remaining inconsistency in what the app offers after the mark is raised as F-036. |
| F-031 | 004 | fixed | The brief's Money paragraph now gives the Q-071 extension and the unanswered-offer change of mind. It also gives the Q-072 pause and hold, and the silent-lister strike. The Strike glossary has the silent-landlord strike. New drift from Q-076 is raised as F-039. |
