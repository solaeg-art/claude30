# Review - design pass 001

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 001
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v002
Candidate-hash: sha256:b7daa27358ef1930d71d6d1d5971307785e451c27601366a680100e34f0de3cc
Inputs: .discovery/I-003/baselines/design/v002 (MANIFEST.md, 03-options.md, 04-system-design.md, 05-data-and-risk.md, adr/ADR-001 to ADR-009, evidence/SRC-037); .discovery/I-003/baselines/requirements/v013/artifacts/02-requirements.md (parent requirements, sha256:dfe1fc07...3855 as recorded in the design MANIFEST); .discovery/I-003/decisions/DEC-001, DEC-003 to DEC-009 (decided records; DEC-002 superseded, not relied on); charter .discovery/_toolkit/roles/architecture-reviewer.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; project guidance CLAUDE.md. No earlier design review exists.
Verdict: CHANGES_REQUESTED
Residual-risks: none

Summary: the design is thorough and traceable on most fronts. The hold state flow, precedence, path catalogue, outbox and idempotency, outage handling, vault and ADRs are strong. Five gaps block approval. The decided DECs set preconditions for Gate 4 approval that the design does not meet. The offline in-person code, as designed, can be forged by one party. The flow leaves three money paths without a defined outcome or continuation, which CON-007 forbids. The remaining findings are about consistency, data and operations.

## Findings

### F-001 - [high] Gate 4 approval preconditions set by decided DECs are not met and not re-routed
- Where: 04-system-design.md "Rollout" steps 2 and 3 and "Delegated to implementation" (not delegated: the at-the-home distance); 03-options.md "Readiness for options review" (last bullet); DEC-004 Required-by and Record 2; DEC-006 Recommendation and Record 2.
- Problem: DEC-004 (risk-owner) says the measuring method "is confirmed by the SPIKE-001 result before Gate 4 design approval". DEC-006 (product-owner) acknowledges that "the at-the-home distance is set from SPIKE-003 and reported to komy before design approval". The candidate's own 03-options lists "Before Gate 4 approval: SPIKE-001 to SPIKE-003 done and recorded as evidence; RQ-005 and RQ-006 done". The design records no spike results. It moves the spikes to Rollout step 3, worded "before design approval of the measuring default", which is a narrower condition than the DECs state. The distance stays an open value that komy must set.
- Why it matters: if the design is approved as frozen, it quietly relaxes conditions the owners acknowledged when they decided. The presence rows (E5, E7, E13) and the measuring default rest on values nobody has measured.
- Requested change: either record the spike results (and the distance) as evidence before approval, or state plainly in the design which DEC conditions are still unmet and for each one name the human (risk-owner for DEC-004, product-owner for DEC-006) who must accept a conditional approval or a superseding record. Make 03-options and 04-system-design consistent on what must happen before Gate 4 approval, including RQ-006.

### F-002 - [high] One shared per-viewing secret lets either phone produce the other party's in-person code
- Where: 04-system-design.md "Offline check-in" bullet 1; ADR-006 Decision; 05-data-and-risk.md threat table row "Offline record to server" and abuse row "A renter at a home with signal claiming no signal".
- Problem: "both apps receive a per-viewing secret... each app shows a short time-based code made from that secret". If both devices hold the same secret, a modified or rooted app on either side can work out the code the other party would have shown. The code then stops proving that the two people met. The abuse table's claim that "a lone renter cannot use it" depends on each device being unable to generate the other's code.
- Why it matters: under FR-029 and v013 rule 9, a code-bearing offline record decides E5 or E7 against Visited. A forged code can move the fee (E7 refund plus lister strikes, or E5 payout) and strikes, and can neutralise RISK-119's protections in reverse. This sits on a trust boundary with money on it.
- Requested change: specify secret distribution so that each party's device holds only the material for the code it displays, the other party's code is checked only by the server, and neither device can derive the other's code. Add a threat-table row and a test (for example in VER-110) showing that a record carrying a self-generated counterpart code is refused.

### F-003 - [high] A report or alert opened during Presence provisional contradicts rule 10 and Q-088, and its effect on W is undefined
- Where: 04-system-design.md "Clock and values" (Review pause: the list of stopped deadlines leaves out W); "States" rows "Presence provisional" and "Review pause (report)"; the paragraph "Facts that arrive during Presence provisional are kept in the log and applied in order only if the provisional row is replaced"; the diagram note "every pre-outcome state can enter a pause"; path catalogue P01 to P71.
- Problem: three statements conflict. (a) Any pre-outcome state can enter a review pause. (b) Facts that arrive during Presence provisional are only logged unless the provisional row is replaced. A report made during W would therefore not pause the home or ask the lister at once, against Q-088 (an owner outcome in v013 rule 10 and the owner time limits) and E22. (c) The pause does not stop W. So if a report is open when W ends, E5 or E7 would become final, but v013 rule 10 (R-27 (d)) lets only E15, E16 (b), E24, E20, E1 and the report's own rows end a hold while a report is open. Nothing settles how Q-074 point 1 ("whichever happened first") applies between a lister absence (E7) and a report. In addition, "a counted late record arrives... renter in and lister not: E7" does not say whether the replaced E7 stays provisional until W, since the lister's own late record could still arrive.
- Why it matters: CON-007 requires every timer combination to end in one table outcome, and VER-056 (3) and (5) require a test for each path. These are money and strike paths (E7 refund plus strikes, against E9, E18 or E20) with no defined answer.
- Requested change: define report and alert handling during Presence provisional consistently with rule 10 and Q-088. State whether W pauses, and which row wins when a report is open at W. State that a re-read E7 or E5 stays provisional until W. Add paths for these cases. Where the owner rows do not settle the precedence (E7 against a report), raise a question to komy before design approval, as CON-007 requires.

### F-004 - [high] After a disagreement decided as "both present", the flow has no continuation, and its wait is left out of the longest-hold and cap-A arithmetic
- Where: 04-system-design.md "States" row "Presence provisional" ("a disagreement is raised: waits for the support decision (48 hours) or E20"); corner C20; "Longest hold" table; "Clock and values" after-hold cap A (A = P minus 315.5 hours); ADR-003 Decision.
- Problem: v013 rule 11 says a support decision "says which row's facts are true". When the team finds that both people were present, neither E5 nor E7 applies, and under rule 4 (Q-103) the hold should go on as a viewed hold. The design defines the viewed-hold end (V) only for "a counted late record" (C20), not for a support decision, which can land up to 48 hours after W and well past H. The longest-hold chain and the cap-A formula also leave out this wait. For example, a disagreement raised just before W (117.5 h) and decided at 165.5 h, followed by match, signing, one rejected alert and one support-team report, ends at about 384.5 h, not 336.5 h. A cap set from P with that formula can therefore let a hold outlast the provider's holding period.
- Why it matters: this is a path with no defined end moment (CON-007, NFR-001). It also miscalculates the figure that RQ-006 and DEC-003 rely on to pick a provider and set the after-hold cap.
- Requested change: define the hold end after a disagreement decided with no ends row (with the owner's approval if it needs a new verdict window). Add disagreement and outage waits to "Longest hold" and to the derivation of A, or explain why they cannot stack. Add a path test.

### F-005 - [high] No outcome is defined for a hold that outlasts the provider's holding period
- Where: 04-system-design.md "Longest hold" last paragraph ("outages and repeated reviews are not capped and stay with RISK-102"); 05-data-and-risk.md RISK-102; ADR-003.
- Problem: the design accepts that outages and repeated reviews can stretch a hold without limit, but no path says what happens when the provider's limit P is reached while the hold is still running. The provider might settle, return or freeze the money. That move would happen outside the flow, with no table row recording who gets the fee or what strikes follow.
- Why it matters: CON-007 says "A path whose outcome the table does not settle... goes back to komy before design approval". Listing it as a residual risk does not meet that rule, because the risk-owner cannot accept away a missing money outcome that the requirement says must be decided.
- Requested change: define the system's behaviour as the limit approaches (alerting, and the instruction the server sends). Put the outcome question to komy (sponsor and product-owner) before design approval, or show that a cap on review and outage stacking keeps every hold inside P.

### F-006 - [medium] A "working days only" support clock would change owner time limits that v013 states in hours and days
- Where: 04-system-design.md "Longest hold" (Support clock), "Runtime flows" step 6, "Operational ownership"; ADR-007 Decision; path P62.
- Problem: the design builds a country setting that lets the support limits run on working days only, to be picked by komy's Q-094 answer. v013 states these limits as elapsed time: NFR-007 (24 hours from the alert), NFR-009 (48 hours), rule 10 and E20 (3 days from the report), and NFR-006 by extension. Choosing "working days only" would change owner time limits and NFR measures, which the design may not do (CON-007). The design also leaves unclear whether the lister's 48 hours to answer a report, which is not a support limit, follow the same setting. Corner 3's timing ("the 48 hours end 24 hours before the 3-day limit") depends on that.
- Why it matters: a configuration switch would quietly amend approved requirements.
- Requested change: state that the "working days only" setting can take effect only after a requirements amendment by komy, and say so where Q-094 is cited. State which clock the lister's 48 hours use under each setting.

### F-007 - [medium] The monitor-unreadable fallback can make holds end later than NFR-001's 5 minutes
- Where: 04-system-design.md "Outages" bullet 1 (worker resumes after the monitor has been unreadable for 15 minutes, with no window recorded); "Failure, retry, idempotency and consistency" (Timers); NFR-001 row of "Quality targets".
- Problem: when the external monitor fails while the service is up, firing is held for up to 15 minutes and no outage window is recorded. In real time the home stays held, and others cannot reserve it, for up to about 15 minutes past the flow moment. Stamping the outcome with the flow moment does not change when the home is actually released. NFR-001 requires 100% of holds to end within 5 minutes.
- Why it matters: this breaks an approved quality measure whenever a third-party monitor fails.
- Requested change: bring the fallback inside the 5 minutes (for example, the server's own health check takes over sooner), or show how NFR-001 is met in that case, and add the boundary to VER-101 or P55.

### F-008 - [medium] "Needs support" after a restore has no time limit or default, and lost online check-ins can flip money rows
- Where: 04-system-design.md "States" row "Needs support"; 05-data-and-risk.md "Backup, restore and recovery" (RPO 5 minutes; "its timers do not fire until a person checks it"); "Failure modes" row "Database lost or corrupted".
- Problem: a hold in Needs support has no time limit and no default outcome, so owner limits (NFR-001, NFR-006 refunds within 3 days, the support limits that end in E20) can be missed without bound. An RPO of 5 minutes can also lose online check-ins, answers or signatures the server had already confirmed. Online records are not kept on the phone after confirmation, so they cannot be re-sent, and the restored facts would then point to E5 or E7 wrongly.
- Why it matters: a restore inside the availability budget could move fees and strikes to the wrong party, or leave holds open indefinitely.
- Requested change: give Needs support a time limit and a default within the owner rows (for example, route to the E20 rule through a raised disagreement), or raise it with komy. Keep each confirmed party action on the phone, with its action id, for at least the RPO plus a margin so it can be replayed after a restore. Add both to VER-106.

### F-009 - [medium] The 72-hour hold on a changed payout number can alter the payout moment owner rows name, and adds a duty to the approver
- Where: 05-data-and-risk.md threat row "Phone app sign-in", RISK-103, VER-103; 04-system-design.md trust boundaries (sensitive actions).
- Problem: "payout number change needs the approver's check and a 72-hour wait during which no payout goes to the new number". E1 pays the landlord "when the second signature is recorded", and E17 (b), E19, E3 and E2 pay "at once". The design does not say what happens to a payout that falls due inside the 72 hours (delayed, or sent to the old number). It also gives the registration approver a new role that v013 does not assign (FR-024 limits that role to registrations and IDs).
- Why it matters: a security control could change the timing of an owner money outcome, and the approver workload behind RISK-011 and NFR-008 grows.
- Requested change: state the effect on a payout due during the wait and show that it keeps each row's moment. If it cannot, put the control to komy as product-owner. Name who checks the change, and why.

### F-010 - [medium] Komy's approved answer Q-105 (b) is set aside on the strength of Q-106, which has no evidence record in the bundle
- Where: 04-system-design.md header note, "What still needs you" (2), corner C17, "Delegated to implementation"; 05-data-and-risk.md abuse row "Paying to see the exact address, then reversing", RISK-116, "Proposed questions"; ADR-003 Consequences.
- Problem: SRC-037 records komy approving Q-105 (b): a renter whose payment was reversed cannot reserve again until the support check closes. The design does not implement it and cites "Q-106" each time. No SRC for Q-106 is in the frozen bundle, so a reviewer cannot confirm that a human decided to park the answer. The design's reason is sound: the block would restrict reserving, which v013 BR-005 and E16 (b) do not allow without an amendment. But the parking itself must carry a human receipt.
- Why it matters: without that receipt, an owner answer is dropped inside the design (charter: no human decision quietly made). Parking it also widens RISK-116, because repeat reversals then reveal exact addresses at no cost.
- Requested change: add the evidence record for Q-106 to the bundle and cite it. Make sure RISK-116's widened statement is what the risk-owner is asked to accept. State where the parked item is tracked for the later release.

### F-011 - [medium] The retention table does not cover several personal-data kinds in the data model
- Where: 05-data-and-risk.md "Retention, residency and deletion" against "Data concepts and ownership"; "Privacy" (subject requests: withdrawal of hosting consent).
- Problem: the retention table gives no keeping period for the following: the hold fact log (check-in locations, accuracy, codes); online check-in records; tape-measure photos and mismatch alert case files; past-tenant reviews (FR-014); ask-the-home questions and answers (FR-016); the reward points ledger; push device tokens; the staff action log; the ID viewer log; payout numbers on landlord accounts; and listing check history. Some may fall under FR-025's "payment, refund, dispute" class (CON-005), but the design does not say which. The design also decides that after hosting consent is withdrawn, documents are "deleted on the normal schedule", that is, kept abroad for up to a year. Whether s.49 allows that is a question for the data-owner and the lawyer.
- Why it matters: the charter requires lifecycle and deletion to be settled for each data kind, and BR-014 and FR-025 set komy's rules by kind. Data with no rule is kept indefinitely by default.
- Requested change: map each personal-data concept to an FR-025 kind. Where none fits, propose a question to the data-owner (do not decide it). Route the after-withdrawal retention to the data-owner and the lawyer (Q-015).

### F-012 - [medium] Cloud-administrator access to the vault falls outside the NFR-003 controls
- Where: 04-system-design.md trust boundaries "Server to sensitive store" and "Cloud console"; ADR-005; 05-data-and-risk.md threat row "Cloud console", RISK-106.
- Problem: komy holds owner rights on the cloud account, and the building team on-call can be granted live access. Owner rights normally allow granting oneself storage read and key decrypt permissions. The design restricts the vault to "the server's identity" at the network and application level, but says nothing about cloud permission separation (decrypt on the vault key only for the server's workload identity), break-glass procedure, or data-access audit logs on the vault and key. komy may not be the registration approver (Q-094).
- Why it matters: NFR-003 and BR-014 say only the approver and the named backup may open IDs. A console path that bypasses the logged viewer would make that guarantee unenforceable and invisible.
- Requested change: specify the permission model for the vault bucket and its key, the audit logging, and the break-glass rule, and state the remaining exposure as a residual risk with its owner.

### F-013 - [medium] The pilot step uses real landlords but promises no real personal data
- Where: 04-system-design.md "Rollout" step 5; DEC-008 Record 2 consequences; VER-107; VER-033 (requirements).
- Problem: step 5 runs a "Kenya pilot with a few real landlords and no real money and no real personal data until the lawyer confirms". Real landlords who register, film their homes or give phone numbers are real personal data. VER-033 asks the pilot to measure registration approval times, which needs real IDs.
- Why it matters: either the pilot breaks DEC-008's "a Kenyan lawyer confirms before any real data is collected", or it cannot produce the evidence VER-033 needs.
- Requested change: say what data the pilot handles and in what environment. Either order the lawyer check before the pilot, or limit the pilot to made-up data and say how VER-033 is then met.

### F-014 - [medium] There is no coverage map from the v013 nodes to the design
- Where: 04-system-design.md and 05-data-and-risk.md as a whole (the "Quality targets" table covers only NFR-001 to NFR-013 and CON-008).
- Problem: no table traces each BR, FR, CON and RISK of v013 to the design element that serves it. Several have no visible design answer: FR-010 rewards and false-report point removal, FR-014 reviews and reporting (Q-026 open), FR-016, FR-017 (sharing never reveals name, phone or address), FR-033 labels, FR-034's effect on publishing and staff controls beyond one line, FR-011 relisting, CON-001 and VER-028, and requirement risks RISK-003, RISK-005, RISK-008, RISK-012 and RISK-014. 05-data-and-risk says only that RISK-001 to RISK-020 "stay as written".
- Why it matters: the charter requires every approved node to be addressed or explicitly deferred by a human decision, and a reviewer cannot confirm that without the trace.
- Requested change: add a coverage table (node, design element or deferral with its decision or question id).

### F-015 - [medium] Nobody is named for operations, yet recovery depends on someone acting
- Where: 04-system-design.md "Operational ownership" (on-call: nobody yet; komy receives every alert), "Observability"; 05-data-and-risk.md "Failure modes" (timer worker stops: restart; key service lost: provider recovery).
- Problem: komy is non-technical and works from a tablet (CLAUDE.md). Several recovery steps assume a capable operator: restarting the worker, running a restore within the 2-hour RTO, key recovery, and acting on reconciliation differences. No residual risk names this gap. RISK-109 covers support staffing only.
- Why it matters: the RTO, NFR-001 and NFR-006 rest on human action that nobody has been given.
- Requested change: state which recovery steps are automatic (for example, managed restart of the worker). For the rest, name a residual risk with its acceptance owner, or a condition that must be met before real money is switched on.

### F-016 - [low] Implementation details sit in prose without an ADR, and one contradicts the delegation table
- Where: 04-system-design.md "Failure, retry, idempotency and consistency" (skip-locked claims, retry schedule of 1, 5, 15 and 60 minutes then hourly), "Containers and boundaries" (`/v1` path), against "Delegated to implementation" ("Retry intervals inside the limits above").
- Problem: some details are given as fixed in the prose but delegated in the table. Only some of them are made contractual by ADR-002 or ADR-003.
- Why it matters: it is unclear which details are binding on the building team (charter: boundary with execution).
- Requested change: mark each one either as contractual (with an ADR reference) or as an example within the delegated limit.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |

Residual risks the risk-owner should see at design approval (named, none accepted here): RISK-119 (lone offline renter), RISK-116 (widened while Q-105 (b) is parked), RISK-102 (provider holding limit and uncapped hold length; see F-004 and F-005), RISK-120 (single-zone database against 99.5%), RISK-109 (support unstaffed), RISK-107 (hosting abroad), and the console-access and no-operator exposures once F-012 and F-015 name them.
