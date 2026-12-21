# Review - design pass 010

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 010
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v010
Candidate-hash: sha256:6494297a396cb480f7a91d18cc15bbf79214cfafb0736f8ad771931a463cc79d
Inputs: .discovery/I-002/baselines/design/v010/ (MANIFEST.md; 04-system-design.md in full; 05-data-and-risk.md in full; adr/ADR-003, ADR-005, ADR-011, ADR-014, ADR-016, ADR-017, ADR-018, ADR-019, ADR-020, ADR-021, ADR-022, ADR-023, ADR-024 in full; decisions/DEC-036, DEC-038, DEC-039 in full; 03-options.md headings only); the approved requirements bundle v022 (.discovery/I-002/baselines/requirements/v022/artifacts/02-requirements.md: "How much fits" and the start of "How money ranges are built" (lines 381-470), the restock and fixture part of "The first-year figure and when the setup money comes back" (lines 740-874), "Launch preconditions" to FR-002 (lines 1460-1753), FR-022 to NFR-002 (lines 2069-2172), RISK-017 to RISK-020 (lines 2472-2514), and searches for "How much fits", "money needed", "birds bought" and "first real sending"); .discovery/_toolkit/roles/architecture-reviewer.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/I-002/reviews/design-009.md in full. The Candidate-hash is copied from the lead's dispatch; I had no way to recompute it (no shell), and the v010 MANIFEST.md lists per-file hashes only. Not read: the other ADRs (ADR-001, 002, 004, 006 to 010, 012, 013, 015), the other decision and evidence records, 03-options.md body, requirements 00 and 01, design reviews 001 to 008, and the repository at 1756d3c. So every "designer read at 1756d3c" statement is taken as written. I did not check that Q-164 to Q-167 and Q-168 are in the initiative MANIFEST; that is taken from the design and the lead.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. RISK-201 to RISK-224 are all marked Residual: yes (except RISK-207), and several have new wording; none is accepted in the candidate.

## Summary for the lead

What v010 is: a full rework against requirements v022. It replaces design v009, which became invalid when Gate 1 was reopened. Every file changed.

What v010 does well:
- **Requirement coverage is complete on paper.** The trace table has a row for every BR, FR, NFR and CON in v022, plus RISK-001 to RISK-020 with a design treatment each. I spot-checked FR-022 to FR-026, BR-010 to BR-014 and NFR-001 and NFR-002 against the requirements text. The approach answers each one, apart from the points below.
- **The decided records are followed faithfully:**
  - DEC-031: plain form checks.
  - DEC-022: one month-by-month count.
  - DEC-024: our drawing in inline SVG.
  - DEC-032: pictures made by the worker.
  - DEC-033: the planner writes every number.
  - DEC-035: OpenAI.
  - DEC-020: KES 6,000 a month and KES 20 per plan.
  - DEC-036: 1 month after the start.
  - DEC-037: tables as files.
  - DEC-038: one shared status record.
  - DEC-039 (no backup picture company) is decided as Option A, and the design builds Option A.
  - I found no human decision made quietly inside the design.
- **The two-step Q-165 handling is honest:**
  - Q-165 (a) (name the dipping case and put the months first) is correctly flagged as changing an approved rule. The design builds the approved v022 form until the requirements are reopened, which matches Q-168.
  - Q-165 (b) (the restock line's wording) is correctly treated as wording only.
- **Privacy plumbing is kept and extended with care:**
  - Pictures are rows in the no-backup planner database and are deleted with their plan.
  - Each picture has a 128-bit picture key, stored only as a hash.
  - Picture addresses always answer 200 and are covered by the redaction filter.
  - The farmer's browser never contacts OpenAI.
  - Test copies never hold an OpenAI key, so the deadline always starts at launch.
  - The picture request is built from a fixed list of plan fields.
  - Startup refuses a malformed status record.
  - The gate refuses any deadline more than 3 months after the start.
- **The picture pot and the Claude pot are under one month-row lock** with set-asides, so a farmer who got step 1 can always get step 2. Money failure paths (stopped attempts, deleting a plan during a call, a lost planner database, a platform restore) are stated for both pots.
- **The money count is pinned well.** The part-month rule, the restock rules, the case-order test and its run-time fallback are fixed in ADR-017, and every worked example in the requirements becomes a build test (VER-214, VER-215).

**Four medium problems, so CHANGES_REQUESTED:**
- **F-053: the picture deadline can silently move later.** After a platform database restore to a point before launch, the next switch-on writes a *new* public-since time. That conflicts with "stopped until re-written" and moves the stop later than komy's 1-month rule allows. This touches RISK-017's accepted limit.
- **F-054: a cleared OpenAI key shows real farmers the made-up test picture.** In production with no key, the gate's state is *stand-in*. The Rollback section and VER-213 instead promise the failed-picture line and no set-aside. As written, clearing the key to stop pictures would show real farmers the made-up "test picture" and still keep back KES 20 for each new plan.
- **F-055: the budget check may leave out the cost of the birds.** ADR-017 (14) defines the money needed as setup plus "running costs" up to first sales. By ADR-017 (3)'s own definitions, birds and chicks bought are one-off amounts, not running costs. v022 counts chicks in the money needed. For birds bought ready to lay, the window up to first sales is empty. A literal build would leave the largest cost out of the "is the money enough" check.
- **F-056: the picture pot pause is longer than the accepted risk says.** Set-asides of unconfirmed plans last up to about 30 days after the last visit and carry into the next month. So a filled picture pot pauses new plans for up to about a month, across the month change. RISK-020 as accepted says "for the rest of the month", and the design's recovery row says "next month". At DEC-020's own planning figure (about 300 starts a month) with few confirmations, the pot sits near full in normal use.

**Six low items:**
- F-057: "the same transaction" across the two databases.
- F-058: part names that reveal the water and power answers.
- F-059: the date of the first real sending is not recorded.
- F-060: NFR-002's picture-time measure.
- F-061: what happens when the picture loop hangs.
- F-062: a guard for Q-165 (a), plus stale text.

**Items for the lead, not design defects:**
- komy must accept as risk-owner the design risks with new or changed wording before design approval. The design says which ones in 05 "Requirement risks after design" and in the RISK nodes.
- F-056 may need komy as sponsor (budget or per-plan limit) and as risk-owner (a design risk for the longer pause). The design should surface it; the design cannot settle it.
- Q-165 (a) waits for the small requirements reopen recorded as Q-168. Nothing in this review blocks that.
- This review accepts no risk and approves nothing.

## Findings

### F-053 - [medium] After a platform restore, switching the planner back on can write a new, later public-since time, which moves the picture deadline past komy's rule
- Where:
  - ADR-014 Decision: "The first time production serves with the switch on, it writes the public-since time once (never overwritten)".
  - ADR-021 (2): the start is "production's public-since time ... read from the platform database; it is never typed".
  - ADR-021 (4): "treats a missing public-since time after a restore as *stopped* until re-written".
  - 04 "Rollback", restore steps (6) "production re-writes it from komy's launch record" and (7) "komy turns the switch on".
  - 05 RISK-222 Treatment; VER-217 (6).
- Problem:
  - The start of the picture deadline lives only in the platform database, which has 30-day point-in-time recovery.
  - A restore to a point before launch (any restore in the first 30 days after launch can reach back that far) empties the row.
  - The write rule is "the first time production serves with the switch on". Seen from the restored database, the next switch-on *is* the first time, so production writes a fresh, later time.
  - ADR-021 (4)'s "stopped until re-written" therefore lasts only until step (7). If step (6) is skipped, done wrong or done after (7), the deadline moves later by however long has passed since launch. Pictures then go on beyond komy's 1-month rule (DEC-036) and possibly beyond LP-P8's 3-month outer limit, which the gate checks only against the restored, later start.
  - The runbook depends on komy, alone, doing seven steps in order (RISK-213). Nothing in the mechanism makes the safe order the only possible order.
  - VER-217 (6) tests "stopped until re-written". It does not test that a switch-on cannot write over the launch moment.
- Why it matters: This is the one control that keeps RISK-017's accepted exposure ("at most 1 month after launch", the condition of komy's acceptance) from growing. DEC-038 was chosen precisely so that the stop does not depend on someone remembering a step. A deadline that can reset itself also makes the component check's "allowed by accepted risk until <deadline>" untrue.
- Requested change:
  - Make the launch moment unable to move later once launch has happened. For example:
    - copy the public-since time into the code-held status record by the first release after launch (DEC-038's "How" already put the start date in the record), and have the gate use the earlier of the record's value and the database's value; or
    - have the auto-write refuse while a launch record exists in the status record, leaving the gate *stopped* until the value is restored.
  - Have the startup check refuse switch-on in production when the status record holds a launch time and the database does not.
  - Add a VER-217 case: after a made-up restore that empties public-since, turning the switch on does not create a later start, and pictures stay stopped until the launch moment is restored.
  - State the result in RISK-222.

### F-054 - [medium] With the OpenAI key cleared in production, the gate says "stand-in", so real farmers would get the made-up test picture and new plans would still keep back KES 20; Rollback and VER-213 promise the opposite
- Where:
  - ADR-021 (4): "*stand-in* (a test copy, or production with no picture key)".
  - 04 flow 12: "not production or no key: stand-in only".
  - 04 "Deployment", Keys: the stand-in "returns a fixed made-up 'test picture'".
  - ADR-019: picture set-aside skipped only "when pictures are stopped or not yet allowed".
  - 04 "Rollback": "clearing the OpenAI key ... the gate then treats production as having no key, new plans set aside nothing for pictures, and step 2 shows the failed-picture line".
  - 04 "Operational ownership", row "Clear the OpenAI key to stop pictures".
  - VER-213 (2): "see step 2 fall back to the failed-picture line".
- Problem:
  - Under the gate as decided in ADR-021 (4), production with no key is in the *stand-in* state, which is neither *stopped* nor *not yet allowed*. So:
    - ADR-019 still takes the KES 20 set-aside;
    - the worker would "make" pictures with the stand-in;
    - real farmers would see the made-up "test picture" with the illustration-only line under it.
  - Rollback and VER-213 describe a different state: no set-aside and the failed-picture line.
  - The builder has to pick one. The ADR is the contract, so the ADR's wording would win, which is the wrong behaviour.
- Why it matters:
  - Clearing the key is komy's only no-release way to stop pictures, for example on a lasting OpenAI refusal, a billing problem or a privacy worry. As written, that action puts a made-up test image in front of real farmers and still uses up picture budget.
  - It also blurs FR-026 and CON-004. The stand-in exists for test copies, and its presence in production is now a reachable state.
- Requested change:
  - Split the gate so that *stand-in* applies only when the copy is not production.
  - In production, no key means a state that behaves like *stopped* for new plans: no set-aside, plan marked "no pictures", failed-picture line, no request. Say whether plans that already hold set-asides keep them, as ADR-021 (4) does for *stopped*.
  - Make flow 12, ADR-019, Rollback, the ownership row and VER-213 (2) agree.
  - Add a VER-217 case: production settings with no key never show the stand-in image.

### F-055 - [medium] The budget check's "money needed" may leave out the birds or chicks bought, by ADR-017's own definitions
- Where:
  - ADR-017 (3): "Running costs and production are per-bird or per-house daily rates ... one-off amounts (birds or chicks bought, spent-hen sale, batch sale) fall on their own day".
  - ADR-017 (14): "Money needed, per case, is the setup cost plus each type's running costs from day 0 to that type's own first sales".
  - ADR-017 (5): a flock bought ready to lay lays from its arrival.
  - v022 "How much fits" (lines 384-392): "the running costs (feed, chicks, labour, water, power and the rest the tables hold) until the first sales".
  - v022 FR-002 example: "300 layers need KES 300,000 to 360,000 for building, equipment and running costs until the first eggs", with birds bought ready to lay.
  - v022 ready-to-lay gap fixture: "the birds bought, counted in month 1, 800 / 850 / 900" against a setup cost of 1,500 to 1,700.
- Problem:
  - ADR-017 (3) puts "birds or chicks bought" in a different class from "running costs". ADR-017 (14) then sums only setup plus running costs, so read literally the purchase of the flock is not in the money needed.
  - For birds bought ready to lay, the window "from day 0 to that type's own first sales" has no length. Whether the day-0 purchase is inside it is not stated.
  - v022 says plainly that chicks count in the money needed. The purchase of ready-to-lay birds is the same kind of start-up outflow, and in the fixture it is about half the size of the setup cost.
  - VER-214 (3) checks "the lines VER-002 ... expect". But the FR-002 example gives only made-up totals, so the test author would build the fixture tables from the same reading the code uses, and the test would not catch the difference.
- Why it matters: The "is the money enough" answer and "about X more" are the figures a farmer acts on before building or borrowing (RISK-016, RISK-019). Leaving out the flock purchase would say "enough" when it is not, on every plan with bought birds. The error would be consistent, so nothing in the plan would look wrong (RISK-219).
- Requested change:
  - In ADR-017 (14), define the money needed as every outflow from day 0 up to and including that type's first sales: the setup cost, birds or chicks bought on day 0, and daily running costs. Exclude only later restocks (Q-163). Say how the day-0 purchase is treated when first sales are on day 0.
  - Add a VER-214 case pinning it with a made-up ready-to-lay plan and a day-old plan, each with explicit purchase values.

### F-056 - [medium] A full picture pot pauses all new plans for up to about a month, across the month change, which is longer than accepted RISK-020 and the design's own recovery row say
- Where:
  - 04 "Capacity", Picture pot: "the picture pot fills after about 5 days and pauses all new plans, text included (RISK-020, accepted)".
  - 04 "Money rules": "Set-asides carry into the next month".
  - 05 "Failure modes", row "Picture pot full": "Recovery: Next month, or komy raises the budget by a release".
  - 05 "Abuse cases", first row; 05 "Requirement risks after design", RISK-020 row.
  - ADR-019 Consequences.
  - v022 RISK-020: "stop all new plans for the rest of the month"; v022 FR-025: the pause message "until the next month".
- Problem:
  - A picture set-aside of a plan that never confirms is released only when the plan is deleted, which is 30 days after its last visit (up to 31). So the pot frees up only as those plans expire, not at the month change.
  - Arithmetic from the design's own figures: KES 6,000 / KES 20 = 300 open plans. A script at the overall limit of 60 a day fills the pot in 5 days. The pause then lasts until those plans start to expire, about 30 days after the last of them, whatever the calendar month.
  - The same holds without misuse. DEC-020 sized the budget for "about 300 starts a month", and the target is only 20 step 2 plans a month. So the pot sits near full in ordinary use, and the planner pauses whenever unconfirmed starts in any rolling 30 days approach 300.
  - The farmer-facing pause message says "until next month" (FR-025), which would often be untrue.
  - The design's recovery row ("Next month") is wrong. Its "What remains" for RISK-020 ("about 5 days of starts fill it") gives the trigger but not how long the pause lasts.
- Why it matters:
  - A modest script, or normal traffic at the planned level, can make the whole planner (text included) unavailable for about a month.
  - komy accepted RISK-020 against "the rest of the month", not this.
  - It is an operability and honesty problem for the pause message, and a sponsor question (budget against per-plan limit), and the design should surface it rather than leave it inside "accepted".
- Requested change:
  - State the real duration and its cause in "Capacity", the failure-mode row and the RISK-020 row (recovery: plans expiring about 30 days after their last visit, or komy raising the budget by release).
  - Add a design-stage risk, or reword the RISK-020 treatment, so that komy can accept the longer pause as risk-owner.
  - Flag the conflict with FR-025's "until the next month" message to the lead as a possible small requirements point.
  - Give komy's page a signal for this case, for example the number of open picture set-asides and the date the oldest one expires.
  - Any change to the amounts is the sponsor's choice, not the design's.

### F-057 - [low] "Marked wanted in the same transaction that admits the first step 2 attempt" spans two databases, which the consistency model rules out
- Where: 04 flow 4 (bold sentence); ADR-020 (2); 04 sequence diagram ("lock; admit step 2 attempt" in DB, then "mark 3 pictures wanted" in PDB); 04 "Consistency model: two databases, no cross-database transaction".
- Problem:
  - The admission happens in the platform database under the month-row lock. The picture rows are in the planner database. One transaction cannot cover both.
  - The order and the failure outcome are not stated:
    - If the admission commits and the "wanted" write is lost (a crash, or the planner database unreachable), the pictures stay in state "none". Step 2 shows no picture block and no retry, yet the KES 20 is held until deletion.
    - If "wanted" is written and the admission is then refused, the pictures are made for a confirmed plan whose step 2 was turned away. That is allowed by BR-004 but not stated.
- Why it matters: The builder decides the order. A wrong order leaves a plan with a set-aside and no way to get its pictures, and that is invisible to komy.
- Requested change:
  - State the order. For example: under the plan-row lock in the planner database, admit in the platform database, then mark wanted before the plan-row lock is released.
  - State what a lost "wanted" write becomes. For example, treat a plan with a picture set-aside and no picture rows at step 2 as "missing", so it is retried at a counted visit.
  - Reword "same transaction".

### F-058 - [low] Part names in the picture request can reveal the water, power or warmth answers
- Where:
  - ADR-024 (2): "water point (and water storage when water is 'none') ... with power 'none' nothing needing power; warmth only as the tables allow".
  - ADR-020 (4): picture 1 is "the whole farm (every house and place)".
  - ADR-022 (2): "the part names for the subject".
  - v022 FR-024: "never ... any other answer"; its example excludes "borehole".
- Problem:
  - If the list of part names for a subject follows the plan's places and equipment, the request tells OpenAI the farmer's water source (a storage tank only when water is "none"), his power (no lit or powered parts) and possibly warmth.
  - FR-024 allows "the names of the parts to draw", but it also forbids "any other answer". The oracle and VER-216 (5) look for the answer values, not for what can be inferred from them, so they would pass.
- Why it matters: RISK-017 is accepted for house sizes, types, numbers, part names and county. An answer passed indirectly is outside what the data-owner allowed (BR-012), and it goes to a company whose keeping is unknown.
- Requested change: Either:
  - fix each subject's part-name list so that it depends only on bird type and house design, never on water, power or warmth; or
  - state the reading that part names derived from those answers are allowed, and send it to komy as data-owner for confirmation.
  Add the chosen rule to VER-216 (5).

### F-059 - [low] The date of the first real sending is never recorded
- Where:
  - ADR-021 (2) and (8); 04 flow 12.
  - v022 BR-012 oracle: "the date of the first real sending from any copy is recorded".
  - v022 LP-P8: "the date of the first real sending is recorded when it happens".
  - DEC-036: "the first real sending date is recorded anyway, LP-P8".
  - DEC-038 Option A "How": "the start date (launch or first real sending, filled in when it happens)".
  - DEC-038 Risks: "the record carrying its own fingerprint in the counts page".
- Problem:
  - The design argues correctly that the first real sending cannot come before launch, so the deadline is unaffected. But the approved oracle asks for the date to be recorded, and nothing records it.
  - Separately, DEC-038's treatment for an older record on a copy (showing the record's fingerprint on the counts page) does not appear: flow 8 shows "the status record's state and deadline" only.
- Why it matters: VER-028 and LP-P8 inspection have no record to look at. The check is cheap, but it is an approved oracle line.
- Requested change:
  - Have production record, once, the time of its first OpenAI request admitted under *allowed*.
  - Show it, and the status record's fingerprint, on komy's page.
  - Name both in VER-217.

### F-060 - [low] NFR-002's picture measure is not the one the design measures, and with no script the page with all pictures needs a tap
- Where: ADR-020 (6) ("NFR-002's picture time is measured from the step 2 admission to the last picture stored"); 04 flow 4 ("being made" with a "Show pictures" button); 04 "Capacity", Time; v022 NFR-002 ("95 percent of step 2 pages with all their AI pictures within 120 seconds").
- Problem:
  - When Claude's step 2 text finishes before the pictures (step 2 text and pictures both take about 30 to 60 seconds), the page is rendered with "being made". The farmer then sees his pictures only if he taps "Show pictures".
  - The design measures when the pictures are stored, not when a page with all of them is shown.
- Why it matters: VER-011 would pass while farmers routinely see step 2 without pictures, and the NFR is not measured as written.
- Requested change:
  - State how a page with all its pictures reaches the farmer without script. For example, an HTML meta refresh on the step 2 page while pictures are wanted or running, limited to about 2 minutes. Say whether such a refresh counts as a visit (it should not move the clock).
  - Or state the page waits a bounded time for the pictures.
  - Measure what NFR-002 states.

### F-061 - [low] A hung picture loop is not restarted, contrary to the failure table, and the site-wide 3-call slots need an expiry
- Where: ADR-020 (1) (the job entry "starts the loop if it is not alive"; "a lock in the platform database, like the four-call limit"); 04 failure table ("Thread dies or hangs: The job-list entry restarts it within a minute"); RISK-216 Treatment.
- Problem:
  - A hung thread is still alive, so the job entry will not start a new one. Only a dead thread is restarted.
  - Recovery from a hang is therefore the 10-minute heartbeat alert and komy restarting the worker (RISK-213), which the failure table does not say.
  - If the 3-call limit is held as rows or leases in the platform database, a hung call or a killed worker could keep its slots. The design states expiry for running pictures (5 minutes) but not for the slots.
- Why it matters: A hang stops all pictures until komy acts. Leaked slots could stop them after a worker restart.
- Requested change:
  - Correct the failure row: a hang is detected by the heartbeat and needs a worker restart.
  - Say that the 3-call slots expire with the 5-minute stopped-attempt rule, or are freed on worker start.
  - Add both to VER-216 (2).

### F-062 - [low] Q-165 (a)'s dormant form needs a guard, and two sentences are stale
- Where:
  - ADR-017 (8); ADR-023 Consequences; 04 "Notes for the lead", Q-165 (a).
  - VER-214 (2) ("With the Q-165 (a) wording entries switched on after its Gate 2 reopen").
  - 04 "Notes for the lead", "Backup picture company (DEC-039, proposed, product-owner)".
  - 04 header's list of governing records (DEC-039 absent).
- Problem:
  - The design makes Q-165 (a) "a wording-list change, not code". Nothing says the wording list may not carry the new entries before the reopen is approved. A wording list needs only komy's fingerprint approval, which is a different and lighter gate than a Gate 2 reopen.
  - VER-214 (2) also tests behaviour that is not yet approved. That is fine as a build test, but it should be marked as such.
  - DEC-039 is decided (Record 2, 2026-12-11, Option A), but 04 still calls it "proposed", and the header does not list it among the governing records.
- Why it matters: The slicer and builder copy these sentences. The approved v022 rule could be changed by a wording release alone. The DEC-039 status confuses the readiness check.
- Requested change:
  - State that the Q-165 (a) wording entries enter an approved wording list only after the reopen is approved, and that the startup check or the approval record names that dependency.
  - Mark VER-214 (2)'s second branch as dormant until then.
  - Update the DEC-039 note and the header list.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

v010 replaces v009 entirely, so every earlier finding was raised against an invalidated design. Where the property survives in v010, the note says where I found it restated. Where the subject was retired by DEC-031 (the separate validator, drift checks, land ask, RISK-215 and VER-212), the earlier closure stands and nothing carries.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. Stopped attempts (flow 16) and the failure table are restated in v010 for text and picture attempts. |
| F-002 | 001 | fixed | Closed in pass 002. The one locked step is restated (flow 2e, "Money rules"), now covering both pots. |
| F-003 | 001 | fixed | Closed in pass 002. Not reopened by v010. |
| F-004 | 001 | fixed | Closed in pass 002. ADR-005 still keeps planner answers below status 400; FR-009 messages are shown on the form. |
| F-005 | 001 | fixed | Closed in pass 002. Not reopened by v010. |
| F-006 | 001 | fixed | Closed in pass 002. Not reopened by v010. |
| F-007 | 001 | fixed | Closed in pass 002. Flow 2a checks and the engine still run before the claim (2c). |
| F-008 | 001 | fixed | Closed in pass 002. VER-203 is restated ("as design v009"). |
| F-009 | 001 | fixed | Closed in pass 002. VER-209 is restated. |
| F-010 | 001 | fixed | Closed in pass 002. Not reopened by v010. |
| F-011 | 001 | fixed | Closed in pass 002. Not reopened by v010. |
| F-012 | 001 | fixed | Closed in pass 002. Not reopened by v010. |
| F-013 | 001 | fixed | Closed in pass 002. ADR-015's rules stand ("Order of edits to shared files"). |
| F-014 | 001 | fixed | Closed in pass 002. "Operational ownership" still requires H-CONSOLE; VER-213 is extended to the picture key. |
| F-015 | 002 | withdrawn | Superseded by F-023 (pass 003), which is fixed. |
| F-016 | 002 | withdrawn | Superseded by F-024 (pass 003), which is fixed. |
| F-017 | 002 | withdrawn | Superseded by F-025 (pass 003), which is fixed. |
| F-018 | 002 | withdrawn | Superseded by F-026 (pass 003), which is fixed. |
| F-019 | 003 | fixed | Closed in pass 004. Not reopened by v010. |
| F-020 | 003 | fixed | Closed in pass 004. Not reopened by v010. |
| F-021 | 003 | fixed | Closed in pass 004. Not reopened by v010. |
| F-022 | 003 | fixed | Closed in pass 004. "Readiness for design review" is present in v010. |
| F-023 | 003 | fixed | Closed in pass 004. ADR-005's catch-all route for malformed paths is restated and extended to `/planner/pic/`. |
| F-024 | 003 | fixed | Closed in pass 004. Not reopened by v010. |
| F-025 | 003 | fixed | Closed in pass 004. Not reopened by v010. |
| F-026 | 003 | fixed | Closed in pass 004. Not reopened by v010. |
| F-027 | 004 | fixed | Closed in pass 005. Not reopened by v010. |
| F-028 | 004 | fixed | Closed in pass 005. Not reopened by v010. |
| F-029 | 005 | withdrawn | Superseded by F-032, then F-042, which is fixed. |
| F-030 | 005 | withdrawn | Superseded by F-033, then F-043, which is fixed. |
| F-031 | 005 | withdrawn | Superseded by F-034, then F-044, which is fixed. |
| F-032 | 006 | withdrawn | Superseded by F-042, which is fixed. |
| F-033 | 006 | withdrawn | Superseded by F-043, which is fixed. |
| F-034 | 006 | withdrawn | Superseded by F-044, which is fixed. |
| F-035 | 006 | withdrawn | Superseded by F-045, which is fixed. |
| F-036 | 006 | withdrawn | Superseded by F-046, which is fixed. |
| F-037 | 007 | fixed | Closed in pass 008. Its subject (the drift checks' probe set) is retired by DEC-031 (ADR-016 (5), ADR-018, VER-219). Nothing carries. |
| F-038 | 007 | fixed | Closed in pass 008. The land ask it concerned is retired by DEC-031; land is never refused under v022. |
| F-039 | 007 | fixed | Closed in pass 008. Budget bands and the off-list budget check are retired (ADR-016, ADR-018). |
| F-040 | 007 | fixed | Closed in pass 008. The limits check that closed submits is retired; TB-9 now names the table, wording and status-record startup refusals. |
| F-041 | 007 | fixed | Closed in pass 008. The engine still runs before the claim (flow 2b, 2c). |
| F-042 | 007 | fixed | Closed in pass 008. "Operational ownership" still carries H-CONSOLE; VER-213 rehearses komy's steps. |
| F-043 | 007 | fixed | Closed in pass 008. The "Resume refused" pattern stands in flow 9 and RISK-210 (a building-team session prepares, komy approves and puts live). |
| F-044 | 007 | fixed | Closed in pass 008. Not reopened by v010. |
| F-045 | 007 | fixed | Closed in pass 008. Not reopened by v010. |
| F-046 | 007 | fixed | Closed in pass 008. Its v009 headers are superseded; the v010 headers name v022 and requirements-021. |
| F-047 | 008 | fixed | Closed in pass 009. The land ask and RISK-215 lapsed with DEC-031. Nothing carries. |
| F-048 | 008 | fixed | Closed in pass 009. The "limits list check failed" reason and its counters are retired (ADR-016 (5)). |
| F-049 | 008 | fixed | Closed in pass 009. The probe set and grid are retired with the drift checks. |
| F-050 | 009 | withdrawn | Its subject, VER-212 (1) and the separate validator, lapsed with DEC-031 and is not in v010. |
| F-051 | 009 | withdrawn | The production drift check is retired (ADR-016 (5), ADR-018, VER-219: "the daily sweep no longer runs a limits check"). |
| F-052 | 009 | withdrawn | ADR-016 (7)(iv), the F-037 notes row and the "limits list check failed" count are all gone with the v009 validator. The general point (a run-time table gap gives a neutral message, counted and alerted) is now stated in flow 2b, the failure table and RISK-220. |
