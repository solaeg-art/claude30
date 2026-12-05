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
Candidate: baselines/design/v001
Candidate-hash: sha256:ed4bf5c52cac9713573aba242c6f912cd31710ed4c93b60133d090c3183691e4
Inputs: .discovery/I-002/baselines/design/v001/ (MANIFEST.md, 03-options.md, 04-system-design.md, 05-data-and-risk.md, adr/ADR-001 to ADR-014, decisions/DEC-001 to DEC-017); .discovery/I-002/baselines/requirements/v012/artifacts/02-requirements.md and evidence/SRC-043.md (Q-072); .discovery/_toolkit/roles/architecture-reviewer.md; .discovery/_toolkit/discovery-flow.md (Gate 4); .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md. No earlier design review exists. Not read: I-001's design v003 and the platform repository (outside this charter's inputs), so I could not check the candidate's statements about I-001's shared-file edits against I-001's own records.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary for the lead

Coverage is complete. Every BR, FR, NFR, CON and RISK in v012 is traced in
04 "Requirement trace" and 05 "Requirement risks after design". The design
follows the decided records, and DEC-017 properly replaces DEC-013. The
SPIKE-004 timing change comes from komy's own Q-072 a answer as architect
(SRC-043), not from the designer. Every residual risk is named and left to
the risk-owner.

The design is sent back for one high finding and four medium findings:
- F-001: a confirm or remake that is cut off can leave a plan stuck for good.
- F-002: two admission checks sit outside the locked step, so they are not exact.
- F-003: the resume step that crosses both databases is not defined.
- F-004: turning the production switch off would write plan links into logs.
- F-005: a model or price change can starve set-asides that are already open.

The low findings are smaller corrections.

## Findings

### F-001 - [high] A cut-off final-design or remake request leaves the plan stuck, with no recovery
- Where: 04-system-design.md "Runtime flows" 4, 7 and 14, the state diagram (`confirming`, `writing_remake`), "Failure, retry, idempotency and consistency"; ADR-002 Decision; ADR-006 Decision
- Problem: Only an abandoned `writing` row is cleaned up (deleted after one hour). Nothing recovers a plan left in `confirming` or `writing_remake` when the process dies between the money step and the plan update. Flow 4 shows "the busy message" whenever a final "is being written". Flow 14 starts "none while one is running for the plan". So a stuck plan shows busy on every later press. Each "Open my plan" or "Confirm" press also counts as a visit, so the plan, and its open set-aside, can stay alive with no limit. A process dying mid-request is a likely event, not a rare one. Under ADR-006 a gunicorn worker that passes its 120-second timeout is killed together with all of its threads, and that ends every other planner request running in it. The design also never says what happens when "Delete my plan now" or the 30-day deletion removes a plan while its request is still running. In that case the set-aside has already been released, but settle says "the cost is taken out of its set-aside", and the finished request then writes to a row that no longer exists.
- Why it matters: A farmer who holds a preliminary plan may never get the final design his set-aside promises (FR-008, NFR-005 "0 waiting preliminary plans whose first final-design attempt is refused", BR-004). Remakes required by FR-014 may never complete. Money stays set aside without end, so new plans pause early.
- Requested change: Define the failure handling for every in-flight state, not only `writing`. Say how a stale `confirming` or `writing_remake` marker is recognised (for example by its age against the time budget) and what it returns to. Say how this lines up with the hourly hold tidy-up. Say what settle and release do when a plan is deleted while its request runs. Add VER-206 cases that kill the process in each of these states.

### F-002 - [medium] The harm-pause check and the overall daily-limit check run outside the locked transaction, so neither is exact
- Where: 04-system-design.md "Runtime flows" 2c and 2e, 4, 9 and 14; "Failure, retry..." row "Overall daily count"; ADR-013 Decision ("checked before and raised inside the one locked money check"); ADR-012 Decision ("checks for an open pause first")
- Problem: Flow 2c checks the harm pause and the day's start count before the rule engine runs. Step 2e only *raises* the start count inside the locked month-row transaction. Two submits made at the same moment can both read 59 and both start, which makes a 61st start. A harm report recorded between step c and the Claude call (or the equivalent point in confirms and remakes) still lets that request start. The failure table claims "the 61st start is always turned away (exact)", but the flow as written does not deliver that. The design also does not say whether recording a harm pause takes the same lock.
- Why it matters: FR-018 makes the overall 60 exact, and its oracle tests "the 61st new plan ... makes no AI request" across all processes. FR-014 oracle (2) says no AI request starts after a harm report. Flow 12 would still hold back the result, so the safety exposure is small. But a sensitive-profile control that the requirements call exact should be exact by design.
- Requested change: Re-check the day's count and the harm-pause state inside the same locked transaction that admits every Claude request (preliminary, final, remake). Make recording a harm pause serialise with that transaction. Keep the early checks only as a fast way to turn people away. Add a test with two simultaneous submits at a count of 59, and one with a harm report recorded during admission.

### F-003 - [medium] What happens to held results at resume, across the two databases, is not defined
- Where: 04-system-design.md "Runtime flows" 9 and 12 and the state diagram (`held_preliminary --> preliminary: resume ...`, `held_final --> ...`); ADR-012 Decision ("At resume, the planner compares each held result's versions ..."); 05 "Retention, residency and deletion" (planner database row: "a held result whose versions changed is removed at the resume")
- Problem: Resume is written in the platform database, but the held results live in the planner database, and there is no transaction across the two. The design does not say how held results are handled at resume:
  - whether the comparison and removal is a sweep run inside komy's resume request, a job, or a lazy step at each plan's next opening;
  - what happens if that sweep partly fails or the planner database is down when komy resumes;
  - what happens if resume is refused after part of the sweep has run;
  - when the "made under corrected rules" flag and the remake-due condition become durable.

  The state diagram shows plan-level transitions fired by "resume", but no plan-level event is defined.
- Why it matters: FR-014 says a held result whose rule changed "is never shown and is removed from the planner's records at the resume". A lazy or half-finished sweep could keep text that must never be shown, possibly until the 30-day deletion. It could also show it if the comparison is ever made against the wrong set of versions. This is the safety path after a rule is found wrong.
- Requested change: State the mechanism, its ordering with respect to the resume record, how it is idempotent and retried, and how a plan that is opened before the sweep reaches it is handled. If removal is lazy, say so and reconcile it with FR-014's "at the resume" wording through the lead. Add the matching VER-024 or VER-206 cases.

### F-004 - [medium] With the production switch off, plan-link addresses answer as if the planner did not exist, which writes links into logs; jobs under the switch are unspecified
- Where: ADR-014 Decision ("the address answers as if the planner did not exist"); 04-system-design.md "Rollback" (switch off as the first rollback step), "Deployment" (production public switch); ADR-005 Context (Django logs not-found addresses)
- Problem: After launch the switch is the stated way to roll back at once. Turning it off makes every plan-link GET and POST fall through to "not found". ADR-005 itself records that Django logs the address of not-found pages, and SPIKE-005 exists because of that. So every farmer who opens his link while the switch is off writes his token into the logs. The design also does not say whether the hourly deletion and tidy-up job keeps running while the switch is off. If it does not, plans could outlive 31 days and set-asides would never be released.
- Why it matters: BR-005 and FR-006 say logs never keep the link (RISK-201). The 31-day deletion promise (NFR-003) has to hold in every switch state.
- Requested change: State how planner addresses answer with the switch off after launch (for example the same 200 "expired" or "closed" page, with no log line that carries the address). State that deletion, tidy-up and the heartbeat run whatever the switch state. Extend VER-201 and VER-204 to cover both.

### F-005 - [medium] Open set-asides are not re-sized when the model, price table or reply limit changes
- Where: 04-system-design.md "Money rules" (Amounts), "Stack selection" Model ("a price change also changes the most-costs of new holds and set-asides"), "Delegated to implementation" (model choice, per-call limits); ADR-007
- Problem: A set-aside is stored as the dollar most-cost of a final design at the time of the preliminary start. If the model, the price table or the reply limit later changes, a waiting plan's final-design attempt needs the new most-cost. Its old set-aside may be too small, so the attempt depends on free room. Near the cap, the first final-design attempt is then refused. The design handles a rate change explicitly (FR-008 (1), (9)) but says nothing about these other changes. It also delegates the model and limits to the building team.
- Why it matters: NFR-005 requires "0 waiting preliminary plans whose first final-design attempt is refused because of the cap". The only exception it allows is komy's rate change. This change is operational and owned by the building team, so it could quietly break a must-level measure that the sponsor set.
- Requested change: Say what happens to open set-asides on a model, price or limit change. Options include re-sizing them under the lock as part of the change, refusing the change while the re-sized amounts would not fit, or naming it as a further exception, which needs the sponsor through the lead. Add the case to VER-008.

### F-006 - [low] After a platform-database restore, the runbook compares the month's cost but does not correct it, and the day's start count goes back too
- Where: 04-system-design.md "Rollback" (after a platform database restore); 05 "Backup, restore and recovery"
- Problem: A restore rolls back the month's recorded cost, the cost entries and the day's overall start count to the restore point. Spending after that point is lost from the record. The runbook only says "compare the month row with Anthropic's usage page". It does not say to record the missing cost, or that the day's count must be brought back to what was actually started.
- Why it matters: Recorded cost plus open amounts can then understate real spend, so the cap could be passed (NFR-005). The Anthropic backstop sits about a quarter above the cap. The 60-a-day limit could also be passed on the day of the restore.
- Requested change: Make the runbook step corrective: record the missing cost before the web process starts (and say who reads Anthropic's figures), and either restore or conservatively set the day's start count. Add this to VER-206's restore case.

### F-007 - [low] Two submits carrying the same form token at the same moment can both pass the idempotency check
- Where: 04-system-design.md "Runtime flows" 2b, 2e and 2f; "Failure, retry..." row "Submit / Repeat tap ..."
- Problem: Step 2b looks the token up before the money step, and the plan row is only inserted at step 2f. A quick double tap can pass 2b twice and write two holds, two set-asides and two start counts. The design does not state a unique constraint on the token hash, or what the losing request does when it meets one: release its amounts and show the winner's plan or the busy message.
- Why it matters: The "never starts a second call" claim depends on this. Without a stated rule, money can stay set aside until the 2-hour tidy-up, and the day's 60 is used up by a farmer's own double tap.
- Requested change: State that the token hash is unique and give the loser's handling: release in the same step, and say whether the second start counts toward the 60.

### F-008 - [low] Where the per-address limit gets the visitor's address, and why that source can be trusted, is not stated
- Where: ADR-013 Decision ("a map from the address Caddy forwards"); 04 "Trust boundaries" TB-1; VER-203
- Problem: The design does not name the header or the proxy-trust rule the planner uses to read the visitor's address behind Caddy. If the application reads the socket address, every farmer appears as one address, and 5 a day becomes the limit for everyone using that process. If it trusts a header the client supplies, one person can bypass the limit trivially. VER-203 tests within one process with a simulated address, so it would not catch either case.
- Why it matters: FR-018's per-address limit, and the RISK-204 treatment that relies on it.
- Requested change: State the address source and the trust rule as part of the contract with the existing front door, without changing the Caddy file unless a packet allows it. Add a hosted-test-copy check to VER-203 that real distinct addresses are seen as distinct and that a forged header is ignored.

### F-009 - [low] Protection of komy's planner-page actions is not stated, while planner POSTs are exempted from form protection
- Where: 04-system-design.md "Trust boundaries" TB-1 and TB-4; ADR-005 Decision ("Planner pages ... do not use form protection"); 05 "Threat analysis" TB-4 rows
- Problem: The design switches form protection (CSRF) off for planner POSTs, which is reasonable because they carry no ambient credential. It does not state that komy's planner page keeps the existing back-office form protection. That page uses the existing back-office session, which *is* an ambient credential. Its actions are: record harm report, record finding, resume, set the exchange rate. The threat table covers a stolen session but not a forged cross-site request.
- Why it matters: A forged "no table found wrong" finding followed by "Resume", or a forged rate change, would undermine the harm pause (FR-014) or the cap (FR-008).
- Requested change: State that komy's planner page keeps the platform's existing form protection and komy check, and that the exemption covers only the public planner addresses. Add a threat row and a check.

### F-010 - [low] When a held final design is counted under FR-010 is stated two ways
- Where: 04-system-design.md "Runtime flows" 12 ("a held final design then releases ... and is counted under FR-010 once" at the opening after resume, and "FR-010 counts a held final design once, when produced")
- Problem: The first sentence counts the held final design when it is shown after resume. The second counts it when it is produced. The months can differ, for example produced in June and shown in July.
- Why it matters: FR-014 (v012) says a held final design "counts once, when it is produced". This count is the OUTCOME-001 measure.
- Requested change: Keep one counting moment, the one FR-014 sets, and say so in flow 12 and ADR-012.

### F-011 - [low] Retention of the planner's records in the live platform database is not stated
- Where: 05-data-and-risk.md "Data concepts and ownership" (ledger entry, cost entry, harm-pause record, finding, exchange rate), "Retention, residency and deletion" (platform database row covers only backups); 04 "Capacity" Storage ("under 40,000 rows a year")
- Problem: The design gives a 30-day limit for released ledger entries in backups. It gives no lifecycle in the live database for released ledger entries (random reference and dates), cost entries, harm-pause records and findings. The storage figure implies they are kept without end.
- Why it matters: The charter asks for retention and deletion before storage choice. Ledger entries are the only platform rows that point to a plan (RISK-211), so how long they live should be decided by someone, not left implicit.
- Requested change: State a retention period and a deletion mechanism for each platform-database planner record, or state explicitly that it is kept, why, and who owns that choice.

### F-012 - [low] The delegated re-valuation method goes beyond DEC-017's acknowledged consequence
- Where: 04-system-design.md "Delegated to implementation" ("dollars converted at each check, or rewritten at the rate change"); DEC-017 Record 2 ("amounts in dollars converted at komy's current rate at every check")
- Problem: The sponsor acknowledged conversion at every check, with amounts kept in dollars. The delegation also allows rewriting the amounts at the rate change. That is a different mechanism, with its own failure mode: a crash part-way through rewriting.
- Why it matters: The design should not widen a decided record on its own authority.
- Requested change: Limit the delegation to what DEC-017 acknowledged, or take the alternative to the sponsor through the lead.

### F-013 - [low] The shared-file plan edits a line of I-001's and fixes file-level edits without an ADR
- Where: 04-system-design.md "Order of edits to shared files" (`templates/web/landing.html` row: "I-001's narrow-screen rule is extended to cover the planner link too"; the rule "Each initiative's CON-001 allowance covers only its own lines"); "Delegated to implementation"
- Problem: Extending I-001's display rule changes an I-001 line. That conflicts with the design's own rule and with CON-001's "nothing else on those pages changes". It may also break I-001's newer tests (RISK-207). The table also prescribes exact edits and their position in named source files (for example "after I-001's entry and before `heartbeats`"). No ADR makes these contractual, which the charter's boundary with execution requires. These statements could not be checked against I-001's records (see Inputs).
- Why it matters: Cross-initiative edits are externally visible, and RISK-207 is marked `Residual: no` on the strength of this table.
- Requested change: Either keep the narrow-screen behaviour on I-002's own lines, or record why changing I-001's line is allowed. Then either put the shared-file ordering under an ADR or cut it down to the file list and the ordering rule.

### F-014 - [low] Who carries out the production recovery steps, and how fast, is not tied to a named, available owner
- Where: 04-system-design.md "Operational ownership", "Rollback"; 05 "Backup, restore and recovery" (planner database recreated "within 4 hours by the building team"); RISK-210
- Problem: Several time-critical production steps are given to "the building team":
  - recreating the planner database within 4 hours;
  - the restore-runbook steps (re-creating set-asides, F-006);
  - releasing corrected tables during a harm pause;
  - inspecting `archive_mode` and snapshots.

  The design does not say who has production access, or how quickly anyone can act. Driver D11 records that komy is solo, non-technical and works from a tablet.
- Why it matters: The RTO and how long a pause lasts (RISK-210) depend on it. Operability ownership is part of the charter.
- Requested change: Name, for each recovery step, who performs it in production and the response time assumed. If that cannot be assured, state the gap as part of the residual risk the risk-owner is asked to accept.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
