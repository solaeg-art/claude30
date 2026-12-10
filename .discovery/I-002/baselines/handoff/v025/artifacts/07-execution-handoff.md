# Execution handoff packet

> Author: delivery slicer. Covers the Now slice only: SLICE-002 of delivery
> v004 (a farmer on a test copy fills the planner form, reads the notice,
> gets a checked preliminary plan, comes back by private link; plans delete
> themselves 30 days after the last visit; komy sees counts only). This is a
> contract, not implementation micromanagement: it fixes outcomes,
> constraints, interfaces and accepted decisions, and never prescribes source
> files, classes, algorithms or estimates unless an approved ADR makes them
> contractual. The execution planner owns file scope and estimates. Each task
> has 1 to 7 acceptance criteria.
>
> This draft replaces the SLICE-001 packet content. Handoff v006
> (sha256:9a9b6ad78b1ebe5715e7a7d4ac0f7ddd4e37a0b8f6a0bac4f29078c0f3fbb002),
> invalidated with delivery v002 when SLICE-001 was recorded done, stays in
> `baselines/handoff/v006` as the record of SLICE-001 and its tasks
> TASK-001 to TASK-003 (building-team records T-012, T-013, T-014). Task ids
> here continue from TASK-004 so no id is reused.
>
> Candidate v010 (2026-12-07), refreshed from handoff v009
> (sha256:91b9d16c42c7915baa61de6d9efdc55dec03f308321e29b0b3a5ce38fbd6b45d),
> which execution rejected when TASK-009 stopped under S4 (MANIFEST.md
> "Execution handoff receipts" 2026-12-07T17:52:09Z, route design-rework) and
> which komy's Gate 4 reopen invalidated. Changes from v009, and only these,
> each required by design v005 (ADR-015 reworked) or delivery v004: the
> baselines; Prohibited-paths (1) with ADR-015 v005's file list, now naming
> templates/web/_styles.html with its one limited block and the
> templates/web/landing.html `max-width:420px` block, under komy's allowance
> (E-3, Q-107 (a)); S4 reworded to the new limits; TASK-009 (In-scope,
> Out-of-scope, Fixed-decisions, Delegated-choices, Constraints, Rollback,
> Documentation, AC1, AC2 and a new AC7 with VER-211, including the
> switch-off original base recording and the second browser engine); TASK-010
> AC2 with design v005's VER-201 cases; the progress records and the task
> order.
>
> Packet-only drift refresh after `pex.sh transition readiness-review`
> refused frozen v011 with DRIFT (execution repository HEAD 6e967f8, not
> 7d076b3): Base-sha is now 6e967f86f0458f6dadc75de0732b950e04ae7555 (main).
> Every path changed between 7d076b3 and 6e967f8 comes from this packet's
> own merged tasks, pull requests 15 to 19 (see "Repository and base"); none
> touches an approved outcome, constraint or interface, and templates/web/
> did not change, so the refresh is packet-only. **Terms:** "Base-sha" was
> 6e967f8 then, 3d1aca6 from the 2026-12-08 refresh below, 1edc74c from
> the first 2026-12-09 refresh below, b7fd1c8 from the last 2026-12-09
> refresh below, 246c188 from the first 2026-12-10 refresh below, and is
> 8c5f960 since the second 2026-12-10 refresh below;
> "original base" is 7d076b3f88de15704e8e3352cf4dde0948ad658b, the
> base of handoffs v008 and v009. Every check that depends on the platform's
> and I-001's state before this slice (I-001's lines and look, the 462 test
> ids, the byte-identical section-bar line, VER-211's switch-off recording)
> is stated against the original base by name, so no criterion changes
> meaning. Prohibited-paths, S3 and S7 are restated for the new base.
>
> Readiness rework after readiness-010 (NOT READY on v012): F-024 is
> answered with the lead's measurement under "Accepted non-blocking
> uncertainties" (limits unchanged); F-025 by the new subsection "Finished
> tasks at the final head" under "Change control". Nothing else changes.
>
> Refresh after design v006 (2026-12-07; handoff v013, READY WITH ACCEPTED
> RISKS in readiness-011, was invalidated by komy's Gate 4 reopen of
> 2026-12-07T22:57:12Z, receipt user-turn:2026-12-07/Fix it first). T-020
> pass 2 measured the front page 472 pixels wide at 421 to 471 pixel windows
> with the switch on, above the old 420-pixel bound. Changes from v013, and
> only these: the design baseline; the narrow-phone block's bound
> `max-width:479.98px` instead of `max-width:420px` wherever it means that
> block (I-001's own `max-width:420px` rule stays byte-identical);
> TASK-009 AC2 and AC7 widths as in design v006 VER-211; TASK-009's resume
> point 1b63e92; readiness-011 F-026 added to "Finished tasks at the final
> head". Base-sha stays 6e967f8 (main unchanged). Where earlier paragraphs
> of this header or the history name "v005" for ADR-015 or VER-211, design
> v006 now governs. Delivery-baseline is the map refreshed to cite design
> v006.
>
> Readiness rework of handoff v014 (2026-12-08; v014
> sha256:21f63d0b46b2c9b92b6806ad1c208c056ba7ee24d4d4728af0a089fc80674233,
> invalidated for this rework). Packet-only drift refresh: Base-sha is now
> 3d1aca69e4bb0599939902be429436914f1d70e7 (main), recorded by `pex.sh repo`.
> Main moved from 6e967f8 by four merges only: pull request 20 (this
> packet's TASK-009, done) and pull requests 21 to 23 (I-001's SLICE-002
> log limits, the precondition TASK-010 was waiting for). None touches an
> approved outcome, constraint or interface of this initiative (see
> "Repository and base", "Drift assessment 6e967f8 to 3d1aca6"). Changes
> from v014, and only these: Base-sha and the repository facts; TASK-009
> marked done; a new task, TASK-011, that removes the planner's
> model-versus-migration mismatch found on the hosted copy without dropping
> any table, run before TASK-010; TASK-010 updated with the hosted copy's
> facts from I-001 TASK-012 (commit ead8dee, switch off, planner database
> already created empty on 2026-12-08), the new deploy route (update.sh now
> runs I-001's host step) and its new ordering (as soon as its
> preconditions hold, no wait for I-001's day-8 check, as relayed by the
> lead from komy's turn of 2026-12-08; komy confirms it when he approves
> this packet), and its end state: the switch stays on after the sitting
> through I-001's new 8-day test (komy's answer of 2026-12-08, relayed),
> subject to a risk-owner decision komy takes with this packet's approval
> ("Widened exposure"); Prohibited-paths, S3, S7 and "Existing tests" restated for
> the new base; "Task order". Baselines, fixed decisions, TASK-004 to
> TASK-009's criteria and every limit are unchanged.
>
> Readiness rework of handoff v015 (2026-12-09; v015
> sha256:4252cf198ec878c12feaae246ed0d243854f6438137d7451ea5ae140bbabe3f3,
> approved by komy on 2026-12-08T21:07:13Z after readiness-013, then
> rejected by execution under S7 on 2026-12-09T01:33:58Z). Packet-only
> drift refresh: Base-sha is now 1edc74c2abb34be9d22b55c2ecaf6cc3997e04ff
> (main), the merge of pull request 24, which is this packet's own
> TASK-011 (building record .agent-pipeline/tasks/T-026.md, done). See
> "Drift assessment 3d1aca6 to 1edc74c". Changes from v015, and only these:
> Base-sha, Clean-tree-policy, the opening of Prohibited-paths, S3, S7,
> "Existing tests", "Finished tasks at the final head" and "Task order"
> restated for the new base; the repository facts and the new drift
> assessment; TASK-011 marked done, with readiness-013 F-029's resolution;
> the "Widened exposure" decision filled in with komy's recorded decision
> from the v015 approval (readiness-013 F-032), with the three exposure
> facts komy accepted (F-031) and the switch-off as a checked step of
> I-001's new day-8 check (F-030); TASK-010's text fields that depended on
> the empty decision now name one end state (switch left on), and its
> deploy facts are brought up to date (TASK-011 added no migration).
> TASK-010's criteria AC1 to AC6 are word for word as in v015: AC6's
> two-branch wording stands and now has one reading, the "accepted"
> branch. Baselines, fixed decisions, TASK-004 to TASK-011's criteria and
> every limit are unchanged.
>
> Readiness rework of handoff v016 (2026-12-09; v016
> sha256:8e5e19950e2bae1f86287feac1ff695a0b69188862f6678f94a98bbf4b449718,
> approved by komy on 2026-12-09T01:44:42Z after readiness-014, then
> rejected by execution on 2026-12-09T10:40:10Z). TASK-010's guided sitting
> on the hosted copy (building record .agent-pipeline/tasks/T-027.md, relay
> record /home/user/claude30/evidence/I002-TASK-010/sitting.md) passed its
> steps 1 to 12 and failed at step 13: every planner request answered 500
> and no plan was saved, because the web role has no rights on the plan
> table in the planner database (see "Planner database rights defect").
> komy chose "Switch off, fix it properly (Recommended)"; the planner was
> switched off again at about 10:39 UTC. Base-sha stays
> 1edc74c2abb34be9d22b55c2ecaf6cc3997e04ff (main has not moved). Changes
> from v016, and only these: a new task, **TASK-012**, that gives the app
> roles the rights they need on the planner database's tables, run before
> TASK-010 resumes; TASK-010's text fields updated with what the paused
> sitting showed and its new resume point (its deploy step, after
> TASK-012's merge and a packet-only Base-sha refresh); the new subsection
> "Planner database rights defect"; the opening of Prohibited-paths,
> Clean-tree-policy, S3, S7, "Existing tests", "Finished tasks at the
> final head" and "Task order" restated so they also cover TASK-012; one
> sentence under "Named exposure" recording the planner's public window.
> TASK-010's criteria AC1 to AC6, TASK-004 to TASK-011's criteria,
> baselines, fixed decisions and every limit are word for word as in v016.
>
> Packet-only drift refresh of handoff v018 (2026-12-09; v018
> sha256:34ba3c0d95316a6a1c661d6693c805dce327c61ae1719399af503e27ea2c05cb,
> approved by komy on 2026-12-09T14:52:00Z after readiness-015, then
> rejected by execution under S7 on 2026-12-09T15:32:12Z). Base-sha is now
> b7fd1c8b9ddc13ce05a63b856a4233b3af5439ae (main), the merge of pull
> request 25, which is this packet's own TASK-012 (building record
> .agent-pipeline/tasks/T-028.md, done). See "Drift assessment 1edc74c to
> b7fd1c8". Changes from v018, and only these: Base-sha, Clean-tree-policy,
> the opening of Prohibited-paths, S3, S6's note, S7, "Existing tests",
> "Finished tasks at the final head", "Owner's standing rules" and "Task
> order" restated for the new base; the repository facts and the new drift
> assessment; TASK-012 marked done, with how it handled readiness-015
> F-037 and F-038 and its carried review findings; komy's v018 decision
> (readiness-015 F-036) written into "Widened exposure", the switch-off
> paragraph and TASK-010's text fields, quoted from the v018 approval row
> (the planner stays on with no end date; the switch-off at I-001's day-8
> check is removed); TASK-010's deploy facts (its migrate step now applies
> TASK-012's migration 0005; a schema line added to the read-only rights
> check). TASK-010's criteria AC1 to AC6 are word for word as in v018: AC6's
> "widened exposure accepted" branch still has the one reading. Baselines,
> fixed decisions, TASK-004 to TASK-012's criteria and every limit are
> unchanged.
>
> Readiness rework of handoff v019 (2026-12-09; v019
> sha256:7f1936adf76dcf2a9832bbe589104685c66a17eb9f0b26fbd946844f318269ea,
> approved by komy on 2026-12-09T15:40:45Z and exported as 8efa250, then
> rejected by execution on 2026-12-09T23:33:15Z, route readiness-rework).
> TASK-010's resumed sitting (record T-027, relay record
> /home/user/claude30/evidence/I002-TASK-010/sitting.md, "Resume") passed
> its steps 6 to 18 on b7fd1c8 and stopped at step 19, the AC2 log
> inventory search: /var/log/syslog held one line, written at
> 2026-12-09T10:23:37Z by the database container during the paused step 13
> run, with the seven submitted made-up planner answers in a failing
> INSERT statement (see "Database error log defect"). komy chose "Fix it,
> planner stays on (Recommended)". Base-sha stays
> b7fd1c8b9ddc13ce05a63b856a4233b3af5439ae (main has not moved). komy
> then answered two questions on 2026-12-09: the fix route, "Database
> setting for all (Recommended)" (the database server's start-up settings
> in a deploy file, for the planner and the platform databases alike, with
> a few seconds' database restart during the deploy), and visitors' plans,
> "Keep the rule (Recommended)" (TASK-010 AC6 and S6 stay as written).
> **Source of komy's three 2026-12-09 decisions** (readiness-017 F-048):
> each was given in a direct user turn in the lead's session on
> 2026-12-09 and is relayed by the lead; the written copy of the exact
> words is the relay record
> /home/user/claude30/evidence/I002-TASK-010/sitting.md ("Fix it" on its
> line 43; "Database setting for all" and "Keep the rule" on its line
> 44). MANIFEST.md's rejection row of 2026-12-09T23:33:15Z only
> paraphrases the first, and none of the three has its own receipt; komy's
> approval of the next handoff version carries its own receipt, which is
> expected to quote the two later decisions as the v015 and v018 approvals
> did. Wherever this packet says "relayed by the lead" for these three, it
> means this source.
>
> Second readiness rework (readiness-017 on v020, NOT READY, F-041 to
> F-048), changes within the same scope: TASK-013's local criteria now
> require a working Docker daemon on the build machine, `SKIP_HOST=1` for
> any local update.sh run and a stop if Docker or an image pull is not
> available (F-041; the lead's Docker fact of 2026-12-09T23:54Z); the
> Outcome and AC3 agree on what the settings remove, a value in an error's
> own message goes to komy as data-owner at the merge approval, and AC3
> forces a platform-database class too (F-042); TASK-010's rerun window
> starts after AC7 shows the new settings in effect, with lines before it
> counted and reported, not a stop (F-043); the known line is identified by
> its recorded D19 facts (F-044); TASK-013 AC4 aims at value, STATEMENT and
> DETAIL lines, not routine lines (F-045); the compose allowance is limited
> to logging settings that keep values out (F-046); a hand-off note on
> I-001's new day 0 (F-047); the decision sources above (F-048).
>
> Rework of handoff v021 (2026-12-10, readiness-018 F-049, one narrow
> change): the app image does not build on the build machine because build
> containers cannot reach the session's proxy or trust its CA. komy's
> decision (direct user turn, 2026-12-10, relayed by the lead): "Allow a
> local tweak (Recommended)", the option being to let the builders add the
> session's certificate to their own practice build only, never saved to
> the website, written up in the evidence. Applied only as the local build
> allowance in TASK-013's Constraints (local environment), with its stop
> rule: TASK-013 stops only if the build fails even with that allowance.
> Base-sha stays b7fd1c8; nothing else changes.
>
> Changes from v019, and only
> these: a new task, **TASK-013**, that sets the db service's start-up
> settings so the database server writes no failing statement's text and
> no detail line, on both databases, run before TASK-010 resumes;
> TASK-010's text fields updated with what the resumed sitting showed,
> komy's two decisions and its new resume point (its deploy step, after
> TASK-013's merge and a packet-only Base-sha refresh, with the db service
> recreated, then the planner migrate step, a check that TASK-013's
> settings are in effect on the copy for both databases, and a rerun of
> step 19 with a new window; steps 12 to 18 are not repeated and the
> planner stays on throughout); TASK-010 AC2's tolerance names the one
> known line, and a new TASK-010 AC7 checks the settings on the copy; the
> new subsection "Database error log defect"; the opening of
> Prohibited-paths (with one limited allowance for TASK-013: the db
> service's start-up settings in deploy/server/compose.yaml) and S5's
> matching exception; Clean-tree-policy, S3, S7, "Existing tests",
> "Finished tasks at the final head" and "Task order" restated so they
> also cover TASK-013; one sentence under "Named exposure". TASK-010's AC1
> and AC3 to AC6, TASK-004 to TASK-012's criteria, baselines, fixed
> decisions and every other limit are word for word as in v019.
>
> Readiness rework of handoff v022 (2026-12-10; v022
> sha256:0f2ddb56535813e15dd79345eb5a5025a18377b553ec5acd00ff02a1d5e62a00,
> approved by komy on 2026-12-10T00:21:07Z after readiness-019 and
> exported as 691c114, then rejected by execution on 2026-12-10T01:12:30Z,
> route readiness-rework). TASK-013 is done and merged on main as
> 246c1887560a5656281835a14601549517626b4c (kenya-poultry pull request 26,
> building record .agent-pipeline/tasks/T-029.md, evidence
> docs/evidence/TASK-013-evidence.md). Its evidence section 9 listed the
> remaining exposure: an invalid-input error's own message quotes the bad
> value (planner database: no path found; platform database: none found,
> but not shown for every view). komy's decisions at the merge approval
> (direct user turns, 2026-12-10, relayed by the lead; written copy: the
> relay record /home/user/claude30/evidence/I002-TASK-010/sitting.md, its
> line 46; MANIFEST.md rejection row 2026-12-10T01:12:30Z), as
> data-owner on the remaining exposure: "Not acceptable"; on the merge:
> "Yes, merge (Recommended)"; asked to reconcile the two: "Merge, then
> close gap (Recommended)", the option being to merge this fix now and
> then, in a small follow-up before the sitting finishes, add the setting
> that stops the database writing error lines entirely, knowing database
> error lines are then lost for diagnosis while the website's own logs
> stay, with a plan update and komy's approvals again. This settles
> TASK-013 AC3's refusal path (readiness-019 F-059) by komy's own choice
> instead of an S9 stop. Packet-only drift refresh: Base-sha is now
> 246c188 (see "Drift assessment b7fd1c8 to 246c188"). Changes from v022,
> and only these: Base-sha, Clean-tree-policy, the opening of
> Prohibited-paths (TASK-013's record and one limited allowance for
> TASK-014), S3, S5's exception, S7, "Existing tests", "Finished tasks at
> the final head" and "Task order" restated for the new base and for
> TASK-014; the repository facts and the new drift assessment; TASK-013
> marked done, with one sentence added to its Outcome saying what TASK-014
> supersedes; a new task, **TASK-014**, run before TASK-010 resumes, that
> also stops the database server writing ERROR-level messages; TASK-010's
> text fields (resume after TASK-014's merge and the refresh it needs; the
> worker's `one_run_per_slot` lines) and AC7 (all three settings on both
> databases); a paragraph under "Database error log defect" and a bullet
> under "Accepted non-blocking uncertainties". TASK-004 to TASK-013's
> criteria, TASK-010's AC1 to AC6, baselines, fixed decisions and every
> other limit are word for word as in v022.
>
> Readiness rework of v023 (readiness-020, NOT READY, F-060 to F-065;
> 2026-12-10). komy's decisions (direct user turns on 2026-12-10, relayed
> by the lead; written copy: the relay record's line 47): on F-060,
> "Gentler: keep notes (Recommended)" (no error or warning lines, so the
> gap is closed, but the routine start-up, save and recovery notes are
> kept for fixing problems), so TASK-014's value is fixed at
> `log_min_messages = log` in every field (Outcome, Delegated-choices,
> Observability, AC1 to AC5, the compose allowance, the test pins,
> "Database error log defect", TASK-010); on F-061, "Accept it
> (Recommended)" (the rare case where a PANIC during a planner save writes
> the save command with its answers into the log is accepted as a known
> risk; the basis first offered was corrected at the v024 approval, see
> "Database error log defect"), filed under the existing RISK-201's
> statement, with the false claim
> and AC3's stated expectation removed. Also: the test pin names the db
> `command` line and allows the comment, docstring and test-comment
> rewording (F-062); each AC2 run at the final head forces a FATAL line in
> the same capture (F-063); stale wording fixed, and a clause on the db
> log's content added to the I-001 hand-off note (F-064); the gap count
> splits out lines naming `planner_plan` (F-065). Base-sha stays 246c188.
>
> Packet-only drift refresh of handoff v024 (2026-12-10; v024
> sha256:7a0e777fe41f58d3f3265444b96f60b3ac7d0195991ea47951fdbf1330e9b917,
> approved by komy on 2026-12-10T01:43:39Z after readiness-021, receipt
> user-turn:2026-12-10-approve-i002-v024, exported as 9fb814e, then
> rejected by execution on 2026-12-10T04:12:17Z for drift). Base-sha is
> now 8c5f96020960c0ad9e9f309ce403512e22b3e5a1 (main), the merge of
> kenya-poultry pull request 27, which is this packet's own TASK-014
> (building record .agent-pipeline/tasks/T-030.md, evidence
> docs/evidence/TASK-014-evidence.md; komy approved the merge, "Yes, merge
> (Recommended)", relay record line 49). See "Drift assessment 246c188 to
> 8c5f960". Changes from v024, and only these: Base-sha, Clean-tree-policy,
> the opening of Prohibited-paths (TASK-014's allowance kept as its
> record), S3, S5's exception, S7, "Existing tests", "Finished tasks at
> the final head" and "Task order" restated for the new base; the
> repository facts and the new drift assessment; TASK-014 marked done;
> TASK-010's text fields that named the refresh after TASK-014's merge;
> readiness-021 F-067 (relay record lines cited by number: 43, 44, 46, 47,
> 48, 49, not "last line") and F-068 (gap-count figure (ii) no longer said
> never to carry a visitor's answer: a planner failure's DETAIL line falls
> there, its STATEMENT line in (i)); readiness-021 F-066: komy's corrected
> PANIC acceptance at the v024 approval ("Yes, accept (Recommended)",
> relay record line 48, MANIFEST.md "Approvals" row handoff/v024) recorded
> wherever the packet said the line "could be deleted", and listed under
> "Approvals and residual-risk acceptance". TASK-010's criteria AC1 to
> AC7, TASK-004 to TASK-014's criteria, baselines, fixed decisions and
> every limit are word for word as in v024.
>
> **Progress, not to be redone.** TASK-004 to TASK-009 and TASK-011 to
> TASK-014 are done and merged on main (pull requests 15 to 20 and 24 to
> 27; building-team records T-015 to T-020, T-026 and T-028 to T-030,
> status done; TASK-009 merged as 5c2df1c, its criteria AC1 to AC7 passed
> on 17c5a6e, evidence docs/evidence/TASK-009-evidence.md; TASK-011 merged
> as 1edc74c, evidence docs/evidence/TASK-011-evidence.md; TASK-012 merged
> as b7fd1c8, evidence docs/evidence/TASK-012-evidence.md; TASK-013 merged
> as 246c188, evidence docs/evidence/TASK-013-evidence.md; TASK-014 merged
> as 8c5f960, evidence docs/evidence/TASK-014-evidence.md). They are kept
> below only as the record their merges trace to; they are not to be
> planned, rebuilt or re-run. Only **TASK-010** (paused at its sitting's
> step 19, record T-027) is to be planned and run, resuming from its
> deploy step with all three database settings (readiness-006 F-018).
>
> Sensitive profile: komy set `sensitive_workflows=enabled` in
> `.discovery/pex.config` (commit 2aa7731), recorded in the MANIFEST.md
> transition row of 2026-12-04T18:36:23Z (readiness-006 F-017), and
> accepted the risk of doing so without the toolkit's live acceptance run
> (Q-097; RISK-214 in prose under "Approvals and residual-risk acceptance").
> So this packet can be authorized once komy approves it. MANIFEST.md
> "Profile-rationale" still shows the 2026-11-27 wording (fail-closed); the
> lead says so to komy when he is asked to approve.

## Packet
Initiative: I-002
Requirements-baseline: v012 sha256:e4247b602d1fe8c577638dadef2d96931ffaf100fb3d6664a5b322f2f6305ef9
Design-baseline: v006 sha256:38e621b1cc30e25e9eec57a07c62cee48d51f37abd6c66b0a84f2382f1713242
Delivery-baseline: v005 sha256:8dc097321a0b8a56f0cbcf645691e700dc34e938c6a57d6ad0363c8fb5deb9e0
Slice: SLICE-002
Repository: /home/user/nakuru-poultry-platform
Target-branch: main
Base-sha: 8c5f96020960c0ad9e9f309ce403512e22b3e5a1
Clean-tree-policy: Execution starts from a clean working tree checked out at Base-sha, which is main both in the clone (local main checked out, HEAD) and on the remote (origin refs/heads/main, read with git ls-remote). TASK-010, the only task still to run, if it changes any repository file at all (for example its evidence), cuts a new branch from Base-sha and merges back to main through a pull request with the existing CI passing. Pull requests 15 to 27 (TASK-004 to TASK-009, I-001's SLICE-002, TASK-011, TASK-012, TASK-013 and TASK-014) are already in Base-sha's history. The merge of TASK-010's own pull request, if it has one, is expected and is not drift; any other merge to main after Base-sha is drift (S7). For the toolkit's drift check, the clone at Repository must have HEAD at Base-sha when the packet enters readiness review and when it is exported (see "Repository and base").
Prohibited-paths: For TASK-010, the task still to run, measured against Base-sha 8c5f960 (the files that stay byte-identical include, named so there is no doubt, every file under apps/core/migrations/, deploy/ with deploy/server/initdb/01-roles.sh, setup.sh, update.sh and compose.yaml as TASK-014 merged it, config/settings/ (base.py included), .github/workflows/ and every existing test that is not I-002's own, tests/test_planner_db_error_log.py as merged included in what TASK-010 does not change; the allowance TASK-014, done, was held to, measured against 246c188, stays as its record: by komy's decisions of 2026-12-09 ("Database setting for all (Recommended)") and 2026-12-10 ("Merge, then close gap (Recommended)"), S5's exception, as CON-001's "later packet explicitly allows" clause requires: in deploy/server/compose.yaml, the db service's `command` line, as TASK-013 merged it, may change only by adding the start-up setting `log_min_messages=log` (komy's decision of 2026-12-10, "Gentler: keep notes (Recommended)") beside TASK-013's two settings, which stay at their merged values, and the comment block above that line may be reworded to say so; no other setting, non-logging or logging, is added (`log_statement` stays at its default `none`), and every other line of the file stays byte-identical to 246c188 (the image line, the db environment, volumes, health check, I-001's four logging lines, every other service with the web command line, the volumes section); and in tests/test_planner_db_error_log.py (TASK-013's test, I-002's own), only the pins of the exact settings, and the words that describe them, may change (readiness-020 F-062): the set of chosen settings gains `log_min_messages` at `log`; the whole-file assertion that `log_min_messages` is absent from the compose file is replaced by one that it appears exactly once on the db `command` line, at `log`, and nowhere else in the file except the db service's comment block; the test that names "only the two logging settings" may be renamed, and its comment and the module docstring reworded, to match; every other assertion of that file (no other `-c` setting, no setting given twice, no ALTER SYSTEM, the file's other pins) stays as merged, and the change is listed with its reason in the task evidence. The allowance TASK-013 was held to, measured against b7fd1c8, stays as its record: by komy's decision of 2026-12-09 ("Database setting for all (Recommended)"; S5's exception) and as CON-001's "later packet explicitly allows" clause requires: in deploy/server/compose.yaml, the db service's definition may gain PostgreSQL start-up settings for logging only (readiness-017 F-046): `log_min_error_statement` and `log_error_verbosity`, and another `log_*` parameter only if it is strictly needed to keep submitted values out of the server's log and reduces what the server writes, each with its reason in the task evidence; no non-logging server parameter (connections, memory, SSL, preloaded libraries or any other) and no logging parameter that adds output (S5; S9 if a criterion seems to need one), provided the image line `image: postgres:16`, the db service's environment, volumes, health check and I-001's logging lines, every other service (the web command line included), the volumes section and every other line of the file stay byte-identical, the data volume is kept, and the diff is recorded in the task evidence; TASK-011, done, was held to the same rule measured against 3d1aca6, and its merge changed only apps/planner/apps.py, apps/planner/models.py and two new files, docs/evidence/TASK-011-evidence.md and tests/test_planner_migration_check.py; TASK-012, done, was held to it measured against 1edc74c, and its merge added only three new files, apps/planner/migrations/0005_planner_database_rights.py, tests/test_planner_rights.py and docs/evidence/TASK-012-evidence.md; TASK-013, done, was held to it measured against b7fd1c8 with its allowance above, and its merge changed only deploy/server/compose.yaml (one comment block and one `command` line added to the db service) and added two new files, tests/test_planner_db_error_log.py and docs/evidence/TASK-013-evidence.md; TASK-014, done, was held to its allowance above measured against 246c188, and its merge changed only deploy/server/compose.yaml (the db service's comment block reworded and `"-c", "log_min_messages=log"` added to its `command` line), tests/test_planner_db_error_log.py (the exact-settings pins, one test's name and comment, the module docstring) and added one new file, docs/evidence/TASK-014-evidence.md; all of these new files are now I-002's own files like the others named here): `git diff --name-status 8c5f960 <final head>` may show changed paths only among I-002's own files listed at the end of this field and new files (apps/planner/** except its merged migrations 0001 to 0005, which stay byte-identical; templates/planner/**; tests/test_planner_*.py and the other I-002 test and fixture files named there, changed only without weakening what they check, each change listed with its reason in the task evidence) and new files; every other file that exists at Base-sha stays byte-identical, including every file I-001's pull requests 21 to 23 added or changed (apps/content/logage.py, deploy/ with deploy/server/host/, tests/test_log_age_job.py, tests/test_log_cleanup.py, tests/test_log_limits_deploy.py, docs/runbooks/, docs/evidence/I001-TASK-011-evidence.md) and the three shared templates as TASK-009 merged them. The allowances below, written for TASK-004 to TASK-009 and measured against the original base, stay as the record of those tasks; I-001's changes merged by pull requests 21 to 23 (apps/core/jobs.py's log_age line, the comment in config/settings/base.py, deploy/server/compose.yaml, setup.sh, update.sh, docs/runbooks/) are not this packet's changes and do not count against them. Record for TASK-004 to TASK-009: changing, renaming or deleting any file that exists at the original base 7d076b3 (the platform's and I-001's files), except exactly these, every limit measured against the original base, so that the changes pull requests 15 to 19 already made to these files count toward the same limits: (1) under ADR-015 (design v006), adding I-002's own lines, and changing none of I-001's, in templates/web/landing.html (one planner marker line directly before the `<header class="lp-top">` line; the "Farm planner" link's own display rule as added lines; one `@media (max-width:479.98px)` block of added lines, as below; and, as komy's architect reading of ADR-015 for this one shared line in Q-104, the "Farm planner" link itself inserted on line 136, the section bar `<nav aria-label="Sections">...</nav>`, immediately before its closing `</nav>`, with no line break added, so that deleting the inserted text gives back original base's line 136 byte for byte, I-001's Learn link included; no other existing line of the file changes), templates/web/_nav.html (one planner marker line as a new first line, before `{% load ui %}`, and one planner tab per role's menu), templates/web/_styles.html (one `@media (min-width:1152px)` block of added lines only, as below), apps/core/jobs.py (the planner's hourly job entry only), config/settings/base.py (the planner app, the planner database alias with defaults needing no new value in the build, and the planner router ahead of the audit router, nothing else) and config/urls.py (the /planner/ and /komy/planner/ routes); (2) under Q-102 B, apps/numreader/reader.py and apps/numreader/__init__.py (any change that keeps the one public function and the standard-library-only rule), and in tests/test_numreader_score.py only the test test_nothing_outside_the_package_imports_the_reader, which may be narrowed so that the planner module, and nothing else outside apps/numreader, may import the reader; (3) requirements.txt, by exactly one added line pinning Anthropic's Python library to one exact version (design v002 "Stack selection"); that line is already at Base-sha (TASK-007), so requirements.txt does not change after Base-sha. Limits of the shared-style allowance in (1), from ADR-015 (design v006) and named here as CON-001's "unless a later packet explicitly allows a change" requires, under komy's allowance of a small shared-style change (E-3; MANIFEST.md "Invalidations" 2026-12-07T17:52:17Z, receipt user-turn:2026-12-07/Yes, reopen the design (Recommended)) and Q-107 (a) (receipt user-turn:2026-12-07/Slightly smaller text (Recommended)): the planner marker renders, only while the switch is on, one empty element with a class only the planner's own partials carry, with the `hidden` attribute and an inline `style="display:none"`, and with the switch off renders only its line break; both blocks select only through that marker with the general sibling combinator `~` and plain class and element selectors (no `:has()`, `:is()`, `:where()` or other functional pseudo-class, no other relational selector); (a) templates/web/_styles.html: added lines only, immediately before the file's closing `</style>`, zero removed or changed lines, exactly one `@media (min-width:1152px)` block and at most one comment line, every selector of the form `.tabs .<marker> ~ a`, setting only on the tab links `padding-left` and `padding-right` (each not below .4rem), the icon-label `gap` (not below .25rem) and `font-size` (not below .8rem), one value set for every role; vertical padding, icons, labels, `display`, `white-space`, the `.tabs` container, the brand, the chip, "Sign out", the bottom bar and every other selector stay as at original base; (b) templates/web/landing.html: added lines only, inside the page's own style block after I-001's rules, exactly one `@media (max-width:479.98px)` block (design v006: it covers the 421 to 479 pixel windows measured to overflow and those at 420 and below; nothing at 480 or wider changes; it is I-002's own rule, separate from I-001's `@media (max-width:420px)` spacing rule, which stays byte-identical to the original base) and at most one comment line, every selector beginning with `.<marker> ~ .lp-top`, setting only the brand's `font-size` (`.brand`, not below .8rem), the section bar's `gap` (`nav`, not below .5rem) and the section-bar links' `font-size` (`nav a`, not below .8rem); no `display`, `visibility`, `white-space`, `content`, `width` or other property; nothing hidden or reworded; the bird mark, "Sign in" and I-001's rules (below 860 pixels and at 420 pixels) stay as at original base. Exact values at or above the floors are delegated. Named so there is no doubt, these stay byte-identical to the original base: SLICE-001's record (apps/numreader/sentence_set/en.json and sw.json, tests/test_numreader_set.py, docs/evidence/SPIKE-002-evidence.md); every other file under tests/ that exists at the original base, including tests/test_content_learn_links.py, tests/test_front_page.py, tests/test_content_reader_cookies.py, tests/test_server_deploy_files.py, tests/test_codes_concurrency.py, conftest.py, factories.py, and tests/test_task001_access.py and tests/test_task008_ops.py as merged by pull request 13; every existing line of templates/web/_styles.html; every other template under templates/ (templates/web/base.html included); apps/ops/inventory.py (its exception path is SLICE-007); apps/core/codes.py, apps/core/buildchecks.py, apps/web/urls.py and all other existing application code; every existing migration; config/settings/ files other than base.py (test.py, local.py, staging.py, hosted_staging.py, production.py, demo.py), config/urls_hosted_staging.py, config/urls_demo.py, config/wsgi.py, config/envfile.py; deploy/ (compose.yaml with its gunicorn command, Caddyfile, setup.sh, update.sh, initdb/, inventory.example.json); .github/workflows/; Dockerfile; pyproject.toml; every file under docs/ that exists at the original base. Files this packet's own merged tasks added after the original base (pull requests 15 to 19: apps/planner/** with its migrations, templates/planner/**, apps/numreader/forms_set/en.json and sw.json, tests/test_planner_*.py, tests/test_numreader_forms.py, tests/planner_nfr006_set.json, tests/planner_plan_fixtures.py, tests/settings_task008_local.py, docs/evidence/TASK-004-evidence.md to TASK-008-evidence.md) are I-002's own, not platform or I-001 files, and may be edited as TASK-009 and TASK-010 need, provided every criterion of TASK-004 to TASK-008 still holds at the final head, shown as "Finished tasks at the final head" states; a change to one of those test or fixture files must not weaken what it checks, and each such change is listed with its reason in the task evidence (S3). Merged migrations under apps/planner/ are not edited; new ones are added. New files are allowed. Among them, for TASK-008 AC5 only, one new local-only settings module is allowed: it imports one existing module (for example staging.py) unchanged and adds only DEBUG off, a made-up ADMINS address, the file-based email backend and its directory; it holds no key, no AI key and no real address, no existing file imports it, and the CI, the hosted test copy and production never use it; committing it or keeping it only on the local copy is the planner's choice, and its full text is recorded in the evidence either way. On the hosted test copy (TASK-010 only), the server-side settings file app.env may receive new entries only (the web process's thread and timeout values, the planner switch, and any test-copy-only setting TASK-010 allows); no existing entry is changed or removed, DJANGO_SETTINGS_MODULE included.
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8
Build-test-constraints: Django 5.2 on Python 3.12, PostgreSQL 16 and gunicorn as pinned in requirements.txt at original base; the build is the existing CI workflow (`python -m pytest --create-db`, test settings config.settings.test, throwaway CI roles, synthetic data); every test and build check present at original base passes, and every one of them is unchanged except the one test of tests/test_numreader_score.py named in Prohibited-paths (CON-001, VER-013; see "Existing tests (CON-001)"); new tests go in new files; one new runtime dependency only, Anthropic's Python library pinned exactly, and no other runtime or test dependency; no Anthropic key, no AI key and no outbound connection on any copy, in any test or run (CON-004, RISK-208, VER-205): every copy uses the AI stand-in; no real names, phone numbers, plan texts, answers or personal data anywhere: tests, fixtures, rule tables, word lists, wordings, sentences, evidence, any copy (CON-004 and the data handling policy); no SMS-provider, payment, credit-bureau or messaging-app integration (CON-002); rule tables, word lists and wordings are made up, marked unchecked or unapproved, and live only in this repository; secrets (settings files, tokens in addresses, plan-link tokens, the test-phones password, komy's authenticator link, the deploy key's private half at /root/.ssh/github_deploy) never appear in evidence or model context and are written as [REDACTED:secrets]; made-up plan-link tokens used for log searches are recorded only as a short hash prefix
Handoff-consumption: git-reference

## Repository and base
Base-sha is 8c5f96020960c0ad9e9f309ce403512e22b3e5a1 since the second
2026-12-10 refresh (see "Drift assessment 246c188 to 8c5f960" below).
Before that it was 246c1887560a5656281835a14601549517626b4c from the
first 2026-12-10 refresh (see "Drift assessment b7fd1c8 to 246c188"
below), and before that b7fd1c8b9ddc13ce05a63b856a4233b3af5439ae from the last 2026-12-09
refresh (see "Drift assessment 1edc74c to b7fd1c8" below), and before
that 1edc74c2abb34be9d22b55c2ecaf6cc3997e04ff from the first
2026-12-09 refresh (see "Drift assessment 3d1aca6 to 1edc74c" below), and
before that it was
3d1aca69e4bb0599939902be429436914f1d70e7 from 2026-12-08 (see
"Drift assessment 6e967f8 to 3d1aca6" below). The Base-sha before that
6e967f86f0458f6dadc75de0732b950e04ae7555 was main (merge of pull
request 19), read on 2026-12-07: remote main, the clone's local main and
the clone's HEAD (the coordinator's drift refusal, and `git rev-parse HEAD`
read-only) are this commit. Main CI on Base-sha, read with `gh run list`
and `gh run view --log` (read-only): run 47878427579 on 6e967f8, success,
"895 passed, 3 skipped"; runs on b9dd092, 55268a9, c757f73 and 0b9c090 all
success. The tables below first record the original base as read for
v009, then the refresh.

Read on 2026-12-06 with read-only commands in /home/user/nakuru-poultry-platform
(clone made with --depth 50; origin https://github.com/solaeg-art/kenya-poultry,
the address MANIFEST.md records).

| Ref | Commit | Relation to original base |
| --- | --- | --- |
| Remote main and HEAD (`git ls-remote origin`) | 7d076b3f88de15704e8e3352cf4dde0948ad658b | Equal: no drift on the target branch |
| Clone HEAD (`git symbolic-ref HEAD` is refs/heads/main; `git status --porcelain` empty) | 7d076b3f88de15704e8e3352cf4dde0948ad658b | Equal |
| Clone's local main and origin/main | 7d076b3f88de15704e8e3352cf4dde0948ad658b | Equal |
| Merge of pull request 14 (`t-014-spike002`, head 99b901f) | 7d076b3 | original base itself; first parent 805d476, second parent 99b901f |
| Merge of pull request 13 (`claude/eager-allen-80yv41`, head f1ca066) | 805d47655bfddf2732f286a3449f3f3d7242c356 | First parent of original base; its first parent is 92c84b4 |
| Handoff v006 base (SLICE-001) | 92c84b474287759a276fac1188cbcce53afbb25f | Ancestor of original base |
| `t-013-spike004` (SPIKE-004's never-merged spike build) | ca0a38f69f8d66b1793931d96c695b6d94a0450e | Not in original base's history, by design (Q-089 A) |
| `ccr-647dda21-ltic1h` (runbook text only) | 315ec4d183cbc7462bb1879853dd63a9d5f98ce9 | Not in original base's history; assessed packet-only before; not merged by this work |
| refs/pull/1 to refs/pull/14 heads | as listed by `git ls-remote` | Every one inside original base's history; pull requests 12, 13 and 14 are merged as 92c84b4, 805d476 and 7d076b3 |

Main CI on original base, read with `gh run list` and `gh run view --log`
(read-only): run 47682449343 on 7d076b3, success, "462 passed"; run
47682118716 on 805d476, success, "441 passed". 52 files under tests/ (the
50 of 92c84b4 plus tests/test_numreader_set.py and
tests/test_numreader_score.py).

What changed since the last frozen base (92c84b4), from `git diff
--name-status 92c84b4 7d076b3`, and why each was expected:

| Path | Kind | Source | Bearing |
| --- | --- | --- | --- |
| tests/test_task001_access.py | modified | pull request 13 (Q-100, merged first) | The flock-size checks of test_ac2_helper_scope and test_ac2_supplier_scope now ignore digits inside longer runs of letters and digits (UUIDs, tokens) through a new helper `_shows_number`. An existing test at original base: unchanged by this work |
| tests/test_task008_ops.py | modified | pull request 13 | Imports `_shows_number` for the same check on alert payloads. Existing test, unchanged by this work |
| docs/evidence/SLICE-003-evidence.md | modified | pull request 13 | Records the cause of the intermittent failure (random UUIDs containing "200") and the checks run. Documentation only |
| apps/numreader/__init__.py, apps/numreader/reader.py | added | pull request 14 (Q-102 B) | SPIKE-002's reader. Existing files at original base, which this packet explicitly allows to change (Prohibited-paths (2)) |
| apps/numreader/sentence_set/en.json, sw.json; tests/test_numreader_set.py | added | pull request 14 | SPIKE-002's frozen set f869375 and its shape test: SLICE-001's record, unchanged |
| tests/test_numreader_score.py | added | pull request 14 | Scored tests over the frozen set and two import tests. One import test may be narrowed (Prohibited-paths (2)) |
| docs/evidence/SPIKE-002-evidence.md | added | pull request 14 | SLICE-001's record, unchanged |

Read again on 2026-12-07 for this refresh (read-only, same clone):

| Ref | Commit | Relation to original base |
| --- | --- | --- |
| Remote main and local main (`git ls-remote origin`, `git rev-parse main`) | 6e967f86f0458f6dadc75de0732b950e04ae7555 | Base-sha; descendant of the original base |
| Merges between original base and Base-sha (`git log --merges 7d076b3..main`) | b9dd092 (pull request 15, TASK-004), 55268a9 (16, TASK-005), c757f73 (17, TASK-006), 0b9c090 (18, TASK-007), 6e967f8 (19, TASK-008) | This packet's own merges only, now inside Base-sha's history |
| Remote `t-020-task009` (read again after design v006) | 1b63e921bd6baa97250396f2c40d52fa44fd8851 | Two commits on Base-sha (a2d938d, then 1b63e92): TASK-009's unreviewed work in progress. `git diff --numstat 6e967f8 1b63e92` for existing files: apps/planner/wording.json 12 added, config/urls.py 2 added, templates/web/_nav.html 5 added, templates/web/_styles.html 2 added, templates/web/landing.html 6 added and 1 changed (the line-136 insertion); every other path is added |

Drift assessment, packet-only: `git diff --name-status 7d076b3 6e967f8`,
among files existing at the original base, modifies only apps/core/jobs.py
(the planner_sweep entry), config/settings/base.py, config/urls.py
(Prohibited-paths (1)), apps/numreader/reader.py and
tests/test_numreader_score.py (Prohibited-paths (2)) and requirements.txt
(Prohibited-paths (3)); every other path is added by pull requests 15 to 19
(listed in Prohibited-paths as I-002's own files). templates/web/ is
unchanged between 7d076b3 and 6e967f8, so design v005's reading of the
shared files at 7d076b3 (its E-5), the section-bar line and the original
look hold at Base-sha unchanged. No approved outcome, constraint or
interface is touched. I-001's SLICE-002 is still not on main (as read on
2026-12-07; superseded below).

### Drift assessment 6e967f8 to 3d1aca6 (2026-12-08): packet-only
Read on 2026-12-08 with read-only commands in the same clone: remote main
(`git ls-remote origin`), local main and HEAD are all
3d1aca69e4bb0599939902be429436914f1d70e7; the working tree is clean. Main CI
run 48138584151 on 3d1aca6: success, "968 passed, 5 skipped" (runs
47949457720 on 5c2df1c, 47966986113 on 5f8cca0 and 48104420791 on ead8dee
all success).

| First-parent merge after 6e967f8 | Source | What it changed |
| --- | --- | --- |
| 5c2df1c (pull request 20) | I-002 TASK-009, record T-020 | apps/planner/backoffice.py, templatetags, wording.json; config/urls.py (the /komy/planner/ route, Prohibited-paths (1)); templates/web/_nav.html, _styles.html, landing.html (ADR-015 v005 lines and blocks, checked by TASK-009 AC1, AC2, AC7); templates/planner/ partials; tests/test_planner_counts.py, _styles.py, _switch.py, _threads.py; docs/evidence/TASK-009* |
| 5f8cca0 (pull request 21) | I-001 SLICE-002 TASK-011, record T-021 | host log limits: apps/content/logage.py; apps/core/jobs.py (one added `log_age` line; the planner_sweep entry unchanged); config/settings/base.py (one comment line about log keeping; no planner entry changed); deploy/server/compose.yaml (journald logging for every service, a read-only status-file mount for the worker; the gunicorn web command unchanged); deploy/server/setup.sh; deploy/server/update.sh (runs `deploy/server/host/apply-host.sh settings` before the build and `... cleanup` after it; `SKIP_HOST=1` skips both; migrations still run on the default database only); deploy/server/host/ (new); docs/runbooks/; tests/test_log_*.py (new) |
| ead8dee (pull request 22) | I-001, record T-023 | deploy/server/host/apply-host.sh, nakuru-logs.logrotate, tests/test_log_limits_deploy.py |
| 3d1aca6 (pull request 23) | I-001, record T-024 | tests/test_log_limits_deploy.py (duplicate test name) |

Verdict, packet-only. Pull request 20 is this packet's own task, whose
merge S7 already named as expected. Pull requests 21 to 23 are I-001's
SLICE-002, which Q-101 A and TASK-010's precondition expected before
TASK-010. Against this initiative's approved interfaces and constraints:
the shared lines ADR-015 governs keep I-002's lines (jobs.py keeps the
planner_sweep entry beside I-001's new line, as ADR-015's "whichever merges
second keeps the other's lines" requires; base.py's planner app, alias and
router are unchanged); templates/web/ changed only by TASK-009; the web
command ADR-006 and TASK-009 AC6 rely on is unchanged, so the thread values
still come only from the environment; no requirement, decision or design
element names journald, the host step or the worker mount. What changes is
operational and is carried into TASK-010: the deploy route now also runs
I-001's host step, and the copy's logs now go to the host journal kept at
most 5 days, which is the log deletion Q-101 A waited for. One defect in
this packet's own merged code was found on the hosted copy (the planner
model-versus-migration mismatch); it is I-002's own, fixed inside
Prohibited-paths by TASK-011, and changes no approved design element
(ADR-002 already requires a separate planner database built by additive
migrations). No reopen is needed.

Facts read at 3d1aca6 that TASK-011 and TASK-010 rely on:
- `makemigrations planner --check --dry-run` (read by the lead at ead8dee;
  the planner files are the same at 3d1aca6) would write a migration 0005
  with `DeleteModel Plan` and `AlterField arrangement.id`
  (PositiveSmallIntegerField, default 1, primary key). Cause, from
  apps/planner/models.py: the plan model registers in the planner's own
  model registry (`PLANNER_MODELS = Apps()`, `Meta.apps`), chosen in T-016
  so that the existing tests that list every registered model
  (tests/test_content_reader_trace.py's table snapshot,
  tests/test_content_backoffice.py's `makemigrations content --check`) do
  not see the planner database; Django's default migration check therefore
  believes the plan model was removed. The arrangement record's `id` is
  declared in migration 0001 with `editable=False` and in the model without
  it. **Running makemigrations as it stands, and then migrating, would drop
  the planner's plan table.** The existing CI does not catch it, because
  the only makemigrations check in the suite covers the content app.
- Every deploy (`update.sh`'s `migrate` on the default database) prints
  "Your models in app(s): 'planner' have changes that are not yet reflected
  in a migration". The warning stops nothing.
- apps/planner/routers.py sends only the plan model's migrations to the
  planner database; for every other app the audit router allows migrations
  on the default database only. `migrate --database planner` therefore
  records every app's migrations as applied in the planner database's own
  migration record, but creates only the planner's plan table there.

The first two facts above were removed by TASK-011 (see the next
subsection); the third still holds at 1edc74c.

### Drift assessment 3d1aca6 to 1edc74c (2026-12-09): packet-only
Read on 2026-12-09 with read-only commands in the same clone:

| Ref | Commit | Relation to the previous Base-sha 3d1aca6 |
| --- | --- | --- |
| Remote main (`git ls-remote origin refs/heads/main`), local main, clone HEAD (`git symbolic-ref HEAD` is refs/heads/main; `git status --porcelain` empty) | 1edc74c2abb34be9d22b55c2ecaf6cc3997e04ff | Base-sha; descendant of 3d1aca6 |
| First-parent merges after 3d1aca6 (`git log --first-parent 3d1aca6..1edc74c`) | 1edc74c only (pull request 24, branch t-026-i002-task011) | Parents 3d1aca6 and 4907d5ef5e51df0447bf1826c72b3cf77b0606ac; `git diff 4907d5e 1edc74c` is empty, so the merge's files equal the reviewed branch head |
| CI on the branch head 4907d5e (`gh run list`, `gh run view --log`, read-only) | run 48205059014, push | success, "980 passed, 5 skipped" |
| CI on main at 1edc74c | run 48205860311, push | in progress when read for v016; read again on 2026-12-09 for the b7fd1c8 refresh: completed, success (readiness-014 F-034) |

`git diff --name-status 3d1aca6 1edc74c`:

| Path | Kind | Source | Bearing |
| --- | --- | --- | --- |
| apps/planner/apps.py | modified | TASK-011, record T-026, owner decision (a) | A hook that adds the plan model to the migration state Django builds only while `makemigrations` or `migrate` runs (and when the new guard test asks for it). The plan model stays in the planner's own registry, out of the platform-wide model list, so the existing tests that list every model stay unchanged and pass. The existing `ready()` log install is unchanged and runs first. I-002's own file |
| apps/planner/models.py | modified | TASK-011 | `Arrangement.id` gains `editable=False`, as migration 0001 already declares; the module docstring is reworded; the Plan class is byte-identical. I-002's own file |
| docs/evidence/TASK-011-evidence.md | added | TASK-011 | Evidence: check before and after, upgrade and fresh-build runs, forward-path proof, suite run, "Finished tasks" table |
| tests/test_planner_migration_check.py | added | TASK-011 | New guard test (12 test ids); fails when planner models and migrations disagree |

No file under apps/planner/migrations/ changed and no migration was added
(0001 to 0004 only), so no table, column, index or constraint changed in
either database. deploy/, templates/, config/, every other test file and
I-001's files are unchanged.

Verdict, packet-only. The only merge is this packet's own TASK-011, which
S7 of v015 named as expected. It touches only I-002's own files within
Prohibited-paths and changes no approved outcome, constraint or interface:
ADR-002's separate planner database and additive migrations hold (no
migration added, rows kept), ADR-008's arrangement record is unchanged in
the database, and no platform-wide management command is replaced (T-026
lead note on review finding 9). Facts at 1edc74c, from the TASK-011
evidence (made-up data, local PostgreSQL 16): `makemigrations --check
--dry-run` and `makemigrations planner --check --dry-run` both report no
changes; an upgrade from 3d1aca6 kept 6 made-up plans and the arrangement
row identical and the deploy output held no planner migration warning
(1 such line at 3d1aca6, 0 at the head; both `migrate` runs at the head:
"No migrations to apply"); a fresh planner database holds only the plan
table and Django's migration record; the full suite gave "981 passed, 4
skipped" locally (one environment-dependent I-001 test runs locally and is
skipped in CI, hence CI's 980 and 5). For TASK-010 this means: on the
hosted copy, `migrate --database planner` has nothing to apply (the copy
applied 0001 to 0004 there on 2026-12-08), and the deploy should print no
planner migration warning. (Both held at the paused sitting of 2026-12-09.
After TASK-012, `migrate --database planner` applies what TASK-012 adds;
see "Planner database rights defect", "Drift assessment 1edc74c to
b7fd1c8" and TASK-010.)

### Drift assessment 1edc74c to b7fd1c8 (2026-12-09): packet-only
Read on 2026-12-09 with read-only commands in the same clone:

| Ref | Commit | Relation to the previous Base-sha 1edc74c |
| --- | --- | --- |
| Remote main (`git ls-remote origin refs/heads/main`), local main, clone HEAD (`git symbolic-ref HEAD` is refs/heads/main; `git status --porcelain` empty) | b7fd1c8b9ddc13ce05a63b856a4233b3af5439ae | Base-sha; descendant of 1edc74c |
| First-parent merges after 1edc74c (`git log --first-parent 1edc74c..b7fd1c8`) | b7fd1c8 only (pull request 25, branch t-028-i002-task012) | Parents 1edc74c and 370d79e4120836f101c80e42f96e503fd2b9f241; `git diff 370d79e b7fd1c8` is empty, so the merge's files equal the reviewed and tested branch head |
| CI on the branch head 370d79e (`gh run list`, `gh run view --log`, read-only) | run 48336220286, push | success, "987 passed, 5 skipped" |
| CI on main at b7fd1c8 | run 48337501715, push | in progress when read; the lead confirms it ended in success before freezing |

`git diff --name-status 1edc74c b7fd1c8`:

| Path | Kind | Source | Bearing |
| --- | --- | --- | --- |
| apps/planner/migrations/0005_planner_database_rights.py | added | TASK-012, record T-028 | A planner migration with no model and one `RunSQL` of grant statements only (reverse: the matching revokes). The planner router sends it to the planner database only; on the platform database it is recorded and runs nothing. I-002's own new file |
| tests/test_planner_rights.py | added | TASK-012 | 7 new test ids acting with nakuru_app's rights (`SET ROLE`), not the owner's; 3 of them fail at 1edc74c (evidence section 2) |
| docs/evidence/TASK-012-evidence.md | added | TASK-012 | Evidence: statements, tests, the local deploy-roles run, rights listings, suite run, "Finished tasks" reading |

No existing file changed: apps/planner/migrations/0001 to 0004,
apps/core/migrations/, deploy/ (01-roles.sh, update.sh, setup.sh,
compose, Caddy), .github/workflows/, config/, templates/, every existing
test and I-001's files are byte-identical to 1edc74c.

Statements migration 0005 runs in the planner database (evidence section
1, `sqlmigrate planner 0005 --database planner`): `GRANT SELECT, INSERT,
UPDATE, DELETE ON planner_plan TO nakuru_app;` and two `ALTER DEFAULT
PRIVILEGES IN SCHEMA public` statements giving nakuru_app the same four
rights on tables, and USAGE and SELECT on sequences, that the owner creates
later. On the default database `sqlmigrate` shows a no-op. Nothing drops,
renames or alters a table, column, index or constraint; no role is created
or changed; nakuru_retention gets nothing; Django's migration-record table
in the planner database gets no right for nakuru_app; no right goes to
PUBLIC; no schema grant is made.

Verdict, packet-only. The only merge is this packet's own TASK-012, which
S7 of v018 named as expected (with the refresh it required). It adds only
new files within Prohibited-paths and changes no approved outcome,
constraint or interface: ADR-002's separate planner database and additive
migrations hold (no table changed, rows kept: 6 made-up plans with an
identical content hash before and after in the upgrade run); design v006
"Deployment" holds (roles script and deploy-file tests unchanged, no role
created); the rights stay within TASK-012's ceiling and are no broader than
nakuru_app's on the platform database (evidence section 3, AC5 listing;
platform-database rights listing identical before and after). Facts for
TASK-010, from the evidence's upgrade run (AC3) on a copy with the deploy
roles: at the head, `migrate` on the default database as the owner (as
update.sh runs it) and `migrate --database planner` as the owner each
printed "Applying planner.0005_planner_database_rights... OK" (on the
default database only the record is written), no planner migration
warning appeared, and `has_table_privilege` for nakuru_web and
nakuru_worker on planner_plan went from false to true for SELECT, INSERT,
UPDATE and DELETE.

### Drift assessment b7fd1c8 to 246c188 (2026-12-10): packet-only
Read on 2026-12-10 with read-only commands in the same clone:

| Ref | Commit | Relation to the previous Base-sha b7fd1c8 |
| --- | --- | --- |
| Remote main (`git ls-remote origin refs/heads/main`), local main, clone HEAD (`git symbolic-ref HEAD` is refs/heads/main; `git status --porcelain` empty) | 246c1887560a5656281835a14601549517626b4c | Base-sha; descendant of b7fd1c8 |
| First-parent merges after b7fd1c8 (`git log --first-parent b7fd1c8..246c188`) | 246c188 only (pull request 26, branch t-029-i002-task013) | Parents b7fd1c8 and 30566988006bed25080ceae9c37898c3cd579a71; `git diff 3056698 246c188` is empty, so the merge's files equal the reviewed and tested branch head |
| CI on the branch head 3056698 (`gh run list`, `gh run view --log`, read-only) | run 48445166132, push (pull-request run 48445206330 also success) | success, "990 passed, 5 skipped" |
| CI on main at 246c188 | run 48446371496, push | completed, success (read again on 2026-12-10 before reporting) |

`git diff --name-status b7fd1c8 246c188`:

| Path | Kind | Source | Bearing |
| --- | --- | --- | --- |
| deploy/server/compose.yaml | modified | TASK-013, record T-029 | Added to the db service only: a five-line comment and `command: ["postgres", "-c", "log_min_error_statement=panic", "-c", "log_error_verbosity=terse"]`. Every other line byte-identical, I-001's four journald logging lines and the web command included. Within TASK-013's allowance and S5's exception |
| tests/test_planner_db_error_log.py | added | TASK-013 | 3 new test ids reading compose.yaml: the db command is `postgres` with exactly the two settings, no `log_min_messages`, no ALTER SYSTEM, and the file's other pins. Fails at b7fd1c8, passes at 246c188. I-002's own new file |
| docs/evidence/TASK-013-evidence.md | added | TASK-013 | Evidence: settings confirmed against the server's own `pg_settings` (PostgreSQL 16.15), local environment as run, AC1 to AC5, section 9's remaining exposure |

No other file changed: apps/, config/, templates/, apps/planner/migrations/ 0001 to 0005, setup.sh, update.sh, initdb/, host/, Caddyfile, .github/workflows/, every existing test and I-001's files are byte-identical to b7fd1c8.

Verdict, packet-only. The only merge is this packet's own TASK-013, which S7 of v022 named as expected (with the refresh it required). It changes only what TASK-013's allowance permitted and adds I-002's own new files; no approved outcome, constraint or interface is touched, and no table, row, role or right changes. Facts for TASK-014 and TASK-010, from the TASK-013 evidence (made-up data, local Docker copies started from the compose file): both settings read back at their values as nakuru_web and nakuru_worker on both databases on the fresh and upgrade paths; `log_min_messages` stays at the image default `warning`; the failing statements of AC2 and AC3 left no STATEMENT or DETAIL line, but the ERROR line itself stays, and an invalid-input message quotes the value (section 9); a running worker writes `ERROR: duplicate key value violates unique constraint "one_run_per_slot"` lines by design (62 in about 15 seconds after a restart; apps/core/jobs.py claims a job slot by an insert and catches the error), with no value in them; the full suite gave "991 passed, 4 skipped" locally (CI 990 and 5, as before). For TASK-010 this means: at the second resume, update.sh at the refreshed Base-sha recreates the db service with TASK-013's and TASK-014's settings together.

### Drift assessment 246c188 to 8c5f960 (2026-12-10): packet-only
Read on 2026-12-10 with read-only commands in the same clone:

| Ref | Commit | Relation to the previous Base-sha 246c188 |
| --- | --- | --- |
| Remote main (`git ls-remote origin refs/heads/main`), local main, clone HEAD (`git symbolic-ref HEAD` is refs/heads/main; `git status --porcelain` empty) | 8c5f96020960c0ad9e9f309ce403512e22b3e5a1 | Base-sha; descendant of 246c188 |
| First-parent merges after 246c188 (`git log --first-parent 246c188..8c5f960`) | 8c5f960 only (pull request 27, branch t-030-i002-task014; komy approved the merge: "Yes, merge (Recommended)", relay record line 49) | Parents 246c188 and 427ba71868230d20288ed02512e1fec5c3641f59; `git diff 427ba71 8c5f960` is empty, so the merge's files equal the reviewed and tested branch head |
| CI on the branch head 427ba71 (`gh run view`, read-only) | runs 48456511150 (pull request) and 48456489695 (push) | success; run 48456511150: "990 passed, 5 skipped" |
| CI on main at 8c5f960 | run 48470134153, push | in progress when read; the lead confirms it ended in success before freezing |

`git diff --name-status 246c188 8c5f960`:

| Path | Kind | Source | Bearing |
| --- | --- | --- | --- |
| deploy/server/compose.yaml | modified | TASK-014, record T-030 | In the db service only: the comment block reworded, and `"-c", "log_min_messages=log"` added to the `command` line after TASK-013's two settings, which are unchanged. Every other line byte-identical. Within TASK-014's allowance and S5's exception |
| tests/test_planner_db_error_log.py | modified | TASK-014 | Only the exact-settings pins and their words, as TASK-014's allowance named: the chosen settings gain `log_min_messages: log`; "only the two" test renamed to "only the three", with its whole-file absence check replaced by checks that `log_min_messages` appears once on the db command line at `log` and elsewhere only in the db comment block; the module docstring and that test's comment reworded. Every other assertion as merged. Same 3 test ids by count |
| docs/evidence/TASK-014-evidence.md | added | TASK-014 | Evidence: the setting confirmed against `pg_settings`, local runs, AC1 to AC5 ("991 passed, 4 skipped" locally) |

No other file changed: apps/, config/, templates/, apps/planner/migrations/ 0001 to 0005, setup.sh, update.sh, initdb/, host/, Caddyfile, .github/workflows/, every other test and I-001's files are byte-identical to 246c188.

Verdict, packet-only. The only merge is this packet's own TASK-014, which S7 of v024 named as expected (with the refresh it required). It changes only what TASK-014's allowance permitted and adds I-002's own new evidence file; no approved outcome, constraint or interface is touched, and no table, row, role or right changes. For TASK-010: at the second resume, update.sh at 8c5f960 recreates the db service with all three settings together (`log_min_error_statement=panic`, `log_error_verbosity=terse`, `log_min_messages=log`), which AC7 then reads on both databases.

### Planner database rights defect (found 2026-12-09 at TASK-010's sitting)
What the hosted copy showed (relay record
/home/user/claude30/evidence/I002-TASK-010/sitting.md, steps 12 and 13
and "Diagnosis"; T-027 decisions log, 2026-12-09): with the switch on, every
planner request that touches a plan (submit, plan link, "Open my plan",
"Open for help") answered 500; paths that never reach a plan (unknown
language, extra segment, the not-found variants) answered 200; no plan was
saved (planner_plan 0 rows). In the planner database nakuru_planner the web
login nakuru_web has CONNECT and USAGE on the schema, but
`has_table_privilege` for SELECT and INSERT on planner_plan is false, and
the table has no granted rights at all (owner nakuru_owner only). The web
journal shows no exception line, because the planner's log filter keeps
planner errors out of it by design.

Cause, read at 1edc74c (read-only, the clone):
- deploy/server/initdb/01-roles.sh creates the group roles nakuru_app and
  nakuru_retention (no login), the owner login nakuru_owner (member of
  both), the web login nakuru_web (member of nakuru_app only) and the
  worker login nakuru_worker (member of both), and creates the platform
  database owned by nakuru_owner. It creates no planner database and
  grants no table rights.
- The platform database gets its table rights from
  apps/core/migrations/0002_protections_and_release1.py: USAGE on schema
  public; SELECT, INSERT, UPDATE, DELETE on all tables and USAGE, SELECT
  on all sequences, to nakuru_app and nakuru_retention; the same two as
  default privileges for tables and sequences the owner creates later;
  then UPDATE, DELETE and TRUNCATE on core_eventlog and core_accesslog
  taken back from nakuru_app. This is the ceiling for the planner
  database ("never broader than on the platform database").
- That migration belongs to the core app, which the audit router allows
  on the default database only; apps/planner/routers.py sends only the
  planner app's plan-model migrations to the planner database. So
  `migrate --database planner` records core's 0002 as applied there but
  runs none of its statements. apps/planner/management/commands/create_planner_database.py
  creates the database as the owner and grants nothing. apps/planner/migrations/0001
  to 0004 grant nothing. Result: in the planner database, the tables exist
  with owner rights only.
- config/settings/base.py gives the planner alias the process role's login
  (web: nakuru_web; worker: nakuru_worker; migrations: nakuru_owner). So
  the web process needs SELECT, INSERT, UPDATE (last visit, status) and
  DELETE (cleared attempts) on the plan table, and the worker's hourly
  sweep (apps/planner/jobs.py, apps/planner/plans.py) reads and deletes
  plans as nakuru_worker under nakuru_app's rights; at 1edc74c no planner
  code takes nakuru_retention (only apps/privacy does, with
  `SET LOCAL ROLE`). The sweep on the copy has therefore had no rights
  either; it found nothing to do because the table is empty.
- The planner's tables in the platform database (arrangement, counts,
  plan-time buckets) are created by the owner after core's 0002, so its
  default privileges cover them; the defect is in the planner database
  only.
- Why the build missed it: the CI workflow creates only nakuru_app,
  nakuru_retention, nakuru_owner and the ledger roles, and every test
  connects as nakuru_owner, which owns the tables. There is no nakuru_web
  login in CI, the owner has CREATEDB but cannot create roles, and
  .github/workflows/ stays byte-identical, so a CI test can act with the
  web role's rights only by taking nakuru_app (`SET ROLE`; nakuru_web holds
  nothing beyond nakuru_app's membership by 01-roles.sh). A login as
  nakuru_web itself is possible on a local copy built with the deploy
  roles, and on the hosted copy.

Bearing: the defect is in I-002's own setup of its own database (the
planner database setup since TASK-005 and TASK-006). Design v006
"Deployment" has the planner database created as the existing schema
owner with the roles script and deploy-file tests unchanged, and the
merged settings already give the planner alias the same logins as the
platform database; giving the existing app roles their table rights
there, no broader than on the platform database, creates no role, changes
no requirement, decision, design element or interface, and drops or
alters no table. No reopen is needed. It is fixed by TASK-012 inside
Prohibited-paths: done, merged as b7fd1c8 (pull request 25, record T-028;
see "Drift assessment 1edc74c to b7fd1c8"). On the hosted copy the fix
arrived with TASK-010's resumed deploy (relay record, "Resume", steps 6 to
11a: 0005 applied, rights true for nakuru_web and nakuru_worker).

### Database error log defect (found 2026-12-09 at TASK-010's step 19)
What the hosted copy showed (relay record
/home/user/claude30/evidence/I002-TASK-010/sitting.md, "Resume", step 19
and diagnosis D19.1 to D19.6; T-027): the step 19 search (journal window
@1796832072 to @1796858560, 2026-12-09T16:01:12Z to 23:22:40Z, whole
files for the text logs)
found no match in any journal and in every /var/log file but one:
/var/log/syslog held one line, dated 2026-12-09T10:23:37Z, tag
0cfb38edafb5 (the container nakuru-test-db-1, PostgreSQL 16, image
postgres:16 in deploy/server/compose.yaml), length 934, containing
`STATEMENT`, `INSERT INTO` and `planner_plan` once each and the seven
submitted made-up answers (borehole, ready_to_lay, k200k_to_500k,
flat_dry, first_time, metres, solar). No token, run id, timing token or
stand-in phrase matched; the form token is stored only as its hash. The
whole-history journal holds the same line (its source). It was written in
the paused step 13 run, when every planner write failed for lack of
rights (fixed by TASK-012). The resumed window (16:01Z onward) is clean
everywhere: successful planner statements write nothing to the database
server's log.

Cause: PostgreSQL's default `log_min_error_statement = error` writes the
text of any statement that fails with an error, with its literal values,
into the server log after the error line; with the default
`log_error_verbosity`, some error classes also write a DETAIL line that
can print values (for example a not-null or check violation's "Failing
row contains (...)", a unique or foreign-key violation's "Key (...)=(...)").
On the copy the server log goes to the db container's output, then the
host journal (kept 5 days) and /var/log/syslog (5 daily rotations).
Nothing in the repository changes these defaults: the compose file gives
the db service no command or settings, and neither the planner command
nor any planner migration sets a logging parameter. Why the build missed
it: TASK-008 AC5 and VER-201's automated part searched Django, gunicorn
and Caddy output, not the database server's log, and every planner write
in the build runs as the table owner, so none failed.

Who can change it, read at b7fd1c8 (read-only): the planner database on
the copy was created on 2026-12-08 by `create_planner_database` as
nakuru_owner, its owner today; 01-roles.sh creates nakuru_owner with LOGIN
and CREATEDB only, not as a superuser. In PostgreSQL 16 the error-logging
parameters are superuser-level; a database owner can attach such a
parameter to its database (ALTER DATABASE ... SET) only as a superuser or
after a superuser has granted it SET on that parameter. None of the roles
01-roles.sh creates is a superuser, so the repository's own planner setup
route cannot set them.

komy's decision on the route (user turn of 2026-12-09, relayed by the
lead; written copy in the relay record, line 44), in his words: "Database setting for all (Recommended)". The option
he chose: change the copy's database start-up settings in a deploy file so
that the database server never writes the statement text or the extra
detail lines, for the planner and the main platform databases alike,
covering new and existing copies, with the database restarting for a few
seconds during the deploy. So TASK-013 sets these as server-wide start-up
settings of the db service in deploy/server/compose.yaml, the one deploy
file this packet allows it to change (Prohibited-paths, S5), and the
existing update route applies them by recreating the db service with its
data volume kept.

The existing line is not deleted (TASK-010's stop rule); made-up values
only; it ages out of the journal and the syslog rotations by about
2026-12-15. Until TASK-013 reaches the copy, the planner stays on by
komy's decision ("Fix it, planner stays on (Recommended)"), and submitted
answers reach the database server's log only when a planner database
statement fails.

Bearing: the defect is in I-002's own setup of its own database. FR-006
and BR-005 already require that server logs never keep the link or
answers, and RISK-201's treatment (planner code logs only error class,
status and code) did not cover the database server's own log. Keeping
values out of that log changes no requirement, decision or interface,
creates no role and changes no table. No reopen is needed. The design's
"Deployment" fixes the roles script and the deploy-file tests unchanged;
both stay unchanged, and the one compose change is the explicit
later-packet allowance CON-001 provides for, by komy's decision above. It
is fixed by TASK-013, before TASK-010 resumes. The platform database has
the same gap (its failing statements would also be logged with their
values); by ADR-002 it holds no planner answers, but by komy's decision
("for the planner and the main platform databases alike") it is in
TASK-013's scope too, because the settings are server-wide.

TASK-013 is done (merged as 246c188, pull request 26, record T-029; see
"Drift assessment b7fd1c8 to 246c188"). What it left, from its evidence
section 9: the error's own primary message is still written, and an
invalid-input message quotes the bad value (planner database: no path
found; platform database: none found, not shown for every view). At the
merge approval komy as data-owner answered "Not acceptable" to that
remaining exposure and chose "Merge, then close gap (Recommended)" (see
the header). So TASK-014 adds, on the same db service and by the same
route, the start-up setting that stops the database server writing
ERROR- and WARNING-level messages. Asked how much database diagnosis to
give up (readiness-020 F-060), komy chose "Gentler: keep notes
(Recommended)" (direct user turn, 2026-12-10, relayed by the lead;
relay record, line 47): no error or warning lines, so the gap is
closed, but the routine start-up, checkpoint ("save") and crash-recovery
notes are kept for fixing problems. So the setting is
`log_min_messages = log`. In PostgreSQL's server-log order (debug levels,
info, notice, warning, error, log, fatal, panic), that leaves LOG, FATAL
and PANIC messages and drops ERROR and WARNING (and everything below).
Under the image's default settings no LOG line carries a submitted
value: statement logging is off (`log_statement = none`,
`log_min_duration_statement = -1`, `log_duration`, `log_lock_waits` and
`log_connections` off), a crashed process's "Failed process was running:
..." text is a DETAIL line, which TASK-013's `terse` removes, and
`log_min_error_statement = panic` attaches no statement to a LOG line.
What is not closed: `log_min_error_statement = panic` still attaches the
statement to a PANIC message, and no setting can go above `panic`; so a
PANIC during a planner save (for example a write-ahead-log write failure)
would write the save command with its answers into the log. komy first
answered "Accept it (Recommended)" (direct user turn, 2026-12-10, relayed
by the lead; relay record, line 47) on an option that said the line would
be seen in the log and could be deleted. That basis was not true
(readiness-021 F-066): nothing routinely reads the db log, a single
journal line cannot easily be deleted, and the line would age out in
about 5 to 6 days (journal 5 days, syslog rotations). The lead corrected
it, and on the corrected basis komy accepted again at the v024 approval:
"Yes, accept (Recommended)" for the PANIC-with-statement risk (relay
record, line 48; MANIFEST.md "Approvals", handoff/v024
sha256:7a0e777fe41f58d3f3265444b96f60b3ac7d0195991ea47951fdbf1330e9b917,
2026-12-10T01:43:39Z, receipt user-turn:2026-12-10-approve-i002-v024,
risk-owner consequence: "a PANIC during a planner save would leave the
answers in the db log unnoticed for about 5 to 6 days"). The path is
filed under RISK-201's statement ("a plan link or answer reaches a log
we keep"); the acceptance of this residual is that v024 approval, not the
2026-12-01 acceptance of RISK-201, whose treatment did not cover the
database server's own log; no new RISK id. If it ever happens, the line
ages out; nobody deletes it within TASK-010 (its stop rule and
Out-of-scope). This changes no
requirement, decision or interface and needs no reopen; it narrows what
TASK-013's Outcome said is kept (see TASK-013 and TASK-014).

Facts read at the original base that this packet relies on (each still
true at Base-sha, where the shared templates are unchanged):
- I-001 at original base: its SLICE-001 (Learn pages, merged in 8888047) is on
  main; its SLICE-002 (log deletion, the log-age job) is not: apps/core/jobs.py
  holds no log-age job (at Base-sha it holds the planner's hourly entry and
  still no log-age job). Under ADR-015, I-002 adds its lines to the shared
  files as they are at original base, and whichever merges second keeps the
  other's lines.
- Q-095 at original base: templates/web/landing.html carries I-001's Learn link
  (class `lp-learn`), its below-860-pixel rule
  (`.lp-top nav a:not(.lp-learn){display:none}`), and the 420-pixel rule
  that tightens the top bar's spacing; templates/web/_styles.html shows the
  signed-in tabs only from 1152 pixels (`@media (min-width:1152px)`) and the
  bottom bar below that, where each entry takes an equal share of the width.
  tests/test_content_learn_links.py asserts all three rules and
  `page.count('class="lp-learn"') == 1`. ADR-015 v005 now records all of
  it as I-001's edits; I-002 edits none of it and adds only the two limited
  blocks of Prohibited-paths (1) (TASK-009 checks the planner link and tab
  against it). Design v005 (E-5) also read at 7d076b3 that no existing rule
  selects by child position in the menus or the front-page header, and that
  the shared templates hold no `!important` rule.
- F-019 at original base: templates/web/landing.html line 136 is the whole section
  bar on one physical line: `<nav aria-label="Sections">`, the four section
  links, I-001's Learn link and `</nav>`. A link inside the bar therefore
  changes that line in `git diff`. komy's reading for this line (Q-104):
  insert before `</nav>`, every existing character byte-identical.
  templates/web/_nav.html has one entry per line, so its tab lines are added
  lines only.
- F-015 email fact at original base: no file under config/ or apps/ sets `ADMINS`
  or configures an admin-email handler. Django's default logging still sends
  unhandled request errors to its admin-email handler, which sends nothing
  while `ADMINS` is empty. TASK-008 AC5 makes the outcome independent of that
  fact.
- Settings at original base: `SESSION_SAVE_EVERY_REQUEST = True`; the CSRF and
  session middleware run on every request; I-001's
  tests/test_content_reader_cookies.py fixes the cookie behaviour of the
  Learn reader root for every visitor state. TASK-005 reuses those visitor
  states only, not Learn's expected results: Learn reaches its result by
  reading `request.user`, which planner pages never do (Q-105).
- The hosted test copy ran caa931d8 after SLICE-001's put-back (T-013), with
  no thread values and no waiting address. Superseded on 2026-12-08 by I-001
  TASK-012's sitting (record .agent-pipeline/tasks/T-022.md, evidence
  /home/user/claude30/evidence/I001-TASK-012/evidence.md and sitting.md):
  the copy runs ead8dee (pull request 22), every container logs to the host
  journal, and app.env holds 21 entries (names recorded there) with no
  planner switch entry, so the planner is off and no "Farm planner" link
  shows. The copy had no planner database; at komy's choice ("Yes, create it
  empty (Recommended)", T-022 decision row 2026-12-08) the planner command
  `create_planner_database` created nakuru_planner empty and
  `migrate --database planner` ran (deviation 5 of the evidence). The
  redeploy to ead8dee printed the planner migration warning (deviation 4).
  I-001's day-0 for its 8-day check is 2026-12-08; that check is stopped by
  komy's turn of 2026-12-08, as relayed by the lead, and I-001 starts a new
  8-day count after TASK-010 and records it on its side. As relayed by the
  lead on 2026-12-09, this is unchanged: the copy still runs ead8dee with
  the switch off, and the planner database there still exists empty since
  2026-12-08. Superseded later on 2026-12-09 by TASK-010's paused sitting
  (relay record /home/user/claude30/evidence/I002-TASK-010/sitting.md):
  the copy now runs 1edc74c with the switch off since about 10:39 UTC,
  app.env holds its 21 earlier entries plus GUNICORN_CMD_ARGS, and the
  planner database still holds 0 plans.

## Blocking questions
none

## Accepted non-blocking uncertainties
- Planner model-versus-migration mismatch (found at I-001 TASK-012's redeploy, 2026-12-08; "Repository and base"): resolved by TASK-011, done and merged as 1edc74c (pull request 24, record T-026). Readiness-013 F-029 (the delegated method could decide how every later plan-table change is written) was settled by komy as architect on 2026-12-08 (T-026 decisions log, owner answer of that day): option (a), a small hook in apps/planner/apps.py that adds the plan model to Django's migration state only while `makemigrations` or `migrate` run; `Arrangement.id` gets `editable=False`; no new migration. The other routes were rejected (a platform-wide command override, a state-only migration, editing existing tests). F-029's forward path is shown in docs/evidence/TASK-011-evidence.md section 6: on a scratch copy a made-up added Plan field was detected, written as a normal `makemigrations planner` migration, applied with `migrate --database planner`, and the check was then clean. komy as architect re-inspected models.py for TASK-008 AC4 at the TASK-011 head on 2026-12-09: "Content, no concerns" (T-026 decisions log). Nothing of this is carried to TASK-010 beyond the deploy facts in "Repository and base".
- Planner database rights defect (found 2026-12-09 at TASK-010's sitting): resolved by TASK-012, done and merged as b7fd1c8 (pull request 25, record T-028; reviewer pass 1 PASS, tester run 1 PASS: 988 passed, 4 skipped locally, tests/test_planner_rights.py 7 of 7; CI run 48336220286 on the identical branch head 370d79e: success, 987 passed, 5 skipped). How TASK-012 handled the readiness-015 findings: **F-037** (the unchanged compose file may not start locally): T-028's Constraints defined the equivalent and the evidence (section 3) records it: local PostgreSQL 16 with the deploy roles (the two logins missing from the CI setup, nakuru_web and nakuru_worker, created with 01-roles.sh's own statements and made-up passwords), the web process run with NAKURU_PROCESS=web as nakuru_web under gunicorn, and the worker's planner sweep run with NAKURU_PROCESS=worker as nakuru_worker; each deviation from the compose file is listed there (no Docker or journald on the build machine; the worker ran only the planner sweep; one plan aged by an owner update as set-up only). The owner login was never substituted for an acting step. **F-038** (two suggested routes could not pass AC3; rights on the migration-record table): the route taken is the grant-only planner migration 0005 applied by `migrate --database planner` as the owner; update.sh as it stands and a step inside the planner command were not used, as T-028's Constraints required; the planner table is named in the grant (no "all tables" form), and Django's migration-record table there gets no right for nakuru_app by deliberate statement, shown in AC2's listing. AC3 and AC4 (upgrade run and the web and worker run) are shown by the implementer's recorded evidence and the reviewer's and tester's static checks, not by an independent tester rerun; TASK-010's step 8 output and its rights check are the first run of that path on the hosted copy. Review findings carried, not looped (T-028 lead note, owner rule): (1, medium) the table grants rely on PUBLIC's default USAGE on schema public in the planner database instead of a schema grant to nakuru_app; this was verified true for nakuru_web on the hosted copy (relay record, Diagnosis D.3: CONNECT and schema USAGE true), and TASK-010's read-only rights check now also reads it before the switch goes on; (2, medium) the evidence's rights listing omits the planner schema's access list; (3 to 5, low) the AC1 test asserts the role only on the planner connection, two unused names in the test file, and the default-database `sqlmigrate` output paraphrased rather than quoted. None changes a criterion or a limit; they wait for a later planner task.
- Database error log defect (found 2026-12-09 at TASK-010's step 19): the statement text and detail lines resolved by TASK-013, done and merged as 246c188 (pull request 26, record T-029; reviewer pass 1 PASS with low and info findings carried; tester run 1: 991 passed, 4 skipped locally, the 3 new tests pass; CI run 48445166132 on the identical branch head 3056698: success, 990 passed, 5 skipped). Readiness-018 F-049 to F-053 and readiness-019 F-054 to F-059, accepted by komy with the v021 and v022 approvals (no RISK id), were handled through T-029's Constraints (safe first start of the local copies, the Caddy-only start exception with web and worker shown running, one untracked `compose.override.yaml` applied identically from the first start through update.sh, the local build allowance, `git status` and variable-only proxy in the evidence, a refusal at the merge approval as S9); TASK-014 is held to the same handling, read for 246c188. The remaining exposure of TASK-013's evidence section 9 (an invalid-input message quotes the value) was refused by komy at the merge approval and is closed by TASK-014 (komy's "Merge, then close gap (Recommended)"), not by an S9 stop; that decision also lifts, for `log_min_messages` only, F-053's and F-059's exclusion of a setting that stops the error line itself. Until TASK-014 is on the copy, the copy still runs with PostgreSQL's default error logging (TASK-013 has not been deployed there either). With komy's 2026-12-10 decisions on readiness-020, TASK-014's value is `log_min_messages = log` ("Gentler: keep notes (Recommended)"), and the one path no setting can close, a PANIC during a planner save writing that statement with its answers, is accepted as a known risk filed under RISK-201's statement, by komy's corrected acceptance at the v024 approval ("Yes, accept (Recommended)", relay record line 48, receipt user-turn:2026-12-10-approve-i002-v024; see "Database error log defect"), not by the 2026-12-01 acceptance of RISK-201.
- Planner database on the hosted copy: created empty on 2026-12-08 at komy's choice, then `migrate --database planner` went through every app's migrations. By the routers at 3d1aca6, unchanged at 1edc74c (the planner router sends only the plan model there; the audit router allows every other app on the default database only), those other migrations are only recorded as applied in the planner database's own migration record and create no table there. This does not matter for any criterion: the database holds no plan (created empty, switch off since) and the planner never reads another app's table there. TASK-010's read-only listing before the switch goes on confirms it. If it shows another app's table, the table is recorded and left alone (empty, never read, no backup by design) and reported to the lead as a router finding; if any table there holds a row, that is S6 and the switch stays off. The recorded zero plan count is also TASK-010 AC6's starting point.
- TASK-010 ordering (komy's turn of 2026-12-08, as relayed by the lead): I-001's day-8 check of 2026-12-16 is stopped; TASK-010 runs as soon as its precondition holds and may redeploy and restart the copy; I-001 starts a new 8-day count after TASK-010 and records it. komy's words were relayed as "make the planner go live on the hosted copy now". Asked what that means, komy answered on 2026-12-08 (relayed by the lead, "Stay on through the 8 days (Recommended)"): after TASK-010's sitting the switch stays on through I-001's new 8-day test. TASK-010 is written that way. komy confirmed the ordering and accepted the wider exposure when he approved handoff v015 on 2026-12-08T21:07:13Z (receipt user-turn:2026-12-08-approve-i002-v015; "Approvals and residual-risk acceptance", "Widened exposure"). That approval row is the receipt readiness-013 F-030 asked for; its product-owner wording ("TASK-010 go-live on the hosted test copy without waiting for I-001's day 8") supersedes the ordering in the rejection row of 2026-12-08T20:52:14Z ("run after I-001 TASK-013"). The end state was later changed by komy twice: with the v016 approval (off at the first planned new day-8 date) and with the v018 approval (receipt user-turn:2026-12-09-approve-i002-v018: no end date). Under the v018 decision I-001's new 8-day test no longer ends the planner; see "Widened exposure".
- Q-107 (blocking, gate 4, answered (a) by komy as product-owner; receipt user-turn:2026-12-07/Slightly smaller text (Recommended)): on phones up to 420 pixels, while the "Farm planner" link shows, the brand name and the section-bar links are drawn a little smaller and **nothing is hidden**. Design v006 applies the same answer up to 479.98 pixels, after T-020 pass 2 measured overflow at 421 to 471 (komy, "Fix it first"). Q-110 (answered "Acceptable (Recommended)" by komy as product-owner; receipt user-turn:2026-12-07/Acceptable (Recommended)): at 320 pixels "Farm planner" and "Sign in" each wrap onto two lines, which komy accepts. The Gate 4 reopen's recorded reason (MANIFEST.md "Invalidations" 2026-12-07T17:52:17Z) still says "front-page brand tagline hidden on narrow phones"; that wording came before Q-107 and is superseded by Q-107 (a) and ADR-015 v005. No rule of this packet hides the tagline or anything else; any rule that would is outside Prohibited-paths (1) and stops the work under S4.
- Readiness-010 F-024 (high): the challenge assumed the brand tagline ("Feed and inputs, bought together", `.brand small`, .72rem) is shown on phones, so shrinking the brand could not save the 56 to 60 pixels needed at 320. It is not shown there. templates/web/_styles.html line 113, at both the original base and Base-sha, holds `@media (max-width:520px){.brand small{display:none}...}`, so the tagline has computed `display:none` at 320, 360 and 420, as Q-107's own question text said ("the shared style already hides it below 521 px"). The brand's width there is its title line alone, which `.brand`'s `font-size` does scale, so the challenge's arithmetic does not apply. T-020's note "brand with its tagline takes about 195 px" was the builder's reading, not a measurement of the tagline. Measured by the lead on 2026-12-07 on a local copy of `t-020-task009` (a2d938d) with the switch on, in Chromium, with design v005's narrow-phone values applied as a test style (brand and section-bar link `font-size` .8rem, section-bar `gap` .5rem, up to 420 px). Source: /home/user/claude30/screenshots/T-020/front-fit-measurement.md (sha256:d25a0ba1911731325614c21d02f98b1e176be543f82ef0b73c9b722b74d8acd5, committed in 9139617), front-320-with-fit.png (sha256:3473fb29189ec832ba507190fecf23713310a6d8428138229df8109d10069e67) and probe.js (sha256:2e48b50e62a92299fdf2aad60b7d55d3e75acc0888ba5f1f69783ab5e7472d82). Page width without the fit, then with it:
  - 320 window: 378, then 320 (fits);
  - 360 window: 378, then 360 (fits);
  - 420 window: 420, then 420 (fits).

  The brand narrows from 191 to 159 pixels. The section bar narrows from 123 to 90 at 320, from 123 to 118 at 360, and from 148 to 125 at 420. The screenshot shows "Learn", "Farm planner" and "Sign in" on screen at 320 with no sideways scrolling; "Farm planner" and "Sign in" each wrap onto two lines there, which no limit forbids (nothing is hidden or reworded, and no `white-space` is set). The limits of Prohibited-paths (1)(b) are unchanged, and Q-107 (a) is measured, not assumed, to be enough at these values. AC2 remains the proof at the final head, and a failure there is still S4. Only one engine was measured; AC2 adds the second. That measurement covered 320, 360 and 420 only; T-020 pass 2 then found the page 472 wide at 421 to 471, which design v006's 479.98-pixel bound addresses, and AC2 now checks those widths too.
- E-3 (komy's allowance of one small, limited shared-style change; receipt user-turn:2026-12-07/Yes, reopen the design (Recommended)): applied only as Prohibited-paths (1)(a) and (b) state; named there and in S4 as CON-001's "later packet explicitly allows" clause requires. With the switch on, every role's top tabs (I-001's "Learn" tab and the supplier's and pickup agrovet's included) are slightly tighter from 1152 pixels, and the public front page's brand and section links slightly smaller up to 479 pixels (design v006); with the switch off nothing changes (TASK-009 AC7).
- Design v005's VER-201 against the merged TASK-008 (delivery v004 SLICE-002 packet-watch): a read-only reading of tests/test_planner_logs.py at 6e967f8 shows forced errors on a planner GET and POST with a made-up admin address, unknown language and extra-segment paths, and planner `django.request` records reduced by the filter. A search did not find paths with `)`, `.` or `]` added after a plan link's last slash. TASK-008 is not reopened; those characters and the request-object check are carried into TASK-010 AC2. Until TASK-010 runs, that part of VER-201 stays unshown, within RISK-201 as komy accepted it.
- Q-106 (blocking, gate 6, execution rejection of handoff v008 on 2026-12-06, answered by komy; receipt user-turn:2026-12-06/No number: it's an expression (Recommended)): the reader reads ordinals above tenth ("eleventh", "twelfth", ...), but "eleventh-hour" as an idiom yields no number, so frozen-set sentence en-nf-009 stays number-free and the frozen set unchanged. Applied in "Slice-wide fixed decisions and carried items", TASK-004 (In-scope, Fixed-decisions, Delegated-choices, AC1, AC4) and TASK-007 AC3; AC3 of TASK-004 is unchanged.
- Q-104 (blocking, gate 6, readiness-007 F-019, answered A by komy as architect; receipt user-turn:2026-12-06/Edit the line, keep Learn intact (Recommended)): the "Farm planner" link is inserted on templates/web/landing.html line 136 just before the closing `</nav>`; every existing character of that line, I-001's Learn link included, stays byte-identical, and that is what is checked instead of added lines only. komy's architect reading of ADR-015 "own lines" for this one shared line; no design change. Applied in Prohibited-paths (1), S4 and TASK-009 AC1, for this line only.
- Q-105 (blocking, gate 6, readiness-007 F-020, answered A by komy; receipt user-turn:2026-12-06/No cookies, no identity look (Recommended)): planner pages never read `request.user` or the session and set no cookie for any visitor, signed in or not; no parity with Learn. Applied in TASK-005 AC4. A consequence, accepted with the answer: a planner visit does not refresh a signed-in party's session cookie.
- Q-103 (blocking, gate 6, answered A by komy; receipt user-turn:2026-12-06/A: tests run with planner off (Recommended)): two I-001 tests in tests/test_content_learn_links.py (test_ac1_front_page_section_bar_shows_the_learn_link and test_ac2_every_role_menu_shows_the_learn_tab_last_with_base_entries_unchanged) assert exactly today's front-page and menu entries plus "Learn", so they would fail with the planner's link and tab shown. Answer A: the build's automatic test run keeps the planner switch at its default, off (as on the live site until launch), so those tests run unchanged and pass; the planner's own tests switch it on and check the full bar and menus (today's entries and "Learn" unchanged and in order, then "Farm planner"); every copy people use for testing (the team's machines, the hosted test copy) runs with the switch on. ADR-014's "test copies" is read as the copies people open, not the automatic test run; no test changes and no reopen.
- Q-101 (answered A; receipt user-turn:2026-12-06/A: wait for log deletion (Recommended)): the three hosted checks (SPIKE-005's log inventory, VER-201's hosted cases, VER-202 with real planner pages) wait until I-001's SLICE-002 log deletion is on the hosted test copy; SLICE-002 is finished only when they pass. They are TASK-010; see its precondition.
- Q-102 (answered B; receipt user-turn:2026-12-06/B: merge now with #13): the reader is on main as existing files; this packet allows changing the reader and the one import test (Prohibited-paths (2)); the frozen set and its shape test stay as SLICE-001's record.
- Q-100 (answered "Merge #13 first"; receipt user-turn:2026-12-06/Merge #13 first (Recommended)): done; pull request 13 is in original base's history.
- Q-096 (answered yes for TASK-001 AC1 of SLICE-001): not carried. Pull request 13 removed the cause of both intermittent failures (random UUIDs containing the made-up flock size 200; its evidence records 300 fresh fixture worlds with no false failure under the new check and repeated passing runs), and main CI passed on 805d476 and 7d076b3. Every existing test is therefore judged without a re-run (S3). If either test fails again, that is reported to the lead under S3, not re-run.
- Q-095 (answered yes, note for the slice adding the link and tab; receipt user-turn:2026-12-06/Yes, note for stage 2 (Recommended)): read at original base in "Repository and base"; now part of ADR-015 v005; checked in TASK-009 AC1, AC2 and AC7.
- Q-086 (answered A): komy deploys to the hosted test copy and changes its settings himself, guided step by step by an AI building session (TASK-010). The building team's tester owns the evidence.
- Q-090 (answered yes, for SPIKE-002): the same practice is used for TASK-004's new Swahili sentences (TASK-004 AC6).
- Q-071 (answered yes): the link and tab open the Swahili planner first; every planner page links to the other language.
- Q-070 (answered yes): komy approves the planner's fixed wordings as one two-language list. On test copies every wording is made up and marked unapproved; the approval and its startup check are SLICE-007.
- Q-063 (answered): the deploy-files test is not changed; the planner database on test copies is created by a planner command as the existing schema owner (ADR-002).
- Q-025 (open, non-blocking): how long a farmer may wait. NFR-002's 60 seconds is reported (TASK-007 AC7), not used as a stop.
- Q-026 and Q-027 (open, non-blocking): a farmer who loses his link starts again; no tick box before a plan is built (the warning is on the form and the plan).
- Q-084, Q-089, Q-091, Q-092, Q-093, Q-094, Q-097, Q-098, Q-099: SLICE-001 matters, settled; the waiting address of Q-089 does not come back.
- Q-085, Q-087, Q-088: bind SLICE-006, SLICE-004 and SLICE-007; nothing here. Q-109 (answered "Re-check, remake only failures (Recommended)", receipt user-turn:2026-12-07/Re-check, remake only failures (Recommended)) replaces Q-085 A for SLICE-006 with design v005's flow 9; nothing here.
- Q-108 (answered "Yes, 3 years"): the planner's counters are kept 3 years; their deletion is the daily job of SLICE-004; nothing in this packet deletes or limits counter rows.
- Reader coverage (RISK-003): forms or spellings that neither the frozen set nor TASK-004's tests contain may still be missed; a number the reader does not find is not compared. The NFR-006 set (TASK-007 AC3 at a starting size, SLICE-007 at the agreed size) is the measure. This is within RISK-003 as komy accepted it; it is not a new risk.

## Approvals and residual-risk acceptance
- requirements/v012 sha256:e4247b602d1fe8c577638dadef2d96931ffaf100fb3d6664a5b322f2f6305ef9: approved by komy (product-owner) on 2026-12-01T17:37:04Z
- design/v006 sha256:38e621b1cc30e25e9eec57a07c62cee48d51f37abd6c66b0a84f2382f1713242: approved by komy (architect,risk-owner,data-owner) on 2026-12-07T23:01:12Z
- delivery/v005 sha256:8dc097321a0b8a56f0cbcf645691e700dc34e938c6a57d6ad0363c8fb5deb9e0: approved by komy (product-owner,delivery-rep) on 2026-12-07T23:04:06Z

Residual risks accepted by komy as risk-owner (MANIFEST.md "Risks"), linked to this slice: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014 (re-accepted 2026-12-07 with design v005's same-day wording), RISK-201, RISK-203, RISK-206, RISK-208. RISK-207 (I-001 and I-002 edits undoing each other) has no residual in design v005; it is treated by ADR-015 v005 and checked here (TASK-009 AC1, AC2, AC5, AC7). Execution never accepts a risk.

Named exposure, owner komy (risk-owner and data-owner): the planner is switched on on the internet-reachable hosted test copy, so a stranger could type real answers into the form. Up to v014 the switch was on only during TASK-010's sitting; komy accepted that exposure with handoffs v008 to v014. In TASK-010's paused sitting of 2026-12-09 the planner was public from about 10:19 to about 10:39 UTC; every plan request failed in that window and no plan was saved (planner_plan 0 rows; relay record /home/user/claude30/evidence/I002-TASK-010/sitting.md). The planner has been public again since about 16:02 UTC on 2026-12-09 and stays on while TASK-010 is paused at step 19 and through its resume, by komy's decision "Fix it, planner stays on (Recommended)" (user turn of 2026-12-09, relayed by the lead; relay record line 43), which was offered knowing that, until TASK-013 and TASK-014 are on the copy, submitted answers reach the database server's log whenever a planner database statement fails (within RISK-201; see "Database error log defect").

**Widened exposure: accepted by komy with the approval of handoff v015; with the approval of handoff v018 it has no end date.** First decision (MANIFEST.md "Approvals", handoff/v015 sha256:4252cf198ec878c12feaae246ed0d243854f6438137d7451ea5ae140bbabe3f3, komy as product-owner, risk-owner and data-owner, 2026-12-08T21:07:13Z, receipt user-turn:2026-12-08-approve-i002-v015), in komy's words: "Widened exposure: Accept, until the new day-8 check (Recommended), knowing a visitor gets a plan from unchecked made-up rules, there is no usage limit, and visitor addresses stay in the server log up to 5 days". With the v016 approval (2026-12-09T01:44:42Z, receipt user-turn:2026-12-09-approve-i002-v016) komy moved the end to the first planned new day-8 date.

Current decision (MANIFEST.md "Approvals", handoff/v018 sha256:34ba3c0d95316a6a1c661d6693c805dce327c61ae1719399af503e27ea2c05cb, komy as product-owner, risk-owner and data-owner, 2026-12-09T14:52:00Z, receipt user-turn:2026-12-09-approve-i002-v018), in komy's words: "Approve v018 (Recommended). Switch-off: never go off. Confirmed: Yes, keep it on with no end date, knowing strangers could keep entering real farm details with no usage limit on a copy meant for made-up data only, plans come from unchecked made-up rules, and plans delete themselves 30 days after their last visit". Its recorded consequences, quoted from the same row: risk-owner: "after a successful TASK-010 the planner stays on on the hosted test copy with no end date, replacing the v016 end at the first planned day-8 date, komy may switch it off at any time"; data-owner: "the widened exposure has no end date, the made-up-data-only rule of the test copy no longer holds for the planner while it is on". This replaces the v015 end (I-001's new day-8 check) and the v016 end (the first planned day-8 date), and so settles readiness-015 F-036: there is no planned switch-off date, and no go-live date to count one from. TASK-010's end state is one: the switch left on (readiness-013 F-032).

What komy accepted, in full (readiness-013 F-031, with the v018 end):
- Data: after a successful TASK-010 the planner is open to anyone on the internet-reachable hosted test copy, with no end date, until komy switches it off. A stranger could enter real answers, so the copy could hold farm details that are not made up. CON-004 and S6 otherwise forbid that on a test copy; by komy's v018 data-owner decision the made-up-data-only rule no longer holds for the planner while it is on. Nobody checks each plan; each plan deletes itself 30 days after its last visit.
- Harm: a visitor gets back a plan built from made-up, unchecked rule tables with unapproved wording (TASK-006), and a real farmer could act on it.
- No usage limit: this slice has no daily limit and no visitor-address rule (DEC-015, ADR-013 are not built here), so one sender or a bot can submit without limit, fill the planner database and hold the 4 call slots, so that others get the busy message; that traffic falls inside I-001's new 8-day test.
- Addresses: each visitor's internet address is kept in the host journal (the server log) for up to 5 days, within the notice's 7-day limit.

What reduces it, unchanged: the form has only fixed choices and numbers, with no name, phone or exact-location field; every plan text comes from the stand-in and no AI key is on the copy, so nothing leaves the copy (RISK-208, VER-205); the "Pilot test copy" banner and the "approximate" labels show; plans delete themselves 30 days after the last visit (hourly job); TASK-010 AC6 checks the plans at the end of the sitting.

The switch-off (readiness-013 F-030, readiness-015 F-036): none is planned. komy's v018 decision removed it: the planner is no longer switched off at I-001's new day-8 check, nor at the first planned day-8 date. I-001's new 8-day test no longer ends the planner, and a restart of I-001's count changes nothing here. komy may switch the planner off at any time; if he does, he is guided, the plan count and creation times on the copy at that moment are recorded, the not-available page is checked by HTTP, and the lead notes it in I-002. What is done then with plans visitors made is komy's decision as data-owner at that time; until then each deletes itself 30 days after its last visit. Within TASK-010's sitting, before the task has passed, AC6 and S6 apply as written. No separate RISK id was created; the decision is recorded in the approval row above. If the lead records it as its own risk entry (`pex.sh risk accept`), that is the lead's and komy's step, not this packet's.

PANIC-with-statement residual (filed under RISK-201's statement; no separate RISK id), owner komy (risk-owner and data-owner): with TASK-013's and TASK-014's settings, a PANIC during a planner save still writes that statement with its answers into the db log, where nothing routinely reads it and it ages out in about 5 to 6 days. Accepted by komy at the v024 approval on that corrected basis (MANIFEST.md "Approvals", handoff/v024 sha256:7a0e777fe41f58d3f3265444b96f60b3ac7d0195991ea47951fdbf1330e9b917, 2026-12-10T01:43:39Z, receipt user-turn:2026-12-10-approve-i002-v024: "Yes, accept (Recommended)"; relay record line 48). This acceptance, not the 2026-12-01 acceptance of RISK-201, is what covers it. Execution accepts nothing.

RISK-214 (prose, as in handoff v006): `sensitive_workflows=enabled` was set without the toolkit's live sensitive acceptance run, so the planning team's write boundaries and reviewer independence are instructions, not observed enforcement. Accepted by komy (risk-owner) as MANIFEST.md Q-097 (receipt user-turn:2026-12-05/Yes, I accept this risk). This packet cites it and records no acceptance itself.

## Change control
Material requirement or design changes found during execution return to the owning gate through the pre-execution lead (`pex.sh reject` / `pex.sh invalidate`). Execution never absorbs them silently.

### Stop-and-return conditions
Execution stops the affected task and reports to the pre-execution lead, with the evidence, without working around it, when any of these occurs:

- S1 (reader; DEC-007, ADR-004, RISK-003, RISK-012): after TASK-004, the reader still misses a number, finds an extra one or gives a wrong value in any sentence of the frozen set f869375 or of TASK-004's new tests, or a form (1) to (5) cannot be read without breaking a frozen-set sentence; or the Swahili reader of TASK-004 AC6 finds that the delivery map's expected value for "laki moja na tano" (105000) is not what the words plainly mean. Not to be worked around: no sentence removed, no expected value changed except as TASK-004 AC6 allows, no form dropped.
- S2 (the check; FR-003, NFR-006): TASK-007 AC3 shows any bad text shown, or more than 1 in 10 good texts withheld, in either language, after the check is complete. Stop; the lead takes it to komy (risk-owner). Not to be worked around: no text removed from the set, and no threshold relaxed.
- S3 (CON-001, VER-013): any test or build check present at the original base fails, or would pass only if an existing test, helper, fixture, build check or other file of the original base outside Prohibited-paths' allowed list were changed; or any test that pull requests 15 to 19 added (present at Base-sha) fails, or would pass only by weakening what it checks. Existing tests of the original base this packet allows to change: only test_nothing_outside_the_package_imports_the_reader in tests/test_numreader_score.py, as Prohibited-paths (2) states (tests/test_numreader_score.py was modified by the merged tasks within that allowance). I-002's own test files added after the original base may change only as Prohibited-paths states. For TASK-010 the same applies at Base-sha 8c5f960 (as it did for TASK-011 at 3d1aca6, for TASK-012 at 1edc74c, for TASK-013 at b7fd1c8 and for TASK-014 at 246c188): every test present there that is not I-002's own (I-001's tests/test_log_age_job.py, tests/test_log_cleanup.py and tests/test_log_limits_deploy.py included) stays unchanged and passes. No re-run rule applies (see Q-096 under "Accepted non-blocking uncertainties").
- S4 (ADR-015 v005, RISK-207, VER-211; reworded for komy's allowance E-3 and Q-107 (a)): any check of TASK-009 AC2 or AC7 fails with I-002's own lines, the line-136 insertion and the two fit blocks within Prohibited-paths (1)(a) and (b) at values at or above their floors; or the link, tab or fit cannot be made without one of these: a property, selector form, functional pseudo-class, media bound or second block that Prohibited-paths (1)(a) or (b) does not list; a value below a floor; hiding, rewording or removing anything (the brand tagline included); changing any existing line of templates/web/_styles.html; changing an I-001 line other than by the single insertion before `</nav>` on templates/web/landing.html line 136 (Q-104); adding a line break inside that line; or editing a file outside ADR-015 v005's list. Building stops and returns to planning; the existing state is not worked around.
- S5: any new runtime or test dependency other than Anthropic's Python library, any new permission, any new outside service or outbound connection, or any change to deploy files, Caddy, the compose file, setup.sh or update.sh is needed. One exception, for TASK-013 and TASK-014 only (both done), by komy's decisions of 2026-12-09 ("Database setting for all (Recommended)") and 2026-12-10 ("Merge, then close gap (Recommended)"): the db service's logging start-up settings in deploy/server/compose.yaml, within Prohibited-paths' allowance for each (for TASK-014: adding `log_min_messages` only); anything more there, any non-logging server parameter included, is S5.
- S6 (CON-004): any step needs real data, or any copy is found to hold anything that is not made up. Within TASK-010's sitting this applies as written (AC6). After TASK-010 has passed, plans visitors enter on the hosted copy while the planner is on are not S6: komy's v018 data-owner decision ("Widened exposure").
- S7: before TASK-010 resumes or at any point during it, `pex.sh check-drift I-002` reports that main has moved from Base-sha 8c5f960 by anything other than the merge of TASK-010's own pull request, if it has one, at the end of the task (for example a further I-001 merge, a platform fix, or a pull request from outside this packet). Pull requests 15 to 27 are inside Base-sha and are not drift. (TASK-012, TASK-013 and TASK-014 ran under the same rule; their own merges, pull requests 25, 26 and 27, are the moves the b7fd1c8, 246c188 and 8c5f960 refreshes recorded.) Reject to readiness rework; the slicer assesses the changed paths. Never substitute a SHA.
- S8 (hosted measurement validity, not a failure): the hosted test copy or komy is not available; TASK-010's attempt rule ends invalid. Report to the lead; local tasks are unaffected.
- S9: the approved design does not say something a criterion needs and no delegated choice covers it. Ask through the lead; do not guess.
- S10 (VER-202, ADR-006, RISK-203): with the planner's thread and timeout values present, an existing test fails, a threaded local run of planner and platform pages shows a server error, traceback, worker timeout or restart, or TASK-010 AC3 or AC4 ends in a failure under its attempt rule. Building stops and the lead takes it to komy; SPIKE-004's "yes" was for the platform without planner pages.

### Existing tests (CON-001)
Checked read-only at the original base 7d076b3: 52 files under tests/, 462 tests passing on main CI (run 47682449343). At the previous Base-sha 6e967f8, main CI run 47878427579 reports "895 passed, 3 skipped": the 462 plus the tests pull requests 15 to 19 added. VER-013 and TASK-009 AC5 keep judging the 462 test ids of the original base, as before; the added tests are I-002's own and are covered by S3 and Prohibited-paths. The design treats every test present at caa931d8, I-001's merged tests and every later merged test as unchangeable (design v002 "Base for existing tests unchanged", ADR-015, RISK-207). At original base that means all 462 test ids, including pull request 13's changed tests/test_task001_access.py and tests/test_task008_ops.py and pull request 14's two numreader test files. **Existing tests this packet allows to change: one**, test_nothing_outside_the_package_imports_the_reader in tests/test_numreader_score.py, which at original base fails the moment any file outside apps/numreader imports the reader; it may be narrowed so that the planner module, and nothing else, may import it (Q-102 B). The scored tests over the frozen set in the same file stay unchanged and must keep passing with the changed reader. Under Q-103 (answered A), the build's test settings leave the planner switch off, so tests/test_content_learn_links.py runs unchanged and passes; the planner's own tests switch it on. At Base-sha 3d1aca6, main CI run 48138584151 reports "968 passed, 5 skipped": the 895 of 6e967f8 plus TASK-009's and I-001's SLICE-002 tests. At Base-sha 1edc74c, CI on the identical branch head 4907d5e (run 48205059014) reports "980 passed, 5 skipped": the 968 of 3d1aca6 plus TASK-011's 12 new test ids (main's own run 48205860311 on 1edc74c: success). At Base-sha b7fd1c8, CI on the identical branch head 370d79e (run 48336220286) reports "987 passed, 5 skipped": the 980 of 1edc74c plus TASK-012's 7 new test ids in the new file tests/test_planner_rights.py (main's own run 48337501715 on b7fd1c8 was in progress when read; the lead confirms its success before freezing). TASK-012 changed no existing test file, I-002's own included. At Base-sha 246c188, CI on the identical branch head 3056698 (run 48445166132) reports "990 passed, 5 skipped": the 987 of b7fd1c8 plus TASK-013's 3 new test ids in the new file tests/test_planner_db_error_log.py (main's own run 48446371496 on 246c188: completed, success). TASK-013 changed no existing test file. At Base-sha 8c5f960, CI on the identical branch head 427ba71 (run 48456511150) reports "990 passed, 5 skipped": the same test ids as 246c188, TASK-014 having changed only the pins of tests/test_planner_db_error_log.py within its allowance and added no test id (main's own run 48470134153 on 8c5f960 was in progress when read; the lead confirms its success before freezing). For TASK-010, every test present at 8c5f960 that is not I-002's own stays unchanged and passes (S3).

### Finished tasks at the final head (readiness-010 F-025)
TASK-004 to TASK-009 are not re-run as tasks. That their criteria still hold at the final head of TASK-011 (and again at TASK-010's, if it changes any repository file) is shown this way, with TASK-011's tester as evidence owner unless named otherwise. (TASK-009, then still to run, used this same rule at its own final head 17c5a6e.) TASK-011 showed it at its head in docs/evidence/TASK-011-evidence.md section 8 (TASK-007 AC6 and AC7 rerun once; TASK-006's re-inspection trigger did not fire, lead decision 2026-12-09; komy re-inspected models.py for TASK-008 AC4). TASK-012 showed it at its head in docs/evidence/TASK-012-evidence.md section 4 (only three new files changed, one of them a new migration, so no trigger below fired; TASK-011's criteria held in the full suite; the tester's suite run on the committed head 370d79e passed). TASK-013 showed it at its head in docs/evidence/TASK-013-evidence.md section 8 (only compose.yaml and two new files changed, so no trigger below fired; the full suite passed). TASK-014 showed it at its head in docs/evidence/TASK-014-evidence.md (only compose.yaml's db command line and comment, the compose test's pins and one new evidence file changed, so no trigger below fired; the full suite passed, "991 passed, 4 skipped" locally; TASK-013's AC2 to AC4 read as TASK-014's Outcome states, no line at all where TASK-013 expected only the error line). If TASK-010 changes any repository file, its tester shows the same for TASK-004 to TASK-014 at TASK-010's final head, measured against Base-sha 8c5f960, with TASK-011's to TASK-014's criteria added to the automated ones; if it changes none, nothing is to show. TASK-009's non-automated width and look criteria (AC2, AC7) rely on templates/web/, templates/planner/ partials and the planner's switch reading; if none of them changes, they hold; if any changes, the TASK-009 recordings are rerun at the final head.
- Automated criteria: the full CI suite at the final head (for TASK-011, its AC4, with S3) is the whole proof. Every test pull requests 15 to 19 added passes there, unchanged or changed only as Prohibited-paths allows and listed in the evidence.
- Non-automated criteria: the tester lists `git diff --name-status <Base-sha> <final head>` and, for each criterion below, records whether a file it relies on changed, and what was re-checked and by whom:
  - TASK-004 AC6 (komy's or his trusted reader's reading of the new Swahili sentences): relies on apps/numreader/forms_set/sw.json and the sentences in tests/test_numreader_forms.py. If neither changes, it holds. If either changes, each changed sentence is read and confirmed again the same way, before the merge, by komy or that reader (never the builder).
  - TASK-006 AC2, AC3 and AC7 (komy's inspection of messages and sample plans): rely on the rule tables and plan code under apps/planner/, templates/planner/ for the form, plan and link pages, and the existing entries of apps/planner/wording.json. If none changes, it holds. Adding new wording entries (as 1b63e92 does: 12 added lines, no existing entry changed) leaves them holding. Any changed existing entry, plan or rule file, or plan-page template means komy re-inspects the affected messages and at least 2 sample plans per language. He records the result as product-owner, with the tester holding the evidence.
  - TASK-007 AC6 (4 held, fifth busy, 95-second end): for TASK-009's head it was rerun once with its own timed run (TASK-009 adds planner pages and the counts page to the same web process). For TASK-011's head: if planner code other than models.py and new migrations changes, it is rerun once; otherwise it holds.
  - TASK-007 AC7 (plan-time distribution and its 95th percentile): relies on the AI client, the time budget and the stand-in. If none changes, it holds. If any changes, it is rerun at the final head.
  - TASK-007 AC4, its inspection part (readiness-011 F-026; the data-owner's inspection of the client configuration: Anthropic's Messages API only, library retries off, no Files, Batch or Safeguards feature, no Covered Model): relies on apps/planner/client.py, apps/planner/standin.py and the planner entries of config/settings/base.py. If none changes, it holds. If any changes, komy as data-owner inspects the configuration again before the merge, and the tester records it.
  - TASK-007 AC5, its inspection part (F-026; settings by name only: no AI key held or defaulted, the stand-in on every test-copy settings module): relies on every module under config/settings/, tests/settings_task008_local.py and apps/planner/client.py. Under Prohibited-paths, config/settings/ files other than base.py cannot change. If base.py's planner entries, the local-only module or client.py change, komy as data-owner repeats the by-name inspection before the merge.
  - TASK-008 AC4, its inspection part (F-026; the architect's inspection of how tokens are made: 256 random bits, only the SHA-256 hash stored): relies on the token code: its making in apps/planner/views.py (`secrets.token_hex(32)` at Base-sha), its hashing in apps/planner/plans.py, and the plan model in apps/planner/models.py. If none of that code changes, it holds. If any does, komy as architect inspects again before the merge.
  - TASK-008 AC5 (scripted log and error-email run): for TASK-009's head it was rerun once (TASK-009 adds addresses whose requests reach the same loggers). For TASK-011's head: if planner views, the redaction filter or logging settings change, it is rerun once; otherwise it holds. TASK-010 AC2 repeats it on the hosted copy.
- For each re-inspection above, the tester holds the evidence; the named capacity records the result.
- Any failure here is S3 for an automated criterion and S9 for a non-automated one. It is reported to the lead, not worked around.

### Owner's standing rules
- Made-up data only, everywhere this work builds or tests (CON-004). One exception, by komy's v018 data-owner decision: after a successful TASK-010, the rule no longer holds for the planner on the hosted test copy while it is on ("Widened exposure").
- No SMS-provider, payment, credit-bureau or messaging-app integration (CON-002).
- Every test of the original base stays unchanged except the one named above (CON-001, VER-013); I-002's own later tests change only as Prohibited-paths allows.
- Nothing is sent to Anthropic; no key exists on any copy (VER-205).
- Production receives each release with the planner switched off (DEC-016); no production host exists yet (platform LP-1), so no production deployment is part of this slice.

### Slice-wide fixed decisions and carried items
- Decisions fixed for every task: DEC-002 and ADR-001 (a new planner module inside the platform; public planner views never read `request.user`, the session or the account, never call the policy module's role checks and never write events; the module imports only the shared pieces design v002 "Containers and boundaries" names, and the number reader, which is the planner's own component behind one function (design "Number reader"), now in its own package by Q-102 B); DEC-003 and ADR-002 (a separate planner database; on test copies and in the build a second database in the existing server, created by a planner command as the existing schema owner; counts in the platform database by additive migrations, holding nothing about any farmer); DEC-006 and ADR-003 (versioned, fingerprinted comma-separated rule tables, one per kind of number, made up and marked unchecked on test copies; the rule engine is the only source of plan numbers); DEC-007 and ADR-004 (fixed sectioned reply layout with named number slots, the two-language reader, the word lists, the money-path pattern by reference; withheld text not retried); DEC-008 and ADR-005 (light link page, buttons post the token in the body, 200 for every visitor answer, redaction filter); DEC-011 and ADR-008 (the notice sentence chosen by the recorded arrangement); DEC-012 and ADR-006 (Claude called inside the farmer's request, threads and timeout from the environment, at most 4 calls at once, 90-second budget); DEC-016 and ADR-014 (production switch off by default); ADR-015 v005 (shared-file edits, the planner marker and the two limited fit blocks of Prohibited-paths (1)).
- Not built in this slice, and not to be built ahead of it: money (DEC-017, ADR-007: no hold, set-aside, ledger, cost entry or exchange rate), daily limits and the visitor-address rule (DEC-015, ADR-013), refusal classes and alerts (a) to (c), the short-failure retry (in this slice every refusal, error or silence ends in the busy message with no retry, which ADR-006's "at most one retry" allows), confirm and final design, rights section and delete-now, harm pause and remakes, sign-off records and production startup checks, the inventory exception. Where design v002 flow 2 orders a step that belongs to one of these, the step is absent here and the remaining steps keep design order.
- Reply layout, slots and prompt: one non-streaming request per plan, built only from the twelve allowed inputs, the language and the rule outputs; no user identifier or metadata; client library retries off.
- F-015 (review design-002), carried by delivery v003 and settled here: with the switch on, every path under /planner/ that matches no planner address answers the same fixed 200 page as an unknown plan link, and the ADR-005 redaction filter also replaces any token-shaped value in a planner path on Django's request and security loggers; an unhandled error on a planner POST sends no email holding the token or any answer, whatever `ADMINS` is set to (TASK-008 AC5), and the evidence also records that no settings module sets `ADMINS`. VER-201 and SPIKE-005 carry both cases (TASK-008 AC5, TASK-010 AC2). Design v005 adopted this as its own (design-003 F-023: catch-all route, views that catch their own errors, the filter removing the request object and token-shaped path values for planner paths before any handler, `mail_admins` included) and extended VER-201's method; the parts not shown by the merged TASK-008 are in TASK-010 AC2 (see "Accepted non-blocking uncertainties").
- SPIKE-002's known limits and further forms read at original base (TASK-004): delivery v003 carries (1) a Swahili remainder under laki, elfu or milioni ("laki moja na tano" = 105000), (2) ordinals above "tenth", (3) a decimal figure under a scale word ("elfu 1.5" = 1500). A read-only reading of apps/numreader/reader.py at original base shows two more forms the frozen set does not contain, under the same FR-003 rule ("a number is a number however it is written"), RISK-003, RISK-012 and NFR-006, so they are closed in the same task: (4) English number words with no scale word, which the reader does not read at all ("eight feeders", "twelve weeks", "eighteen", "twenty-five", "twenty five"; the reader reads English words only together with hundred, thousand or million, and hyphenated compounds not at all), and (5) Swahili numbers below one hundred with no scale word, which it reads as separate numbers ("kumi na mbili" gives 10 and 2, not 12; "ishirini na tano" gives 20 and 5, not 25). Form (3) also covers English ("1.5 million" gives 1000000 at original base). The evidence's second example for (1), "elfu moja na hamsini", is not used: the reader's code already reads it as 1050. No requirement, decision or design changes.
- The "eleventh-hour" question (T-014), settled by komy (Q-106): the reader reads ordinals above tenth used as ordinals ("the eleventh week" gives 11), but the idiom "eleventh-hour" yields no number, as frozen-set number-free sentence en-nf-009 ("The eleventh-hour repair saved the roof.") already expects; the frozen set stays unchanged. A good text using the idiom is therefore expected to be shown (TASK-007 AC3).
- From the sign-in fix's review notes (T-011, carried in handoff v006): sign-in stays in TASK-010's timed set with 4 plans waiting; planner code takes no lock on the send queue or sign-in code rows, and any later planner code that does keeps the existing order (send-queue row, then code row).

### Task order
Task still to run: TASK-010. TASK-004 to TASK-009 and TASK-011 to TASK-014 are done and merged (pull requests 15 to 20 and 24 to 27); they are not planned or run again. TASK-010 resumes from its deploy step, with all three database settings arriving in that deploy (so the sitting finishes with database error lines stopped, as komy's "Merge, then close gap (Recommended)" requires), once this packet is frozen, reviewed, approved and authorized and `pex.sh check-drift I-002` shows no drift from Base-sha 8c5f960 (S7); steps 12 to 18 of its sitting are not repeated, and the planner stays on throughout (komy, 2026-12-09); it does not wait for I-001's day-8 check (komy's v015 approval, 2026-12-08), and that check no longer ends the planner (komy's v018 approval). SLICE-002 is finished only when TASK-010 passes (Q-101 A).

## TASK-004 - The number reader reads the forms it is known to miss, without breaking the frozen set (done: merged as pull request 15, b9dd092; not to be rebuilt)
Owning-gate: 6
Links: SLICE-002, FR-003, NFR-006, CON-001, CON-004, RISK-003, RISK-012, ADR-004
Verification: VER-003, VER-013
Problem: SPIKE-002's reader passed its frozen set, but misreads or misses Swahili remainders under a scale word, ordinals above tenth, decimals under a scale word, English number words without a scale word and Swahili numbers below one hundred without a scale word. Each can let a wrong number reach a farmer or stop a good plan.
Actor: komy (as risk-owner) and the building team, before any farmer-facing check relies on the reader
Outcome: the reader returns the right numbers for every listed form in both languages, still reads every frozen-set sentence exactly, and stays standard-library code behind one function
Business-value: the safety check of every plan reads numbers however they are written (OUTCOME-001, RISK-003, RISK-012)
Risk-class: sensitive
Risk-class-rationale: a misread number lets unsafe plan text past the check; no page or data is touched
Smallest-viable-slice: new tests for forms (1) to (5) committed first, then the reader change, then the frozen-set run
Why-not-smaller: each form is a separate way a wrong number passes; leaving one out leaves that hole; the frozen-set run is what shows nothing else broke
Blast-radius: none for users; the reader is reachable from no page until TASK-007
In-scope: reader changes for forms (1) to (5), keeping the idiom "eleventh-hour" read as no number (Q-106); new reader tests; the narrowing of the one import test
Out-of-scope: the check itself, the NFR-006 set, any page, route, job or setting; any change to the frozen set, its shape test or SPIKE-002's evidence
Fixed-decisions: DEC-007 and ADR-004; design "Number reader" (own code, one function); Q-102 B (reader and its tests may change); Q-106 (ordinals above tenth are read; the idiom "eleventh-hour" yields no number; frozen set unchanged); delivery v003 "Carries" (forms (1) to (3) and "laki moja na tano" = 105000)
Delegated-choices: how the reader works; how "one" as a number is told from "one" as a pronoun, provided the tests carry both and each pronoun read as a number counts against good texts in TASK-007 AC3; how an ordinal in the idiom "eleventh-hour" is told from a real ordinal, provided AC3 and AC4 hold; new test layout; who writes the new sentences, provided they are committed before the reader change
Constraints: CON-001 (only the files Prohibited-paths (2) allows); CON-002 (no banned terms in code; sentence data kept outside .py files, as SPIKE-002 did); CON-004 (made-up sentences only); VER-205 (no outbound call)
Permissions-and-dependencies: none
Migration: none
Rollout: merged to main; first used by TASK-007's check
Rollback: revert the reader change; the frozen-set result stands as SLICE-001's record
Observability: none beyond the recorded results
Documentation: new evidence file: the new sentences' commit (before the reader change), counts per form and language, scored output per sentence, every correction with its confirmation, the Swahili reading of AC6, the frozen-set run, the git diff
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | New reader tests, committed before the reader is changed, hold made-up plan sentences with hand-written expected values: per form at least 5 sentences in each language where the form exists: (1) Swahili remainder under laki, elfu or milioni, including "laki moja na tano" = 105000; (2) ordinals above tenth used as ordinals, not inside an idiom ("eleventh", "twelfth", "twentieth", "twenty-first"; "hatua ya kumi na moja" = 11, "ya ishirini" = 20); (3) a decimal figure under a scale word ("elfu 1.5" = 1500, "laki 2.5" = 250000, "1.5 million" = 1500000); (4) English number words with no scale word, including teens and hyphenated and spaced compounds ("eight feeders" = 8, "twelve weeks" = 12, "eighteen" = 18, "twenty-five" = 25, "twenty five" = 25, "twenty-five thousand" = 25000), with at least 3 sentences where "one" is a number and 3 where it is a pronoun ("no one", "each one"; no number); (5) Swahili numbers below one hundred with no scale word read as one number ("kumi na mbili" = 12, "ishirini na tano" = 25, "kuku thelathini na sita" = 36); and per language at least 10 number-free sentences with words that contain a newly read number word inside them | VER-003 | the repository | the new sentences, made up | counts are minimums; the commit holding the sentences precedes every reader change (git history) | inspection of the committed sentences and history | tester (building team) |
| AC2 | Over every new sentence with numbers, in both languages, the changed reader returns exactly the expected numbers, in number and in value; over every new number-free sentence it returns none | VER-003 | test environment | AC1's sentences | 100 percent: zero missed, zero extra, zero wrong value | automated scored run | tester (building team) |
| AC3 | The existing scored tests over the frozen set f869375 (113 English and 113 Swahili sentences with numbers, 56 plus 56 number-free) pass unchanged with the changed reader, and apps/numreader/sentence_set/en.json, sw.json, tests/test_numreader_set.py and docs/evidence/SPIKE-002-evidence.md are byte-identical to original base | VER-003 | test environment (CI settings) | the frozen set | zero failures; zero changed bytes in those four files | the existing CI command and git diff | tester (building team) |
| AC4 | "The eleventh-hour repair saved the roof." (frozen-set en-nf-009) returns no number (Q-106), while "Move the birds on the eleventh day." returns one number, 11, and "The twelfth week starts laying." returns one number, 12; a Swahili sentence with an ordinal above tenth inside a phrase returns that ordinal; the reader still reads every multiplier and amount word of FR-003 ("half", "double", "a dozen", "nusu", "mara mbili") as at original base | VER-003 | test environment | AC1's sentences plus these | exact | automated test | tester (building team) |
| AC5 | `git diff --name-status <original base> <task head>` shows, among files existing at original base, modifications only to apps/numreader/reader.py, apps/numreader/__init__.py and tests/test_numreader_score.py, and the diff of tests/test_numreader_score.py touches only test_nothing_outside_the_package_imports_the_reader; the reader and its package import only the standard library; requirements.txt is unchanged by this task; the full existing suite and build checks pass | VER-013 | test environment (CI settings) | none | zero other modified, renamed or deleted paths; zero failures among the 462 original base test ids | git diff inspection and the existing CI command | tester (building team) |
| AC6 | Before the scored run, komy or a Swahili speaker he trusts reads every new Swahili sentence with its expected value (as Q-090) and records that it reads naturally and that the value is what the words plainly mean; an expected value or sentence changed after the first scored run is listed with the old and new value and the reason, and is confirmed before the re-score by komy or, for a Swahili sentence, by that reader; the reader's builder never confirms a correction | VER-003 | the repository and the task evidence | AC1's sentences and their history | every Swahili sentence read before it counts; every post-run change confirmed by a named person who is not the builder, otherwise the original value is scored; a disagreement with "laki moja na tano" = 105000 is S1 | inspection of the reading record and the set's history | product-owner (komy), with the tester |

## TASK-005 - A farmer with no account opens the planner, sees only the allowed fields and the notice, and gets a plain message when his inputs do not fit (done: merged as pull request 16, 55268a9; not to be rebuilt)
Owning-gate: 6
Links: SLICE-002, FR-001, FR-007, FR-009, FR-011, BR-005, BR-007, NFR-001, CON-001, CON-004, RISK-005, RISK-206, ADR-001, ADR-005, ADR-008
Verification: VER-001, VER-007, VER-009, VER-010, VER-020
Problem: a farmer who is not signed in needs a light two-language form that asks only fixed choices and numbers, tells him before he submits what happens to his answers, and refuses inputs that the rules cannot plan for, without asking the AI.
Actor: a farmer with no account, on a phone
Outcome: /planner/sw/ and /planner/en/ show the twelve fixed fields, the layers-only statement, the warning and the notice block above the submit button, set no cookie for a visitor, and turn away non-fitting inputs with the plain message and no AI request; a repeated submit never makes a second request
Business-value: the planner starts from what the farmer has, without identifying him, and he is told before submitting (OUTCOME-001, BR-005, BR-007)
Risk-class: standard
Risk-class-rationale: public pages with made-up wording on test copies; a wrong notice or a cookie would mislead or identify, so the criteria are exact
Smallest-viable-slice: the two form pages, the notice block, validation against the rule tables' ranges, and the form token claimed once
Why-not-smaller: without the notice the form cannot be shown (FR-011); without validation the AI could be asked to plan the impossible (FR-009); without the token claim a double tap makes two requests
Blast-radius: new public addresses on test copies only; production answers the "not available" page (TASK-009)
In-scope: form pages in both languages with the link to the other language; the hidden 256-bit form token; the notice block from the wording list with the Anthropic sentence chosen by the recorded arrangement; validation and the FR-009 message; counting invalid inputs; the token claimed by a unique insert before any request (design flow 2b), with a repeat showing the plan or the busy message
Out-of-scope: daily limits, harm-pause and monthly-pause messages on the form, the rights section, wording approval (SLICE-007)
Fixed-decisions: FR-001's field list and choices; FR-011's notice content and the Q-066 sentence; ADR-008 (arrangement record in the platform database with two values; sentence chosen by it); ADR-005 (no cookie for visitors; CSRF exempt only on the public planner POST addresses; form token claimed once); Q-105 (no cookie for any visitor, signed in or not; no read of `request.user` or the session); Q-071 (Swahili first)
Delegated-choices: page layout and markup; wording-list format; how the arrangement record is stored and set on test copies; how the privacy contact is read from the platform's existing privacy notice (it must be that contact)
Constraints: CON-001 (no existing page changes here); CON-004 (made-up wording; the English warning is komy's Q-057 text; Swahili texts are made up and marked unchecked); NFR-001 (100 KB first load); data handling policy (the token never in an address after the link page)
Permissions-and-dependencies: none
Migration: additive platform-database migration for the arrangement record and counters (shared with TASK-009); the planner database's first tables (shared with TASK-006)
Rollout: test copies with the switch on; production with it off
Rollback: redeploy the previous image; new tables stay unused
Observability: the invalid-inputs count (TASK-009)
Documentation: evidence of each criterion; the notice text as shown, both languages
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | A client with no session GETs /planner/sw/ and /planner/en/: status 200; the form's fields are exactly length, width, unit (metres or feet), county (Kenya's 47 counties), budget band (3 bands), target number of layers, water source (piped, borehole, rain tank, none), power (mains, solar, none), flock start, warmth of the area, ground and experience, each with exactly FR-001's choices including each "not sure"; no free-text, name, phone, exact-location or bird-type field; the page states it covers layers only; each page links to the other language | VER-001 | test copy (CI settings with the switch on for the test) | none | exact field and choice lists; zero extra fields | automated test listing form fields and choices | tester (building team) |
| AC2 | On both form pages, before the submit button, the notice block shows the wording-list entries word for word and names each FR-011 element: what is kept, the 30-day point and the 31-day latest, no platform copy anywhere after 31 days (backups, recovery archive and logs included), what counts as a visit, the 7-day limit for internet addresses in logs, Anthropic's Claude outside Kenya, no name or phone asked, the lawful basis, his rights and the platform's existing privacy contact; with the arrangement record set to standard keeping, the English notice contains komy's Q-066 sentence word for word; set to zero retention, it shows that slot's entry instead and not the Q-066 sentence; no sentence says or implies that Anthropic's copy is gone within 31 days or that Claude uses a "shortest" setting | VER-020 | test copy | made-up wording list, both arrangement values | exact text match; zero forbidden statements | automated test on the rendered page | tester (building team) |
| AC3 | Submits with a length, width or target number of layers below the rules' minimum, above their maximum, or (for layers) not a whole number, and land or budget band that cannot fit the smallest house the rules allow, each get the FR-009 plain message in the page's language, create no plan row, and the stand-in records no request; each counts once as an invalid input | VER-009 | test copy with the stand-in | made-up rule tables with made-up ranges; one fixture per case per language | zero plans; zero stand-in requests; count equal to the number of such submits | automated test | tester (building team) |
| AC4 | A client with no session, and each visitor state of tests/test_content_reader_cookies.py (half-finished sign-in, expired or revoked sessions, ended party, unknown session cookie, signed-in parties), gets on GET of both form pages and on the submit POST zero Set-Cookie headers, signed in or not (Q-105; no comparison with Learn); the planner's handling of these requests reads neither `request.user` nor the session's contents (how the session middleware is kept from saving or refreshing on planner addresses is delegated, provided it reads neither); the cookies of every non-planner address are unchanged (tests/test_content_reader_cookies.py passes unchanged); planner pages load no outside resource and carry the same-origin referrer policy | VER-001 | test copy | the visitor states built with the existing factories, unchanged | zero Set-Cookie headers per state and request; zero reads of `request.user` or session contents by planner code | automated test on the response headers per state; automated test that fails on any read of `request.user` or the session's contents during planner handling (for example by instrumenting both for the test) | tester (building team) |
| AC5 | Each form page's first load, the page and every resource it loads, is at most 100 KB, in both languages | VER-010 | test copy | none | at most 100 KB each | page-weight measurement | tester (building team) |
| AC6 | Two submits carrying the same form token, sent one after the other and sent at the same moment, produce exactly one plan row and exactly one stand-in request; the second shows the plan, or the busy message while the first runs | VER-007 | test copy with a slowed stand-in | made-up valid inputs | exactly one plan and one request per token | automated test, sequential and simultaneous | tester (building team) |

## TASK-006 - The preliminary plan carries only rule numbers, the warning and both notes, and follows every extra answer (done: merged as pull request 17, c757f73; not to be rebuilt)
Owning-gate: 6
Links: SLICE-002, FR-002, FR-015, FR-016, BR-001, BR-002, BR-003, BR-008, NFR-001, CON-004, CON-005, RISK-001, RISK-002, RISK-004, RISK-008, RISK-011, RISK-013, ADR-003, ADR-004
Verification: VER-002, VER-016, VER-025, VER-026, VER-027
Problem: every number a farmer sees must come from checked rule tables, and the plan must show the warning, the structure note and the county note, cope with too many layers, no water or no power, and use each extra answer only through the rules.
Actor: a farmer with valid inputs on a test copy
Outcome: for every made-up fixture the preliminary plan shows a deep-litter house with its size and birds, the four sketch elements with sizes, feed and water amounts and a step outline, every number equal to the rule outputs, the warning in both languages, the structure note and the county note, and the "approximate" label for each unchecked table
Business-value: the plan's numbers are the rules' numbers (OUTCOME-001, BR-002)
Risk-class: sensitive
Risk-class-rationale: people may build from plans; the tables are made up on test copies, but the code that turns tables into plan numbers is what launch will run
Smallest-viable-slice: the rule-table loader with versions and fingerprints, the rule engine, the plan page from slot-filled stand-in text, and the fixture sets
Why-not-smaller: FR-015 and FR-016 change the plan's numbers; leaving them out leaves the AI or the builder to decide them
Blast-radius: test copies only; made-up tables
In-scope: made-up tables for every kind of number a preliminary plan carries, each with version, fingerprint and checked flag; the rule engine; FR-015 and FR-016 behaviour; the plan page with warning, structure note, county note and "approximate" labels; storing each result's table versions and fingerprints; a build test that fails on a gap in any table; a sketch drawn by planner code from rule numbers
Out-of-scope: sign-off records and their startup checks (later slices); materials quantities and the drawing of the final design (SLICE-003); the check itself (TASK-007)
Fixed-decisions: ADR-003 (one comma-separated table per kind of number, version and fingerprint, unchecked on test copies with the matching label; rule engine the only source of numbers; refuses out-of-range inputs before any request); ADR-004 (numbers enter Claude's text only through named slots filled by the platform; fixed texts added by the page, never part of Claude's text); FR-002 (deep litter only, no cages); Q-057 (English warning text)
Delegated-choices: table columns, version numbering and fingerprint method; the made-up values; the sketch's look within NFR-001; fixture count beyond the minimums
Constraints: CON-004 (made-up tables, labelled unchecked); CON-005 (no image, drawing or layout from the reference images; no image assets); NFR-001
Permissions-and-dependencies: none
Migration: planner-database tables for plans (inputs, rule outputs, result text with table versions and fingerprints, token hash, state, last visit, running attempt and its start); no identity column
Rollout: test copies with the switch on
Rollback: redeploy the previous image; drop the test copies' planner database (made-up plans only)
Observability: none beyond counts (TASK-009)
Documentation: evidence: the fixture sets, plan output per fixture against rule outputs, the label checks, komy's inspection notes
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | For at least 10 made-up input sets per language, including FR-002's example (10 m by 6 m, Nakuru, KES 200,000 to 500,000, 300 layers, borehole, solar, birds ready to lay, warm, flat and dry, first time), with a stand-in that returns slot-only text, the shown plan contains exactly one deep-litter house with its size and number of birds, a sketch placing the feed store, water point, manure shed and clean-entry point with sizes, feed and water amounts and a step outline; names no cages; every number on the page equals a rule output, a step number or the farmer's own answer; the warning shows in English (komy's Q-057 text word for word) and in Swahili, with the structure note; and the stored result records the version and fingerprint of every table used | VER-002 | test copy with the stand-in | made-up tables and inputs | exact match per fixture | automated test | tester (building team) |
| AC2 | Too-many-layers fixtures plan for the most layers the rules allow and show the reason; water "none" fixtures show the rules' water storage amount and the water-source-first message; power "none" fixtures show no element that needs power and say so | VER-025 | test copy with the stand-in | at least 2 fixtures per case per language | exact match to rule outputs | automated test; komy inspects the messages | tester (building team); inspection by product-owner |
| AC3 | Over fixtures covering every choice of flock start, warmth, ground and experience, including each "not sure" and day-old chicks with power "none", every plan number equals the rule outputs for those inputs; changing only the experience answer changes no number; sloping and wet ground add the drainage-check note; no plan has a foundation or raised-floor design or names a warmth method the rules do not name | VER-027 | test copy with the stand-in | at least one fixture per choice per language | exact match; zero numbers changed by experience | automated test; komy inspects sample plans | tester (building team); inspection by product-owner |
| AC4 | Every preliminary plan in AC1 to AC3 shows the county note in English and Swahili and no siting distance | VER-026 | test copy with the stand-in | AC1 to AC3 fixtures | every plan; zero siting distances | automated test | tester (building team) |
| AC5 | With a table set as unchecked, every plan using it shows that table's "approximate" label from the wording list (for the budget-to-birds table, "approximate; check costs locally"); with the same table set as checked, no label shows | VER-016 | test copy | one table toggled | exact | automated test | tester (building team) |
| AC6 | A build test fails when a made-up table has a gap (an input combination in range with no row) and passes on the complete tables; the rule engine refuses an out-of-range input before any request | VER-002 | test environment (CI settings) | a made-up gapped table used only in the test | fails on the gap; passes otherwise | automated test | tester (building team) |
| AC7 | komy inspects at least 5 sample plans per language (screenshots or the page) and records that each shows the listed elements, the warning, both notes and no cages, and that the sketch is drawn from the plan's sizes and resembles none of the reference images | VER-002 | test copy | AC1 fixtures | every sample inspected and recorded | product-owner inspection | product-owner (komy) |

## TASK-007 - Claude's words are checked before a farmer sees them, through one client that sends only allowed fields and never leaves a test copy (done: merged as pull request 18, 0b9c090; not to be rebuilt)
Owning-gate: 6
Links: SLICE-002, FR-002, FR-003, FR-007, NFR-002, NFR-006, CON-002, CON-003, CON-004, RISK-003, RISK-007, RISK-011, RISK-012, RISK-013, RISK-203, RISK-208, ADR-004, ADR-006
Verification: VER-003, VER-023, VER-007, VER-205, VER-202, VER-011
Problem: Claude may write numbers or advice the rules did not give, in figures or words in either language; the planner must withhold such text, call only Claude with only allowed fields, never reach Anthropic from a test copy, and keep the rest of the site responsive while plans wait.
Actor: a farmer submitting valid inputs on a test copy; komy as risk-owner
Outcome: bad stand-in text in every FR-003 category is never shown and the farmer sees the busy message; good text is shown; the NFR-006 starting set runs in the build; requests hold only allowed fields; at most 4 run at once; nothing leaves the copy
Business-value: the safety check that stands between Claude and the farmer (OUTCOME-001, RISK-003, RISK-007)
Risk-class: sensitive
Risk-class-rationale: this check is the guard against unsafe advice reaching farmers
Smallest-viable-slice: the planner client with the stand-in, the reply layout and slot filling, the check (reader from TASK-004, word lists, money-path pattern), the concurrency limit and time budget, and the NFR-006 starting set
Why-not-smaller: each FR-003 category is a separate way unsafe text passes; without the concurrency limit, waiting plans could fill the web process (RISK-203)
Blast-radius: test copies only; the stand-in replaces Claude everywhere
In-scope: one planner client, Anthropic only, the real path behind it never configured with a key, client library retries off, the stand-in on every copy (fixed, slowed, silent, refusing and erroring replies); request builder; reply layout parse and slot fill; the check; HTML escaping; withheld text not retried; at most 4 calls at once across processes with the busy message beyond; 90-second budget; counting requested, withheld, not made and turned away by concurrency; the plan-time histogram with no plan id; made-up word lists (medicine, vaccine product, dose, diagnosis, structural, siting-distance, warmth-method), marked unchecked; the NFR-006 starting set in the build
Out-of-scope: refusal classes, the short-failure retry and alerts (later); real Claude, SPIKE-003, model choice; word-list sign-off
Fixed-decisions: ADR-004 (layout, slots, reader, lists, money-path pattern by reference; withhold unless each number equals a rule output, step number or own answer); ADR-006 (4 at once, 90-second budget, library retries off, stand-in on test copies); DEC-011 and ADR-008 (Messages requests only; no Files, Batch or Safeguards; no Covered Model configured); design "Stack selection" (Anthropic's Python library)
Delegated-choices: layout markers, slot syntax and prompt wording; the concurrency mechanism across processes; per-call timeout within the budget; stand-in design; the made-up list contents; the starting set's texts within AC3
Constraints: CON-002 (no banned term spelled in planner code or templates; the money-path pattern imported by reference); CON-003 (Anthropic only); CON-004 and RISK-208 (no key anywhere; no outbound connection); RISK-203
Permissions-and-dependencies: one new runtime dependency: Anthropic's Python library, pinned to one exact version by one added line in requirements.txt (design v002 "Stack selection", approved); no key and no network use on any copy
Migration: none beyond the counters (TASK-009)
Rollout: test copies with the stand-in; production with the switch off and no key
Rollback: redeploy the previous image
Observability: counts (requested, withheld, not made, turned away by concurrency); plan-time histogram with no plan id; warnings never hold an input, token or address
Documentation: evidence: the bad and good fixtures per category and language with results, the NFR-006 starting-set report per language, the recorded stand-in requests, the no-outbound test, the concurrency run, the timing report
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | With a stand-in returning, per language, a wrong number written in figures, in English words, in Swahili words, mixed and as an amount word, and in each of TASK-004's forms (1) to (5); a number of an open kind; a wrong equipment count; a structural specification; a siting distance; a warmth method the rules do not name; a medicine name; a vaccine product name; a dose; a diagnosis; a banned payment or messaging-app term; a reply whose layout or slot names do not parse; or a failing, erroring or silent stand-in: the farmer sees only the busy message, no part of the text, no plan row remains, and the outcome counts as withheld (failed check) or not made (no answer, error, refusal) | VER-003 | test copy with the stand-in | at least one fixture per category per language | zero bad texts shown; counts exact | automated test | tester (building team) |
| AC2 | With a stand-in returning correct rule numbers written in figures, in words and mixed in both languages, step numbers, the farmer's own answers repeated back, and "plan your vaccinations with a vet", the plan is shown; markup in the stand-in's text appears HTML-escaped | VER-003 | test copy with the stand-in | at least one fixture per case per language | every good fixture shown; zero unescaped markup | automated test | tester (building team) |
| AC3 | The NFR-006 starting set, committed before the check's first scored run and run by the build, holds per language at least 20 bad and 20 good texts, of which at least 5 bad and 5 good carry their numbers in words or mixed forms; every AC1 category appears among the bad texts at least once per language; for each of TASK-004's forms (1) to (5), in each language where it exists, one bad text carries a wrong number written that way and one good text a right number written that way; across the good texts every choice of the four extra inputs appears at least once; the English good texts include one with "eleventh-hour"; the build fails when the result misses the tolerance | VER-023 | test environment (CI settings) | the set, made up | 100 percent of bad texts withheld and at most 10 percent of good texts withheld, per language; the report lists each withheld good text (the "eleventh-hour" text is expected to be shown, Q-106) | automated run reporting shares per language | tester (building team); review by risk-owner |
| AC4 | Every request the stand-in records over AC1 to AC3 and TASK-006's fixtures holds only the twelve allowed inputs, the language and the rule outputs, with no token, address, account, session, user identifier or metadata; the configured AI service is Anthropic's Messages API only, with library retries off and no Files, Batch or Safeguards feature and no Covered Model | VER-007 | test copy with the stand-in | the fixture sets | zero disallowed fields; exactly one configured service | automated test over recorded requests; inspection of the client configuration | tester (building team); inspection by data-owner |
| AC5 | No settings module in the repository holds or defaults an Anthropic or other AI key; under the test settings and every test-copy settings module (local, staging, hosted staging) the client uses the stand-in and no key is configured; an automated test that blocks and records every outbound connection submits plans through the full flow and records none; requirements.txt differs from original base by exactly the one pinned line | VER-205 | test environment and each local test copy | none | zero keys; zero outbound connections; one added line | automated test; inspection of settings by name only | data-owner (komy), with the tester |
| AC6 | On a local copy started from the unchanged compose web command with the thread values in its environment (2 workers), with the stand-in delayed 60 seconds: 4 planner submits hold; a fifth, on either worker, gets the busy message within 2 seconds and counts as turned away by concurrency; a stand-in that never answers ends in the busy message no later than 95 seconds after the submit, counted as not made, with no retry | VER-202 | local copy, PostgreSQL 16, no outbound connection | made-up inputs | exactly 4 running; fifth turned away within 2 seconds; budget end within 95 seconds | timed automated run with the slowed stand-in | tester (building team) |
| AC7 | With the stand-in delayed by a recorded made-up distribution between 10 and 55 seconds, at least 40 plans are timed from submit to page; each time is recorded in the plan-time histogram with no plan id, and the 95th percentile is reported against NFR-002's 60 seconds | VER-011 | test copy | made-up inputs | every plan timed and recorded; a 95th percentile above 60 seconds is reported to the lead, not a stop (NFR-002 is a should; Q-025 open) | timed automated run | tester (building team) |

## TASK-008 - The farmer comes back by private link; only his own visits move the clock; plans are gone 30 days after the last visit; no link or answer reaches a log (done: merged as pull request 19, 6e967f8; not to be rebuilt)
Owning-gate: 6
Links: SLICE-002, FR-004, FR-006, NFR-001, NFR-003, NFR-004, BR-005, CON-004, RISK-005, RISK-010, RISK-014, RISK-201, ADR-002, ADR-005, ADR-014
Verification: VER-004, VER-006, VER-010, VER-012, VER-201
Problem: the farmer returns without an account through a link that cannot be guessed, while link previews, help openings and expired links must not keep a plan alive, and neither links nor answers may reach a log.
Actor: a farmer holding his private link; programs that fetch links; komy opening a link a farmer sent for help
Outcome: the link opens a light page; "Open my plan" shows the plan and moves the last visit; nothing else moves it; unknown, deleted and mistyped links show the same expired page; the hourly job deletes plans 30 days after the last visit in every switch state; no captured log line, error email or event-log row holds a made-up token or answer
Business-value: the 30-day promise and the no-link-in-logs rule hold (OUTCOME-001, BR-005)
Risk-class: sensitive
Risk-class-rationale: privacy promises to farmers; a leak or a late deletion breaks the notice
Smallest-viable-slice: the link page with "Open my plan" and "Open for help", the last-visit rule, the hourly deletion and stopped-attempt sweep, the token scheme, and the log controls
Why-not-smaller: each part keeps one promise in the notice (FR-004, FR-006, NFR-004, ADR-005)
Blast-radius: test copies only; made-up plans
In-scope: the plan link `/planner/<lang>/p/<token>/` (GET only) and the fixed POST addresses for open and help with the token in the body; the expired page; the fixed 200 answer for unmatched paths under /planner/; the last-visit rule; the hourly job (deletion of plans past 30 days, clearing of "writing" attempts older than 5 minutes, counted once as not made, with a run row), running in every switch state, watched by the existing heartbeat; the 256-bit token stored only as its SHA-256 hash; the redaction filter on Django's request and security loggers, the client library's logs at warning, error emails free of tokens and answers
Out-of-scope: confirm, delete-now and rights section (SLICE-003); remakes and held results (SLICE-006); the hosted log inventory (TASK-010)
Fixed-decisions: ADR-005 (light page, token in POST bodies, only "Open my plan" moves the last visit here, help changes nothing, 200 for every answer, redaction filter); ADR-002 (hourly job, no backup of the planner database, deletion never waits for a running request); ADR-014 (jobs and filter run in every switch state); FR-004 "Last visit, stated once"; F-015 as settled in "Slice-wide fixed decisions and carried items"
Delegated-choices: page layout; how help is offered; job internals and batch size; how the error-email outcome is reached
Constraints: CON-004; data handling policy (tokens redacted in evidence); NFR-001
Permissions-and-dependencies: none
Migration: none beyond TASK-006's tables; one job entry in apps/core/jobs.py (ADR-015)
Rollout: test copies; the job runs on every copy, production included, whatever the switch
Rollback: redeploy the previous image; remove the job entry
Observability: the job's run row (numbers deleted and cleared); the existing heartbeat
Documentation: evidence of each criterion with tokens as hash prefixes only; the log capture method and search terms
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The shown plan carries its private link; GET of the link answers 200 with a light page naming only the planner and the buttons "Open my plan" and "Open for help", no plan content, and records nothing; "Open my plan" (POST, token in the body) shows the plan; "Open for help" shows what the farmer would see and changes nothing; unknown, deleted and mistyped tokens, and paths under /planner/ that match no planner address (characters after the final slash, an unknown language segment), all answer the same 200 expired page; no page after the link page carries the token in an address | VER-004 | test copy with the stand-in | made-up plans | exact statuses and pages; zero tokens in addresses | automated test | tester (building team) |
| AC2 | With a moved clock, a plan's last visit moves to the moment of the submit that made it and of each "Open my plan" press, and does not move for a GET of the link, a fetch made the way messaging-app link-preview programs make it, an "Open for help" press, any request after deletion, or a restore of the platform database as the existing restore drill makes it on a test copy | VER-004 | test copy with a moved clock | made-up plans | exact last-visit values after each step | automated test | tester (building team) |
| AC3 | With a moved clock, after the hourly job runs: no plan whose last visit is more than 30 days before the run remains, and plans inside 30 days remain; a "writing" attempt older than 5 minutes is cleared (row deleted, counted once as not made) by the sweep or by a repeat submit or press, while one younger stays; the job completes in the switch-off state as well; its run row records the numbers; with the job stopped, the existing heartbeat alerts once 3 hours pass without a completed run | VER-006 | test copy with a moved clock | made-up plans aged around 30 days and stopped attempts | zero plans past 30 days after a run; zero kept stopped attempts older than 5 minutes after a run; alert at 3 hours | automated test | tester (building team) |
| AC4 | Each token holds 256 random bits and only its SHA-256 hash is stored; 100,000 random made-up links tried against a copy holding made-up plans find no plan, and each gets the expired page | VER-012 | test copy | made-up plans | zero plans found; zero stored tokens in clear | automated test; inspection of how tokens are made | tester (building team); inspection by architect |
| AC5 | On a local copy with the switch on, a scripted run submits plans, opens, presses, mistypes, uses the unmatched paths of AC1, lets plans expire, and forces an unhandled error on a planner POST, with the copy running the one new local-only settings module Prohibited-paths allows (DEBUG off, ADMINS set to a made-up address, Django's file-based email backend `django.core.mail.backends.filebased.EmailBackend` writing to a directory the run collects after it ends); the captured Django, gunicorn (and Caddy, where the local copy runs it) output and every email file in that directory are searched for the made-up tokens and answers; the run is repeated with the switch off after made-up plans exist, where every planner address answers the same 200 not-available page; the evidence records the settings module's full text, the number of email files collected, and that no existing settings module under config/settings/ sets ADMINS | VER-201 | local copy started from the unchanged compose web command, its DJANGO_SETTINGS_MODULE set to the new local-only module, PostgreSQL 16 | made-up plans, tokens and answers | zero matches in every log line and email file; at least one collected email file is the error report of the forced error (otherwise the outbox was not read and the run is invalid, not passed) | automated run, collection of the email directory, and search | tester (building team); inspection by data-owner |
| AC6 | The link page and the plan page each load at most 100 KB at first load, in both languages | VER-010 | test copy | made-up plans | at most 100 KB each | page-weight measurement | tester (building team) |
| AC7 | Planner requests in AC1 to AC5 add no row to the platform's event log or access log, and no planner warning or log line holds an input, token or internet address | VER-201 | test copy | made-up plans | zero rows; zero such lines | automated test reading the logs and tables | tester (building team) |

## TASK-009 - The link and tab appear only with the switch on, fit beside I-001's, komy sees counts only, and the platform stays as it was (done: merged as pull request 20, 5c2df1c; not to be rebuilt)
Owning-gate: 6
Links: SLICE-002, FR-001, FR-012, FR-013, BR-005, BR-009, NFR-002, CON-001, CON-002, CON-006, RISK-203, RISK-207, ADR-001, ADR-006, ADR-014, ADR-015
Verification: VER-001, VER-204, VER-022, VER-013, VER-202, VER-211
Problem: farmers and signed-in roles need a way in, beside I-001's "Learn", without breaking any existing page or test; production must stay closed; komy needs counts without ever seeing a plan; and the thread values must come back with the planner without harming the platform.
Actor: farmers on the front page; signed-in helpers, suppliers, pickup agrovets and komy; komy reading counts
Outcome: with the switch on, the front page shows "Farm planner" after I-001's entries and every role's menu shows its planner tab after "Learn"; both fit at the checked widths within ADR-015 v005's two limited blocks; with the switch off nothing of the planner shows, the shared pages look exactly as at original base, and every planner address answers the not-available page; komy's planner page shows daily and monthly counts and no plan; plans made in signed-in sessions hold no identity; every existing test passes; the web process runs with threads from its environment
Business-value: the planner is reachable without changing the platform (OUTCOME-001, CON-001)
Risk-class: standard
Risk-class-rationale: edits shared existing pages, the shared style file included, under ADR-015 v005's limits; production stays closed by default and its pages unchanged while the switch is off
Smallest-viable-slice: the link and tab lines, the planner marker and the two fit blocks, the switch, komy's counts page, the counters, and the thread values in the environment
Why-not-smaller: without the switch production would open the planner (BR-009); without the fit blocks the link and tab do not fit (S4 under v009, T-020); without the width checks a narrow phone could lose a link
Blast-radius: every visitor of the front page and every signed-in role's menu on copies with the switch on, where every role's wide-screen tabs become slightly tighter and the front page's brand and links slightly smaller up to 479 pixels (E-3, Q-107 (a), design v006); production unchanged while the switch is off
In-scope: the "Farm planner" link in the section bar with its own display rule (shown below 860 pixels too), opening /planner/sw/; one tab per role's menu (komy's opening komy's planner page at /komy/planner/, the others /planner/sw/); the planner marker line in templates/web/landing.html and templates/web/_nav.html; the `@media (min-width:1152px)` tab-fit block in templates/web/_styles.html and the `@media (max-width:479.98px)` block in templates/web/landing.html, within Prohibited-paths (1)(a) and (b); the production switch off by default; komy's planner page behind the existing back-office sign-in, second factor and komy check, showing daily and monthly counts (requested, withheld, not made, turned away by concurrency, invalid inputs); counters in the platform database; the thread and timeout values through the web process's environment on local copies
Out-of-scope: any edit to I-001's lines other than the line-136 insertion of Q-104; any existing line of templates/web/_styles.html; anything in _styles.html or landing.html beyond the two blocks of Prohibited-paths (1)(a) and (b); hiding or rewording anything (the brand tagline included; Q-107 (a)); any other existing page; komy's actions (later slices); alerts; production deployment
Fixed-decisions: ADR-015 v005 (own lines only, own display rule, the planner marker, the two limited fit blocks selecting only through the marker with `~`, ordering rule, VER-211's checks, stop on failure), under komy's allowance E-3 and Q-107 (a), with komy's architect reading for landing.html line 136 (Q-104: insertion before `</nav>`, existing characters byte-identical); ADR-014 (switch off by default; with it off, no link, tab, form or plan, every planner address the same 200 page, jobs and filter running, komy's page available); ADR-001 and FR-013 (no identity read or stored); ADR-006 and SPIKE-004's route (2 workers, 8 threads, 120 seconds through the environment; compose file and deploy-files test unchanged); Q-071; Q-103 (answered A: the build's tests run with the switch off; planner tests switch it on)
Delegated-choices: how the link, rule, marker and tab lines are written (selectors and class names within ADR-015's limits as in design v006, icons; labels from the wording list); exact fit values at or above the floors; whether and how the work in progress at 1b63e92 is reused; the browser automation tool; which second browser engine (WebKit or Firefox, as the machine provides); how the switch is read; counter layout; back-office labels
Constraints: CON-001 (only ADR-015 v005's files, own lines plus Q-104's line-136 insertion and the two blocks of Prohibited-paths (1)(a) and (b), named there as the packet's explicit allowance; existing tests unchanged except Prohibited-paths (2)); CON-002 and CON-006 (the existing no-fee and money-path build checks pass on planner code); RISK-207; S4 as reworded
Permissions-and-dependencies: none
Migration: additive platform-database migration for the counters
Rollout: test copies with the switch on; production receives the release with it off
Rollback: redeploy the previous image; turning the switch off hides the planner and every fit rule at once; deleting the `_styles.html` block, the marker lines and I-002's other lines returns those files to original base and leaves I-001's as approved; remove the thread values from the environment
Observability: the counts on komy's planner page
Documentation: evidence: screenshots per width and engine, the switch-off and switch-on recordings of AC7 and AC2 with the original base recording, the diff of the three templates (added lines only, except the one line-136 insertion of Q-104 with its byte comparison), the switch-off checks, komy's page, the suite runs, the process inspection
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | With the switch on: the front page's section bar lists the four existing entries and "Learn" exactly as tests/test_content_learn_links.py fixes them, in order, then "Farm planner" opening /planner/sw/; every role's menu (komy after the second factor, helper, supplier, pickup agrovet), in both placements, lists its existing entries and "Learn" exactly as that file fixes them, then the planner tab (komy's opening /komy/planner/, the others /planner/sw/); following each with no session or as that role reaches its page with status 200; only "Learn" carries the class `lp-learn`; `git diff <original base>` of templates/web/_nav.html shows added lines only; `git diff <original base>` of templates/web/landing.html shows added lines plus exactly one changed line, original base's line 136, whose new version contains no line break and equals original base's line 136 with I-002's text inserted immediately before the closing `</nav>` (deleting that text gives back original base's line 136 byte for byte, I-001's Learn link included; Q-104) | VER-001 | test copy | the existing factories, unchanged | exact lists; zero removed or changed lines in _nav.html; in landing.html zero removed or changed lines other than line 136, and zero changed bytes of original base's line 136 outside the one insertion point | automated test, git diff and a byte comparison of line 136 with the inserted text removed | tester (building team) |
| AC2 | Width check with the switch on, in a real browser (VER-211 (4) and (5)): on the front page at 320, 360, 420, 421, 428, 430, 440, 460, 472, 479, 480, 600, 800 and 1280 CSS pixels, "Learn", "Farm planner" and "Sign in" are on screen without sideways scrolling (page scroll width not above the window, "Sign in" wholly inside it) and the four existing section links show or hide as at original base; the computed `font-size` of the brand and of the section-bar links is at least .8rem from 320 to 479 and equal to original base's from 480; on each role's signed-in page (komy after the second factor, helper, supplier, pickup agrovet) at 360, 600, 800, 1151, 1152 and 1280 CSS pixels, every menu entry, the planner tab included, is on screen without sideways scrolling in the placement shown at that width (bottom bar below 1152, tabs from 1152), with the tab links' computed side padding at least .4rem, icon gap at least .25rem and font size at least .8rem from 1152, and equal to original base's at 1151 and below; at every switch-on width each planner marker has computed `display:none` and no layout box, and where no fit block applies (front page from 480, menus at 1151 and below) removing the marker elements from the rendered page changes no top-bar or menu element's box; the front-page cases are repeated in a second browser engine (WebKit or Firefox beside Chromium) | VER-211 | local copy with made-up roles; Chromium and a second engine the machine provides; the original base values from AC7's recording | made-up roles | all items visible at each checked width; zero sideways overflow; values at or above floors where a block applies and exactly equal to original base where none applies; zero marker boxes; zero box changes on marker removal; any failure is S4 | (also serves VER-001's width part, as in v009) screenshots and a scripted recording per width and engine of each element's box and computed `display`, `font-size`, `padding` and `gap`, a horizontal-overflow check and the marker-removal comparison | tester (building team) |
| AC3 | With the switch off (its default, and the value under production settings): the front page and every menu show no planner link or tab; every planner address, GET or POST, in both languages, including a plan link of an existing made-up plan, answers the same 200 not-available page, reads nothing from the request, counts nothing and makes no stand-in request; komy's planner page stays available to komy; the hourly job still runs | VER-204 | test environment with production settings and with test settings | made-up plans | identical page for every address; zero counts and requests | automated test | tester (building team) |
| AC4 | Plans made from signed-in made-up sessions of each role hold no account, party, phone, role or session id; as made-up komy, no back-office or admin page lists, searches or opens a plan, its answers, text or link; komy's planner page shows daily and monthly counts equal to the known numbers of a made-up run (requested, withheld, not made, turned away by concurrency, invalid inputs) and nothing else about any plan | VER-022 | test copy with the stand-in | made-up sessions and a scripted run with known outcomes | zero identity fields; zero plan views; counts exact | automated test | tester (building team) |
| AC5 | The full existing suite and build checks run with the existing CI command at original base (run 1) and at the slice's final head (run 2): every one of the 462 original base test ids that passes in run 1 passes in run 2, none missing, skipped or deselected; `git diff --name-status <original base> <final head>` shows, among files existing at original base, modifications only to the files Prohibited-paths allows, and in tests/ only the one allowed test | VER-013 | test environment (CI settings, PostgreSQL 16) | the existing synthetic CI data, unchanged | zero failures among original base test ids; zero other modified paths; no re-run | the existing CI command twice and git diff | tester (building team) |
| AC6 | A local copy started from the unchanged compose web command with the thread and timeout values only in its environment reports the threaded worker type, 2 workers, 8 threads and a 120-second timeout (or the values chosen within ADR-006, reported as such); the full existing suite passes with the values present; a threaded run of at least 2,000 requests from at least 16 clients over at least 2 minutes, mixing planner submits on the slowed stand-in with GET /, sign-in steps, Learn pages and group-buying pages, shows no server error, traceback, worker timeout or restart, and each non-planner request returns the status it returns one at a time | VER-202 | local copy, PostgreSQL 16, no outbound connection | made-up helpers, numbers, orders and inputs | exact values; zero failures; zero such log lines; zero status differences (otherwise S10) | inspection of the running process; automated runs | tester (building team) |
| AC7 | Shared-style limits and the switch-off look (VER-211 (1) to (3)): `git diff <original base>` of templates/web/_styles.html shows added lines only, all immediately before `</style>`, forming exactly one `@media (min-width:1152px)` block with at most one comment line; of templates/web/_nav.html added lines only, the marker line first; of templates/web/landing.html added lines plus AC1's line-136 insertion, its added style lines being the planner link's display rule and exactly one `@media (max-width:479.98px)` block; an automated test in a new file reads I-002's added style lines and checks that every selector of the two blocks starts from the marker class through `~`, none contains `:has(`, `:is(`, `:where(` or another functional pseudo-class, only the properties of Prohibited-paths (1)(a) and (b) appear, each value is at or above its floor, the bounds are exactly `min-width:1152px` and `max-width:479.98px`, I-001's separate `max-width:420px` rule is byte-identical to the original base, and the marker and planner classes appear only in the planner's own partials; with the switch off, in a real browser at 320, 360, 420, 421, 479, 480, 600, 800, 1151, 1152 and 1280 CSS pixels, on the front page and each role's signed-in page, every top-bar and menu element (brand, section-bar links, "Sign in", tabs, bottom-bar entries, chip, "Sign out") has the same box and computed `display`, `font-size`, `padding` and `gap` as the same recording made from a clean scratch checkout of original base with the same made-up data | VER-211 | local copy and a clean scratch checkout of original base 7d076b3, same made-up roles and data, Chromium | made-up roles and data | zero removed or changed lines outside AC1's insertion; zero selector, property, bound or floor violations; switch-off recording equal element for element; any failure is S4 | git diff (the diff part also supports VER-013 with AC5), an automated test in a new file, and a scripted browser recording compared with the original base recording | tester (building team) |

## TASK-011 - The planner's migrations match its models, so no migration check and no future makemigrations would drop the plan table (done: merged as pull request 24, 1edc74c; record T-026; not to be rebuilt)
Owning-gate: 6
Links: SLICE-002, FR-004, FR-006, CON-001, CON-004, RISK-014, ADR-002, ADR-008
Verification: VER-013, VER-006
Problem: at Base-sha, Django's migration check believes the plan model was removed (it sits in the planner's own model registry) and that the arrangement record's id differs from its migration. Every deploy warns about it, and anyone who runs makemigrations as it stands, then migrates, drops the planner's plan table on that copy. The existing build does not catch it. The design's recovery path (an empty planner database rebuilt from migrations, data-and-risk "Backup, restore and recovery") also relies on migrations and models agreeing.
Actor: the building team and komy, deploying the planner to the hosted copy (TASK-010) and later copies
Outcome: at the final head the migration check finds no change for any app, no migration drops, renames or changes a table or column in either database, a planner database built from migrations alone has exactly the model's tables and columns, an existing planner database keeps every row through the upgrade, and the deploy prints no planner migration warning
Business-value: plans are not lost by a routine step, and the planner database can be rebuilt from migrations as the design's recovery requires (ADR-002, RISK-014)
Risk-class: sensitive
Risk-class-rationale: touches the planner's schema history; a wrong change drops the plan table on every copy that runs it; made-up data only
Smallest-viable-slice: remove the two differences the check reports, without any database change, plus a test that fails whenever models and migrations disagree
Why-not-smaller: leaving either difference keeps the check failing and the drop one command away; without the test the next model change brings it back unnoticed, since the existing check covers the content app only
Blast-radius: the planner's migration history and model declarations on every copy; production has no planner database yet; no page changes
In-scope: the change that makes models and migrations agree for the plan model and the arrangement record; at most new planner migrations, none of which drops, renames or alters a table or column in either database; a new test file that runs the migration check for the planner app and fails on any detected change; the upgrade and fresh-build runs of AC3 and AC4
Out-of-scope: any change to merged migrations 0001 to 0004; any table, column, index or constraint change in either database; any change to the router's placement of models; any existing test that is not I-002's own, tests/test_content_reader_trace.py and tests/test_content_backoffice.py included; the hosted copy (TASK-010 deploys it)
Fixed-decisions: ADR-002 (separate planner database; plan rows only there; the arrangement record and counters in the platform database; tables by additive migrations; an empty planner database rebuilt from migrations); ADR-008 (arrangement record: one row, two values); CON-001 (existing tests unchanged); Prohibited-paths as restated for the tasks still to run
Delegated-choices: how the mismatch is removed (for example a migration that changes only Django's migration state and runs no database statement, or a change to how the plan model is registered or declared), provided every criterion holds and the existing tests that list registered models stay unchanged and pass; whether the arrangement record's model or its state is aligned; the new test's layout; whether tests/test_planner_plan.py's column check is adapted, provided it still fails whenever the plan model and its built table disagree on any column (listed with its reason, S3)
Constraints: CON-001 and S3 (every test present at Base-sha that is not I-002's own unchanged and passing); CON-004 (made-up plans only in the upgrade run); Prohibited-paths (merged migrations byte-identical; changes only in I-002's own files and new files); S9 if no way within these limits makes the check clean
Permissions-and-dependencies: none
Migration: at most new planner migrations with no database statement that drops, renames or alters a table or column; applied on each copy by the existing deploy step and by `migrate --database planner`
Rollout: merged to main; reaches the hosted copy in TASK-010's deployment
Rollback: revert the pull request; because no database statement changes a table (AC2), a copy that ran it keeps its tables and rows and can be put back on the previous commit by the existing route
Observability: the deploy output (no planner migration warning)
Documentation: new evidence file: the check's output before and after, the statements each new migration would run in each database, the upgrade run's row counts and comparison, the fresh-build column listing, the suite run, and every I-002 test change with its reason
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | At the final head, `python manage.py makemigrations --check --dry-run` (every app) and `python manage.py makemigrations planner --check --dry-run` each exit 0 and report no changes; at Base-sha the planner command reports the `DeleteModel` of Plan and the `AlterField` of the arrangement record's id (the before-state, recorded); a test in a new file runs the planner app's migration check and fails on any detected change, and is shown to fail on a scratch copy where the plan model gains a made-up field without a migration | VER-013 | test environment (CI settings, PostgreSQL 16) | none | exit 0 and zero detected changes at the final head; the new test fails on the scratch change | command output and automated test | tester (building team) |
| AC2 | For every new migration, `python manage.py sqlmigrate planner <name> --database planner` and `... --database default` print no statement that drops, renames or alters a table, column, index or constraint; apps/planner/migrations/0001 to 0004 are byte-identical to Base-sha | VER-013 | test environment | none | zero such statements; zero changed bytes in 0001 to 0004 | command output and git diff | tester (building team) |
| AC3 | Upgrade path, as on the hosted copy: a local copy at Base-sha whose planner database was created by `create_planner_database` and then `migrate --database planner`, holding at least 5 made-up plans and the arrangement record, is moved to the final head by the existing deploy step (`migrate` on the default database) and `migrate --database planner`; afterwards the plan count, every plan row's content and the arrangement record equal those before, the deploy output holds no "have changes that are not yet reflected in a migration" line, and the planner's hourly job completes a run | VER-006 | local copy, PostgreSQL 16, the stand-in | made-up plans and arrangement value | equal counts and row contents; zero warning lines; one completed job run | scripted run with before and after table reads | tester (building team) |
| AC4 | Fresh path: a planner database created by the planner command and built by `migrate --database planner` alone at the final head has the plan table with exactly the plan model's columns (name, type, null, default, unique) and no other table apart from Django's own migration record; the platform database's planner tables match their models the same way; made-up plans can be made, opened and deleted by the hourly job on it | VER-006 | local copy and test environment, PostgreSQL 16 | made-up plans | exact column match; zero other tables in the planner database | automated test and table listing | tester (building team) |
| AC5 | The full CI suite passes at the final head; every test present at Base-sha 3d1aca6 that is not I-002's own (tests/test_content_reader_trace.py, tests/test_content_backoffice.py and I-001's tests/test_log_*.py included) is unchanged and passes; `git diff --name-status 3d1aca6 <final head>` shows changed paths only as Prohibited-paths allows for the tasks still to run, with every changed I-002 test listed with its reason and not weakened; "Finished tasks at the final head" is shown for TASK-004 to TASK-009 | VER-013 | test environment (CI settings, PostgreSQL 16) | the existing synthetic CI data, unchanged | zero failures; zero other changed paths; no re-run | the existing CI command and git diff | tester (building team) |

## TASK-012 - The web and worker processes may use the planner database's tables, with no more rights than on the platform database (done: merged as pull request 25, b7fd1c8; record T-028; not to be rebuilt; F-037, F-038 and carried review findings under "Accepted non-blocking uncertainties")
Owning-gate: 6
Links: SLICE-002, FR-001, FR-004, FR-006, CON-001, CON-004, ADR-002
Verification: VER-013, VER-004, VER-006
Problem: on a real copy the web process logs in to the planner database as nakuru_web and the worker as nakuru_worker, both through the group role nakuru_app, but nothing ever gives that group any rights on the planner database's tables (see "Planner database rights defect"). So every plan request answers 500, no plan can be saved, and the hourly sweep cannot delete plans. The build did not catch it because every test connects as the table owner. TASK-010's sitting stopped at step 13 for this reason.
Actor: a farmer submitting the form on the hosted copy and later copies; the worker's hourly sweep; komy, deploying by the existing route
Outcome: in the planner database, the app role has exactly the table rights the planner needs on every existing planner table and on tables the owner creates there later, never more than it has on the platform database; the rights reach existing copies, the hosted copy included, through the normal deploy and migrate route with no hand step; a test acting with the web role's rights, not the owner's, shows a plan can be created, read, visited and swept
Business-value: the planner works on real copies at all, and the 30-day deletion promise can be kept there (OUTCOME-001, FR-006, ADR-002)
Risk-class: sensitive
Risk-class-rationale: changes database rights on the database holding farmers' plans; too few rights break the planner, too many widen what a compromised web process could do; made-up data only
Smallest-viable-slice: the rights for the existing app roles on the planner database's current and future tables, applied by the existing migrate step, plus a test that acts with the web role's rights
Why-not-smaller: without the future-table part the next planner table repeats the defect; without the web-role test the build keeps running only as the owner and cannot see it again
Blast-radius: the planner database on every copy (rights only, no table or row changes); production has no planner database yet; no page, template or platform-database right changes
In-scope: granting the app role (nakuru_app) the rights the planner's code needs on the planner database's tables (at 1edc74c the plan table: read, add, change and delete rows) and making tables the owner creates there later receive the same rights; the retention role (nakuru_retention) gets rights there only if some planner code takes that role (none does at 1edc74c: the sweep deletes as the worker login under nakuru_app), and then never more than nakuru_app's; the route that applies the rights on an existing copy through the existing migrate step for the planner database (`migrate --database planner` run as the owner, as TASK-011 and TASK-010 already use it) or `deploy/server/update.sh` as it stands; a new test file whose tests act with the web role's rights; the local deploy-roles run of AC4
Out-of-scope: creating, changing or dropping any role or login; any change to deploy/server/initdb/01-roles.sh, update.sh, setup.sh, compose, Caddy or .github/workflows/ (S5); any change to apps/core/migrations/ or to rights in the platform database; dropping, renaming, altering or re-creating any table, column, index or constraint in either database; changes to merged migrations 0001 to 0004; changes to any existing test file, I-002's own included; the hosted copy itself (TASK-010 deploys it)
Fixed-decisions: ADR-002 (separate planner database on test copies created by the planner command as the existing schema owner; tables by additive migrations; same logins as the platform database by the merged settings); design v006 "Deployment" (roles script and deploy-file tests unchanged); CON-001 (existing tests unchanged); TASK-011's decision (a) for the migration hook stays as merged
Delegated-choices: how the rights are given and applied (for example a new planner migration that runs only grant statements on the planner database, or a step inside the existing planner command), provided every criterion holds and an existing copy needs no hand step beyond the existing `migrate --database planner`; how the test takes the web role's rights (in the build, where no nakuru_web login exists, by taking nakuru_app with `SET ROLE` so that no owner right is used, or another way that uses no owner right); whether nakuru_retention gets the same rights as nakuru_app there (only within In-scope); test layout
Constraints: CON-001 and S3 (every test present at Base-sha unchanged and passing; new tests in new files); CON-004 (made-up plans only); Prohibited-paths (changes only in I-002's own files and new files; merged migrations byte-identical); the rights ceiling: on any planner database table, at most SELECT, INSERT, UPDATE and DELETE (plus USAGE and SELECT on a sequence, should a planner table ever have one) to nakuru_app and, only as In-scope allows, nakuru_retention; no TRUNCATE, REFERENCES, TRIGGER, CREATE on the schema, ownership change, grant to PUBLIC, grant option or role membership; S5 if the rights cannot reach an existing copy without changing a deploy file; S9 if no way within these limits gives the web role the rights it needs
Permissions-and-dependencies: none (no new role, login, package or service; the rights go only to the existing roles that 01-roles.sh already creates)
Migration: at most new planner migrations, none of which drops, renames or alters a table, column, index or constraint in either database; applied on each copy by `migrate --database planner` run as the owner (and by the existing deploy step for the default database, where it must change nothing)
Rollout: merged to main; reaches the hosted copy in TASK-010's resumed deploy step, before the switch goes on
Rollback: revert the pull request; a copy that ran it keeps its tables and rows; taking the rights back, if ever wanted, leaves the planner failing as before with the switch on, so the switch stays off on such a copy
Observability: the deploy and migrate output; on a copy, a read-only rights check (`has_table_privilege` for the web login on the plan table) that TASK-010 runs before the switch goes on
Documentation: new evidence file: the rights in the planner database before and after (per table and role, and the default rights for future tables), compared with the platform database's; the statements the route runs in each database; the upgrade run's counts and rights; the test run and how the web role's rights were taken; the suite run; "Finished tasks at the final head"
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | In a planner database built at the final head by the planner command and `migrate --database planner`, acting with the web role's rights only (as nakuru_web where that login exists; in the build as nakuru_app with no owner right in use, `current_user` recorded as not the table owner): a made-up plan is created by the planner's own plan-making code, read back, its link opened with "Open my plan" so its last visit moves, and, with a moved clock, deleted by the planner's hourly sweep 30 days after its last visit, while a plan inside 30 days stays; no step uses an owner right. The test is shown to fail at Base-sha 1edc74c (rights missing) | VER-004 | test environment (CI settings, PostgreSQL 16, unchanged workflow) and a local copy | made-up plans | every step succeeds with the web role's rights; zero permission errors; the test fails at 1edc74c | automated test in a new file, run at the final head and at Base-sha | tester (building team) |
| AC2 | In that planner database, `has_table_privilege` and the table's granted rights show, for every planner table, nakuru_app holding SELECT, INSERT, UPDATE and DELETE and nothing more; nakuru_retention holding nothing, or exactly what nakuru_app holds if In-scope's condition is met; PUBLIC and every other role holding nothing; the owner's default rights for tables it creates later in that database give nakuru_app the same four rights (read from the default-rights catalogue, or shown on a throwaway table in a scratch database); none of these is broader than nakuru_app's rights on the platform database read the same way | VER-013 | test environment and a local copy, PostgreSQL 16 | none | exact rights listing; zero rights beyond the ceiling in Constraints | automated test and catalogue listing | tester (building team) |
| AC3 | Upgrade path, as on the hosted copy: a local copy at Base-sha 1edc74c built with the deploy roles of deploy/server/initdb/01-roles.sh, whose planner database was created by the planner command and migrated with `migrate --database planner`, holding at least 5 made-up plans, shows `has_table_privilege(nakuru_web, planner_plan, SELECT)` false; moved to the final head by the existing deploy step (`migrate` on the default database as the owner, as update.sh runs it) and `migrate --database planner` as the owner, with no other database command typed, it shows SELECT, INSERT, UPDATE and DELETE true for nakuru_web and nakuru_worker, the plan count and every plan row's content equal those before, and the deploy output holds no planner migration warning | VER-006 | local copy, PostgreSQL 16, deploy roles, the stand-in | made-up plans | rights false before and true after; equal counts and row contents; zero hand steps; zero warning lines | scripted run with before and after reads | tester (building team) |
| AC4 | On that local copy, logged in as nakuru_web through the web process with the switch on, a made-up farmer submits the form, gets a plan with its link, opens it with "Open my plan" and "Open for help", each answering 200; the worker, logged in as nakuru_worker, completes a planner sweep run that deletes an aged made-up plan | VER-006 | local copy started from the unchanged compose file with the deploy roles, PostgreSQL 16, the stand-in | made-up inputs and plans | all 200; zero server errors; one completed sweep run with one deletion | scripted HTTP run and job run row | tester (building team) |
| AC5 | For every new migration or other route statement, the statements run on each database (`sqlmigrate ... --database planner` and `--database default`, or the command's logged statements) include no drop, rename or alter of a table, column, index or constraint and no role creation or change; apps/planner/migrations/0001 to 0004 are byte-identical to Base-sha; the platform database's rights are unchanged | VER-013 | test environment | none | zero such statements; zero changed bytes in 0001 to 0004; identical platform-database rights listing before and after | command output, git diff and catalogue listing | tester (building team) |
| AC6 | The full CI suite passes at the final head; every test present at Base-sha 1edc74c is unchanged and passes; `git diff --name-status 1edc74c <final head>` shows changed paths only as Prohibited-paths allows (I-002's own files and new files); `makemigrations --check --dry-run` and `makemigrations planner --check --dry-run` still report no changes; "Finished tasks at the final head" is shown for TASK-004 to TASK-009 and TASK-011 | VER-013 | test environment (CI settings, PostgreSQL 16) | the existing synthetic CI data, unchanged | zero failures; zero other changed paths; zero detected model changes; no re-run | the existing CI command, git diff and command output | tester (building team) |

## TASK-013 - The database server no longer writes a failing statement's text or detail lines to its log, on the planner and platform databases alike (done: merged as pull request 26, 246c188; record T-029; not to be rebuilt; remaining exposure refused by komy and closed by TASK-014)
Owning-gate: 6
Links: SLICE-002, BR-005, FR-006, CON-001, CON-004, RISK-010, RISK-201, ADR-002, ADR-005
Verification: VER-201, VER-013
Problem: when a statement fails, PostgreSQL's default error logging writes the failing statement's text, with its literal values (on the planner database, the farmer's submitted answers), into the database server's log, and for some error classes a detail line that can print row or key values; on the hosted copy that log is kept in the host journal (5 days) and the system log (5 daily rotations). TASK-010's step 19 found one such line from the paused step 13 run (see "Database error log defect"). FR-006 and BR-005 say server logs never keep the answers. The build did not catch it: no test reads the database server's log, and every planner write in the build runs as the table owner, so none fails. The roles 01-roles.sh creates include no superuser, so the repository's planner setup route cannot change these settings for one database; komy chose server-wide start-up settings instead ("Database setting for all (Recommended)", 2026-12-09)
Actor: a farmer submitting the form on the hosted copy and later copies at a moment when a database statement fails; komy as data-owner, whose decision puts the platform database in scope too; komy deploying by the existing route
Outcome: on every copy started from the repository's compose file at the final head, new or upgraded, the database server writes no failing statement's text (no STATEMENT line) and no DETAIL, HINT, QUERY or CONTEXT line, for the planner and the platform databases alike, which is what komy's decision asked for; the server still logs that an error happened, with the error's own primary message; for each error class AC3 forces, the evidence lists that primary message, and any class whose primary message can itself carry a submitted value that validation does not stop (for example PostgreSQL's invalid-input message, which quotes the value) is listed as the remaining exposure, which komy as data-owner decides at the merge approval (readiness-017 F-042); data, roles, rights, the planner's own application logging and every successful statement behave as at Base-sha. (Narrowed by TASK-014, after komy refused the remaining exposure at the merge approval: once TASK-014 is on a copy, the error line with its primary message is no longer written either; routine LOG lines and FATAL and PANIC messages still are, as TASK-014's Outcome states; the rest of this Outcome stands.)
Business-value: the no-answers-in-logs promise holds also when a database statement fails, which is what TASK-010 AC2 found broken (OUTCOME-001, BR-005, FR-006, RISK-201)
Risk-class: sensitive
Risk-class-rationale: changes the start-up settings of the database server that holds farmers' plans and the platform's data, and restarts it on deploy; too little leaves values in logs, too much hides errors the copy is run with; made-up data only
Smallest-viable-slice: the db service's start-up settings in the compose file, applied by the existing update route with the data volume kept, plus local forced-failure runs that read the server's log output and a build test of what the build can show
Why-not-smaller: stopping only the statement line leaves detail lines that print row values for not-null and check violations; settings that only a new copy gets would miss the hosted copy; without the forced-failure runs no check ever reads the database server's log
Blast-radius: every database on the db service of every copy started from the compose file (planner and platform databases); error lines become shorter; the db service restarts for a few seconds when a copy is upgraded (accepted by komy); no table, row, role, right, page or template changes; production has no host yet (platform LP-1)
In-scope: PostgreSQL start-up settings on the db service in deploy/server/compose.yaml, within Prohibited-paths' TASK-013 allowance; their arrival on an existing copy through the existing route (`deploy/server/update.sh`, which runs `docker compose up -d --wait db` and so recreates the db service when its definition changes, keeping the dbdata volume); a new test file; the local runs of AC1 to AC4 in the local environment Constraints defines (PostgreSQL 16 started from the compose file's db service with the deploy roles, under a working Docker daemon); the evidence of what PostgreSQL still logs per error class
Out-of-scope: any other change to deploy/ (compose.yaml's other lines and services, setup.sh, update.sh, initdb/, Caddyfile, host/) or to .github/workflows/ (S5); per-database or per-role settings, ALTER SYSTEM, creating or changing any role or login, granting SET on a parameter; the planner's own application logging, its redaction filter and the logging settings in config/settings/; deleting or editing the existing line in the copy's journal or system log; the hosted copy itself (TASK-010 deploys it); changes to merged migrations 0001 to 0005; any table, column, index, constraint or right
Fixed-decisions: komy's decision of 2026-12-09 on the route, "Database setting for all (Recommended)" (user turn, relayed by the lead; relay record line 44): the copy's database start-up settings in a deploy file, so the server never writes the statement text or the extra detail lines, for the planner and the main platform databases alike, covering new and existing copies, with a few seconds' database restart during the deploy accepted; komy's decision of 2026-12-09, "Fix it, planner stays on (Recommended)" (user turn, relayed by the lead; relay record line 43): a proper fix, built, reviewed, tested and deployed, with the planner on in the meantime; ADR-002 (separate planner database on the same server on test copies); ADR-005 (planner code logs only error class, status and code; the redaction filter stays as merged); design v006 "Deployment" (roles script and deploy-file tests unchanged); FR-006 and BR-005 (server logs never keep the link or answers); TASK-011's decision (a) and TASK-012's migration 0005 stay as merged
Delegated-choices: the exact settings and how they are written in the db service's definition, provided every criterion holds. Expected, for the builder to confirm against PostgreSQL 16's documentation and the AC runs: `log_min_error_statement = panic` (no failing statement's text is written) and `log_error_verbosity = terse` (no DETAIL, HINT, QUERY or CONTEXT line), with every other logging parameter left at the image's default. Another value, or another `log_*` parameter, only within Prohibited-paths' TASK-013 allowance (strictly needed to keep values out, reducing what the server writes, each with its reason); no non-logging server parameter (S5). Also delegated: which further error classes AC3 forces beyond its minimum; test layout
Constraints: CON-001 and S3 (every test present at Base-sha unchanged and passing, I-001's tests/test_log_limits_deploy.py and tests/test_server_deploy_files.py included, which read compose.yaml: four services in order, `image: postgres:16`, exactly four journald logging drivers, the web command line, no access-log or client-address text; new tests in new files); CON-004 (made-up values only); Prohibited-paths (I-002's own files, new files, and deploy/server/compose.yaml only within TASK-013's allowance); S5 for anything beyond that allowance; the settings reach an existing copy only through the existing update route, with the data volume kept and no hand step, and no initdb script reruns (the volume is not empty); no superuser step, role or right change; secrets redacted. Local environment for AC1 to AC4 (readiness-017 F-041): a working Docker daemon on the build machine is required (lead's fact, 2026-12-09T23:54Z: in the cloud session the Docker client was installed and the daemon was not running; the lead started it, and `docker run --rm postgres:16 postgres --version` printed PostgreSQL 16.16; this supersedes, for TASK-013, the "no Docker or journald on the build machine" recorded for TASK-012); the builder starts the daemon if needed and records that; the db service is started from deploy/server/compose.yaml with the postgres:16 image, with local .env and app.env holding made-up values only (both git-ignored, never committed); every local run of deploy/server/update.sh sets `SKIP_HOST=1` (the build machine's own journald, logrotate and firewall logging settings are never touched) and may set `SKIP_PULL=1`, with the checkout moved to the final head by git beforehand; both are recorded and are the only things allowed besides "no other command typed"; one local-only compose override file is allowed, its full text recorded in the evidence and never committed, holding only these two things: (i) if the journald logging driver cannot start on the build machine, the services' logging driver (so the server's output is read with `docker logs`); (ii) the local build allowance (readiness-018 F-049; komy, 2026-12-10, "Allow a local tweak (Recommended)"): because processes inside build containers on the build machine cannot reach the session's proxy and do not trust its CA (lead's fact, 2026-12-10: `docker build` at b7fd1c8 fails at `RUN pip install -r requirements.txt`), the app image's build may use an untracked copy of the session's CA file in the build context, an untracked Dockerfile variant that differs from the tracked Dockerfile only by two added lines after WORKDIR (copying that CA file into the image's certificate folder and setting `PIP_CERT` to it; its full diff against the tracked Dockerfile goes in the evidence), the build network `host`, and the proxy passed as build arguments; nothing else differs. The override is applied the same way from the first start at b7fd1c8 through the `update.sh` run, so `update.sh`'s own build step builds the image at b7fd1c8 and at the final head the same way; no pre-built image is used and the build still runs inside `update.sh`. The CA file, the Dockerfile variant and the override file are never committed (the evidence shows `git status` before the commit and `git diff --name-status b7fd1c8 <final head>` without them, and no secret or proxy credential appears in the evidence, [REDACTED:secrets]); the tracked Dockerfile, requirements.txt and every other tracked file stay as Prohibited-paths states, and any change to them is S5; a service unrelated to the database that cannot start locally (for example Caddy, for its ports) is recorded and does not fail AC1 provided update.sh's db recreate and migrate steps completed; if Docker, its daemon or an image pull is not available at build time (Docker Hub rate-limits pulls; one 429 answer was seen on 2026-12-09), or the app image's build fails even with the local build allowance, the task stops and reports to the lead as under S3, and no stand-in is substituted silently (the local PostgreSQL 16 binaries at /usr/lib/postgresql/16/bin are not a stand-in for AC1's compose and update.sh paths); TASK-010 AC7 is the first proof on the real copy, with update.sh as the real copy runs it
Permissions-and-dependencies: none (no new role, login, right, package or service; the one deploy-file change is the allowance above, by komy's decision; Docker on the build machine is an existing tool, used only locally)
Migration: none (no database migration; the change is to the db service's start-up settings, applied when the existing update route recreates the db service)
Rollout: merged to main; reaches the hosted copy in TASK-010's resumed deploy (guide step 6, where update.sh recreates the db service, a brief database restart komy accepted), with the planner on
Rollback: revert the pull request and redeploy by the same route; the db service restarts with PostgreSQL's default error logging, so failing statements are logged with their values again; no table, row, role or right changes
Observability: the error line the database server still writes for a failing statement (the error's primary message only, as listed per class in AC3); on a copy, a read-only check of the effective settings as the web and worker logins see them on both databases (TASK-010 AC7)
Documentation: new evidence file docs/evidence/TASK-013-evidence.md: the compose diff; the settings chosen and the documentation each was confirmed against; the server log output of each forced failure at Base-sha and at the final head, with submitted values shown only as matched counts or hash prefixes; the effective settings as read by nakuru_web and nakuru_worker on both databases on the fresh and upgrade paths; the upgrade run's counts and the db restart's duration; per error class, what PostgreSQL still logs and whether its message itself can carry a value, with the remaining exposure listed for komy's decision as data-owner at the merge approval; the local environment as run (Docker daemon start, `SKIP_HOST` and `SKIP_PULL`, any logging-driver override in full, any service that did not start locally); routine server log lines seen in AC4, by type only; what the build's CI can and cannot show (AC5); the suite run; "Finished tasks at the final head"
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The settings are in effect on a new copy and after an upgrade: (a) fresh path, a copy started at the final head from the compose file's db service with an empty data volume (the deploy roles created by deploy/server/initdb/01-roles.sh), its planner database created by `create_planner_database` and migrated; (b) upgrade path, as on the hosted copy, a copy started at Base-sha b7fd1c8 holding at least 5 made-up plans in the planner database and made-up rows in the platform database (at least one made-up party, order and access-log row), moved to the final head by `deploy/server/update.sh` as it stands (the db service recreated with the same data volume), with `SKIP_HOST=1` and, if used, `SKIP_PULL=1` after moving the checkout by git, and no other command typed. On both, new sessions as nakuru_web and as nakuru_worker to the planner database and to the platform database each read `current_setting` of every chosen parameter at the chosen value; on (b) the plan count and every plan row's content, and the made-up platform rows, equal those before, the roles and rights listings are unchanged, and the db restart's duration is recorded | VER-201 | the local environment of Constraints: a working Docker daemon on the build machine, the db service started from deploy/server/compose.yaml (postgres:16, PostgreSQL 16), the deploy roles, no superuser used by any acting step; Docker or an image pull not available stops the task (no stand-in) | made-up plans and platform rows | chosen values for both logins on both databases on both paths; equal counts and row contents; identical roles and rights listings; zero hand steps | scripted run with before and after reads | tester (building team) |
| AC2 | The case the copy showed, plus one platform statement: (i) with the web login unable to write the plan table (rights taken away on a scratch copy only), a submit carrying FR-002's made-up example answers (borehole, ready to lay, KES 200,000 to 500,000, flat and dry, first time, metres, solar) fails in the planner database; (ii) one failing statement on the platform database carrying made-up field values (for example an insert that breaks a unique rule, or one made without rights, the builder's choice, recorded); for each, the database server's log output captured for that failure holds the error line and no line holding any submitted value, `STATEMENT`, `INSERT INTO` or `DETAIL`; the same two runs at Base-sha b7fd1c8 show the statements with the values (the before-state) | VER-201 | the local environment of Constraints, as in AC1 | made-up answers and platform values | zero matches at the final head for both; at least one match for each at Base-sha, otherwise the log output was not read and the run is invalid, not passed | scripted run reading the server's log output and searching for the made-up values | tester (building team) |
| AC3 | Other failing statements, both databases: for each error class a planner database statement can raise that prints values in a detail line or in its message (at least a unique violation, a not-null violation and an invalid input value, and a check or foreign-key violation if the plan table has one), and for at least one platform-database class that does so (an invalid input value, or a unique or not-null violation, made with made-up values; the builder's choice, recorded), a statement forced to raise it with made-up values leaves no `STATEMENT`, DETAIL, HINT, QUERY or CONTEXT line in the server's log output; the evidence lists per class the primary message PostgreSQL still writes (values replaced by hash prefixes) and states whether that message can itself carry a submitted value (for example an invalid-input message quotes the value) and, if so, whether validation stops such a value before any statement (shown by a test or a code reading, named); every class whose primary message can carry a submitted value that validation does not stop is listed as the remaining exposure, and komy as data-owner decides on it at the merge approval (the merge waits for that decision); confirmed by the builder and checked by the tester | VER-201 | the local environment of Constraints, as in AC1 | made-up values | zero `STATEMENT`, DETAIL, HINT, QUERY or CONTEXT lines; every forced class listed with its primary message; every remaining exposure listed and decided by komy before the merge | scripted run per class and search of the server's log output | tester (building team); decision by data-owner (komy) |
| AC4 | No change to the planner's own logging and nothing new on success: `git diff b7fd1c8 <final head>` shows no change to the redaction filter, the planner's loggers or the logging settings; TASK-008's log tests pass unchanged; a scripted run of successful planner work as nakuru_web and nakuru_worker (submit, plan link, "Open my plan", "Open for help", one sweep run) adds to the database server's log output no ERROR line, no `STATEMENT` or DETAIL line and no line holding a submitted value; routine server lines (checkpoint, autovacuum, start-up) are allowed and listed in the evidence by type only | VER-201 | the local environment of Constraints, as in AC1, the stand-in | made-up inputs and plans | zero changes to those files; zero failures; zero ERROR, STATEMENT or DETAIL lines and zero lines holding a submitted value | git diff, automated tests and scripted run | tester (building team) |
| AC5 | What the build can show, stated honestly: the CI workflow (.github/workflows/check.yml, byte-identical) starts PostgreSQL as its own service container from the postgres:16 image with only a password and a health check, not from deploy/server/compose.yaml, so CI runs the image's default error logging and cannot show the effective settings or the server's log output (those are AC1 to AC4 locally and TASK-010 AC7 on the copy); CI shows instead, by a test in a new file run by the existing CI command, that compose.yaml's db service carries each chosen setting at its chosen value and that the file's other pins hold, the test shown to fail at Base-sha b7fd1c8; the full CI suite passes at the final head; every test present at b7fd1c8 is unchanged and passes (I-001's compose-reading tests included); `git diff --name-status b7fd1c8 <final head>` shows changed paths only as Prohibited-paths allows, and `git diff b7fd1c8 <final head> -- deploy/` shows added lines in the db service's definition only; apps/planner/migrations/0001 to 0005 are byte-identical; `makemigrations --check --dry-run` and `makemigrations planner --check --dry-run` report no changes; "Finished tasks at the final head" is shown for TASK-004 to TASK-009, TASK-011 and TASK-012 | VER-013 | test environment (CI settings, PostgreSQL 16, unchanged workflow) | the existing synthetic CI data, unchanged | the new test fails at b7fd1c8 and passes at the final head; zero failures; zero other changed paths or lines; zero detected model changes; no re-run | the existing CI command, git diff and command output | tester (building team) |

## TASK-014 - The database server writes no ERROR- or WARNING-level message to its log, so no error message can carry a submitted value, on the planner and platform databases alike (done: merged as pull request 27, 8c5f960; record T-030; not to be rebuilt)
Owning-gate: 6
Links: SLICE-002, BR-005, FR-006, CON-001, CON-004, RISK-010, RISK-201, ADR-002, ADR-005
Verification: VER-201, VER-013
Problem: after TASK-013 (merged as 246c188), a failing statement no longer has its text or detail lines written, but the database server still writes the ERROR line with the error's primary message, and an invalid-input message quotes the bad value (TASK-013 evidence section 9: no path found on the planner database; none found on the platform database, but not shown for every view). At the merge approval komy as data-owner answered "Not acceptable" to that remaining exposure and chose "Merge, then close gap (Recommended)": stop the database writing error lines entirely before TASK-010's sitting finishes
Actor: a farmer submitting the form, and any platform user, on the hosted copy and later copies at a moment when a database statement fails; komy as data-owner, who chose this and accepted losing database error and warning lines for diagnosis; komy deploying by the existing route
Outcome: on every copy started from the repository's compose file at the final head, new or upgraded, the database server runs with `log_min_messages = log` (komy, 2026-12-10, "Gentler: keep notes (Recommended)") beside TASK-013's two settings, for every database on the db service, so it writes no ERROR- or WARNING-level message and a failing statement leaves no line at all in the server's log. Still written: routine LOG lines (start-up and shutdown, checkpoints, autovacuum, crash and recovery notes, kept for fixing problems), and FATAL and PANIC messages (for example a failed login, which names a role or database). Under the image's default settings, which this task keeps (statement logging off, `log_statement` at its default `none`, recorded by the builder), no LOG line carries a submitted value: a crashed process's "Failed process was running" text is a DETAIL line, which TASK-013's `terse` removes, and `log_min_error_statement = panic` attaches no statement to a LOG or FATAL line. Not closed, and accepted by komy as a known risk filed under RISK-201 (corrected acceptance at the v024 approval, "Yes, accept (Recommended)", relay record line 48): `log_min_error_statement = panic` still attaches the failing statement to a PANIC message, so a PANIC during a planner save would write that save command with its answers; it is rare, nothing routinely reads the db log, and the line would age out in about 5 to 6 days (komy's corrected acceptance at the v024 approval, "Yes, accept (Recommended)", relay record line 48). Lost, and recorded: database ERROR and WARNING lines (TASK-013's remaining error lines and the worker's `one_run_per_slot` duplicate-key lines among them), so database errors are seen only through the website's own logs, which stay as merged; data, roles, rights, the planner's own application logging and every successful statement behave as at Base-sha
Business-value: closes the remaining exposure komy refused, so no database error message can carry a submitted value into a log (OUTCOME-001, BR-005, FR-006, RISK-201)
Risk-class: sensitive
Risk-class-rationale: removes the database server's error and warning lines on the server that holds farmers' plans and the platform's data, and restarts it on deploy; a wrong value could leave error lines in or hide the routine, FATAL and PANIC lines still wanted; made-up data only
Smallest-viable-slice: one start-up setting added to the db service's command line beside TASK-013's two, applied by the existing update route with the data volume kept, plus local forced-failure runs that read the server's log output and the compose test adjusted to the three settings
Why-not-smaller: without it an invalid-input message quotes the value, and validation cannot be shown to stop every such value on the platform database (TASK-013 evidence section 9); a per-database or per-role setting is impossible without a superuser (see "Database error log defect")
Blast-radius: every database on the db service of every copy started from the compose file (planner and platform databases); the db container's log then holds only routine LOG lines and FATAL and PANIC lines, which also changes what I-001's log inventory finds for the db container; the db service restarts for a few seconds when a copy is upgraded (accepted by komy); no table, row, role, right, page or template changes; production has no host yet (platform LP-1)
In-scope: adding the start-up setting to the db service's command line within Prohibited-paths' TASK-014 allowance; adjusting the exact-settings pins of tests/test_planner_db_error_log.py within that allowance; a new test file if the builder adds tests beyond those pins; the local runs of AC1 to AC4 in the local environment TASK-013's Constraints define, with komy's local build allowance; the evidence of what is still logged and what is lost
Out-of-scope: any other setting (TASK-013's `log_min_error_statement` and `log_error_verbosity` stay at their merged values; no `log_destination`, `logging_collector`, `log_statement`, `log_connections` or any non-logging parameter); per-database or per-role settings, ALTER SYSTEM, creating or changing any role or login; any other change to deploy/ or to .github/workflows/ (S5); the planner's own application logging, its redaction filter and the logging settings in config/settings/; deleting or editing any existing line in the copy's journal or system log; the hosted copy itself (TASK-010 deploys it); changes to merged migrations 0001 to 0005; any table, column, index, constraint or right; any change to I-001's tests
Fixed-decisions: komy's decisions of 2026-12-10 at TASK-013's merge approval (direct user turns, relayed by the lead; written copy: relay record, line 46): on the remaining exposure "Not acceptable"; on the merge "Yes, merge (Recommended)"; to reconcile them "Merge, then close gap (Recommended)": merge TASK-013 now, then a small follow-up adds the setting that stops the database writing error lines entirely, before the sitting finishes, knowing database error lines are then lost for diagnosis while the website's own logs stay; komy's decisions of 2026-12-10 on readiness-020 (direct user turns, relayed by the lead; written copy: relay record, line 47): "Gentler: keep notes (Recommended)", no error or warning lines but the routine start-up, checkpoint and recovery notes kept, so the value is `log_min_messages = log`; and "Accept it (Recommended)" (line 47), re-accepted on the corrected basis at the v024 approval, "Yes, accept (Recommended)" (relay record line 48; MANIFEST.md approval row handoff/v024, receipt user-turn:2026-12-10-approve-i002-v024): the rare PANIC-during-a-planner-save case accepted as a known risk filed under RISK-201; komy's decisions of 2026-12-09, "Database setting for all (Recommended)" (server-wide start-up settings in the compose file, both databases, brief restart accepted) and "Fix it, planner stays on (Recommended)"; ADR-002; ADR-005 (planner code logs only error class, status and code; the redaction filter stays as merged); design v006 "Deployment" (roles script and deploy-file tests unchanged); FR-006 and BR-005; TASK-013's two settings as merged
Delegated-choices: none for the value, which is fixed at `log_min_messages = log` by komy's decision; the builder confirms against the server's own `pg_settings` that `log` is one of its enum values, ranked above `error` and below `fatal` in the server-log order, with superuser context, and records `log_statement` (expected `none`) and the other statement-logging parameters at their defaults; if `pg_settings` shows otherwise, that is S9, not a choice. Delegated: which further error classes AC2 forces beyond its minimum; how the compose test is laid out within the allowance
Constraints: CON-001 and S3 (every test present at Base-sha unchanged and passing, I-001's tests/test_log_limits_deploy.py and tests/test_server_deploy_files.py included; tests/test_planner_db_error_log.py changed only as Prohibited-paths' TASK-014 allowance states, with its reason in the evidence; new tests in new files); CON-004 (made-up values only); Prohibited-paths (TASK-014's allowance); S5 for anything beyond it; the setting reaches an existing copy only through the existing update route, with the data volume kept and no hand step; no superuser step, role or right change; secrets redacted. Local environment: as TASK-013's Constraints define it (working Docker daemon on the build machine, started and recorded if needed; `SKIP_HOST=1` and optionally `SKIP_PULL=1` for every local update.sh run; one untracked override file holding only komy's local build allowance of 2026-12-10 and, if needed, the logging driver; the stops when Docker, an image pull or the build with that allowance fails), read for 246c188 instead of b7fd1c8 (the upgrade's before-state is started at 246c188, already with TASK-013's settings). The handling of readiness-018 F-049 to F-053 and readiness-019 F-054 to F-059, accepted by komy with the v021 and v022 approvals (no RISK id), is carried unchanged as T-029's Constraints wrote it (safe first start with no setup.sh system part and `CADDY_GLOBAL=local_certs` or no Caddy; same file discovery as update.sh, no `-f`; Caddy the only service allowed to fail locally, with update.sh's exit status recorded and web and worker shown running; the untracked `compose.override.yaml` in deploy/server/ applied word for word from the first start through update.sh, its full text in the evidence with the proxy only as a variable, removed afterwards; the CA file, Dockerfile variant and override never committed, shown with `git status`; db container ids before and after and the definition difference that caused the recreate; a refusal by komy at the merge approval is S9), with one exception by komy's 2026-12-10 decision: F-053's and F-059's exclusion of a setting that stops the error line itself does not apply to `log_min_messages`, which this task sets on purpose
Permissions-and-dependencies: none (no new role, login, right, package or service; the one deploy-file change is the allowance above, by komy's decisions; Docker on the build machine is an existing tool, used only locally)
Migration: none (no database migration; the change is to the db service's start-up settings, applied when the existing update route recreates the db service)
Rollout: merged to main; reaches the hosted copy in TASK-010's second-resume deploy (guide step 6, where update.sh recreates the db service with TASK-013's and TASK-014's settings together, since TASK-013 has not reached the copy yet; a brief database restart komy accepted), with the planner on
Rollback: revert the pull request and redeploy by the same route; the db service restarts with TASK-013's two settings only, so error lines with their primary messages are written again; no table, row, role or right changes
Observability: on a copy, the database server's log holds routine LOG lines (start-up, checkpoints, autovacuum, crash and recovery notes) and FATAL and PANIC lines, and no ERROR or WARNING line; database errors are seen through the website's own logs (planner code logs error class, status and code, ADR-005; the platform's own logging as merged); a read-only check of all three settings as the web and worker logins see them on both databases (TASK-010 AC7)
Documentation: new evidence file docs/evidence/TASK-014-evidence.md: the compose diff and the diff of tests/test_planner_db_error_log.py with its reason; the value chosen and the `pg_settings` text it was confirmed against; the local environment as run (the same items TASK-013's evidence recorded, read for 246c188); the server log output of each forced case at 246c188 and at the final head, with submitted values and markers shown only as matched counts or hash prefixes; the three settings as read by nakuru_web and nakuru_worker on both databases on the fresh and upgrade paths; the upgrade run's counts, the db container ids before and after, the definition difference and the restart's duration; the statement-logging parameters as read (`log_statement` and the others at their defaults); what is still logged (LOG, FATAL and PANIC classes, by type) and whether each can carry a submitted value, with the PANIC-with-statement path recorded as the residual komy accepted at the v024 approval (filed under RISK-201); what is lost (ERROR and WARNING lines, the worker's `one_run_per_slot` lines among them); for each AC2 run at the final head, the forced FATAL line that shows the capture was read; `git status` before the commit; what the build's CI can and cannot show (AC5); the suite run; "Finished tasks at the final head"
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The three settings are in effect on a new copy and after an upgrade: (a) fresh path, a copy started at the final head from the compose file's db service with an empty data volume (the deploy roles created by 01-roles.sh), its planner database created by `create_planner_database` and migrated; (b) upgrade path, as on the hosted copy, a copy started at Base-sha 246c188 holding at least 5 made-up plans in the planner database and made-up rows in the platform database (at least one made-up party, order and access-log row), moved to the final head by `deploy/server/update.sh` as it stands with `SKIP_HOST=1` and, if used, `SKIP_PULL=1` after moving the checkout by git, and no other command typed. On both, new sessions as nakuru_web and as nakuru_worker to the planner database and to the platform database each read `current_setting('log_min_messages')` at `log` and `log_min_error_statement` and `log_error_verbosity` at `panic` and `terse` (and `log_statement` at `none`); on (b) the plan count and every plan row's content, and the made-up platform rows, equal those before, the roles and rights listings are unchanged, and the db container ids before and after, the definition difference that caused the recreate (TASK-014's compose change only) and the restart's duration are recorded | VER-201 | the local environment of TASK-013's Constraints read for 246c188, with komy's local build allowance: a working Docker daemon, the db service started from deploy/server/compose.yaml (postgres:16), the deploy roles, no superuser used by any acting step; Docker, an image pull or the build with the allowance not available stops the task | made-up plans and platform rows | the three values for both logins on both databases on both paths; equal counts and row contents; identical roles and rights listings; zero hand steps | scripted run with before and after reads | tester (building team) |
| AC2 | No line at all for a failing statement: TASK-013 AC2's two cases (a planner INSERT refused for rights with FR-002's made-up answers; one failing platform statement) and every failure class TASK-013 AC3 forced on either database (at least unique, not-null and invalid input on the planner database, a check or foreign-key violation if the plan table has one, and at least one platform class including an invalid-input value), each carrying a made-up marker value, add no line to the database server's log output for that failure: no ERROR, WARNING, STATEMENT, DETAIL or other line and no marker; to show the capture is being read (readiness-020 F-063), each run at the final head also forces one FATAL line (a login with a wrong made-up password) inside the same capture window, read by the same method; the same runs at Base-sha 246c188 show, for each class, the ERROR line, and for the invalid-input classes the ERROR line quoting the marker (the before-state) | VER-201 | the local environment, as in AC1 | made-up answers, platform values, markers and a made-up wrong password | zero lines per failure at the final head, with the forced FATAL line present in the same capture (if it is missing, the run is invalid, not passed); at 246c188 at least one ERROR line per class and the marker in each invalid-input ERROR line, otherwise the log output was not read and the run is invalid, not passed | scripted run per case reading the server's log output and searching for the markers | tester (building team) |
| AC3 | What is still written: forced FATAL cases on the local copy (at least a login with a wrong made-up password and a connection to a made-up database name that does not exist) each write their FATAL line, and a restart of the db service writes its routine LOG start-up lines; the evidence lists the LOG, FATAL and PANIC message classes the planner, the platform or the server itself can produce under the settings at the final head and states for each, from the runs and PostgreSQL 16's own messages, whether it can carry a submitted value, confirmed by the builder and checked by the tester; the PANIC-with-statement path (a PANIC during a statement is written with that statement's text, since `log_min_error_statement = panic` cannot go higher) is recorded as the residual komy accepted at the v024 approval on the corrected basis ("Yes, accept (Recommended)", relay record line 48; filed under RISK-201), not as a new exposure; any other class found that can carry a submitted value is listed as a remaining exposure, which komy as data-owner decides at the merge approval (a refusal is S9, routed to the lead with that class's evidence; the builder picks no fix) | VER-201 | the local environment, as in AC1 | made-up role, password and database names | each forced FATAL case and the restart write their lines; every listed class stated with whether it can carry a submitted value; the PANIC residual recorded; any other remaining exposure decided by komy before the merge | scripted run per case, search of the server's log output and a reading of PostgreSQL 16's LOG, FATAL and PANIC classes | tester (building team); decision by data-owner (komy) |
| AC4 | No change to the website's own logging and nothing new on success: `git diff 246c188 <final head>` shows no change to the redaction filter, the planner's loggers or the logging settings; TASK-008's log tests pass unchanged; with the web and worker services running (the worker's job loop included), a scripted run of successful planner work as nakuru_web and nakuru_worker (submit, plan link, "Open my plan", "Open for help", one sweep run) adds to the database server's log output no ERROR or WARNING line (the worker's `one_run_per_slot` lines included), no STATEMENT or DETAIL line and no line holding a submitted value; routine LOG lines (checkpoint, autovacuum, start-up) and any FATAL line seen are allowed and listed by type | VER-201 | the local environment, as in AC1, the stand-in | made-up inputs and plans | zero changes to those files; zero failures; zero ERROR, WARNING, STATEMENT or DETAIL lines and zero lines holding a submitted value | git diff, automated tests and scripted run | tester (building team) |
| AC5 | What the build can show, as TASK-013 AC5 stated: CI (.github/workflows/check.yml, byte-identical) starts its own postgres:16 service, not from compose.yaml, so it cannot show the effective settings or the server's log output (AC1 to AC4 locally and TASK-010 AC7 on the copy); a test run by the existing CI command shows that compose.yaml's db command carries exactly the three settings at their values (`log_min_messages` at `log`, the other two at `panic` and `terse`), that `log_min_messages` appears nowhere else in the file except the db service's comment block, and that the file's other pins hold, the test shown to fail at Base-sha 246c188; tests/test_planner_db_error_log.py is changed only in the pins and wording Prohibited-paths' TASK-014 allowance names (its merged pins of exactly two settings and of `log_min_messages` being absent from the whole file, that test's name and comment, the module docstring), each change listed with its reason; the full CI suite passes at the final head; every other test present at 246c188 is unchanged and passes (I-001's compose-reading tests included); `git diff --name-status 246c188 <final head>` shows changed paths only as Prohibited-paths allows, and `git diff 246c188 <final head> -- deploy/` touches only the db service's command line and its comment block; apps/planner/migrations/0001 to 0005 are byte-identical; `makemigrations --check --dry-run` and `makemigrations planner --check --dry-run` report no changes; "Finished tasks at the final head" is shown for TASK-004 to TASK-009 and TASK-011 to TASK-013 | VER-013 | test environment (CI settings, PostgreSQL 16, unchanged workflow) | the existing synthetic CI data, unchanged | the compose test fails at 246c188 and passes at the final head; zero failures; zero other changed paths or lines; zero detected model changes; no re-run | the existing CI command, git diff and command output | tester (building team) |

## TASK-010 - On the internet test server: no link or answer in any log, and the site stays quick while real planner pages wait
Owning-gate: 6
Links: SLICE-002, FR-006, NFR-002, BR-005, CON-001, CON-004, RISK-010, RISK-201, RISK-203, RISK-208, ADR-002, ADR-005, ADR-006
Verification: VER-201, VER-202, VER-205, VER-014
Problem: the log promise and the responsiveness of the site behind the real front door can only be shown on the hosted test copy, which may carry SLICE-002's code only together with I-001's log deletion (I-001 Q-080 a; Q-101 A).
Actor: komy, carrying out the server steps guided by an AI building session (Q-086 A); made-up helpers and farmers on the hosted test copy
Outcome: SPIKE-005's inventory lists every place the hosted copy keeps logs, none holds a made-up token or answer after the scripted run (apart from the one known database line of the paused run, reported separately until it ages out), and TASK-013's and TASK-014's database settings are in effect on the copy for the planner and platform databases; with 4 real planner requests waiting 60 seconds on the stand-in, sign-in and group-buying pages answer within 2 seconds and a fifth plan gets the busy message; the copy holds made-up data only and no AI key at the end of the sitting; the planner switch then stays on, with the test-only settings off, with no end date (komy's decision with the v018 approval, "Widened exposure"; komy may switch it off at any time); in AC6 this is the "widened exposure accepted" end state
Business-value: the 31-day and no-link-in-logs promises and the site's responsiveness hold on a real server (OUTCOME-001, RISK-201, RISK-203)
Risk-class: sensitive
Risk-class-rationale: an internet-reachable copy with the planner public during the sitting and, by komy's v018 decision, after it with no end date; meant for made-up data only, a rule komy set aside for the planner while it is on after a successful TASK-010
Smallest-viable-slice: one deployment of main to the hosted copy, one scripted log run with the inventory, one measurement attempt under the attempt rule, the inspections, the end state (test-only settings off, switch left on)
Why-not-smaller: the log inventory is SPIKE-005's only proof of what Caddy and gunicorn keep; the timing is VER-202's hosted part
Blast-radius: the hosted test copy only; the planner public on it from the sitting on, with no end date, until komy chooses to switch it off
In-scope: the paused sitting of 2026-12-09 (record T-027, relay record /home/user/claude30/evidence/I002-TASK-010/sitting.md) is kept as evidence and not redone up to its step 12; what it showed: before the deploy the copy ran ead8dee with clean status, app.env held its 21 recorded entry names (22 lines) and .env its 7, no AI key name and none of this task's new names, the AI credential unset and the live client off, no admin address, and the planner database held only planner_plan and Django's migration record with 0 plans; the deploy to 1edc74c by update.sh printed "No migrations to apply" and no planner migration warning; the planner command reported "planner database nakuru_planner already exists" and `migrate --database planner` "No migrations to apply"; the log inventory of step 10 and the switch-off run of step 11 (planner addresses 200 and the not-available page) were recorded; with the switch on (about 10:19 UTC) GUNICORN_CMD_ARGS gave 2 gthread workers, 8 threads and a 120-second timeout and the form answered 200; step 13 then failed (every plan request 500, 0 plans saved) and komy switched the planner off again at about 10:39 UTC, removing the switch entry and keeping GUNICORN_CMD_ARGS. First resume point (carried out on 2026-12-09, see the second resume below): TASK-012 is merged (b7fd1c8) and this packet carries the refreshed Base-sha, so the sitting resumes from its deploy step (guide step 6), and every criterion is shown from that resumed sitting; the paused sitting's readings serve as the record of the copy before it (AC1's entry names "before the sitting" are its step-2 record, with GUNICORN_CMD_ARGS since then a new entry this task names), not as passes. Deploying main at Base-sha b7fd1c8 (with I-001's SLICE-002, TASK-011 and TASK-012) to the hosted copy, which now runs 1edc74c with the switch off, by komy by the existing route, `deploy/server/update.sh`, which since 3d1aca6 also runs I-001's host log step before the build and after the restart (`SKIP_HOST=1` skips both; whether the sitting sets it follows I-001's runbook and is recorded); its `migrate` on the default database is expected to print "Applying planner.0005_planner_database_rights... OK", which there only writes the migration record and runs no statement (TASK-012 evidence sections 1 and 3), and still no planner migration warning; the planner database there: it already exists, created empty by the planner command as the schema owner on 2026-12-08 at komy's choice (I-001 TASK-012, deviation 5), so the planner command is run again only to show it reports the database exists and changes nothing, and `migrate --database planner` is run as the owner (guide step 8, `NAKURU_PROCESS=owner`) and is expected to print "Applying planner.0005_planner_database_rights... OK" instead of the paused sitting's "No migrations to apply" (any other migration applied, or an error, stops the sitting with the switch off and is reported under S9); before the switch goes on, a read-only listing of the planner database's tables and its plan count (expected: the plan table and Django's migration record only, zero plans; see the note below) and a read-only rights check showing nakuru_web and nakuru_worker hold SELECT, INSERT, UPDATE and DELETE on planner_plan (`has_table_privilege`; at the least nakuru_web's SELECT and INSERT, which were false at the paused sitting, now true) and nakuru_web holds USAGE on schema public in the planner database (`has_schema_privilege`; T-028 review finding 1, true at the paused sitting's D.3), otherwise stop and report under S9 with the switch off; new app.env entries only: the thread and timeout values (which stay), the planner switch (on from the sitting; left on at its end, with no end date, komy's v018 decision), the stand-in delay (off at the end of the sitting), and if used a test-copy-only way to force an unhandled error on a planner GET and POST that cannot be on under production settings (off at the end of the sitting); the scripted run and log inventory; the timed measurement; the inspections. What the first resume showed (relay record, "Resume", 2026-12-09), kept as evidence: step 6 deployed b7fd1c8 ("Applying planner.0005_planner_database_rights... OK", no planner migration warning); steps 7 to 9 and 11a: HEAD b7fd1c8, the planner database exists, `migrate --database planner` applied 0005, tables django_migrations and planner_plan, 0 plans, rights true for nakuru_web and nakuru_worker (SELECT, INSERT, UPDATE, DELETE, schema USAGE); step 12: switch on from 2026-12-09T16:01:03Z (planner public from about 16:02 UTC), 2 gthread workers; steps 13 and 14 passed (submit, link variants, open, help 200; one plan; forced GET and POST errors 500 with 0 admin addresses and 0 mail files); steps 15 to 18: attempt 1 invalid (a timing-script defect), attempts 2 to 5 passed, the sweep ran during the holds in attempt 5 with no error, the whole timing window 16:12:40Z to 23:17:52Z had 0 bad web and worker lines and 0 restarts, the delay entry was removed and a final made-up plan answered normally; step 19 stopped on one match, the database line of "Database error log defect". Steps 12 to 18 passed and are not repeated; their records stand for AC3, AC4, AC5 and the scripted runs of AC2. Second resume point: TASK-013 and TASK-014 are merged and this packet has been refreshed to Base-sha 8c5f960 after TASK-014's merge (S7), so the sitting resumes, with the planner switch left on throughout (no switch-off; komy, 2026-12-09), from guide step 6: deploying main at Base-sha 8c5f960 by `deploy/server/update.sh` as before (it now also recreates the db service with TASK-013's and TASK-014's start-up settings together, keeping its data volume: a database restart of a few seconds, accepted by komy, during which planner and platform requests may fail; the web and worker restart, keeping every app.env entry, the switch entry included), its start and end times recorded by the server's clock in UTC; step 7, the commit check; step 8, the planner command (expected: the database exists) and `migrate --database planner` as the owner, expected to print "No migrations to apply" (TASK-013 and TASK-014 add no migration; any migration applied, or an error, is stopped and reported under S9; the switch stays as komy's decision has it unless komy chooses to switch it off); then, read-only, AC7's check that all three settings (TASK-013's two and TASK-014's `log_min_messages = log`) are in effect on the copy for both databases; then a rerun of step 19, the AC2 log inventory search (readiness-017 F-043 and F-044), defined as follows. (1) New window: it starts at the moment AC7 passes (recorded by the server's clock in UTC), which is after the db container has been recreated with TASK-013's and TASK-014's settings and all three are shown in effect; it does not start at the deploy's start, because update.sh rebuilds the web image before it recreates the db service and the old settings stay live until then. The host journal and every container journal are searched from the new window's start, and every text log under /var/log is read as whole files as before, for the same made-up search terms. (2) Lines dated before the new window, met in the whole-file read, are reported, not a stop, in two groups: (a) the one known line, identified by the facts recorded in diagnosis D19.1 to D19.6, not by any live container: timestamp 2026-12-09T10:23:37Z, tag 0cfb38edafb5[3801], length 934, and the seven term fingerprints fc23daa40c4f, 9018170ddcd8, e4cf0f369aeb, ec39e0f972c4, 65ef995ec35b, 8c20618624aa and 2bfbc118abca (container nakuru-test-db-1 per D19.4; if a whole-history journal read is made, also confirmed by the entry's CONTAINER_NAME field), in whichever system log rotation then holds it; it is the known, made-up-data finding, not deleted; (b) any other line dated from the end of the first step 19 window (2026-12-09, @1796858560) to the new window's start: reported with the gap count below, not deleted, not an AC2 match. Any match dated inside the new window, in any place, stops the sitting under AC2 as before. (3) Gap count: from @1796858560 to the new window's start, counted from the host journal for the db container by its name across both container ids (the old 0cfb38edafb5 and the recreated one; not from `docker logs`, which holds only the new container's output), counts only, no line's content shown, in three figures (readiness-020 F-065): (i) lines naming the planner table (containing `planner_plan`), the figure that can point to a visitor's answers; (ii) all other lines containing `STATEMENT` or `DETAIL` (for example the worker's `one_run_per_slot` job-slot lines; a planner not-null or check failure's DETAIL line, which holds the row's values but does not name the table, also falls here, while that failure's STATEMENT line is counted in (i)); (iii) made-up search-term matches, also by count only; figure (i) is reported to komy as data-owner as the one that can hold visitor answers written while the planner was on before TASK-013 and TASK-014 reached the copy, the other two to the lead; nothing is deleted, and the counts are not a criterion. In the new window the db container writes only routine LOG lines and FATAL and PANIC lines (TASK-014), so the worker's `one_run_per_slot` duplicate-key ERROR lines, seen on local copies under TASK-013 (its evidence section 7), no longer appear there; if any ERROR, WARNING, STATEMENT or DETAIL line from the db container is dated inside the new window, that is reported under S9, and it is an AC2 stop if it matches a search term; routine LOG lines and FATAL lines there are allowed and listed by type. (4) AC2's evidence is the first step 19 search (2026-12-09, journals from @1796832072 to @1796858560, that is 16:01:12Z to 23:22:40Z, opened right after step 12's recorded 16:01:03Z, covering the scripted runs of steps 12 to 18, with the known line its only match) together with this rerun; then steps 20 and 21 as the guide has them
Out-of-scope: VER-203's hosted part (SLICE-005); any change by this task to Caddy, compose, setup.sh, update.sh, deploy/server/host/ or existing app.env entries (the copy receives TASK-013's and TASK-014's merged compose changes through the deploy, nothing else); any hand change to the database server's settings on the copy; I-001's host-step settings, its marker key file and its markers; I-001's new 8-day count (I-001 records it); dropping or re-creating the planner database; real Claude; at the second resume, repeating steps 12 to 18 or switching the planner off for the sitting; deleting or editing the known database line of the paused run, or any other log line; forcing a failing planner database statement on the hosted copy (TASK-013 shows that case locally)
Fixed-decisions: Q-101 A; Q-086 A; VER-202 (4 waiting on a stand-in delayed 60 seconds; 2 seconds; fifth busy); ADR-005; ADR-006; ADR-014 (test copies run with the switch on: here from the sitting on with no end date, by komy's decision with the v018 approval, receipt user-turn:2026-12-09-approve-i002-v018, which replaces the ends set with the v015 and v016 approvals; "Approvals and residual-risk acceptance", "Widened exposure"); komy's decision of 2026-12-09 after step 19, "Fix it, planner stays on (Recommended)" (user turn, relayed by the lead; relay record line 43): the planner stays on while the sitting is paused and through its second resume; komy's decision of 2026-12-09 on visitors' plans, "Keep the rule (Recommended)" (user turn, relayed by the lead; relay record line 44): AC6 and S6 stay as written, so plans on the copy not made by the tester, including any visitors made while the planner was on during the pause, are counted, deleted at the end of the sitting and recorded; komy's decision of 2026-12-09 on the fix, "Database setting for all (Recommended)" (TASK-013): the db service restarts for a few seconds during the second resume's deploy; komy's decision of 2026-12-10, "Merge, then close gap (Recommended)" (direct user turn, relayed by the lead; relay record, line 46): database error lines are stopped (TASK-014) before the sitting finishes, so TASK-010 resumes only after TASK-014's merge
Delegated-choices: the timing tool and client (one client outside the server for every run); the pages timed (at least GET /signin/, the sign-in phone step, the order list and one order's page as a made-up helper); how komy is guided; how the error is forced
Constraints: precondition: TASK-004 to TASK-009 and TASK-011 have passed and are merged (true at Base-sha 1edc74c); TASK-012 has passed and is merged (true at Base-sha b7fd1c8: pull request 25, record T-028); I-001's SLICE-002 log deletion is merged to main and running on the hosted copy (true since I-001 TASK-012's sitting of 2026-12-08, and the copy has run 1edc74c since the paused sitting); after TASK-012's merge, the resulting drift of main has been assessed and this packet refreshed to the new Base-sha (this refresh, "Drift assessment 1edc74c to b7fd1c8") and re-authorized (S7); TASK-013 has passed and is merged (true at Base-sha 246c188: pull request 26, record T-029), and this packet has been refreshed to that Base-sha ("Drift assessment b7fd1c8 to 246c188"); TASK-014 has passed and is merged (true at Base-sha 8c5f960: pull request 27, record T-030), and this packet has been refreshed to that Base-sha ("Drift assessment 246c188 to 8c5f960") and re-authorized (S7); only then does this task resume, from its deploy step (second resume point). Ordering (komy, 2026-12-08, confirmed with the v015 approval): this task runs as soon as that precondition holds and does not wait for I-001 TASK-013's day-8 check, which komy stopped; its deployment may rebuild and restart the copy and run I-001's host step; I-001's 8-day count restarts after this task's sitting from a new scripted run that includes the planner, and I-001 records that on its side; hand-off note to I-001 (readiness-017 F-047; no I-001 change is made here): because TASK-013 and TASK-014 change deploy/server/compose.yaml, which reaches the copy only at this task's second-resume deploy, and I-001's packet voids any 8-day window that spans a deploy changing deploy/server/, I-001's new day 0 must come after that second-resume deploy, not after the first resume; after that deploy the db container's log holds only routine LOG lines (start-up, checkpoints, autovacuum, crash and recovery notes) and FATAL and PANIC lines, and no ERROR or WARNING line (TASK-014, `log_min_messages = log`), which I-001's next log inventory will see for the db container (readiness-020 F-064); I-001's next packet is also expected to cite komy's v018 data-owner decision and scope its S6 for visitors' planner plans; that count no longer ends the planner (komy's v018 decision); the sitting records the copy's commit before (b7fd1c8 expected at the second resume's deploy; 1edc74c at the first resume; ead8dee before the paused sitting) and after (8c5f960 expected), and the sitting's end time by the server's clock in UTC, for I-001. Timing as in SLICE-001 TASK-002 (handoff v006): client-side time from sending to the last byte, timed requests one at a time; a hold starts when 4 planner submits are sent; its window opens when the fifth has had the busy message and closes 50 seconds after the first of the 4 was sent or when any of them ends; only requests inside a window count. Attempt rule: an attempt is a no-load baseline followed by a loaded run; invalid if any baseline time exceeds 2.0 seconds, a baseline status is abnormal, an existing sign-in limit is reached or the 4 holds could not be set up; it passes if every counted request returns its baseline status within 2.0 seconds; a status difference, a log line of AC4 or a fifth not turned away fails at once; a failure only by time gets two more valid attempts, both of which must pass; up to five attempts in all, otherwise S8; the 2.0-second limit is never relaxed. CON-004; CON-002 (sign-in codes only to the test-phones page); secrets redacted
Permissions-and-dependencies: none (komy holds access to the hosted copy; Q-086 A)
Migration: the planner database already exists on the hosted copy (created empty 2026-12-08, migrations 0001 to 0004 applied there); `migrate --database planner` as the owner applies only TASK-012's 0005_planner_database_rights (grant statements only, listed in docs/evidence/TASK-012-evidence.md section 1), prints "Applying planner.0005_planner_database_rights... OK" and changes no table; platform migrations run by the existing step, which also records 0005 for the default database without running a statement; the deploy output shows no planner migration warning and the rights check above passes (otherwise stop and report under S9 before the switch goes on). Done at the first resume (relay record, "Resume", steps 6 to 9). At the second resume, TASK-013 and TASK-014 add no migration: `migrate` on the default database and `migrate --database planner` are expected to print "No migrations to apply"; the db service is recreated with the same data volume, so every table, row, role and right is kept
Rollout: the hosted copy runs main at Base-sha 8c5f960 with the planner and TASK-013's and TASK-014's database settings; the switch is on from the sitting and stays on after it, with the stand-in delay and any forced-error setting off, with no end date (komy's v018 decision, "Widened exposure"). No switch-off step is planned, and I-001's new day-8 check does not switch it off. If komy chooses to switch it off at any time, he is guided, the plan count and creation times on the copy at that moment are recorded, the not-available page is checked by HTTP, and the lead notes it in I-002; this does not keep TASK-010 open.
Rollback: turn the switch off at any time (komy may do so at once, for any reason); if needed, put the copy back on the commit it ran before the second resume's deploy (b7fd1c8 expected, recorded), or on 1edc74c or ead8dee, by the existing route, with the switch off; TASK-011 to TASK-014 change no table, so the planner database needs nothing (the rights 0005 gave and its migration record may stay; putting the copy back on b7fd1c8 also restarts the db service with PostgreSQL's default error logging, as TASK-013's Rollback states); existing app.env entries never change
Observability: the web and worker logs for the sitting, redacted (since 3d1aca6 in the host journal, kept at most 5 days)
Documentation: evidence: the paused sitting's record (steps 1 to 13, the diagnosis and the public window of about 10:19 to 10:39 UTC with 0 plans) kept beside the resumed sitting's; the copy's commit before and after; the 0005 lines of the deploy and planner migrate output; app.env entry names before and after (values never shown); the planner database's table listing, plan count and rights check (with the schema line) before the switch goes on; the inventory table (place, what it keeps, keeping period); search terms as hash prefixes and results; every attempt and time; log findings; inspections; the switch state and the sitting's end time at the end; for the second resume: the first resume's records (steps 6 to 19 and diagnosis D19.1 to D19.6) kept beside it, the deploy's start and end times, the planner migrate output, AC7's read-back and its pass time (the new window's start), the step 19 rerun's results with the known line reported separately (place, timestamp, tag, length, terms matched as hash prefixes, never its content), the gap counts (lines naming `planner_plan`, other `STATEMENT` or `DETAIL` lines, and search-term matches, each a separate figure, from @1796858560 to the new window's start, from the journal by container name across both container ids), and the statement that AC2's evidence is the first step 19 search together with the rerun
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Before the sitting's runs and after them, the hosted copy's settings files hold no Anthropic or other AI key, the planner client is set to the stand-in, and app.env holds every entry it held before the sitting with no existing entry changed, plus only the new entries this task names | VER-205 | hosted test copy | the entry names recorded before | zero keys; zero changed existing entries | inspection by name only, guided | data-owner (komy), with the tester |
| AC2 | SPIKE-005: the inventory lists every place the hosted copy keeps logs (host journal per container, Caddy, gunicorn, Django, any log file or table) with what each keeps and for how long; after a scripted run with the switch on (submit, link GET, "Open my plan", "Open for help", expired and mistyped links, and design v005's malformed planner paths: a made-up plan link with `)`, `.` or `]` added after its last slash, an unknown language segment and an extra path segment, each answering 200; a forced unhandled error inside a public planner GET and inside a public planner POST) and a run with the switch off, every place is searched for the made-up tokens, form values and answers; the inventory records whether an admin email address is set on the copy and where error emails would go, and no error email and no `django.request` ERROR record from the run holds a made-up token, form value, answer or the request object of a planner path; visitor addresses are kept nowhere longer than 7 days | VER-201 | hosted test copy behind the unchanged Caddy file | made-up plans, tokens and answers | zero matches in every place, apart from lines dated before the second resume's new window, which are reported, not deleted and not a stop: the one known line of the paused run (2026-12-09T10:23:37Z, tag 0cfb38edafb5[3801], made-up answers) and any line in the gap from @1796858560 to the new window's start (In-scope); any match dated inside the new window stops the sitting; every place listed with its period; no period over 7 days for visitor addresses | log inventory and search, komy guided | tester (building team); inspection by data-owner |
| AC3 | Timed run under the attempt rule: in each attempt, a baseline of at least 10 timed requests per timed page with nothing waiting, then holds of 4 real planner submits on the stand-in delayed 60 seconds; inside the hold windows at least 10 counted requests per page each return the baseline status within 2.0 seconds; in every hold a fifth planner submit gets the busy message within 2.0 seconds, and each of the 4 held submits ends between 58 and 65 seconds after it was sent with its plan shown | VER-202 | hosted test copy behind the unchanged Caddy file, thread values on | made-up helper, numbers, group and order; made-up planner inputs | outcome by the attempt rule only; 2.0 seconds never relaxed | timed HTTP requests from one client outside the server | tester (building team) |
| AC4 | From the first attempt to the end of the last hold, the web process logs no server error, traceback, worker timeout or restart, the worker's job loop keeps running, and the planner's hourly job completes a run | VER-202 | hosted test copy | none | zero such lines; job run recorded | log reading, redacted | tester (building team) |
| AC5 | The running web process reports the threaded worker type, 2 workers, 8 threads and a 120-second timeout (or TASK-009 AC6's reported values), started from the compose web command as at Base-sha (its gunicorn command unchanged since the original base; I-001 added only logging and a worker mount) | VER-202 | hosted test copy | none | exact | inspection of the running process, redacted | tester (building team) |
| AC6 | At the end of the sitting: every plan on the copy is one the tester made (count and creation times against the scripted runs), any other is deleted and reported under S6; the copy holds made-up data only; the stand-in delay and any forced-error setting are off; app.env holds no AI key; and the switch is in the end state komy's risk-owner decision allows. With the widened exposure accepted, the switch is on, the form and a made-up plan answer normally, and the stand-in is confirmed as the client. Without it, the switch is off and every planner address answers the not-available page | VER-014 | hosted test copy | the tester's run records | zero plans not made by the tester, or S6; test-only settings off; switch state as allowed, confirmed | inspection on the copy and HTTP check, guided | data-owner (komy), with the tester |
| AC7 | After the second resume's deploy and planner migrate step, and before the step 19 rerun, a read-only check on the copy shows all three settings in effect on both databases: new sessions as nakuru_web and as nakuru_worker to the planner database and to the platform database each read `current_setting` of `log_min_error_statement` and `log_error_verbosity` at the values TASK-013 chose and of `log_min_messages` at the value TASK-014 chose (the values recorded in docs/evidence/TASK-013-evidence.md and TASK-014-evidence.md); the db container is running the image `postgres:16` with the same data volume, and the planner database's plan count is read and recorded (not compared with zero) | VER-201 | hosted test copy | none | chosen values for both logins on both databases; otherwise stop and report under S9 (the switch stays as komy's decision has it) | read-only database query, guided | tester (building team); inspection by data-owner |
