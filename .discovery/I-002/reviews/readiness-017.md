# Review - readiness pass 017

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 017
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v020
Candidate-hash: sha256:83fda115ddc960e1ce8fd9762c79d2b27018be14de97cd8f8f592c6a38a1fd8c
Inputs: .discovery/I-002/baselines/handoff/v020/artifacts/07-execution-handoff.md. I read lines 1 to 280 (header, Packet, the start of "Repository and base"), lines 420 to 819 (end of the 3d1aca6 to 1edc74c drift, "Drift assessment 1edc74c to b7fd1c8", "Planner database rights defect", the new "Database error log defect", copy facts, "Blocking questions" to "Task order") and lines 1100 to 1173 (TASK-012 AC6, TASK-013 and TASK-010) in full. Lines 281 to 419 (earlier drift history) and TASK-004 to TASK-012 between lines 820 and 1099 were located by heading only. I compared TASK-010's AC1 to AC6 with v019 lines 1012 to 1017: AC1 and AC3 to AC6 are identical word for word; AC2 differs only in its Tolerance cell (the known line). v019 holds 57 criterion rows and v020 63 (57 plus TASK-013's 5 plus TASK-010 AC7); I did not compare the content of TASK-004 to TASK-012's rows. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier passes reviews/readiness-016.md (in full) and readiness-015.md (finding headings and verdict only). To check what the packet cites, I used these. .discovery/I-002/MANIFEST.md: lines 18, 105, 345 to 347 and 483 to 485, and a search for v020, the three quoted decisions and the candidate hash. evidence/I002-TASK-010/sitting.md lines 20 to 44 ("Resume", step 19, D19.1 to D19.6, komy's choice). .discovery/I-001/MANIFEST.md: searched for 2026-12-09 (no row) and read line 148. .discovery/I-001/baselines/handoff/v024/artifacts/07-execution-handoff.md: searched for compose, restart and byte-identical; read TASK-013 (lines 244 to 277). The build clone /home/user/nakuru-poultry-platform was read with file reads only: .git/HEAD (refs/heads/main); deploy/server/compose.yaml, deploy/server/update.sh, deploy/server/initdb/01-roles.sh, .github/workflows/check.yml, tests/test_server_deploy_files.py and apps/planner/models.py in full; tests/test_log_limits_deploy.py lines 1 to 127 and its other compose matches; the compose matches in tests/test_planner_concurrency.py, test_planner_threads.py and test_planner_logs.py; docs/evidence/TASK-012-evidence.md lines 55 to 94. Not checked, because I have no shell: the aggregate hash (it matches the dispatch and MANIFEST line 105), refs/heads/main's commit, `git ls-remote`, the working-tree state, CI, and any live PostgreSQL or Docker run. What I say below about PostgreSQL 16 and Docker Compose comes from their documented behaviour, not from a run. The dispatch summarised the background, including that komy's decisions came in direct user turns. I used that summary only as a list of things to check, not as evidence. It held no drafts or author reasoning. The packet itself says "relayed by the lead", and the MANIFEST holds only a transition summary of the two new decisions (row 485).
Verdict: NOT READY
Residual-risks: none named. This verdict is NOT READY. A later READY WITH ACCEPTED RISKS would name the same MANIFEST risks as readiness-016 (RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208), plus the exposures below.

## Residual risks the human decision will face (not accepted here)

- The widened exposure with no end date (komy's v018 approval, MANIFEST line 130). It is unchanged and recorded in an approval row, not as a RISK entry.
- New: until TASK-013 is on the copy, the planner is public, and any failing planner database statement writes a visitor's submitted answers into the db container log, kept in the journal for 5 days and in syslog for 5 rotations. This rests on komy's "Fix it, planner stays on (Recommended)" (relay record line 43; MANIFEST row 347 records it only in paraphrase). The packet names it under "Named exposure" within RISK-201. It is not a separate RISK entry.
- RISK-214 (Q-097), in prose, as before.

## What v020 changed, checked

- **Base and scope.** Base-sha stays b7fd1c8, and the clone's HEAD is refs/heads/main. Only TASK-013 and then TASK-010 are to run, and Task order, S7 and Clean-tree-policy say so consistently. TASK-013 has 5 criteria and TASK-010 now has 7, the most allowed. Both trace to SLICE-002 and to VER-201 and VER-013 (TASK-010 also to VER-202, VER-205 and VER-014). No source file is prescribed and no estimate is given. There are no blocking questions.
- **The diagnosis matches the record.** "Database error log defect" agrees with relay D19.1 to D19.6: 2026-12-09T10:23:37Z, tag 0cfb38edafb5, container nakuru-test-db-1, length 934, `STATEMENT`, `INSERT INTO` and `planner_plan` once each, the seven made-up answers, and no token. The end of the first step 19 window, @1796858560, is the relay's figure (about 23:22:40Z).
- **The settings route is technically sound for the STATEMENT and DETAIL lines.**
  - `log_min_error_statement = panic` stops the STATEMENT line for every error, fatal error and warning. `log_error_verbosity = terse` stops the DETAIL, HINT, QUERY and CONTEXT lines. That covers "Failing row contains (...)", "Key (...)=(...)" and the JSON CONTEXT snippets that print values.
  - Both parameters are superuser-level in PostgreSQL 16. 01-roles.sh creates no superuser, so "Who can change it" is correct.
  - Settings given on the server's command line override postgresql.conf and postgresql.auto.conf in the existing volume. Only per-database or per-role settings could override them, and those need a superuser. Reading `current_setting` in new sessions as nakuru_web and nakuru_worker on both databases (TASK-013 AC1, TASK-010 AC7) is the right check, because the parameter takes effect in the session that fails.
  - On a fresh volume, the image's entrypoint passes the same arguments to its temporary start-up server.
  - What the route does not remove: the error's own primary message. Most classes carry no value in it ("permission denied for table", "violates not-null constraint", "violates check constraint", "duplicate key value"). Invalid-input messages do quote the value. Django sends parameters bound on the client side, so a value Django did not validate can appear in such a message. The planner keeps the answers in a JSON field and offers fixed choices, so its exposure here looks small. The packet's Outcome still promises more than its criteria hold (F-042).
- **update.sh recreates the db service.**
  - Line 18, `compose up -d --wait db`, recreates the db container when its definition changes (Compose compares a configuration hash). The named volume dbdata survives the recreate, and no init script reruns on a non-empty volume.
  - The web and worker containers are recreated at line 20 because line 17 rebuilds the image.
  - The order matters for TASK-010. Line 17 (`compose build web`, minutes) runs before line 18, so the old db settings stay live for several minutes after the deploy starts (F-043).
- **The compose allowance fits I-001's and I-002's compose-reading tests.** A `command:` key in the db block passes all of these:
  - the service list `^  (\w+):$` and the four-driver count;
  - the web and worker block regexes, and the worker's `index("command:")`, which is confined to the worker block;
  - `^\s+command: (\["gunicorn".*\])`, which a postgres command does not match;
  - the banned-text pattern (`^\s*log\s*(\{|$)` does not match `log_min_error_statement`), and the `--threads`/`--timeout` bans.

  The allowance pins the image, environment, volumes, health check, logging and every other line, and AC5 limits the deploy diff to added lines in the db definition. It is tight about where the change goes, and looser about what may be added (F-046).
- **The TASK-013 criteria are not vacuous where it matters.** AC2 needs at least one match at b7fd1c8 for each failure, otherwise the run is invalid, so the log output must really be read. AC5's compose test must fail at b7fd1c8. AC5 states honestly that check.yml starts its own postgres:16 service, so CI cannot show the effective settings or the server log. That is true of check.yml.
- **TASK-010's second resume.** The order is consistent across In-scope, Migration, Rollout, Task order and AC7: deploy (db recreated, the planner left on), commit check, planner migrate expecting "No migrations to apply", AC7 read-back, then the step 19 rerun. Steps 12 to 18 are not repeated, and their records stand. AC2's tolerance names the one known line. komy's "Keep the rule" is carried into Fixed-decisions with AC6 and S6 unchanged.
- **I-001.** TASK-013's compose change is a change under deploy/server/. Under I-001 v024 TASK-013 AC3 that voids any 8-day window that spans the deploy. This agrees with the packet's "I-001's count restarts after this task's sitting", but I-001 has still recorded nothing since 2026-12-08T19:27:47Z (F-047).

## Findings

### F-041 - [high] TASK-013's local criteria need Docker and update.sh, and the packet itself records that the build machine has no Docker
- Where: 07-execution-handoff.md, TASK-013 AC1 Environment ("local copy started from deploy/server/compose.yaml's db service, PostgreSQL 16 (postgres:16) ...") and AC1 (b) ("moved to the final head by `deploy/server/update.sh` as it stands ... with no other command typed"); AC2 to AC4 ("local copy as in AC1"); In-scope ("the local runs of AC1 to AC4 on PostgreSQL 16 started from the compose file's db service"). Against: the packet's own line 699, which records for TASK-012 "no Docker or journald on the build machine", and docs/evidence/TASK-012-evidence.md section 3 ("no Docker here, journald logging cannot start").
- Problem:
  1. Without Docker, neither the compose db service nor update.sh can run. So AC1 (b), the only pre-hosted proof that the existing route recreates the db service and keeps its data, cannot be met as written, and AC1 to AC4 have no defined environment.
  2. Even with Docker, update.sh as it stands runs `git pull --ff-only` and I-001's apply-host.sh, which changes the machine's journald, logrotate and firewall logging, unless SKIP_PULL=1 and SKIP_HOST=1 are set. "No other command typed" does not say whether those switches are allowed.
  3. Readiness-015 F-037 raised the same gap for TASK-012. T-028 then had to define an equivalent. The packet repeats the requirement while recording the fact that defeats it.
- Why it matters: The building planner must invent the verification environment and decide what stands in for update.sh. That is the guess this gate exists to prevent. If the equivalent skips update.sh, the first run of the recreate path is TASK-010's step 6 on the public copy with the planner on. A failure would then show at AC7 as an S9 stop with the old logging still live, which is one more rework cycle like the one that rejected v019.
- Requested change: Either require a Docker-capable environment for AC1 to AC4 (and name which update.sh switches are allowed), or define the no-Docker equivalent in the packet. A workable equivalent is a throwaway PostgreSQL 16 cluster started with exactly the parameters read from the compose db definition, roles made by 01-roles.sh's own statements, and the server's stderr captured as its log. In that case also state that AC1 (b)'s recreate-by-update.sh part is shown first by TASK-010 AC7, and say what TASK-013's tester records instead.

### F-042 - [medium] TASK-013's Outcome promises no submitted value in any log line, but AC3 can pass with a value in an error's own message, with no decision route and no platform-side check
- Where: TASK-013 Outcome ("a failing statement leaves no submitted value (any form answer or number, plan text, or platform field value) in any line of the server's log"); AC3 Criterion ("or the remaining exposure stated for the lead and komy") and Tolerance ("zero submitted values in any line other than a class's own message as listed"); Delegated-choices (the expected settings leave the primary message).
- Problem:
  1. The chosen route cannot remove a value that PostgreSQL puts in the primary message, for example `invalid input syntax for type ...: "<value>"`. AC3 accepts such a class if the exposure is "stated", which leaves the Outcome false while the task passes. No one is named to decide whether the remaining exposure is acceptable, and no stop condition applies.
  2. The Outcome covers platform field values, but AC3 forces planner-database classes only. AC2 (ii) forces one platform statement, chosen by the builder, which may carry no value in its message at all (permission denied, unique).
- Why it matters: FR-006 and BR-005 are the requirement, and komy as data-owner decided the route on the promise that the server "never writes the statement text or the extra detail lines". That wording is narrower than the Outcome. The tester would have to judge on his own whether a stated exposure passes.
- Requested change: Make the Outcome and AC3 say the same thing. Either narrow the Outcome to what the route delivers (no STATEMENT, DETAIL, HINT, QUERY or CONTEXT line; primary messages listed per class), or keep it and make a value-carrying primary message that validation does not stop an S9 stop routed to komy as data-owner. Then state whether platform-database invalid-input messages are in scope.

### F-043 - [medium] TASK-010's second resume gives lines written under the old settings two different outcomes
- Where: TASK-010 In-scope, second resume point ("the recorded start time of this deploy ... being the start of the rerun's window"; "every text log under /var/log read as whole files"; "any other match, in any place, stops the sitting"; the gap count "from the end of the first step 19 window ... to the start of the new window ... not a criterion"); AC2 Tolerance; Documentation.
- Problem:
  1. Gap lines. A db line written by a failing visitor statement between @1796858560 and the deploy is "counted, not a criterion" by the gap rule. The same line, still in /var/log/syslog, is found by the whole-file read whenever it contains one of the search terms, and those terms include ordinary choice keys such as borehole and solar. AC2 says it stops the sitting. One line, two outcomes.
  2. Inside the new window. The window opens at the deploy's start, but update.sh rebuilds the web image (line 17) before it recreates the db service (line 18). For several minutes inside the new window the planner is on and the old settings are live. A visitor's failing statement then would stop the sitting, although TASK-013 was not yet running.
  3. The gap count reads "db container log lines". After step 6 the db container is new. `docker logs` of the new container holds none of the gap, so a count taken that way is 0 by construction. The count also takes only lines with both `STATEMENT` and `planner_plan`, which misses DETAIL-only lines such as "Failing row contains (...)", which carry the answers.
  4. The rerun's journal window holds none of the tester's scripted activity. Steps 12 to 18 lie in the first window. So AC2's journal result is really the first step 19 search plus the rerun. The packet does not say that the two together are AC2's evidence.
- Why it matters: The tester would decide at the console, with komy and the public planner on, whether a line stops the sitting. The building team should not be choosing that.
- Requested change:
  - Start the rerun window at the moment the recreated db container started (or at AC7's pass).
  - Treat db-container lines dated before that moment the way the gap rule treats them: counted, reported to komy as data-owner, not deleted, not an AC2 match.
  - Take the gap count from the journal or syslog by container name or old tag (not by `docker logs`), and count DETAIL lines too.
  - State that AC2's evidence combines the first search (journals 16:01:03Z to 23:22:40Z) with the rerun.

### F-044 - [low] The known line cannot be "confirmed against the container name" after the db container is recreated
- Where: TASK-010 In-scope, second resume ("the tester confirms the tag against the container name").
- Problem: Step 6 removes the container with short id 0cfb38edafb5 and makes a new nakuru-test-db-1 with a new id, so no live container answers to the old tag. D19.4 already confirmed the mapping.
- Why it matters: As written, the step cannot be done. A tester might treat that as "not confirmed", and so as a stopping match.
- Requested change: Identify the known line by the recorded D19 facts: timestamp 2026-12-09T10:23:37Z, tag 0cfb38edafb5[3801], length 934 and the seven hash-prefixed terms. Cite D19.4 for the container name, and confirm in the journal by its CONTAINER_NAME field if a whole-history read is made.

### F-045 - [low] TASK-013 AC4's "zero new server log lines" will meet PostgreSQL 16's routine checkpoint lines
- Where: TASK-013 AC4 Criterion and Tolerance ("adds no line to the database server's log output"; "zero new server log lines").
- Problem: Since PostgreSQL 15, `log_checkpoints` is on by default. Any run that writes data is followed within `checkpoint_timeout` (5 minutes) by "checkpoint starting" and "checkpoint complete" LOG lines. TASK-013 keeps every other logging parameter at the default, so a correct build can fail AC4, or the tester waives the lines ad hoc.
- Requested change: Aim the tolerance at what matters: no new ERROR, STATEMENT or DETAIL line and no line holding a submitted value. Routine LOG lines (checkpoint, autovacuum) may be listed in the evidence by type only.

### F-046 - [low] "Any other value or additional parameter is recorded with its reason" lets the builder add any server parameter
- Where: TASK-013 Delegated-choices; Prohibited-paths' TASK-013 allowance ("PostgreSQL start-up settings only (server parameters the database server reads when it starts)").
- Problem: The allowance admits any server parameter, for example connections, memory, SSL, `shared_preload_libraries` or a logging parameter that adds output, as long as it is recorded. komy's decision was about not writing statement text and detail lines. AC2 to AC4 would catch some side effects, not all (a memory or connection change).
- Requested change: Limit the allowance to logging parameters that reduce what the server writes. Any other parameter is S5, or S9 if a criterion seems to need it.

### F-047 - [low] I-001 still records neither its stop nor the planner's open-ended exposure, and TASK-013 now also voids any I-001 window spanning its deploy (supersedes F-040)
- Where: .discovery/I-001/MANIFEST.md (last row 2026-12-08T19:27:47Z); I-001 v024 TASK-013 AC3 ("if any deployment changed deploy/server/ ... the window is void and restarts") and Constraints (CON-004, S6). Against: I-002 v020 TASK-010 Constraints and "Widened exposure".
- Problem: Everything in F-040 still holds. In addition, TASK-013's change to deploy/server/compose.yaml reaches the copy only at TASK-010's second-resume deploy. I-001's new day 0 must therefore come after that deploy, not after the first resume.
- Why it matters: It does not block TASK-013 or TASK-010. I-001's next packet would otherwise have to work this out itself.
- Requested change: When I-001 records its stop and new day 0, its refreshed packet cites komy's v018 data-owner decision, scopes its S6 for visitors' planner plans, and places day 0 after TASK-010's second-resume deploy.

### F-048 - [low] The quote of komy's decision cites a row that only paraphrases it, and the two new decisions have no receipt yet
- Where: Header (lines 177 to 186), "Database error log defect", TASK-013 and TASK-010 Fixed-decisions: "Fix it, planner stays on (Recommended)" cited to "MANIFEST.md rejection row 2026-12-09T23:33:15Z"; "Database setting for all (Recommended)" and "Keep the rule (Recommended)" cited as "user turn, relayed by the lead".
- Problem: Row 347 reads "komy chose a proper fix with the planner staying on". The quoted words are in the relay record (line 43). The two later decisions appear only in transition summary row 485, with no receipt id. They widen a deploy-file limit (CON-001) and fix how visitors' plans are handled.
- Requested change: Cite the relay record for the first quote. Have komy's v020 (or successor) approval row quote the other two decisions with a receipt, as the v015 and v018 approvals did.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values come only through the environment. TASK-013's allowance keeps the compose web command byte-identical. |
| F-003 | 001 | fixed | Closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 keeps the timing, hold window and attempt rule. Its attempts are done and not repeated. |
| F-005 | 001 | fixed | The waiting address does not come back. |
| F-006 | 001 | fixed | TASK-009 AC5 (done). |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | Put-back discipline in TASK-010 AC1 and AC6. Rollback names the pre-deploy commit, 1edc74c or ead8dee. |
| F-009 | 001 | fixed | TASK-004 AC6 confirmation by someone other than the builder, re-checked under "Finished tasks at the final head". |
| F-010 | 002 | fixed | S10 unchanged. |
| F-011 | 003 | fixed | SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | S3 still states that no re-run rule applies. |
| F-014 | 004 | fixed | RISK-214 named in prose, citing Q-097. |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | Header still cites the 2026-12-04T18:36:23Z transition row. |
| F-018 | 006 | fixed | Only TASK-013 and then TASK-010 run. TASK-010 resumes from its deploy step. |
| F-019 | 007 | fixed | Unchanged. |
| F-020 | 007 | fixed | Unchanged. |
| F-021 | 007 | fixed | TASK-008 AC5's re-run trigger is carried to TASK-013's head. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | "Finished tasks at the final head" now binds TASK-013's tester against b7fd1c8, with TASK-011's and TASK-012's criteria. |
| F-026 | 011 | fixed | The inspection criteria are still listed with their triggers. |
| F-027 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-028 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-029 | 013 | fixed | As readiness-014 recorded. TASK-013 keeps decision (a) as merged. |
| F-030 | 013 | fixed | As readiness-016 recorded; no switch-off is planned. |
| F-031 | 013 | fixed | "What komy accepted, in full" unchanged from v019. |
| F-032 | 013 | fixed | TASK-010 names one end state. AC6 is word for word as in v019. |
| F-033 | 014 | fixed | As readiness-015 recorded. Its I-001 part is carried in F-047. |
| F-034 | 014 | fixed | As readiness-015 recorded. The packet still says run 48337501715 was "in progress when read". MANIFEST row 18 of v019's freeze recorded success. Not re-checked. |
| F-035 | 014 | fixed | As readiness-015 recorded; unchanged. |
| F-036 | 015 | fixed | As readiness-016 recorded. Its I-001 part is carried in F-047. |
| F-037 | 015 | fixed | Closed for TASK-012 as readiness-016 recorded. The same gap recurs for TASK-013 as F-041. |
| F-038 | 015 | fixed | As readiness-016 recorded; unchanged. |
| F-039 | 016 | withdrawn | Moot. The rights check was carried out at the first resume with all four table rights and schema USAGE true for both nakuru_web and nakuru_worker (relay record "Resume" steps 7 to 9 and 11a: web and worker t,t,t,t,t). The second resume does not repeat it. The wording is unchanged in v020, but no step depends on it any more. |
| F-040 | 016 | withdrawn | Superseded by F-047, which restates it with TASK-013's effect on I-001's window. |

Verdict: NOT READY
