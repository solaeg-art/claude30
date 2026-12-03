# Review - requirements pass 002

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 002
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v002
Candidate-hash: sha256:1e062b2bcc00f3086122039686536832ef94a1636cc1c56ae92a9f644ca6b081
Inputs: .discovery/I-002/baselines/requirements/v002/ (MANIFEST.md, artifacts/00-brief.md, 01-stakeholders.md, 02-requirements.md, artifacts/evidence/SRC-009, SRC-022, SRC-023, SRC-024, SRC-025 and SRC-030 read in full; the others consulted through the source register); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/discovery-flow.md (Gate 2); .discovery/_toolkit/templates/initiative/REVIEW.md; project CLAUDE.md; .discovery/I-002/MANIFEST.md (read only to check recorded question states, answers and receipts, as named in the dispatch); prior review .discovery/I-002/reviews/requirements-001.md. The drafts/ directory was not opened or used. The dispatch contained no drafts or author reasoning.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
The rework answers pass 001 well. All fourteen earlier findings are closed
below. Two things stop a PASS. First, a recorded blocking question (Q-058) is
still open, and whichever answer komy gives, the text of must-priority
requirements and of the farmer notice has to change. So the frozen hash
cannot be the one komy approves (F-015). Second, the candidate contradicts
itself on whether the specialist checks of materials and budget numbers must
be done before launch (F-017). It also leaves open whether real farmer
answers may reach the planner before the platform's own launch preconditions
are met (F-016). The other findings are smaller and can be fixed in the
same rework.

## Findings

### F-015 - [high] Open blocking question Q-058 changes must-priority text whichever way it is answered, and the recommended answer conflicts with Q-038
- Where: 02-requirements.md status note, "Deletion and backup limits, stated once", "Where planner data may sit" (backups row), "Approval preconditions" item 4, BR-005, FR-006, FR-011 (Statement and Acceptance-oracle), RISK-010, VER-019, "Open questions" PQ-58; 01-stakeholders.md Glossary "Backup" and "Notice"; MANIFEST Q-038, Q-056, Q-058 (blocking, open)
- Problem: The candidate itself says Q-058 must be answered before approval, and it is recorded as blocking and open. Both possible answers change the frozen text.
  (a) If each backup is kept at most 31 days, a plan may sit in a backup for about 62 days after the last visit. That contradicts the confirmed Q-038 answer "Everything a farmer enters is gone within 31 days at most". The FR-011 notice and its oracle would then also have to say "up to about 62 days" (RISK-010's treatment already says "the notice must say so"). FR-011 does not require that today.
  (b) If no copy may exist more than 31 days after the last visit, the BR-005 and FR-006 oracles ("no backup copy ... older than 31 days") test the wrong thing.
  The analyst recommends (a) because it "matches the plain words" of Q-056. The recommendation does not mention that (a) reverses part of a confirmed data-owner answer (Q-038).
- Why it matters: Under discovery-flow.md Gate 2 step 6, a PASS leads to komy approving this exact hash. That hash would be stale as soon as Q-058 is answered. On a sensitive, fail-closed initiative, the deletion promise is the core privacy statement made to farmers.
- Requested change: Have Q-058 answered before the next freeze. Show komy that option (a) changes his Q-038 answer, and get that change recorded and confirmed if he chooses it. Then align the backups row, BR-005, FR-006, FR-011 (statement and oracle, including the period the notice must state), RISK-010, VER-019 and the glossary to the single answer, and freeze a new candidate.

### F-016 - [medium] Whether real farmer answers may reach the planner before the platform's launch preconditions is left non-blocking, and the planner's launch preconditions leave out terms with the AI provider
- Where: 00-brief.md conflicts item 12; 02-requirements.md "Launch preconditions" (LP-P1 to LP-P5), "Answered since review pass 001" closing note on Q-017, BR-007; SRC-009; MANIFEST Q-017 (non-blocking, open), Q-036
- Problem: SRC-009 quotes the platform rule: "No real farmer, party or personal data may enter any environment until the packet's launch phases are met". komy decided that planner answers are treated like other farmer information (Q-036). The planner is a tab in the same website (Q-019), so going public means real farmer data in production. Q-017 (may the planner go public before LP-1 to LP-11) is still non-blocking and open. The analyst's own note says LP-4 (processor terms) and LP-5 (notice and lawful basis) bear on Claude and the notice. The planner's launch preconditions LP-P1 to LP-P5 do not include the platform's LP-1 to LP-11. They also do not include any agreement or terms with Anthropic covering processing of farmer answers. BR-007 asks only for an internal written exception that the lawyer checks.
- Why it matters: As written, the planner could launch with real farmer answers going to an overseas processor before the platform's own privacy preconditions are met. That would contradict a recorded platform rule. Gate 3 or the execution team would have to decide this compliance question.
- Requested change: Either make Q-017 blocking and record komy's answer, or state in the requirements that the planner takes no real farmer answers until the platform's launch preconditions (or a named subset) are met. Also state whether terms with the AI provider covering farmer answers are a planner launch precondition, with an owner.

### F-017 - [medium] The candidate contradicts itself on whether unchecked materials and budget numbers may reach farmers
- Where: 02-requirements.md BR-002 (Statement and Acceptance-oracle), "Launch preconditions" LP-P2, VER-016, "Kinds of number in a plan" (materials and budget rows), FR-005 Acceptance-oracle; MANIFEST Q-031, Q-033, Q-050, Q-057
- Problem: Q-050 and LP-P2 say the fundi or quantity surveyor checks the materials rules and the budget-to-birds table before launch, as a launch precondition. BR-002's oracle ("or the matching 'approximate' label while unchecked") and VER-016 ("or the matching 'approximate' label is shown") allow the planner to launch with those rules unchecked, as long as a label is shown. If the checks really must happen before launch, no farmer ever sees an "approximate" label, and the labels only matter in test copies. If launch may go ahead with labels, LP-P2 is not a precondition.
- Why it matters: This decides whether real farmers can get materials quantities and flock sizes that no qualified person has checked. That is safety- and money-relevant (RISK-008), and a tester could not tell which oracle governs.
- Requested change: Have the product-owner or risk-owner state which applies: either LP-P2 is a hard launch precondition (and the "approximate" labels are a pre-launch or test-copy matter only), or launch may proceed with labelled, unchecked numbers (and LP-P2 and Q-050 are restated, with the risk recorded). Align BR-002, VER-016, LP-P2 and FR-005 with that choice.

### F-018 - [medium] "Last visit", which starts the 30-day deletion clock, is not defined
- Where: 02-requirements.md BR-005, FR-004, FR-006, NFR-003, Target process steps 7 and 9, Exceptions "A plan is wrong" (komy opening a link, Q-048), "Link forwarded to someone else"; 01-stakeholders.md Glossary "Private link"; MANIFEST Q-022
- Problem: Every retention limit counts from the farmer's "last visit to the plan", but nothing says what counts as a visit. Cases left open: komy opening a link a farmer sent for help (Q-048), which would extend the farmer's retention; anyone the link was forwarded to; automated fetches such as the link previews that messaging apps make when a link is shared, which would also reset the clock; and whether a visit during a harm pause counts. As written, a link shared in a chat could keep a plan alive with no visit by the farmer at all.
- Why it matters: The deletion oracles (BR-005, NFR-003, VER-004, VER-006) cannot be checked without a definition. The execution team would otherwise pick one, and that choice changes how long farmer data is kept.
- Requested change: Have the data-owner define what resets the 30-day clock (for example, only opening the plan page by a person, or any opening), including komy's support opening and automated fetches. Put the definition in the glossary and in the oracles.

### F-019 - [low] The text check does not say how it treats numbers written as words
- Where: 02-requirements.md FR-003 (Statement and Acceptance-oracle), NFR-006 Scenario, VER-003
- Problem: FR-003 checks "every number" in AI text against the allowed kinds. The bad-text set in NFR-006 lists "wrong or open-kind numbers" but does not require numbers written as words ("five hundred birds", or the Swahili equivalent such as "mia tano") or in mixed forms. A check that reads only digits would pass the oracle and still let invented numbers through.
- Why it matters: Claude often writes numbers as words, especially in Swahili prose. This is the main path by which RISK-003 could get past the safety control.
- Requested change: State that numbers in words (in both languages) are numbers for FR-003, and require such cases in the NFR-006 bad-text and good-text sets.

### F-020 - [low] Equipment counts per bird (feeders, drinkers, nest boxes, perches) have no listed kind or welfare checker
- Where: 02-requirements.md "Kinds of number in a plan", FR-005 (materials list), BR-002
- Problem: A layer house's materials list naturally includes feeders, drinkers, nest boxes and perches. Their counts follow from per-bird welfare ratios. The kinds-of-number table has no such row, so either these counts fall under "materials quantities", checked only by the fundi or quantity surveyor (not a welfare checker), or they are an unlisted kind that FR-003 must withhold. That second case would raise the share of good text that gets blocked (RISK-012).
- Why it matters: A wrong nest-box or feeder ratio harms birds, and the requirements do not say whether the vet checks it.
- Requested change: State whether equipment counts appear in plans. If they do, add a kind with the livestock officer or vet as checker (or say explicitly that the fundi's materials check covers them). If they do not, say so.

### F-021 - [low] BR-005's example contradicts its own oracle on the deletion lag
- Where: 02-requirements.md BR-005 Example versus BR-005 Acceptance-oracle and NFR-003
- Problem: The example says that when 30 days have passed with no visit, the plan "no longer exist[s]". The oracle and NFR-003 allow it to remain until the first daily run after day 30 (up to 31 days). Pass 001 raised this same 30-versus-31 conflict (F-013), and it now remains only in the example.
- Why it matters: A tester following the example would fail a correct build.
- Requested change: Make the example match the oracle.

### F-022 - [low] Load-bearing platform facts are cited from the analyst's reading, not from evidence records
- Where: 00-brief.md conflicts item 15; 02-requirements.md "Where planner data may sit" (backups, logs and event-log rows), RISK-009, "Notes for the lead" last item
- Problem: The Kenya-only component check (apps/ops/inventory.py), the backups and point-in-time recovery component, the application-logs component, the 3-year append-only event log (apps/core/models.py, apps/privacy/retention.py) and LP-1 support BR-007's exception, the event-log row and RISK-009. They are cited only as "analyst read, not yet an evidence record". No SRC record exists for them in the frozen bundle.
- Why it matters: On a sensitive profile, privacy requirements rest on claims that cannot be traced to a verified record at the base SHA.
- Requested change: Register these facts as evidence records (researcher), or mark the dependent statements as assumptions with a validation owner.

## Observations (not findings; outside the candidate)
- MANIFEST "Specialist consultations" is still empty, although the candidate now lists the five launch checks (LP-P1 to LP-P5) and asks the lead to record them with `pex.sh specialist require`. Pass 001 F-014 is closed as fixed because the candidate side is done. The recording is still outstanding as a lead action.
- MANIFEST "Assumptions" is empty. PA-01 to PA-03 (00-brief.md) are proposed with validation owners but not recorded. PA-03 (komy does not read planner records by direct database access) is load-bearing for BR-005 and FR-013.
- The pass 001 observation on Profile, Framing and Policy receipts quoting what look like I-001 question numbers is still open, as the candidate's own note says.
- Q-055, Q-056 and Q-057 were answered by option labels ("1 a, 2 yes, 3 a, 4 a, 5 yes"). Q-057 bundles five separate confirmations into one "yes" (SRC-030 notes the caveat). This is acceptable as recorded, but the lead may want to restate those five points in the approval brief.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Q-036 records the data-owner's decision (privacy rules apply, with a lawyer-checked exception for Claude); BR-007 and FR-011 add the notice before submit with the platform's privacy contact (Q-037); Q-016 is answered (the lawyer checks the warning, the notice and the data handling); RISK-009 updated. The launch-timing part of the compliance question is raised separately as F-016. |
| F-002 | 001 | fixed | "Where planner data may sit" names the live records, backups and recovery archive, logs, event log, AI provider and counts, each with a decided limit (Q-038, Q-056); RISK-010 records the residual. The remaining start-point ambiguity for backups (Q-058) is raised as new finding F-015. |
| F-003 | 001 | fixed | Q-039 decides the preliminary plan contents and deep litter only; FR-002 and FR-005 state the contents with oracles; cages are a non-goal. |
| F-004 | 001 | fixed | "Kinds of number in a plan" lists every allowed kind with its checker; ventilation and timings are checked by the vet (Q-040); the budget table by the fundi or quantity surveyor (Q-033); step numbers and repeated answers need no checker (Q-057). Equipment counts are raised separately as F-020. |
| F-005 | 001 | fixed | NFR-006 gives a measurable test set (at least 50 bad and 50 good texts per language, 100 percent of bad texts withheld, at most 10 percent of good texts withheld; Q-041); FR-012 counts withheld plans and alerts above 1 in 4 a day. Numbers written as words are raised separately as F-019. |
| F-006 | 001 | fixed | Q-015 answered (English and Swahili throughout); Q-042 names the translator, the lawyer's check of both languages and komy's approval; BR-001 and VER-017 updated. |
| F-007 | 001 | fixed | Siting and approval raised and answered as Q-043; BR-008 adds the county note with the lawyer's check; RISK-011 covers the risk; siting distances are a non-goal and are withheld by FR-003. |
| F-008 | 001 | fixed | Earlier "all suggestions" answers read back in groups A to D (Q-051 to Q-054) and groups 1 to 4, with changes recorded (Q-012 cap); Q-034 and Q-035 answered; "Approval preconditions" tracks this. |
| F-009 | 001 | fixed | Units set (Q-045, length and width in metres or feet), ranges taken from the checked rules, conflict behaviour decided (Q-046, FR-015), and the impossible "other birds" exception replaced. |
| F-010 | 001 | fixed | The OUTCOME-001 guardrail now covers withheld plans, wrong-plan and harm reports, and unchecked numbers (FR-012, FR-014); PA-01 (phone and internet access) and PA-02 (target with no baseline) are proposed with validation owners. Recording them in MANIFEST is a lead action (see observations). |
| F-011 | 001 | fixed | FR-013 states that plans are never joined to a signed-in identity and that komy sees counts only in the back office and admin pages, with oracle VER-022; the support link case is decided (Q-048); direct database access is stated as assumption PA-03. |
| F-012 | 001 | fixed | Q-049 and FR-008: a plan starts only if it cannot pass the cap, komy sets the exchange rate by hand and the rate is stored with each cost, the month follows East Africa Time; NFR-005 is consistent. |
| F-013 | 001 | fixed | The BR-005 oracle, FR-006 and NFR-003 now agree (due at 30 days, removed by the first daily run, at most 31 days). One leftover inconsistency in BR-005's example is raised as F-021. |
| F-014 | 001 | fixed | "Launch preconditions" LP-P1 to LP-P5 list the required specialists and their checks; CON-002 now states its coverage correctly; FR-003 stops banned payment and messaging-app terms (Q-041). Recording the specialists in MANIFEST with `pex.sh specialist require` is still a lead action (see observations). |
