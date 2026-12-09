# Review - readiness pass 015

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 015
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v018
Candidate-hash: sha256:34ba3c0d95316a6a1c661d6693c805dce327c61ae1719399af503e27ea2c05cb
Inputs: .discovery/I-002/baselines/handoff/v018/artifacts/07-execution-handoff.md. I read lines 1 to 250 (header, Packet, the start of "Repository and base"), lines 300 to 603 (the end of the 3d1aca6 drift facts, the 1edc74c drift assessment, the new "Planner database rights defect", copy facts, "Blocking questions" to "Task order") and lines 820 to 930 (TASK-009 AC5 to AC7, TASK-011, TASK-012 and TASK-010) in full. Lines 250 to 300 (the 6e967f8 to 3d1aca6 drift, unchanged history) and TASK-004 to TASK-009 (lines 604 to 819) were only located by heading. I compared TASK-010 with .discovery/I-002/baselines/handoff/v016/artifacts/07-execution-handoff.md lines 758 to 783 side by side, and checked by search that v016's TASK-010 AC1, AC4 and AC5 rows equal v018's; the AC2, AC3 and AC6 rows were compared only by reading v018 against readiness-014's record of them. v016's switch-off paragraph (its line 445) was located but not re-read; readiness-014 F-033 quotes the same restart sentence from it. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-014.md. To check what the packet cites, I used these. .discovery/I-002/MANIFEST.md: the candidate row (line 103), the handoff/v015 and v016 approval rows (lines 127 and 128), the export and rejection receipts (lines 336 to 339) and the transition rows 460 to 467. evidence/I002-TASK-010/sitting.md in full. .agent-pipeline/tasks/T-027.md: searched only (decision rows 116 to 118, carried notes line 92). .agent-pipeline/tasks/T-008.md: searched for Docker. .discovery/I-001/MANIFEST.md: searched for 2026-12-09 (no rows). The execution clone /home/user/nakuru-poultry-platform was read with file reads only: .git/HEAD (refs/heads/main) and refs/heads/main (1edc74c2abb34be9d22b55c2ecaf6cc3997e04ff); deploy/server/initdb/01-roles.sh, apps/core/migrations/0002_protections_and_release1.py, apps/planner/routers.py, apps/planner/models.py, apps/planner/jobs.py, apps/planner/management/commands/create_planner_database.py, apps/planner/migrations/0002_plan.py, deploy/server/update.sh and .github/workflows/check.yml in full; config/settings/base.py lines 80 to 129 and a search; apps/planner/plans.py lines 40 to 153; searches of deploy/server/compose.yaml, apps/core/guard.py, apps/ (for `SET ROLE` and retention use) and tests/ (for `SET ROLE`, `RunSQL`, grants and migration-list checks); tests/test_planner_plan.py lines 440 to 470; the test names of tests/test_planner_migration_check.py. Not checked, because I have no shell: the aggregate hash (it matches the dispatch and MANIFEST line 103), `git ls-remote`, the working-tree state, CI logs, a live PostgreSQL run of any grant, and the hosted copy itself. The dispatch summarised the change and the diagnosis. I used that summary only as a list of things to check, not as evidence. It held no drafts or author reasoning.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208

Also named, outside the Residual-risks field because it has no RISK id: the widened exposure of TASK-010, accepted by komy as risk-owner and data-owner with the v015 approval (MANIFEST line 127) and bounded by komy with the v016 approval (line 128, "Off at the first planned date ... even if the 8-day count restarts"). RISK-214 is named in prose (Q-097), as before.

## Residual risks named for the human decision

- The MANIFEST "Risks" entries linked to SLICE-002 are the same as in v016 (packet line 532). Each has an "accepted" row by komy. This verdict accepts none of them.
- The widened exposure. komy's v016 decision bounds it at the first planned new day-8 date. The packet's text still states the wider reading (F-036). The lead should restate komy's v016 bound when he asks komy to approve v018, so that the v018 approval row does not appear to reverse it.
- The 20-minute public window of 2026-12-09 (about 10:19 to 10:39 UTC, 0 plans saved) fell inside the sitting exposure komy accepted with v008 to v016. It needs no new acceptance. The packet records it under "Named exposure".
- RISK-214 (Q-097, owner komy), in prose. The lead still has to tell komy that MANIFEST "Profile-rationale" shows the old fail-closed wording.

## What v018 changed, checked

- **The diagnosis matches the code.**
  - 01-roles.sh creates nakuru_app and nakuru_retention (no login), nakuru_owner (CREATEDB, in both), nakuru_web (in nakuru_app only) and nakuru_worker (in both). It creates the platform and ledger databases, no planner database, and grants no table rights. This is as the packet states.
  - Core 0002's GRANTS_SQL is quoted correctly: schema USAGE, the four table rights, sequence USAGE and SELECT, the same two default privileges to nakuru_app and nakuru_retention, then UPDATE, DELETE and TRUNCATE on core_eventlog and core_accesslog taken back from nakuru_app.
  - PlannerRouter returns None for every app other than the planner, so the audit router keeps core's migrations off the planner database. The packet's point stands: `migrate --database planner` records core 0002 there but runs none of its statements.
  - create_planner_database runs `CREATE DATABASE` as the owner login and grants nothing. Migration 0002_plan creates the table and grants nothing.
  - base.py gives the planner alias the process role's login (web, worker or owner). So on a copy the web process reaches planner_plan as nakuru_web, with only nakuru_app's rights.
  - The relay record (Diagnosis D.2 to D.4) shows `has_table_privilege` false for SELECT and INSERT, CONNECT and USAGE true, and no grants on the table. That is what an owner-created table in a fresh PostgreSQL 16 database looks like.
  - CI (check.yml) creates nakuru_app, nakuru_retention, nakuru_owner (no CREATEROLE) and the ledger roles only, and runs pytest as the owner. So the build could not see the defect. This is as stated.
- **The worker's sweep gets the rights it needs.** jobs.sweep calls `clear_stale_attempts` (select, then a filtered delete) and `delete_expired` (select ids, then delete). The web path needs INSERT (`claim`), SELECT, UPDATE (`finish`'s save, `record_visit`) and DELETE (`discard`, `clear_if_stale`). nakuru_worker is in nakuru_app (01-roles.sh line 16), so SELECT, INSERT, UPDATE and DELETE for nakuru_app cover both processes.
  - No planner code takes nakuru_retention. Only apps/privacy does, with `SET LOCAL ROLE`, on models from the platform-wide registry. Plan is not in that registry. The packet's "retention only if some planner code takes it" is right.
  - The plan's primary key is a UUID with no identity column, so no sequence right is needed at 1edc74c.
  - The sweep's counts and job-run rows go to the platform database, where the worker already has rights.
- **TASK-012 is safe.** The ceiling in Constraints is SELECT, INSERT, UPDATE and DELETE, plus sequence USAGE and SELECT should one ever exist. It names no TRUNCATE, REFERENCES, TRIGGER, schema CREATE, ownership change, PUBLIC grant, grant option or membership. That is no broader than nakuru_app's rights on the platform database, and narrower for nakuru_retention.
  - Out-of-scope keeps 01-roles.sh, update.sh, setup.sh, compose, Caddy, .github/workflows/, apps/core/migrations/ and platform-database rights unchanged, and allows no role creation. Prohibited-paths names those files explicitly for TASK-012.
  - AC2 checks the rights per table and role, and the default privileges, against the platform database. AC5 checks that no statement drops or alters anything, that 0001 to 0004 are byte-identical and that platform rights are unchanged.
  - The rights to Django's migration-record table in the planner database are left open (F-038).
- **TASK-012 is testable.**
  - A planner migration that runs only SQL passes `allow_migrate` with no model name, so the router sends it to the planner database only. On the default database it is recorded as applied and runs nothing. That makes the AC5 `sqlmigrate` reads meaningful.
  - The build already uses `SET ROLE nakuru_app` and `SET LOCAL ROLE nakuru_app` in existing tests (tests/test_hosted_test_phones.py line 146, tests/test_build_checks.py line 98). nakuru_owner is a member of nakuru_app in CI. So AC1's route needs no workflow change.
  - At 1edc74c the test planner database has no grants, so AC1's "fails at Base-sha" is reachable.
  - No existing test lists planner migrations or forbids SQL migrations. test_planner_plan.py compares columns only. TASK-011's guard test is about model state and the plan-only table set, neither of which a grant changes.
  - The local run (AC3, AC4) logs in as nakuru_web and nakuru_worker as the dispatch states. AC4's environment is open to doubt (F-037).
- **TASK-012 can be carried out on the copy by the normal deploy.** update.sh migrates the default database as the owner and starts web and worker. Then komy types the existing `migrate --database planner` as the owner, which TASK-010 already runs. The hosted planner database and its table are owned by nakuru_owner (relay record steps 3 to 4), so the owner can grant on them and set its own default privileges.
  - TASK-010's In-scope and Migration fields now expect the migrate step to apply what TASK-012 lists. They add a read-only `has_table_privilege` check for nakuru_web and nakuru_worker before the switch, with S9 and the switch kept off on failure.
  - TASK-010 no longer expects "No migrations to apply" for the resumed deploy, which would have been wrong. Two of TASK-012's suggested routes cannot do this (F-038).
- **TASK-010's resume is coherent.** The Constraints precondition adds TASK-012's merge and the packet-only Base-sha refresh. Rollback now names 1edc74c (or ead8dee). Documentation keeps the paused sitting's record beside the resumed one.
  - AC1's "before the sitting" is the paused sitting's step-2 record, with GUNICORN_CMD_ARGS named as this task's new entry. That matches relay step 12 ("new names GUNICORN_CMD_ARGS and NAKURU_PLANNER_PUBLIC only") and the switch-off line ("GUNICORN_CMD_ARGS line kept").
  - The public window (switch on at 10:18:57Z, off at about 10:39, 0 rows) matches the relay record.
  - The AC1 to AC6 rows I compared are unchanged. Clean-tree-policy and S7 treat TASK-012's own merge as expected, and they still require the refresh for TASK-010 because the toolkit's drift check cannot apply the exclusion.
- **Readiness checks.** There are no blocking questions. TASK-012 has 6 criteria. It traces to SLICE-002, FR-001, FR-004 and FR-006, and to VER-013, VER-004 and VER-006. Each criterion names an input, an output, the environment, the tolerance, the method and the evidence owner. Repository, branch and Base-sha 1edc74c are present, and the clone's HEAD is at 1edc74c. No source file is prescribed and no estimate is given.

## Findings

### F-036 - [medium] The packet still states the restart reading that komy rejected with the v016 approval, and the "first planned date" is now unset
- Where: 07-execution-handoff.md, "The switch-off (readiness-013 F-030)" (line 546: "if I-001's count restarts ... the switch stays on until the restarted count's day-8 check unless komy switches it off earlier"). Also TASK-010 Outcome, Risk-class-rationale, Blast-radius and Rollout ("until I-001's new day-8 check"). Against: MANIFEST line 128 (v016 approval, risk-owner: "goes off on the first planned new day-8 date, about 8 days after go-live, even if I-001's count restarts") and transition row 463. I-001 MANIFEST has no row on 2026-12-09.
- Problem:
  1. readiness-014 F-033 asked for komy's reading to be recorded. komy chose the narrower one, but v018 still carries the old sentence word for word. The building planner had to settle the conflict itself (T-027 decision row 118, "taken from komy's latest decision, not from ... the older wording").
  2. komy's bound is "about 8 days after go-live". The go-live of 2026-12-09 failed after 20 minutes and was switched off. The packet does not say whether the first planned date counts from the resumed sitting or from 2026-12-09.
  3. F-033's second part is still open. I-001 has recorded neither the stop of the old count nor a new day 0, nor whether its scripted run makes planner plans.
- Why it matters: TASK-012 is not affected. TASK-010 can still run, because it ends with the switch left on and does not carry out the switch-off. But the packet komy is asked to approve describes a longer exposure than he accepted. Without a note, his v018 approval row would sit beside two conflicting statements of the same risk-owner decision.
- Requested change:
  - At the refresh TASK-010 already needs after TASK-012's merge, replace the restart sentence with komy's v016 bound. Say which go-live it counts from, and have the resumed sitting record that date with its end time.
  - Until then, the lead quotes komy's v016 bound when asking for the v018 approval, so the approval row keeps it.
  - I-001's side records the stop and the new day 0 no later than the end of the resumed sitting, as F-033 asked.

### F-037 - [medium] TASK-012 AC4 requires the unchanged compose file locally, which may not start in the building environment
- Where: TASK-012 AC4, Environment ("local copy started from the unchanged compose file with the deploy roles"). Clone: deploy/server/compose.yaml, where every service uses `logging: driver: journald` (lines 39 to 77) and the db service mounts ./initdb. .agent-pipeline/tasks/T-008.md row 162 ("In this container `docker ps` fails (no daemon)").
- Problem: The compose file now sends every container's output to the host journal. Docker refuses to start a container with the journald driver when the host has no journald, and the building container has been recorded without a Docker daemon. The criterion offers no equivalent and names no stop route. S8 covers only the hosted copy, and S5 is about changing deploy files. Earlier local criteria (TASK-009 AC6) asked only for the unchanged compose web command.
- Why it matters: The planner either has to invent an equivalent, such as running the compose web and worker commands with their NAKURU_PROCESS logins, or has to stop without a defined route. Either way it is a guess about what counts as the proof. The proof is still important: it is the only build-side run that logs in as nakuru_web and nakuru_worker themselves.
- Requested change: State what counts if the compose file cannot start locally. For example: roles made by running 01-roles.sh, the web process started from the compose web command with NAKURU_PROCESS=web and the deploy web login, and the worker started from the compose worker command with NAKURU_PROCESS=worker, with any deviation from the compose file recorded. Otherwise name the stop route. AC3's environment ("deploy roles") would read the same way.

### F-038 - [low] Two suggested routes cannot meet AC3, and rights on Django's migration-record table are left open
- Where: TASK-012 In-scope ("... or `deploy/server/update.sh` as it stands") and Delegated-choices ("or a step inside the existing planner command"). Against: TASK-012 AC2 and AC3, and TASK-010 In-scope ("the planner command is run again only to show it reports the database exists and changes nothing"). Clone: update.sh line 19 (default-database migrate only), create_planner_database.py lines 37 to 39 (returns early when the database exists), routers.py `allow_migrate`.
- Problem:
  1. update.sh migrates only the default database, where the router skips planner migrations, so it cannot apply planner-database rights as it stands. A step inside the planner command either never runs on an existing copy (the early return) or runs there, which contradicts TASK-010's "changes nothing" and AC3's "no other database command typed". In practice only a planner migration applied by `migrate --database planner` meets every criterion.
  2. A grant "on all tables" in the planner database also covers Django's migration-record table there. That stays within the platform ceiling, where core 0002 did the same. But the planner's code never needs it, and AC2 checks only "every planner table".
- Why it matters: It is small, and AC3 catches a wrong choice. But a route the packet offers should be one that can pass.
- Requested change: At the next refresh, drop or qualify the two routes. Say whether nakuru_app may hold rights on the planner database's migration-record table, and have AC2's listing include that table either way.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values come only through the environment (TASK-010 AC5; GUNICORN_CMD_ARGS was a new app.env entry at the paused sitting, compose web command unchanged). |
| F-003 | 001 | fixed | Reader gaps were closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 keeps the client-side timing, the hold window and the attempt rule. The 2.0-second limit is never relaxed. |
| F-005 | 001 | fixed | The waiting address does not come back. The exposure is named and accepted by komy (MANIFEST lines 127 and 128). |
| F-006 | 001 | fixed | TASK-009 AC5 (done) compared the 462 original-base test ids. |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | The put-back discipline stays in TASK-010 AC1 and AC6. Rollback names 1edc74c or ead8dee. |
| F-009 | 001 | fixed | TASK-004 AC6 keeps confirmation by someone other than the builder, re-checked under "Finished tasks at the final head". |
| F-010 | 002 | fixed | S10 still routes a threaded-run failure to komy. |
| F-011 | 003 | fixed | SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | S3 still states that no re-run rule applies, with the reason. |
| F-014 | 004 | fixed | RISK-214 is named in prose with komy as acceptance owner, citing Q-097. |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | The header still cites the 2026-12-04T18:36:23Z transition row and the Profile-rationale wording. |
| F-018 | 006 | fixed | Only TASK-012, then TASK-010, are to be planned and run. |
| F-019 | 007 | fixed | TASK-009 merged with the line-136 insertion checked (AC1). |
| F-020 | 007 | fixed | Q-105 is unchanged. TASK-005 is merged. |
| F-021 | 007 | fixed | The TASK-008 AC5 oracle is unchanged. Its re-run trigger is restated for TASK-012's head. |
| F-022 | 008 | withdrawn | Superseded by F-023, as readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | "Finished tasks at the final head" now also binds TASK-012's tester, against 1edc74c, with TASK-011's criteria added. |
| F-026 | 011 | fixed | The three inspection criteria are still listed, with their triggers. |
| F-027 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-028 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-029 | 013 | fixed | As readiness-014 recorded. TASK-012's Fixed-decisions keep decision (a) as merged. |
| F-030 | 013 | fixed | As readiness-014 recorded. What is still open is carried in F-036. |
| F-031 | 013 | fixed | As readiness-014 recorded; the "What komy accepted, in full" list is unchanged. |
| F-032 | 013 | fixed | TASK-010 still names one end state (switch left on), and AC6 has one reading. |
| F-033 | 014 | fixed | komy chose the reading with the v016 approval (MANIFEST line 128: off at the first planned new day-8 date even if the count restarts). The packet text not yet carrying it, the go-live date it counts from, and I-001's missing records are carried as F-036. |
| F-034 | 014 | fixed | The result of run 48205860311 is recorded as success in the relay record's pre-sitting line (evidence/I002-TASK-010/sitting.md line 5) and in transition row 462. The packet's CI table still says "in progress when read"; the refresh after TASK-012 can update it. |
| F-035 | 014 | fixed | komy as architect kept decision (a) "knowing the hook wraps Django's ProjectState.from_apps process-wide only while makemigrations or migrate run" (MANIFEST line 128). |

Verdict: READY WITH ACCEPTED RISKS
