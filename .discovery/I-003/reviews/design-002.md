# Review - design pass 002

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 002
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v003
Candidate-hash: sha256:8bad6b0d5a5a042fbaf4d9a5788fca41e53fe7a1438a37d88f6ad879bc9ffab5
Inputs: .discovery/I-003/baselines/design/v003 (MANIFEST.md, 03-options.md, 04-system-design.md, 05-data-and-risk.md, adr/ADR-006 and ADR-007 read in full, other ADRs checked by search, decisions/ and evidence/SRC-038, SRC-039); .discovery/I-003/baselines/requirements/v015/artifacts/02-requirements.md (parent requirements, sha256:e72e646e...7535 as recorded in the design MANIFEST; "Hold end states", FR-021, FR-022, FR-025, CON-004, CON-007 read in full); .discovery/I-003/decisions/DEC-010 and DEC-011 (decided, Record 2), with DEC-001, DEC-003, DEC-005, DEC-007 to DEC-009 relied on as cited in the candidate (DEC-002, DEC-004, DEC-006 superseded, not relied on); charter .discovery/_toolkit/roles/architecture-reviewer.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; project guidance CLAUDE.md; prior review reviews/design-001.md.
Verdict: CHANGES_REQUESTED
Residual-risks: none

Summary: the rework is thorough and closes all sixteen findings of design-001. DEC-010 and DEC-011 now re-route the trial conditions by a human decision, and a live-copy intake switch enforces them. Each party has its own code secret. The no-show wait, the support decisions and the restore case are defined from v015 rule 3 and rule 10. The longest hold and the cap A are recomputed (432.5 h; A = P minus 411.5 h, which I checked). CON-004 now settles the provider holding limit. A coverage table traces every v015 node. One new medium finding blocks approval: while a restore case is open, the design pauses every deadline of the hold. That includes owner time limits which v015 lets only an outage move, and it can change which row applies. The other three new findings are low.

## Findings

### F-017 - [medium] The restore case pause stops owner time limits that v015 lets only an outage move
- Where: 04-system-design.md "Clock and values" bullet "Restore case pause (rule 3 (iii), corner C25)" ("every deadline of that hold stops, W included"); States row "Needs support"; corner C25 owner-status column ("the pause of the hold's deadlines while the case is open is the design's answer to how this extension combines with the others"); 05-data-and-risk.md "Backup, restore and recovery" (last bullet but one); VER-106; path P77.
- Problem: v015 rule 3 (iii) and Q-113 C25 say only that the home stays held while support decides the app-opened disagreement, within 48 hours or E20. The design goes further. It stops every deadline of the hold, beyond the restore's own outage window. That covers the no-show wait W and with it the 24 hours in which a record made without signal may arrive (rule 9 and R-32, an outcome: it counts only if it "reaches the server within 24 hours"). It also covers the support limits of other cases open on the same hold (an alert's 24 hours under NFR-007, a report's 3 days from the report under rule 10 and E20), the lister's 48 hours to answer a report, and the E13 24-hour money wait. The owner time limits table lets these move only by an outage (E16 (c)). CON-007 says the flow "may not create, drop or change an outcome or a time limit". The Review pause, by contrast, lists exactly which deadlines stop, and komy accepted that list (corners 6 and 9, Q-091). It also says that W and the arrival limit never pause.
- Why it matters: an offline record that arrives after the R-32 limit, as moved by the outage only, would still count while the restore case is open. That can turn E5 or E7 into Visited, which changes the fee and the strikes. An open alert or report on the same hold could run past its owner limit without reaching E20 when v015 says it should.
- Requested change: limit the restore case pause to what rule 3 (iii) gives: the hold end is held, along with the deadlines that the accepted Review pause already stops. For each owner limit named above, say whether it keeps running, apart from the restore outage window. Or, if the facts in doubt really do need those limits stopped, put that to komy before design approval as CON-007 requires. Update P77 and VER-106 to match.

### F-018 - [low] Q-115 and Q-116 are cited to the MANIFEST Questions register, which the frozen bundle does not contain
- Where: 04-system-design.md header note (Q-115 readings, Q-116), "Decided direction" table rows 7 and 8, Rollout steps 3 to 5; 05-data-and-risk.md header and "Proposed questions".
- Problem: this is the same pattern as F-010. The candidate cites "MANIFEST Questions register, receipt user-turn:2026-12-24/Approve all (condition decisions and readings)" for Q-115 and Q-116, but no SRC record for them is in the bundle. Their substance can be traced: DEC-010 points 2 and 3, DEC-011 point 2 and DEC-010's Option A cons were decided under that same receipt. So no human decision is missing, but the candidate cites a source a reviewer cannot open.
- Why it matters: it keeps the receipt trail that F-010 asked for, and Gate 5 readers will need it.
- Requested change: cite the DEC-010 and DEC-011 clauses that carry each Q-115 reading and Q-116, or add an evidence record for them to the bundle.

### F-019 - [low] The append-only hold fact log and FR-025 (a)'s 90-day location replacement are not reconciled, and the registration record has no mapped period
- Where: 05-data-and-risk.md "Data concepts and ownership" (Hold fact log: "append-only", contains check-ins and codes; Action receipt: server copy in the fact log); "Retention, residency and deletion" (check-in records row; mapping table, Hold fact log row); Registration concept.
- Problem: FR-025 (a) requires the precise check-in location to be replaced by distance and accuracy 90 days after the outcome is final. The design stores check-ins in an append-only log, and maps that log to CON-005, which is never deleted. It does not say where the precise location lives so that it can be replaced without editing the log. The Registration record (decision, reason, who decided) is not mapped to any FR-025 or CON-005 kind. Minor: the header says ADRs are in `drafts/adr/`, but the frozen bundle holds them under `artifacts/adr/`.
- Why it matters: if this is left open, the building team either breaks the append-only rule or keeps precise locations forever, and FR-025 (a) is not met.
- Requested change: state where the precise location is held (for example in a separate record that the log references) and how it is replaced. Map the registration record. Fix the ADR location note.

### F-020 - [low] After a restore, the replay request may not reach phones that the restored database does not know
- Where: 04-system-design.md "Restore and replay" ("the server asks every app active since the restore point to resend its stored receipts"); 05-data-and-risk.md "Backup, restore and recovery" (Recovery from a lost period).
- Problem: the restored database has no record of sessions, push tokens or sign-ups created in the lost window, so it cannot know every app that was active since the restore point. A phone whose only confirmed actions fall in that window may never be asked to resend.
- Why it matters: lost confirmed actions are the F-008 concern. Without them a hold can end up in Needs support, or in the wrong row, when a replay could have proved its facts.
- Requested change: make the replay start from the phone. For example, each phone that holds receipts not yet acknowledged resends them at its next contact once the server signals a restore. Add this case to VER-106.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | DEC-010 (risk-owner) and DEC-011 (product-owner), decided Option A with receipts, supersede DEC-004 and DEC-006 and move the trial and provider conditions from design approval to before any real person, home or fee. The Rollout table "Conditions before anything real" names each condition, its owner and its status, and the live-copy intake switch enforces them (VER-107, RISK-123). 03-options "Readiness" is now consistent with this, including RQ-006. |
| F-002 | 001 | fixed | Each party now has its own code secret per viewing. Each phone holds only its own, the server alone checks a received code, and a self-made counterpart code is refused (Offline check-in, ADR-006, threat table, P61, VER-110). |
| F-003 | 001 | fixed | "Reviews during Presence provisional" applies Q-109 and v015 rule 10: the report is checked after the no-show facts settle, W never pauses, a re-read E7 stays provisional until W, and same-minute ties are ordered. The paths P72 to P75, P80 and P81 each have a single answer. |
| F-004 | 001 | fixed | v015 rule 3 (i) and (ii) (Q-113, Q-114) define the continuation after a "both present" decision (C24). The longest hold (432.5 h) and A = P minus 411.5 h are recomputed; I checked the arithmetic. Paths P70, P71, P76, P82 and P83 are added. |
| F-005 | 001 | fixed | CON-004 (Q-110) now allows only a provider that extends the holding time on instruction. The server extends 72 h ahead, confirms by re-query and alerts on failure (P78). The remaining case, every provider setting a total limit, cannot meet CON-004, so it is routed to komy under DEC-003 before a provider is chosen, with real payments off meanwhile. RISK-102 stays residual. |
| F-006 | 001 | fixed | Q-111 is in v015: support limits count elapsed time every day and no working-days setting exists (ADR-007). The lister's 48 hours are elapsed time. |
| F-007 | 001 | fixed | The service's own health records take over after 3 minutes, which keeps hold ends within NFR-001's 5 minutes (Outages, P55, VER-101). |
| F-008 | 001 | fixed | Signed receipts are kept on the phone for 72 h and replayed. Needs support is bounded by C25 (automatic disagreement, 48 h or E20, v015 rule 3 (iii)). New issues about the pause scope and replay reach are raised as F-017 and F-020. |
| F-009 | 001 | fixed | v015 FR-021 (Q-113, C26): a payout due during the wait goes on time to the previous verified number. There is no staff check, so FR-024's role is unchanged (P79, VER-103). |
| F-010 | 001 | fixed | SRC-038 (Q-106 "Later release") is in the bundle and cited. RISK-116 states the widened exposure for the risk-owner, and the parked rule is to be carried into the Gate 5 delivery map. |
| F-011 | 001 | fixed | v015 FR-025 (a) to (h) (Q-112) are applied, and the remaining concepts are mapped to an FR-025 or CON-005 kind. Retention after consent is withdrawn goes to the lawyer before real data (Rollout step 5). Remaining detail is in F-019. |
| F-012 | 001 | fixed | A vault permission model is specified: workload identity only, a deny rule, data-access audit logs in a locked bucket, alerts and a break-glass account (VER-112). The remaining exposure is named as RISK-121 (risk-owner). |
| F-013 | 001 | fixed | Rollout step 5 now says the pilot handles real personal data with no real money, in the live copy only. It starts only after the DEC-010 and DEC-011 conditions, the lawyer's hosting check and FR-025 (h). VER-033 is met with real registrations. |
| F-014 | 001 | fixed | "Coverage of requirements v015" traces every BR, FR (FR-001 to FR-035, with no FR-030), NFR through the Quality targets table, CON and RISK-001 to RISK-020, each with a deferral id where one applies. |
| F-015 | 001 | fixed | The table lists which recovery steps are automatic and which are manual. A named operator who has passed VER-106 is a condition before real money (step 6), and RISK-122 (risk-owner) covers the gap until then. |
| F-016 | 001 | fixed | Each detail is marked either contractual (ADR-002, ADR-003, ADR-006) or an example within a delegated limit ("Delegated to implementation"). |

Residual risks the risk-owner should see at design approval (named, none accepted here): RISK-119 (lone offline renter), RISK-116 (widened while Q-105 (b) is parked), RISK-102 (provider extension failure, uncapped hold length), RISK-121 (owner-level console access to IDs, detected not prevented), RISK-122 (no named operator; this also covers the real-data pilot, step 5, which runs before the operator condition of step 6), RISK-123 (real data before the conditions hold), RISK-120 (single-zone database against 99.5%), RISK-109 (support unstaffed), RISK-107 (hosting abroad) and RISK-103 (payout redirection). RISK-117 (cost, no ceiling) is for the sponsor.
