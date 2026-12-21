# Delivery map

> Author: delivery slicer. Slices are vertical: each delivers an actor outcome
> or tests a critical assumption end to end, and carries its own data,
> security, observability, migration, rollout, and verification work. Task
> detail exists only for the Now slice, and only in the execution handoff.
> The number of `Horizon: now` slices may not exceed the project WIP limit.
> The product owner orders slices; the delivery representative confirms
> feasibility. This team does not dictate estimates.
>
> Candidate v006 (2026-12-10). komy reopened Gate 2 on 2026-12-10 after his
> own browser submit on the live test copy was refused with the general
> message (MANIFEST.md "Invalidations" 2026-12-10T11:38:38Z to 11:51:46Z;
> requirements v012, design v006, delivery v005 and handoff v025
> invalidated). Requirements v014
> (sha256:0560ac34ce213424c23301fe14e88e0fa2f816980c39e395aa4d886d71038cc2,
> approved by komy 2026-12-10T12:02:11Z) remove the "under KES 200,000"
> budget band from FR-001's form and make FR-009 a heading line plus one
> line per answer that does not fit, with the allowed range in the
> farmer's unit and a land-size line. Design v009
> (sha256:b0eec285cf05cdd8d7b67382d10faaba4128dc21df10d6125c19829076b95929,
> approved by komy as architect, risk-owner and data-owner
> 2026-12-10T12:50:40Z) implements it under DEC-018 Option B (decided by
> komy): ADR-016, a separate answer-limits validator with its own signed
> copy of the limits beside the untouched engine, with drift checks;
> RISK-215 (accepted by komy with RISK-210 and RISK-213) and VER-212 are
> new, and VER-213 (komy's tablet rehearsal) was added in design v007 and
> v008. Changes from v005, and only these: (1) the FR-001 and FR-009 change
> goes into **SLICE-002** (still Now), not a new slice, because it corrects
> SLICE-002's own outcome ("inputs that do not fit get a plain message and
> no plan") on the same form and the same test copy, found at SLICE-002's
> own go-live, and SLICE-002 already links FR-001 and FR-009; a new slice
> would only re-link the same requirements, and the WIP limit allows one
> Now slice; SLICE-002 gains ADR-016, RISK-215 and VER-212, the validator
> work in its Includes, design-009 F-050 to F-052 in its Carries, and is
> finished only when the change is built and on the hosted test copy;
> (2) SLICE-004, SLICE-006 and SLICE-008 link ADR-016 and, where it
> applies, RISK-215, and SLICE-003 records why neither applies; (3) VER-213
> is placed in SLICE-004 (its set-aside part needs SLICE-004's money) and
> SLICE-008 (the production host); (4) SLICE-002's progress, the
> dependency rows, "Repository drift" (Base-sha 593bcaf), "Questions for
> komy" and "Readiness" are brought up to date. The order, every other
> slice's outcome and every other slice are unchanged.
>
> Candidate v005 (2026-12-07), kept as written. Gate 4 was reopened again by komy on
> 2026-12-07 (MANIFEST.md "Invalidations" 2026-12-07T22:57:12Z, impact
> ADR-015, VER-211, RISK-207, SLICE-002, TASK-009; receipt
> user-turn:2026-12-07/Fix it first) after T-020 pass 2 measured the front
> page 472 pixels wide at 421 to 471 pixel windows with the switch on.
> Design v005, delivery v004
> (sha256:79bb5784201d6ad1f2f833259285629cbe9e7c8e4dd0149b3f054a28f2228e80)
> and handoff v013 are invalidated. Design v006
> (sha256:38e621b1cc30e25e9eec57a07c62cee48d51f37abd6c66b0a84f2382f1713242)
> is approved (komy, architect, risk-owner and data-owner,
> 2026-12-07T23:01:12Z); its only change is the narrow-phone fit block's
> bound, `max-width:479.98px` instead of 420, with VER-211's widths
> extended and I-001's own 420-pixel rule untouched. This map changes only
> to cite design v006 and to carry that bound and those widths where it
> quoted them. Everything below that names "v005" for ADR-015 or VER-211
> reads as design v006 unless it is a dated record.
>
> Candidate v004 (2026-12-07), kept as written. Gate 4 was reopened by komy on 2026-12-07
> after execution stop S4 on TASK-009 (MANIFEST.md "Invalidations"
> 2026-12-07T17:52:17Z, impact ADR-015, RISK-207, SLICE-002, TASK-009;
> receipt user-turn:2026-12-07/Yes, reopen the design (Recommended)).
> Design v002, delivery v003
> (sha256:111e72c6c85097609fce8f7c568e069a3358d54e8285ecf1b5c77810d6af0d1e)
> and handoff v009
> (sha256:91b9d16c42c7915baa61de6d9efdc55dec03f308321e29b0b3a5ce38fbd6b45d)
> are invalidated; their approvals and originals are kept. Design v005 is
> approved (komy, architect, risk-owner and data-owner, 2026-12-07T18:28:12Z).
> Changes from v003, and only these, each required by design v005:
> (1) SLICE-002's shared-file work follows ADR-015 v005: `_styles.html`
> joins the file list with one limited wide-screen tab block, `landing.html`
> gains one limited narrow-phone block (Q-107 (a)), both selecting through a
> hidden planner marker; the width checks, the stop condition and VER-211
> replace the v003 width check; (2) SLICE-002's F-015 carry, SLICE-004's
> F-017 and F-018 carries and SLICE-006's F-016 carry now point to the
> design's own answers (design-003 F-023 to F-026), with the extended
> methods of VER-201, VER-206 (8), VER-208 (6) and VER-210 (5); (3) Q-083 a
> and Q-108 (3-year keeping of the planner's platform-database records) are
> written into SLICE-002 and SLICE-004; (4) design-005's low findings F-029
> to F-031 are placed where they land (SLICE-004, SLICE-008); (5) the
> progress of SLICE-002 (TASK-004 to TASK-008 merged, TASK-009 stopped with
> its built work saved) and the dependency rows, "Repository drift",
> "Questions for komy" and "Readiness" are brought up to date. Q-082 lands
> in the design's "Operational ownership" and RISK-014, RISK-210 and
> RISK-213 (re-accepted by komy 2026-12-07); it changes no slice. The
> Now/Next/Later order, every slice's outcome and every other slice are
> unchanged.
>
> Inputs (v006): approved requirements v014
> (sha256:0560ac34ce213424c23301fe14e88e0fa2f816980c39e395aa4d886d71038cc2),
> approved design v009
> (sha256:b0eec285cf05cdd8d7b67382d10faaba4128dc21df10d6125c19829076b95929),
> decided DEC-002, DEC-003, DEC-006, DEC-007, DEC-008, DEC-010, DEC-011,
> DEC-012, DEC-014, DEC-015, DEC-016, DEC-017 and DEC-018 (DEC-001, DEC-004,
> DEC-005, DEC-009 and DEC-013 are superseded and not used), review
> design-009 (PASS, low findings F-050, F-051 and F-052, carried in
> SLICE-002). Inputs of v005, for the record: approved requirements v012
> (sha256:e4247b602d1fe8c577638dadef2d96931ffaf100fb3d6664a5b322f2f6305ef9),
> approved design v006
> (sha256:38e621b1cc30e25e9eec57a07c62cee48d51f37abd6c66b0a84f2382f1713242),
> review design-005 (PASS, low findings F-029, F-030 and F-031). Review design-002's F-015 to F-018
> were withdrawn in design review 005 as re-raised and fixed in design-003
> (F-023 to F-026); this map keeps their numbers where earlier records use
> them. These review numbers are not the readiness-006 findings of the same
> numbers, which are named "readiness-006 F-017" and "readiness-006 F-018"
> below. WIP limit: 1 Now slice (`pex.config` `wip_active_slices=1`).
> Execution repository base in MANIFEST.md:
> 593bcaf411c929747cc6ef7e25a1b01a51fd59ff (recorded with `pex.sh repo`),
> which is platform main; see "Repository drift" at the end.
>
> Standing rules that bind every slice: made-up data only on every copy we
> build or test, and test copies never reach Anthropic (CON-004, RISK-208,
> VER-205); no SMS-provider, payment, credit-bureau or messaging-app
> integration (CON-002; komy's alerts use the platform's existing alert
> function, which is not a new integration); existing tests, I-001's tests
> once merged, and build checks unchanged unless the execution packet
> explicitly allows a test change (CON-001, VER-013, RISK-207); shared files
> are edited only as ADR-015 states. Nothing in this map reopens a
> requirement, decision or design choice; where a slice depends on something
> the design does not yet state, it says so and names the stop condition.
>
> Outside the build: the launch preconditions LP-P1 to LP-P7 (the vet or
> livestock officer, the fundi or quantity surveyor, the translator and the
> lawyer; Anthropic's terms and the LP-P7 (b) record; the platform's own
> launch steps LP-1 to LP-11) are human work. Slices 1 to 7 build and verify
> on test copies with made-up data, with made-up rule tables, word lists and
> wordings marked unchecked on test copies; production receives each release
> with the planner switched off (DEC-016). Only SLICE-008 (Later) depends on
> the launch preconditions.
>
> Sensitive profile: komy set `sensitive_workflows=enabled` in
> `.discovery/pex.config` (commit 2aa7731), recorded in the MANIFEST.md
> transition row of 2026-12-04T18:36:23Z, and accepted the risk of doing so
> without the toolkit's live acceptance run (Q-097; RISK-214, kept in prose
> in the packet). So a packet built from this map can be authorized once
> komy approves it. MANIFEST.md "Profile-rationale" still shows the
> 2026-11-27 wording (fail-closed); readiness-006 F-017 asks the lead to say
> so when komy approves.

## Done
Done slices keep their id and order number so earlier packets and building
records still trace to them. The toolkit's slice horizons are only now, next
and later, so a done slice is recorded here in prose and no longer carries a
slice record of its own; every requirement, constraint, risk and ADR it
linked is also linked by SLICE-002, so nothing loses its slice.

### SLICE-001 (order 1) - Before any planner is built, the two riskiest assumptions get a yes or no: done 2026-12-06
Built under handoff v005 and its drift refresh v006 (both approved by komy
as product-owner and risk-owner). Building-team records, all status done
with a PASS review: `.agent-pipeline/tasks/T-012.md` (TASK-001),
`T-013.md` (TASK-002), `T-014.md` (TASK-003).

- **SPIKE-004: yes** (lead's written answer in T-013, 2026-12-05), at
  platform commit 3d70a84 (Q-099: TASK-001 and TASK-002 stand as done there).
  TASK-001 (T-012): the thread and timeout values reach the web process
  through its environment only (gunicorn's `GUNICORN_CMD_ARGS`; 2 workers,
  8 threads each, 120-second timeout, as ADR-006), with the compose file
  and the deploy-files test unchanged; the existing suite passed 441 of 441
  with and without the values; 4,992 requests from 16 clients at once gave
  the same answers as one at a time, with no server error; all 60 sign-in
  code bursts met their limit. TASK-002 (T-013), on the hosted test copy:
  while 4 waiting requests held slots for about 60 seconds, timed sign-in
  and group-buying pages answered in at most 0.974 seconds (limit 2),
  every fifth request got the busy answer at once, and no server error,
  worker timeout or restart appeared. The copy was put back exactly: it
  runs caa931d8 again, its settings file has the same fingerprint as
  before, the thread values are off and the waiting address is gone.
  Limits the record states: the hosted sign-in bursts were 5, not 20
  (komy's choice in the sitting), and judged by page answers only; worker
  continuity on the hosted copy is shown by count; T-012's local copy used
  the owner database role, which T-013 repeated under the web and worker
  roles. DEC-012 Option A stands; stop condition S1 did not apply.
- **SPIKE-002: yes, scoped to the frozen sentence set** (T-014,
  2026-12-06, from 92c84b4). On set commit f869375 the reader found every
  number with its right value in 113 English and 113 Swahili sentences and
  found none in 56 plus 56 number-free sentences; komy read 20 Swahili
  sentences first and found them "all natural" (Q-090); no expected value
  was corrected; CI passed (441 tests at 92c84b4, 462 with the reader). The
  reader and the set are on the **unmerged** branch `t-014-spike002` of
  solaeg-art/kenya-poultry: f869375 (set), 2e95fd0 (reader), 99b901f
  (evidence `docs/evidence/SPIKE-002-evidence.md`). DEC-007 Option A
  stands; stop condition S2 did not apply.
- **Known limits outside the frozen set** (T-014 review pass 1, findings 1
  to 3, recorded as "Known limits" in the evidence): (1) a Swahili
  remainder under laki, elfu or milioni is read wrong ("laki moja na tano"
  gives 100005, not 105000); (2) ordinals above "tenth" are not read; (3) a
  decimal figure under a scale word is cut short ("elfu 1.5" gives 1000,
  not 1500). Each can let a wrong number pass the check or stop a good
  plan, so they fall under RISK-003 and RISK-012 and the NFR-006 test set.
  They are carried into SLICE-002. The builder's non-blocking question on
  the idiom "eleventh-hour" (read as no number today) goes with them.
- **What the results change in this map:** SLICE-002 becomes Now and
  carries the known limits, the thread values coming back, the reader's way
  to main (question 6), the hosted copy's state (question 7), pull request
  13 (Q-100) and readiness-006 F-017 and F-018. Nothing else changes:
  SLICE-003 to SLICE-008 do not use the reader's limits or the thread
  values beyond what SLICE-002 settles, and the order stays as komy
  approved it (Q-084 A).

## Now
**SLICE-002 - A farmer on a test copy fills the planner form in Swahili or
English, reads the notice before submitting, gets a checked preliminary
plan and comes back to it by private link; plans delete themselves 30 days
after the last visit; komy sees counts only.**

Why now: SLICE-001 answered both riskiest assumptions "yes", so DEC-012
(Claude called inside the farmer's own request, with threads) and DEC-007
(the fixed rule-based number check) hold, and the first planner outcome can
be built on them. It is next in the order komy approved (Q-084 A); every
later slice extends what it builds. It is still built and checked on test
copies with made-up data only, and production receives it with the planner
switched off (DEC-016).

Progress at v006 (read-only on 2026-12-10 in the clone
`/home/user/nakuru-poultry-platform`, main 593bcaf, and the building-team
records): TASK-004 to TASK-009 and TASK-011 to TASK-014 are merged (pull
requests 15 to 20 and 24 to 27; records T-015 to T-020, T-026 and T-028
to T-030, all done), and TASK-010, the hosted checks, passed on
2026-12-10 with no repository change (record T-027, done; relay record
`evidence/I002-TASK-010/sitting.md`): the planner is public on the hosted
test copy with no end date since 2026-12-09T16:01:03Z (komy's v018
decision), at 8c5f960. What SLICE-002 still needs, by komy's Gate 2
reopen of 2026-12-10: the FR-001 and FR-009 change under ADR-016 (the
separate validator with its made-up answer-limits copy and drift checks,
the per-answer messages, the form's two budget bands), built on main and
put on the hosted test copy as soon as it is ready (komy's choice,
MANIFEST.md "Invalidations" 2026-12-10T11:38:38Z), which restarts I-001's
8-day window. The packet carries it as TASK-015 (build) and TASK-016
(deploy and check on the hosted copy). SLICE-002 is finished when both
pass.

Earlier progress under handoff v009 (on Base-sha
7d076b3f88de15704e8e3352cf4dde0948ad658b), read-only on 2026-12-07, kept as
written:

- **Merged to solaeg-art/kenya-poultry main, now
  6e967f86f0458f6dadc75de0732b950e04ae7555**, each with its building-team
  record at status done: TASK-004 reader forms (T-015, pull request 15,
  merge b9dd09227822a99b0c6a8c6ffc97361bb317b92b), TASK-005 form, notice,
  input checks and form token (T-016, pull request 16,
  55268a9d5893959a09d56dc887e15e6c4865b34a), TASK-006 preliminary plan
  (T-017, pull request 17, c757f73c4250bd50848d36d8a3641fc7f3fda08d),
  TASK-007 the check and the one client (T-018, pull request 18,
  0b9c090c27ebb45e86b991f5c4ff5d7718359fcf), TASK-008 private link,
  last-visit clock, hourly deletion and log redaction (T-019, pull request
  19, 6e967f86f0458f6dadc75de0732b950e04ae7555). These stand as built; this
  map does not reopen them.
- **TASK-009 stopped under S4** (T-020, status `blocked:question`; MANIFEST.md
  "Execution handoff receipts" 2026-12-07T17:52:09Z, handoff/v009 rejected,
  route design-rework): with I-002's own lines alone and the switch on, the
  front page was 378 pixels wide at 360 and 320, komy's wide-screen tabs
  1248 at 1152 and 1312 at 1280, the helper's 1227 and 1291; everything
  else fitted, and with the switch off every width fitted (design v005
  E-1, E-2). Its built work is saved, not merged: as
  `.agent-pipeline/logs/T-020/senior-dev-1-full.patch`
  (sha256:147492f78db62755eb12ef0bcddea12be587d780c8be545488b2884704a34948)
  and as uncommitted changes on branch `t-020-task009` (at 6e967f8) in the
  clone (four changed files: `apps/planner/wording.json`, `config/urls.py`,
  `templates/web/_nav.html`, `templates/web/landing.html`; ten new files).
  T-020 also records a passing suite (919 passed, 4 skipped) and a passing
  threaded mixed run for its AC6. Whether any of it is reused is the
  refreshed packet's and the execution planner's choice; it must then meet
  ADR-015 v005 and VER-211 like new work.
- **TASK-010** (hosted checks) has not started; it waits for I-001's
  SLICE-002 on the hosted test copy (Q-101 A).

(At v005: SLICE-002 was finished only when the remaining TASK-009 work,
under ADR-015 v005, and TASK-010 passed. Both have since passed; at v006
SLICE-002 is finished when the FR-001 and FR-009 change, TASK-015 and
TASK-016, passes.)

## Next
Ordered at outcome level. The order is the one komy approved (Q-084 A);
komy as delivery representative confirms feasibility.

3. SLICE-003 - A farmer confirms his plan and gets the final design with
   the full roadmap and a printable drawing, can read what is kept, and can
   delete his plan himself.
4. SLICE-004 - komy's month never passes KES 25,000, and every farmer who
   holds a preliminary plan can still get his final design.
5. SLICE-005 - Misuse is limited (60 new plans a day, 5 from one address)
   and komy is told at once when Claude refuses or too many plans are
   withheld or not made.
6. SLICE-006 - When a rule may have harmed someone, komy pauses the
   planner, records what the checker found, and only re-checked rules
   reach farmers after the resume.
7. SLICE-007 - Production refuses to open the planner while any launch
   condition the code can see is broken, and everything the launch records
   need is ready to be filled in.

## Later
8. SLICE-008 - Launch: farmers in Kenya use the planner on the live
   website. Outcome: after LP-P1 to LP-P7 are recorded (VER-028), the
   specialists' signed rule tables, word lists and texts, the lawyer's
   checks, Anthropic's terms and the keeping record are in place, the
   production planner database is checked on the chosen host (SPIKE-006),
   and komy turns the production switch on. Hypotheses it tests:
   OUTCOME-001's target of 20 final designs a month within 3 months is
   reachable (A-002), and farmers can reach and use a web page on a phone
   (A-001). This slice cannot be scheduled until the production host
   (platform LP-1) and the specialists are known.

## Dependencies and decoupling
| Dependent slice | Depends on | Why | How to decouple |
| --- | --- | --- | --- |
| SLICE-002 to SLICE-008 | SLICE-001 result | DEC-012 and DEC-007 hold only if SPIKE-004 and SPIKE-002 pass | Satisfied 2026-12-06: both "yes" (see "Done"). Nothing to decouple any more |
| SLICE-002 number reader | The reader SPIKE-002 proved | The check reads numbers with it | Satisfied: merged with pull request 14 (7d076b3, Q-102 B) and its known limits closed by TASK-004 (pull request 15) before TASK-007's check relied on it. Nothing to decouple any more |
| SLICE-002 packet base | Pull request 13 merged to main (Q-100) | It changes two existing tests that every packet treats as unchangeable (CON-001, VER-013) | Satisfied: merged as 805d476 before handoff v007 to v009; those two files are existing tests at every later base |
| SLICE-002 remaining work (TASK-009, then TASK-010) | TASK-004 to TASK-008, merged on main 6e967f8 | The link, tab, counts page and switch checks use the planner the merged tasks built | Nothing to decouple: the refreshed packet is cut on a main that contains them and names only the tasks still to run (readiness-006 F-018) |
| SLICE-002 hosted parts (SPIKE-005's log inventory and VER-201 on the hosted copy, VER-202 with real planner pages) | The hosted test copy running SLICE-002's code; that code sits on a main that holds I-001's Learn pages, while the copy runs caa931d8 (T-013 put-back) without them; I-001's Q-080 (a) lets I-001's pages onto an internet-reachable copy only together with I-001's SLICE-002 (log deletion), which is not merged; komy's guided sitting (Q-086 A) | The hosted proofs need the real copy behind the unchanged front door | The local parts of SLICE-002 do not wait. The hosted parts (TASK-010) wait for I-001's SLICE-002 on that copy (Q-101 A, answered at delivery v003). Running them from a commit without I-001's pages is not possible, because SLICE-002 is cut on a main that holds them |
| SLICE-002 shared-file edits | I-001's SLICE-001 (merged in 8888047, with its 420-pixel landing rule and the `_styles.html` menu fit e0fee58, both at 7d076b3 and unchanged up to 6e967f8) and SLICE-002 (log-age job in the job list, not merged) | ADR-015 v005: I-002 adds only its own lines (plus the one Q-104 insertion and the two limited fit blocks), on top of every I-001 change merged when the packet is cut | ADR-015's ordering rule already decouples: if I-001's change is not merged, I-002 adds its lines to the file as at caa931d8 and whichever merges second keeps the other's lines. The one stop-and-return is ADR-015 v005's: if VER-211's width checks cannot pass within the two blocks' limits, or the fit needs any other property, selector, bound, file or an I-001 line, building stops and returns to planning |
| SLICE-002 log proof on the hosted copy (SPIKE-005) | I-001's ADR-005 log settings on that copy (5-day journal, no access log) | The design relies on I-001's log rules for "logs never keep the link" | SPIKE-005 inventories the logs as they are. Updated in v003: because SLICE-002's code can reach the copy only with I-001's pages (row "SLICE-002 hosted parts"), under Q-101 A the inventory runs once I-001's SLICE-002 is on the copy, so its log settings are there too; VER-019's log-keeping part on the production host stays in SLICE-008 |
| SLICE-002 FR-001 and FR-009 change (v006) | The merged engine, loader and rule tables, unchanged (ADR-016 (1), (2), read at 8c5f960 and unchanged at 593bcaf); the hosted test copy as TASK-010 left it (planner on, three database log settings); komy's guided sitting (Q-086 A) | The validator words refusals from a copy checked against those tables; the hosted check needs the real copy | Built and checked locally first (TASK-015); the hosted deploy and check (TASK-016) follows its merge "as soon as it is ready" (komy). If the engine or a table would have to change, that is a design change (VER-212 (0)): building stops and returns to planning |
| I-001's new 8-day window | SLICE-002's hosted deploy of the FR-001 and FR-009 change | komy chose to put it on the copy as soon as it is built, restarting the I-001 8-day window (MANIFEST.md "Invalidations" 2026-12-10T11:38:38Z) | Nothing to decouple on I-002's side: the packet hands I-001 the deploy time; I-001 records its new day 0 after it |
| SLICE-003 | SLICE-002 | Confirm, final design and rights extend the plan page and plan states SLICE-002 builds | None needed |
| SLICE-004 | SLICE-002, SLICE-003 | Holds and set-asides wrap the preliminary and final-design requests | Could start after SLICE-002 alone if the final-design set-aside release is added when SLICE-003 lands; kept in order to avoid re-work |
| SLICE-004 money settings | SPIKE-003 (real cost and time per request; needs komy's Anthropic organization and a spike key; question 4, answered Q-087 A: any time before SLICE-007) | Most-costs, the backstop value and the time budget | Build and verify with made-up prices and the design's estimated most-costs; real figures enter later through flow 17's re-sizing step, at the latest in SLICE-007 |
| SLICE-004 restore runbook | Question 5 (ADR-015 file list) | The design adds planner steps to `docs/runbooks/restore.md`, which ADR-015's list does not name and I-001 also changes | Answered Q-088 A: a small Gate 4 reopen of ADR-015 adds the runbook under the same ordering rule before the SLICE-004 packet; that reopen will reopen this map again |
| SLICE-005 | SLICE-004 | The overall daily count of 60 is checked inside the one locked step | The per-address limit and the alerts do not need the locked step and could ship first if the order changes |
| SLICE-006 | SLICE-003, SLICE-004 | Held final designs, set-asides during a pause, and the harm-pause re-check inside the locked step | None: the harm pause is defined over money and final designs |
| SLICE-006 resume reading | The approved design's resume rule (F-016, settled in design v005 as design-003 F-024) | Q-085 A (2026-12-02) kept design v002's reading ("a changed word list during a pause also means make it again"); design v005 flow 9 compares only the rule tables FR-014 names and re-checks a held result against the current word lists without an AI request, deleting and remaking only one that fails (VER-208 (6)) | Nothing to decouple: SLICE-006 builds design v005. The difference from the recorded Q-085 A answer is raised for komy as risk-owner under "Questions for komy" (question 8), before the SLICE-006 packet |
| SLICE-007 | SLICE-002 to SLICE-006 | Startup checks cover every rule table, word list, wording list, arrangement and money setting the earlier slices introduce | A check can ship with the slice that introduces its item; SLICE-007 then only completes the set |
| SLICE-008 | SLICE-001 (done) to SLICE-007; LP-P1 to LP-P7; production host (LP-1); SPIKE-006; enabling sensitive work (done 2026-12-04, see header) | VER-028 needs every record; VER-019 and VER-203 need the real host | None: launch is the integration point by definition |

## SLICE-002 - A farmer on a test copy gets a checked preliminary plan and returns by private link
Owning-gate: 5
Links: OUTCOME-001, BR-001, BR-002, BR-003, BR-005, BR-008, FR-001, FR-002, FR-003, FR-004, FR-006, FR-007, FR-009, FR-011, FR-013, FR-015, FR-016, NFR-001, NFR-002, NFR-003, NFR-004, NFR-006, CON-001, CON-002, CON-003, CON-004, CON-005, CON-006, RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-207, RISK-208, RISK-215, ADR-001, ADR-002, ADR-003, ADR-004, ADR-005, ADR-006, ADR-008, ADR-014, ADR-015, ADR-016
Horizon: now
Order: 2
Actor-outcome: a farmer with no account, on a phone, opens the "Farm planner" link on a test copy's front page (signed-in roles from the new tab), lands on the Swahili form with a link to English, fills the twelve fixed-choice fields with no free text, reads the notice block above the submit button, submits, and gets a preliminary plan whose every number comes from the rule tables, with Claude's words (the AI stand-in on test copies) checked before he sees them, the warning in both languages, the structure note and the county note; inputs that do not fit get no plan and no AI request, and a plain message in his language: a heading line, then one line for each answer that does not fit naming it and giving the range the checked rules allow in his unit (a land-size line with the smallest land when the land cannot hold the house and the other places), never his own number (FR-009 as in requirements v014); the budget offers only "KES 200,000 to 500,000" and "over KES 500,000" (FR-001); a plan that fails the check is never shown; he keeps a private link, and opening it shows a light page with "Open my plan" and "Open for help"; only "Open my plan" moves the last-visit clock; an unknown or deleted link shows the same "expired" page; 30 days after the last visit the plan is gone; komy sees daily and monthly counts only, never a plan.
Includes: Data: new planner module; the separate planner database (on test copies a second database in the existing database container, created by a planner command as the existing schema owner, so the compose file, the database-roles script and both deploy-files tests stay unchanged; ADR-002); platform-database counter rows by additive migrations, kept 3 years (Q-083 a, Q-108; they hold nothing about any farmer, and the daily job that deletes them after 3 years arrives with SLICE-004, long before any row is that old); plans hold only allowed inputs, rule outputs, result text with the table versions used, the token hash and the clock; no identity read (ADR-001, TB-3). Rules: rule-table loader with versioned, fingerprinted made-up tables marked unchecked, shown with the "approximate" label on test copies only (ADR-003, VER-016 test-copy part); FR-015 and FR-016 choices including each "not sure". The check: reply layout with number slots, the number reader SPIKE-002 proved (merged with pull request 14, Q-102 B) with its three known limits closed before the check relies on it (see "Carries"), made-up word lists (medicine, vaccine product, dose, diagnosis, structural, siting-distance, warmth-method) and the money-path pattern by reference; the NFR-006 test set in the build at a starting size, failing the build when it fails (ADR-004, VER-023 automated part). Claude client: one client, Anthropic only, allowed fields only, stand-in on every test copy, no key on any test copy, client retries off, concurrency limit of 4 with the busy message, 90-second time budget; the thread and timeout values come back with the planner code, through the web process's environment only, by the route SPIKE-004 showed (2 workers, 8 threads, 120 seconds within ADR-006; compose file and deploy-files test unchanged), having been taken off every copy at SLICE-001's put-back (ADR-006, VER-007, VER-205, VER-011). Form token claimed once by a unique insert before any call (flow 2b; F-007). Privacy and security: no cookie set on planner pages; form protection switched off only on the public planner POST addresses; the token only in POST bodies, never in an address after the link page; 256-bit token, hash only stored (NFR-004, VER-012); the log redaction filter; SPIKE-005's log inventory on the hosted test copy (ADR-005, VER-201). Notice: the form's notice block from the wording list, with the Anthropic sentence chosen by the recorded arrangement setting (ADR-008; the production refusal of a mismatch is SLICE-007). Deletion: hourly worker job deletes plans whose last visit is over 30 days old, runs whatever the production switch state, records its run, and the existing heartbeat alerts after 3 hours (FR-006, NFR-003, VER-006). Counts: requested, withheld, not made, invalid inputs (FR-012's counts; its alerts are SLICE-005). komy's planner page: counts only, behind the existing back-office sign-in, second factor and komy check (FR-013, VER-022). Front page and menu (ADR-015 v005, VER-211): the "Farm planner" link inserted on the section-bar line before its closing `</nav>` (Q-104) with its own display rule, and one planner tab per role in `_nav.html`, each shown only with the switch on; one hidden planner marker line in `landing.html` (directly before the `<header class="lp-top">` line) and one as the first line of `_nav.html`, rendered only with the switch on, empty, with `hidden` and inline `display:none`; two planner-only fit blocks that select only through the marker with `~` (no `:has()` or other functional pseudo-class): one `@media (min-width:1152px)` block of added lines immediately before `</style>` in `templates/web/_styles.html`, setting only tab-link side padding (not below .4rem), icon gap (not below .25rem) and label size (not below .8rem), one value set for every role (komy's allowance, E-3); and one `@media (max-width:479.98px)` block of added lines in `landing.html`'s own style block after I-001's rules (a rule of I-002's own; I-001's `max-width:420px` rule stays byte-identical; design v006), setting only the brand's and the section-bar links' font size (not below .8rem) and the section-bar gap (not below .5rem), nothing hidden or reworded (Q-107 (a)). No existing line of `_styles.html` and no I-001 line changes. Width checks in a real browser: with the switch off at 320, 360, 420, 421, 479, 480, 600, 800, 1151, 1152 and 1280 CSS pixels, the front page's and each role's top bar and menu equal a clean Base-sha recording element for element; with the switch on, I-001's TASK-005 AC7 cases with the planner link at 320, 360, 420, 421, 428, 430, 440, 460, 472, 479, 480, 600, 800 and 1280 (page scroll width not above the window, "Sign in" wholly inside it), and each role's menu with the planner tab at 360, 600, 800, 1151, 1152 and 1280, everything on screen without sideways scrolling, values at or above the floors where a block applies and equal to the Base-sha where none does, the marker without a layout box, and the switch-on front-page cases repeated in a second browser engine. Production switch (DEC-016, ADR-014): off by default; while off, every planner address, GET or POST, answers the one 200 "not available" page and no link or tab is shown; the jobs and heartbeat run in every switch state (VER-204 switch part). Wordings: made-up two-language wording list entries for this slice's messages, unapproved on test copies. FR-001 and FR-009 change (added at v006; ADR-016, DEC-018 Option B, RISK-215): the form offers only the two budget bands, the removed band's label is deleted and the engine's three-band order list stays as it is; length and width accept any decimal; a separate answer-limits validator beside the engine reads only its own answer-limits copy (made up and marked unchecked on test copies, with a made-up sign-off record, naming the engine table versions and fingerprints it matches; the real checker's sign-off is LP-P1, SLICE-008) and the form's lists, and composes the heading and per-answer lines from fixed wording entries with number slots filled only from the copy or the engine-accepted recomputation; the unchanged engine runs once per submit before the token is claimed and is asked answer by answer which answers it refuses, and decides (the plan goes ahead when only the validator refuses; an off-list budget is always refused with the budget-choice line); the engine module, its loader, its rule tables and its merged tests stay unchanged (VER-212 (0)); the "validator and engine disagree" count with komy's "refusal disagreement" alert and the "limits list check failed" turned-away count with its alert, through the existing alert function; drift checks in the build (about 22,000 engine runs, within 5 minutes) and, with production settings, at startup and daily, a failure closing only new submits; the new wording entries in English and Swahili join komy's Q-070 list (made up and marked unapproved on test copies); nothing new is logged and the redaction filter is unchanged; deployed to the hosted test copy as soon as it is built (komy), with the planner left on. Observability: plan time as a duration histogram with no plan id; warnings never hold an input, token or address. Verification: VER-001, VER-002, VER-003, VER-004, VER-006, VER-007, VER-009, VER-010 (form and plan page), VER-011, VER-012, VER-013, VER-014, VER-020 (automated part), VER-022, VER-023 (automated part), VER-025, VER-026 (preliminary plans), VER-027, VER-201 (as extended in design v005: malformed planner paths, a forced error with a made-up admin address and an in-memory mail backend, no `django.request` ERROR record holding a request object for a planner path), VER-202 (with real planner pages), VER-204 (switch-off part), VER-205, VER-211, VER-212 (all parts, the drift check in (2) with production settings). Rollout: same image on every copy; test copies run with the switch on; production receives this release with the switch off, so its shared pages keep their Base-sha look (VER-211 (3)), and cannot open the planner, because the startup checks that allow the switch on arrive in SLICE-007 (fail closed). Rollback: redeploy the previous image; new tables stay unused; dropping the test copies' planner database loses only made-up plans; deleting the `_styles.html` block, the two marker lines and I-002's other `landing.html` and `_nav.html` lines returns those files to the Base-sha, leaving I-001's edits as approved (ADR-015 Reversibility).
Carries: F-015 (review design-002, low; settled in design v005 as design-003 F-023): with the switch on, a catch-all route answers every other path under `/planner/` with the same 200 page (no not-found log line); public planner views catch their own errors; the redaction filter on `django.request` and `django.security` removes the request object and token-shaped path values for planner paths before any handler, `mail_admins` included. VER-201's extended method proves it locally (malformed paths with `)`, `.` or `]` after the last slash, an unknown language segment, an extra segment; a made-up admin address with an in-memory mail backend and an error forced inside a public planner GET and POST: no email and no `django.request` ERROR record holds a token, form value, answer or request object), and SPIKE-005's inventory on the hosted copy records whether an admin address is set and the error-email path (TASK-010). SPIKE-002's known limits (T-014 review pass 1, findings 1 to 3; RISK-003, RISK-012, NFR-006): before any farmer-facing check relies on the reader, it reads with their right values (1) a Swahili remainder under laki, elfu or milioni ("laki moja na tano" = 105000), (2) ordinals above "tenth", and (3) a decimal figure under a scale word ("elfu 1.5" = 1500), and the reader's own tests and the NFR-006 test set carry, per language, sentences in each of these forms, the bad texts among them with a wrong number written that way. SPIKE-002's frozen set f869375 and its result stay as SLICE-001's record. The builder's open question on the idiom "eleventh-hour" (T-014) is settled in the packet: under ADR-004 a number the reader finds that matches no rule output, step number or answer withholds the plan, so the packet states which reading it builds and counts its effect on good texts within NFR-006's at most 1 in 10. Both are done: TASK-004 (pull request 15) closed the limits, and komy settled the idiom as no number (Q-106); TASK-007 (pull request 18) built the check on that reader. Design-009 F-050 to F-052 (low, carried to slicing with komy's design v009 approval), for the FR-001 and FR-009 change: F-050, VER-212 (1)'s "the list is empty exactly when the engine makes a plan" holds only for an offered budget band; with the removed band or another off-list value the expected result is the budget-choice line plus exactly the answers the engine refuses, and the grid with those two extra budget values is 2 units x 4 grounds x 4 budget values = 32 combinations, not 16, the submit count adjusted to match, without moving the budget-choice check into the validator (ADR-016 (4)); F-051, the packet requires the build to state where the production drift check runs, that new submits get the busy message until its first run passes, a production time limit, and that an interrupted or timed-out run leaves submits closed and alerts komy (consistent with ADR-016 (7)(i)); how it is scheduled stays delegated, but it may not run inside a farmer's request; F-052, a rule-table gap is "not expected while the drift checks pass", not "cannot occur": the packet tests the neutral "not planned" message with no plan row for a gap in the single engine run and in the land ask, and treats the F-037 notes row's "full product" wording and flow 8's missing "limits list check failed" reason as stale, building ADR-016 (8)(iii)'s 536 combinations and showing that reason on komy's planner page.
Packet-watch: existing tests that assert the exact front page or menu (for example `tests/test_front_page.py` and I-001's `tests/test_content_learn_links.py`) must pass unchanged, with the switch off in the build's test run (Q-103 A); if the link or tab cannot be added without changing one, the packet must say explicitly whether that test may change (CON-001), or the slice stops. Stop condition (replaces handoff v009's S4): if VER-211's width checks cannot pass within ADR-015 v005's two blocks and floors, or the fit needs any other property, selector, bound, file, or an I-001 line, building stops and returns to planning. The packet must name komy's allowance (E-3, Q-107 (a)) explicitly in its Prohibited-paths and stop conditions, as CON-001's "unless a later packet explicitly allows a change" requires; `templates/web/_styles.html` becomes an allowed path for added lines only, in the one block. I-001's 420-pixel landing rule and its `_styles.html` menu fit (Q-095, answered) are now in ADR-015's record and stay unedited. The merged TASK-008 was built against design v002's F-015 carry; the packet compares its evidence with v005's extended VER-201 method and carries any case not yet shown (for example the `django.request` ERROR record without a request object, the malformed-path characters) as a criterion of a remaining task, without reopening merged work. If the saved TASK-009 work is reused, its existing changes are judged against ADR-015 v005 and VER-211 like new work; T-020 was built before the marker and the fit blocks existed. Pull request 13 is merged (805d476); its two changed tests are existing tests at the packet's base, and handoff v009 already records that no Q-096 re-run rule applies. The hosted test copy runs caa931d8 after SLICE-001's put-back; the hosted parts (SPIKE-005's inventory, VER-201's hosted cases, VER-202 with real planner pages) are TASK-010 and follow Q-101 A. From the sign-in fix's review notes (T-011, carried in handoff v006): while sign-in codes are checked under a row lock with the normal password hasher, a burst of codes for one account can hold several request slots for a few seconds; VER-202 with real planner pages keeps sign-in in its timed set with 4 plans waiting; and any planner code that touches sign-in or the send queue keeps the existing lock order (send-queue row, then code row). The packet does not repeat readiness-006 F-017 (it cites the 2026-12-04T18:36:23Z transition row for sensitive work, not "Latest-handoff") or readiness-006 F-018 (its task order names only the tasks still to run).
Dependencies: SLICE-001 (done 2026-12-06: SPIKE-004 yes, SPIKE-002 yes); TASK-004 to TASK-008 (merged on main 6e967f8); I-001's SLICE-002 on the hosted test copy for the hosted parts (Q-101 A; satisfied, TASK-010 passed 2026-12-10); for the FR-001 and FR-009 change, the engine and tables as merged (unchanged by design) and the hosted copy as TASK-010 left it
Not-applicable: RISK-009 - the inventory exception, the lawyer's position and the LP-P7 record are SLICE-007 and SLICE-008, and no real answer leaves a test copy; RISK-015 - test copies send nothing to Anthropic, and the sentence shown is checked for production in SLICE-007; RISK-202 - the production host is not chosen, SPIKE-006 and VER-019's host part are SLICE-008, and test copies hold made-up plans only; RISK-211 - no money record exists before SLICE-004, and this slice's counter rows are per day with no plan reference (FR-013, VER-022); RISK-213 - the planner stays closed in production until SLICE-008, so no production repair step can be needed for it, and the repair runbook steps arrive in SLICE-004 and SLICE-006; its VER-213 rehearsal needs SLICE-004's set-asides for its second part and the production host for its repeat, so it is placed in SLICE-004 and SLICE-008, and a "limits list check failed" alert while this slice runs on a test copy needs no production step; ADR-007 - money is SLICE-004; ADR-009 - the rights section is SLICE-003; ADR-010 - the inventory exception is SLICE-007; ADR-011 - the drawing is SLICE-003; ADR-012 - the harm pause is SLICE-006; ADR-013 - daily limits are SLICE-005; RISK-205 - refusal classes and alert (c) are SLICE-005; RISK-210 - harm pauses and corrected-table releases are SLICE-006, including a new answer-limits copy version released with a corrected table (ADR-016 (3)); this slice changes no rule table; RISK-212 - remakes are SLICE-006

## SLICE-003 - A farmer confirms and gets his final design and drawing, and can delete his plan himself
Owning-gate: 5
Links: OUTCOME-001, BR-001, BR-002, BR-003, BR-004, BR-005, BR-008, FR-004, FR-005, FR-006, FR-010, NFR-001, NFR-002, CON-001, CON-004, CON-005, RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-011, RISK-201, RISK-208, ADR-001, ADR-002, ADR-003, ADR-004, ADR-005, ADR-006, ADR-009, ADR-011, ADR-012, ADR-014
Horizon: next
Order: 3
Actor-outcome: a farmer holding a preliminary plan presses "Confirm this plan" and gets the final design with the full roadmap, the materials list and a printable layout drawing with sizes from the rule numbers only, each carrying the warning, structure note and county note in both languages and no prices; a second press while it is being written shows the busy message; the plan page carries "What we keep" (what is kept, until when, no platform copy after 31 days, the Anthropic sentence for the recorded arrangement) and "Delete my plan now" with a confirm step, which removes the plan at once; komy's count of final designs counts each plan's first final design once and survives deletion.
Includes: Data: plan states preliminary, confirming and final; the confirm choice; the "first final design counted" flag set in the same write that stores it, counter raised right after (flow 12 counting rule, F-010). Drawing: inline SVG drawn by planner code from rule numbers, no image assets from reference images (ADR-011, CON-005, VER-015), measured separately for page weight (NFR-001). The check runs on every final design, including the medicine and dose lists (VER-005 roadmap rule). Privacy: delete-now removes the plan row at once; a request still running for a deleted plan finds no plan and discards its result (flow 6). Running attempt with its 5-minute limit for "confirming", cleared by the next press or the hourly sweep (flow 16, the parts that need no money). Verification: VER-005, VER-010 (final design page and drawing), VER-015, VER-018, VER-026 (final designs, on screen and printable), VER-004 (confirm counts as a visit), VER-006 (delete-now). Rollout and rollback: as SLICE-002; made-up plans only.
Dependencies: SLICE-002
Not-applicable: CON-002 - no integration and no payment path is added, the no-fee check from SLICE-002 keeps scanning planner code; NFR-003 - the hourly deletion and its heartbeat are SLICE-002, delete-now only removes a plan earlier; NFR-004 - links are made as in SLICE-002, unchanged; RISK-009 - no answer leaves a test copy, and the rights section's Anthropic sentence comes from the same arrangement setting as SLICE-002's notice, checked for production in SLICE-007; RISK-010 - delete-now only shortens how long a plan lives, the stores and logs are settled in SLICE-002; RISK-014 - no new store, delete-now uses the planner database of SLICE-002; RISK-202 - the production host is SLICE-008; RISK-203 - final-design requests share SLICE-002's concurrency limit and time budget, and VER-202 is unchanged; RISK-207 - this slice edits no shared file, the routes and tab were placed in SLICE-002; RISK-211 - set-asides arrive with SLICE-004; ADR-007 - the set-aside release at confirm arrives with SLICE-004; ADR-010 - the inventory exception is SLICE-007; ADR-013 - confirms and final designs are not limited daily, and the limits are SLICE-005; ADR-015 - no shared file is edited in this slice; RISK-210 - harm pauses and corrected-table releases are SLICE-006; RISK-212 - remakes are SLICE-006; ADR-016 - confirm, the final design and delete-now never read the answer-limits copy (ADR-016 (8)) and add no refusal of the farmer's answers; RISK-215 - the copy only words FR-009 refusals of new submits, built in SLICE-002, and this slice adds no table or copy change

## SLICE-004 - komy's month never passes KES 25,000, and every waiting farmer's final design stays paid for
Owning-gate: 5
Links: OUTCOME-001, BR-006, FR-006, FR-008, NFR-003, NFR-005, CON-001, CON-004, CON-006, RISK-006, RISK-014, RISK-207, RISK-208, RISK-209, RISK-211, RISK-213, ADR-002, ADR-006, ADR-007, ADR-014, ADR-015, ADR-016
Horizon: next
Order: 4
Actor-outcome: komy sets the exchange rate on his planner page and sees the month's recorded cost and the open holds and set-asides in KES; before Claude is asked for a preliminary plan, the planner keeps back the most that request and its final design could cost, so recorded cost plus everything kept back never passes the KES 25,000 cap; new preliminary plans pause when the next one would not fit and start again next month; a farmer with a preliminary plan can always get his first final design; a stopped or failed request gives back what it should; a rate change re-values every open amount at once; a release that changes the model, price or limits re-sizes untouched set-asides or waits; after a restore of the main database the planner stays closed until the corrective steps are done.
Includes: Data: the one money ledger in the platform database under random references that say nothing about the farmer, month rows, cost entries with the rate used, the rate and its history, the money-settings fingerprint (DEC-017); released ledger entries deleted within about an hour; the planner's platform-database records (cost entries, rate changes, and also counters, month rows and money-settings records) kept 3 years and then deleted by the daily job (Q-083 a, Q-108). The one locked step over recorded cost, holds and set-asides (DEC-017, ADR-007); hold, settle, release, carry-over at the month change; recovery of stopped attempts with money (flow 16); hourly money tidy-up; the re-sizing step of flow 17 run as the schema owner beside the migration step; the monthly summary on the 1st with the reminder to check the bill (Q-049); the daily alert while no rate is set. Restore: the planner steps 1 to 6 of design "Rollback" written into the restore runbook and run on a test copy (VER-206 (7)). Prices and most-costs: made-up figures, or the design's estimates until SPIKE-003. Order in the submit (ADR-016 (7), added at v006): the hold comes after the answer-limits validation and the single engine run, so a refused submit, a table gap or a "form could not be read" submit takes no hold and no set-aside (VER-212 (3a) kept passing). Verification: VER-008, VER-206 (all cases (1) to (8), including the restore runbook (7) and the show-then-release case (8) for a final design), VER-207 (4), VER-210 (all cases (1) to (5), including an old process after the re-sizing step (5)), VER-018 (unchanged by money), VER-013, VER-213 on the hosted test copy (komy, from his tablet only, switch-off and on, and the empty planner database recreate with the set-asides released as VER-206 (5); placed here because its second part needs this slice's money). Rollout and rollback: as SLICE-002; reversing the migrations drops counts, ledger and cost records, so a platform backup comes first.
Carries: F-017 (review design-002, low; settled in design v005 as design-003 F-025): the one locked step compares the running process's money-settings fingerprint with the recorded one at every admission, as its first check, so an old web process still running after the re-sizing step is refused with the busy message, writes no hold or set-aside at the old amounts and alerts komy (VER-210 (5)). F-018 (review design-002, low; settled in design v005 as design-003 F-026): the plan is written as final shown first, then the set-aside is released; the hourly tidy-up releases any open set-aside whose live plan has its final design shown (VER-206 (8)). The same case for a held final design shown after a resume is carried into SLICE-006.
Packet-watch: design-005 F-030 and F-031 (low, non-blocking, for the lead): a few design lines still name the building team as the one who acts in production (for example flow 17's retry of a refused re-sizing step), while "Operational ownership" makes komy the performer of every production step (Q-082); and the design does not state what the hourly tidy-up does while the planner database cannot be reached, nor reconcile 05's "within about 3 hours" release of a lost database's set-asides with a same-day re-creation. The packet follows "Operational ownership" for who acts, and states the tidy-up's behaviour with the planner database unreachable only within the design's safe-side rule (never past the cap); if that needs a design statement, it stops and asks through the lead (S9 pattern). The design's "Rollback" adds planner steps to `docs/runbooks/restore.md`, and I-001's approved design v003 also changes the restore procedure (its reader hold and re-application step), but ADR-015's list of existing files I-002 may change does not name that runbook. Before this slice's packet is cut, the lead settles with komy as architect whether ADR-015 is reopened to add the runbook under the same ordering rule (question 5); the packet must not apply the ordering rule to that file by its own reading. No test at caa931d8 reads the runbooks.
Dependencies: SLICE-002, SLICE-003
Not-applicable: CON-002 - no payment path or payment integration exists, and the no-fee check keeps scanning planner code; RISK-010 - the ledger holds no plan-linked data beyond a random reference, and RISK-211 covers its lifetime; RISK-201 - money records and alerts carry a random reference and amounts only, and SLICE-002's log rules apply unchanged; RISK-202 - the production host is SLICE-008; RISK-203 - no new waiting request is added; RISK-204 - the per-address limit is SLICE-005; RISK-212 - remakes are SLICE-006; ADR-001 - the money step reads no visitor identity, and the module boundary set in SLICE-002 is unchanged; ADR-005 - no new public address and no new token handling; ADR-010 - the inventory exception is SLICE-007; ADR-012 - the harm-pause re-check inside the locked step arrives with SLICE-006; ADR-013 - the overall daily count inside the locked step is SLICE-005

## SLICE-005 - Misuse is limited, and komy is told at once when Claude refuses or too many plans fail
Owning-gate: 5
Links: OUTCOME-001, BR-006, FR-012, FR-018, CON-001, CON-002, CON-003, RISK-006, RISK-012, RISK-204, RISK-205, ADR-001, ADR-004, ADR-006, ADR-007, ADR-013
Horizon: next
Order: 5
Actor-outcome: a farmer who starts a 6th new plan from the same internet address in an EAT day, or the 61st new plan of the day across Kenya, sees the polite daily-limit message and no request is made, while confirms, final designs and earlier plans keep working; komy gets the existing alert at once on the first of each lasting refusal from Claude, and when withheld or not-made plans pass 1 in 4 of a day.
Includes: Limits: the overall 60 checked and counted inside the one locked step (exact); the per-address 5 in web-process memory, keyed by the rightmost `X-Forwarded-For` entry only from the configured trusted front-door address, otherwise the connection's address, never stored or logged (DEC-015, ADR-013); only shown starts count toward 5, failed starts count toward 60 only; a missing forwarded address logs a warning with no address and alerts komy once a day; the Caddy file unchanged. Refusal classes: FR-012's short-failure list exactly, at most one retry within the time budget; every other refusal lasting, never retried, alert (c) on the first of each form, repeated at most once in 6 hours per form (ADR-006). Alerts (a) and (b) by daily share, at most once a day each, through the existing alert function with counts only. Verification: VER-021, VER-030, VER-203 (automated part and the hosted-test-copy part with two real client addresses and a forged header), VER-207 (1) and (5), VER-013. Rollout and rollback: as SLICE-002. The production front-door re-check of VER-203 is SLICE-008 (SPIKE-006).
Dependencies: SLICE-004
Not-applicable: CON-004 - the stand-in produces every refusal form, nothing reaches Anthropic, and the limits store no address; CON-006 - limits and alerts add no payment path, and the no-fee check from SLICE-002 covers planner code; RISK-203 - the concurrency limit and its count were built in SLICE-002; RISK-207 - no shared file is expected to change, and any change outside ADR-015's list stops the slice; RISK-209 - the recorded cost and the bill comparison are SLICE-004; RISK-212 - remakes are SLICE-006; ADR-002 - no new store, the per-address counts stay in memory; ADR-008 - the arrangement and its sentence are unchanged by refusal handling; ADR-010 - the inventory exception is SLICE-007; ADR-012 - the turn-away by harm pause is counted in SLICE-006; ADR-014 - with the switch off nothing is counted, as built in SLICE-002; ADR-015 - no shared file is expected to change; ADR-005 - no new public address and no token handling, the per-address count is keyed by the visitor address only

## SLICE-006 - When a rule may have harmed someone, komy pauses the planner and only re-checked rules reach farmers after the resume
Owning-gate: 5
Links: OUTCOME-001, BR-002, BR-004, FR-010, FR-014, FR-017, CON-001, CON-002, RISK-002, RISK-003, RISK-008, RISK-013, RISK-210, RISK-212, RISK-213, RISK-215, ADR-002, ADR-003, ADR-004, ADR-005, ADR-006, ADR-007, ADR-012, ADR-013, ADR-014, ADR-016
Horizon: next
Order: 6
Actor-outcome: komy records wrong-plan reports and harm reports as counts; from a harm report, no request starts for a new plan, a final design or a remake, while farmers can still open their plans; a request already running ends normally and its passing result is held back; komy records what the checker found; if a table was found wrong, komy cannot resume until a corrected version signed by the right checker and approved by komy is released; on "Resume", every held result that must never be shown is removed before the pause ends; afterwards held results whose versions did not change are shown, shown plans that used a wrong version carry the "used a rule since corrected" notice and are remade at the farmer's next "Open my plan", at most 3 a day per plan; a rule or table version without the right checker's re-check and komy's approval is never used.
Includes: Data: harm-pause records and findings in the platform database (kept 3 years, Q-083 a); held results and their versions, remake-due and notice flags in the planner database. Versions and sign-off: every rule table and word list carries a version and fingerprint, each sign-off record names table, version, fingerprint, checker capacity, check date, written check reference and komy's approval date; a version signed by the wrong checker, or unsigned, is never used (made-up sign-offs on test copies; FR-017, ADR-003). Answer-limits copy (ADR-016 (3), added at v006): a corrected table that changes a copy number is released with a new copy version checked and approved with it; one that changes none keeps the copy, with the checker's "copy unaffected" statement in the sign-off record, and the drift checks pass in both cases; a late or wrong copy closes only new submits (RISK-210, RISK-215). The harm pause re-checked inside the one locked step; the three-step resume with "Finish resume" and the hourly retry (flow 9); held results (flow 12), notices (flow 13), remakes (flow 14) with their running attempt and 5-minute limit; FR-010's once-per-plan count for held final designs. komy's actions keep the platform's form protection and komy check (TB-4). Alerts: pause opened, resume refused, resume not finished. Wordings: the pause, confirm-during-pause and both notice messages from the wording list. Verification: VER-024, VER-029 (automated part), VER-206 (8) (held final design), VER-207 (2) and (3), VER-208 (all cases (1) to (6)), VER-209, VER-013. Rollout and rollback: as SLICE-002; a corrected table during a pause is an ordinary release (design "Deployment").
Carries: F-016 (review design-002, low; settled in design v005 as design-003 F-024): at the resume the design compares only the checked rule-table versions FR-014 names; a held result whose tables did not change is checked again against the current word lists without an AI request, shown if it passes, and deleted with its remake due before the pause ends if it fails; the resume makes no AI request (flow 9; VER-208 (6)). This differs from the recorded Q-085 A answer (question 8 below); the slice builds design v005. F-018's held-final-design case (from SLICE-004; design-003 F-026): a held final design shown after the resume is written as shown before its set-aside is released, and the hourly tidy-up releases a left-over set-aside (VER-206 (8)).
Dependencies: SLICE-003, SLICE-004
Not-applicable: CON-004 - made-up reports, findings and sign-offs only, nothing reaches Anthropic; RISK-203 - remakes share the 4-call limit built in SLICE-002; RISK-207 - no shared file is edited, komy's planner page and its route exist from SLICE-002; ADR-001 - no identity is read, the module boundary is unchanged; ADR-010 - the inventory exception is SLICE-007; ADR-011 - a remade final design uses SLICE-003's drawing unchanged; ADR-015 - no shared file is edited

## SLICE-007 - Production refuses to open the planner while any launch condition the code can see is broken
Owning-gate: 5
Links: OUTCOME-001, BR-007, BR-009, FR-011, CON-001, CON-003, RISK-009, RISK-015, RISK-206, RISK-207, RISK-208, ADR-002, ADR-003, ADR-006, ADR-008, ADR-009, ADR-010, ADR-014, ADR-015
Horizon: next
Order: 7
Actor-outcome: komy, or whoever runs a production release, sees production refuse to run the planner (and refuse the switch on) when any rule table or word list lacks a matching sign-off by the right checker, the wording list lacks komy's approval, the recorded Anthropic arrangement is not one of the two allowed or its sentence is not approved, a Covered Model is configured, or the planner database reports its recovery archive on; the inventory check accepts Claude outside Kenya only by a recorded exception id, shown as "allowed by exception"; when the arrangement changes, the sentence and the setting change in one release.
Includes: Startup checks with production settings (ADR-003, ADR-008, ADR-014, VER-204 full); the inventory exception path in the ops module and its listing (ADR-010, Q-063: the deploy-files test is not changed); the arrangement setting and the two approved sentence slots (flow 15); the money-settings and wording-list fingerprints refused on mismatch; the NFR-006 set grown to the agreed size and run per language (VER-023), ready for the vet's and komy's review. Verification: VER-204, VER-020 (automated part re-run against both arrangement sentences), VER-023, VER-013, VER-014. Rollout: production with the switch off; the switch can turn on only after SLICE-008's records. Rollback: as SLICE-002; reverting the inventory exception makes the Claude row a problem line again, so the switch must be off first.
Packet-watch: `tests/test_task008_ops.py` at caa931d8 asserts that `deploy/inventory.example.json` passes the Kenya check; the exception path must keep every existing inventory test passing unchanged (CON-001, Q-063).
Dependencies: SLICE-002 to SLICE-006
Not-applicable: CON-004 - no real record or answer is used; CON-002 - no integration is added, and the inventory exception names Claude only (CON-003); RISK-203 - no new waiting request is added; ADR-001 - no identity is read, the module boundary is unchanged; ADR-013 - the production front-door re-check is SLICE-008

## SLICE-008 - Launch: farmers in Kenya use the planner on the live website
Owning-gate: 5
Links: OUTCOME-001, BR-001, BR-002, BR-005, BR-007, BR-008, BR-009, FR-011, FR-017, NFR-002, NFR-006, CON-001, CON-002, CON-003, CON-004, RISK-001, RISK-002, RISK-003, RISK-004, RISK-008, RISK-009, RISK-010, RISK-011, RISK-014, RISK-015, RISK-201, RISK-202, RISK-203, RISK-206, RISK-208, RISK-210, ADR-002, ADR-003, ADR-004, ADR-005, ADR-006, ADR-008, ADR-009, ADR-010, ADR-012, ADR-013, ADR-014, RISK-207, RISK-213, ADR-007, RISK-215, ADR-016
Horizon: later
Order: 8
Actor-outcome: on the day komy turns the production switch on, farmers in Kenya reach the planner from the live front page and get plans built only from the specialists' signed tables and word lists, in the translator's and lawyer's approved words, under Anthropic terms komy accepted, from a planner database on a Kenyan host with no backup, archive or snapshot; komy can judge the target of 20 final designs a month over the first 3 months.
Includes: Outcome and hypotheses only (see "Later"). Records: LP-P1 to LP-P7 (VER-016, VER-017, VER-020 inspection part, VER-028, VER-029 inspection part); SPIKE-003 if not run earlier; SPIKE-006 on the chosen host and VER-019 for every place planner data may sit, including logs and the production front door re-check of VER-203. Design-005 F-029 (low, for the lead): every production repair step rests on komy running it from his tablet in the host's web console (Q-082), which the design does not yet list as a host requirement and no check rehearses; it lands here, where the host is chosen; design v007 and v008 answered it with host requirement H-CONSOLE and VER-213, whose repeat on the production host before launch is part of this slice (SPIKE-006). The vet's or livestock officer's sign-off of the answer-limits copy, with komy's approval, on the LP-P1 list beside the rule tables (ADR-016 (3)), added at v006. Not schedulable until the production host is chosen (platform LP-1) and sensitive work is enabled.
Dependencies: SLICE-001 to SLICE-007
Not-applicable: RISK-005 - link handling is unchanged since SLICE-002 and its residual is already accepted; RISK-211 - set-aside lifetimes are verified in SLICE-004; RISK-212 - the remake bound is verified in SLICE-006; ADR-001 - the module boundary is unchanged since SLICE-002; ADR-011 - the drawing is unchanged since SLICE-003, and its fixed texts come from the approved catalogue; ADR-015 - launch changes only the production switch setting, no shared file

## Repository drift
Read-only on 2026-12-10, in the same clone: remote `main`
(`git ls-remote origin refs/heads/main`), local `main` and `HEAD` are
593bcaf411c929747cc6ef7e25a1b01a51fd59ff, the working tree is clean, and
MANIFEST.md "Repository" records this Base-sha. Since 8c5f960 (TASK-014's
merge, the last packet base) main gained one merge, kenya-poultry pull
request 28 (branch t-032-platform-wording, record T-032, done; CI run
48548381982 on 593bcaf: success, "996 passed, 5 skipped"). It is outside
I-002: farmer-facing text says "the platform" instead of "komy", with a new
consent-notice version (a new farmers migration), and it changes no file
under `apps/planner/`, no planner template, no planner test and no deploy
file. It changes `templates/web/landing.html` only in I-001 and platform
text lines (the sign-in box, the example timeline, the services, farmers,
data cards and the footer), not the section-bar line, the planner marker,
the style block or any line I-002 added (ADR-015), and two platform tests
(`tests/test_s2_task005_exceptions.py`, `tests/test_s3_task004_notice_info.py`)
plus a new one. The design's facts read at 8c5f960 hold at 593bcaf
(design v009, "Notes for the lead"). The packet records the drift
assessment.

Read-only, at the time of writing v005 (2026-12-07), kept as written, in the clone
`/home/user/nakuru-poultry-platform` (origin
`https://github.com/solaeg-art/kenya-poultry`, the address MANIFEST.md
records):

- `git ls-remote origin`: remote `main` and `HEAD` are
  6e967f86f0458f6dadc75de0732b950e04ae7555; local `main` and `origin/main`
  are the same commit. Since handoff v009's Base-sha
  7d076b3f88de15704e8e3352cf4dde0948ad658b (merge of pull request 14, the
  reader; its first parent 805d476 merges pull request 13), main gained
  only this slice's own merges, pull requests 15 to 19 (TASK-004 to
  TASK-008; see "Now"). 7d076b3 is an ancestor of 6e967f8.
- `git diff --name-status 7d076b3 6e967f8`: among files that existed at
  7d076b3, modified are `apps/core/jobs.py`, `config/settings/base.py`,
  `config/urls.py` (all on ADR-015's list), `apps/numreader/reader.py` and
  `tests/test_numreader_score.py` (both allowed by handoff v009,
  Q-102 B) and `requirements.txt` (Anthropic's library, the one dependency
  v009 allowed); everything else is added. `templates/web/` is unchanged
  between the two commits, so design v005's reading of the shared files at
  7d076b3 (E-5) holds at 6e967f8. I-001's SLICE-002 is not on main.
- The clone's checked-out branch is `t-020-task009` at 6e967f8 with
  TASK-009's uncommitted work (see "Now"), so the working tree is not
  clean. For the toolkit's drift check and the packet's clean-tree policy,
  the clone must be clean with HEAD at the packet's Base-sha when the
  refreshed SLICE-002 packet is frozen and exported, which needs the saved
  work kept outside the tree first (lead's action; this role does not
  write to the execution repository).
- `t-013-spike004` (ca0a38f) stays unmerged by design (Q-089 A);
  `ccr-647dda21-ltic1h` (315ec4d, runbook text only) stays outside main's
  history, as assessed before.
- MANIFEST.md "Repository" still records Base-sha caa931d8; the packets
  record their own base. The refreshed SLICE-002 packet records which I-001
  commits its base contains (ADR-015's ordering rule).

## Questions for komy
Plain-language questions. Questions 1 to 7 and Q-095 are answered and kept
here for the record. Question 8 (from v005) does not block this map or the
SLICE-002 packet and should be answered before the SLICE-006 packet.
Questions 9 and 10 are new in v006; neither blocks this map, and both are
asked before the packet is approved.

New in v006:

9. **The new message wordings, before strangers see them** (product owner;
   non-blocking). The change adds new fixed messages in English and
   Swahili (the heading, a line for each answer in metres and in feet, the
   budget lines, the "no range" lines and "form could not be read"). Under
   Q-070 you approve all planner wordings as one list before launch; on
   test copies they are written by the building team and marked
   unapproved. The hosted test copy is public, so strangers will read
   them. (A) Before the deploy to the test copy, you, or a Swahili
   speaker you trust, read every new Swahili line and you read the
   English ones, and say they read naturally and mean the same; your
   formal approval of the whole list stays with Q-070 before launch
   (recommended: strangers see readable wording, and the formal approval
   keeps its place). (B) Formal Q-070 approval of these lines now,
   before the deploy. (C) No reading before the deploy; Q-070 before
   launch only.
10. **How many new wordings** (product owner; non-blocking, for the
    record). The design (ADR-016) counts 16 new entries per language; the
    lead's message counted 13. The packet follows the design's list; if
    you meant fewer lines, say which, because that would change the design.

Answered:
1. Order and first hand-over: Q-084 A (the two tests on their own first, as
   SLICE-001; done).
2. A changed word list during a harm pause: Q-085 A (keep the design; held
   plans are made again).
3. Who works on the internet test server: Q-086 A (komy himself, guided).
4. When the Anthropic account will exist: Q-087 A (any time before
   SLICE-007; estimates until then).
5. The restore instructions: Q-088 A (small ADR-015 reopen before the
   SLICE-004 packet).

Answered at delivery v003 and the SLICE-002 packet: question 6 as Q-102 B
(the reader merged to main with pull request 13; done, pull request 14);
question 7 as Q-101 A (the server checks wait for I-001's log deletion);
Q-095 "Yes, note for stage 2", now part of ADR-015 v005. Their original
wording, for the record:

6. **How the number reader reaches the main code** (product owner; before
   the SLICE-002 packet). The reader that passed the Swahili and English
   number test sits on a side branch (`t-014-spike002`), not in the main
   code. It also has three known gaps the planner must close (for example
   it reads "laki moja na tano" as 100,005 instead of 105,000). (A) Keep
   the branch apart; the SLICE-002 work starts from it, closes the three
   gaps and brings the reader into the main code with the first planner
   work (recommended: the reader joins the main code only once its known
   gaps are closed; and the rule "existing tests never change" does not
   lock in a reader we already know needs fixing). (B) Merge the branch
   into the main code now, together with pull request 13 (one move of the
   main code before the packet); the SLICE-002 packet then has to allow
   changes to the reader and its tests explicitly.
7. **The checks on the internet test server** (product owner; when you
   approve this map). Three SLICE-002 checks run on the internet test
   server: the search of its logs for private plan links, the log tests
   with real planner pages, and the "site stays quick" test with real
   planner pages. That server still runs the older code without the blog
   and academy pages. The new code includes them, and you decided for the
   blog and academy work (I-001 Q-080 a) that those pages go on an
   internet server only together with its 7-day log deletion (I-001's
   SLICE-002), which is not built yet. (A) SLICE-002's work on the test
   copies on the team's own machines goes ahead now; the three server
   checks wait until I-001's log deletion is on that server, and SLICE-002
   is finished only when they pass (recommended: no promise is bent, and
   the checks stay in the slice that builds what they check; this map is
   written this way). (B) SLICE-002 finishes on those local checks; the
   three server checks move to SLICE-005's server sitting, which needs the
   server anyway (one sitting less for you, but the map changes again and
   SLICE-003 and SLICE-004 would be built before the server checks).
- **Q-095 (answered, architect):** record I-001's 420-pixel landing rule
  and its `_styles.html` change as a note for the slice that adds the
  planner link and tab ("Yes, note for stage 2"); ADR-015 v005 now carries
  both.

New in this version:

8. **When a word list changes during a harm pause** (risk owner; before the
   SLICE-006 packet; non-blocking). On 2 December you chose, for this case,
   to have every kept-back plan made again (Q-085 A). The design you
   approved today works a little differently: a kept-back plan whose rule
   tables did not change is checked again against the new word list, with
   no new AI request; if it passes it is shown, and only if it fails is it
   removed and made again. Nothing that fails the check is ever shown. (A)
   Keep today's design (recommended: it follows the rule as written, saves
   AI cost and still never shows a failed plan; SLICE-006 is built this way
   in this map). (B) Go back to "every kept-back plan is made again", which
   would reopen the design before SLICE-006.

## Readiness
v006: `pex.sh trace I-002 --stage delivery` passes on the drafts (165
nodes, 68 requirements, all verified and sliced); the lead runs
`verify-handoff.sh --delivery` before freezing. Gate 5 needs komy's
confirmation as delivery representative and as product owner (the order is
unchanged; the FR-001 and FR-009 change sits in SLICE-002). The refreshed
Gate 6 packet names TASK-015 (build) and TASK-016 (deploy and check on the
hosted copy) as the tasks still to run, on Base-sha 593bcaf, and copies
this map's delivery baseline once it is approved.

v005 text, kept as written: Ready to freeze for delivery review once `verify-handoff.sh --delivery`
passes. Gate 5 also needs komy's confirmation as delivery representative
(`delivery_feasibility=required`) and as product owner (the order, unchanged
from Q-084 A). The refreshed Gate 6 packet for SLICE-002 is not drafted
yet. It is cut on the main code at that time (now 6e967f8), as one packet
naming only the tasks still to run (TASK-009 under ADR-015 v005 and VER-211,
and TASK-010, each with at most 7 criteria), after the clone's tree is clean
(see "Repository drift"). It names komy's allowance (E-3, Q-107 (a)) in its
Prohibited-paths and stop conditions and does not repeat readiness-006
F-017 and F-018. Sensitive work is enabled (header), so once komy approves
the packet it can be authorized.
