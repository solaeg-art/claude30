# Review - readiness pass 018

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 018
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v021
Candidate-hash: sha256:139b7c552cfd00a34d30ef5d2a59027d026f975d7ed55f6f2e6d96b22c9779de
Inputs: .discovery/I-002/baselines/handoff/v021/artifacts/07-execution-handoff.md. I read lines 1 to 270 (header, Packet), lines 575 to 838 ("Database error log defect", copy facts, "Blocking questions" to "Task order") and lines 1125 to 1201 (end of TASK-012, TASK-013 and TASK-010) in full. Lines 271 to 574 and TASK-004 to TASK-012 were located by heading only. Against v020 I checked only that both hold 63 criterion rows and that TASK-010 AC1, AC4, AC5, AC6 and AC7 read the same; I did not compare TASK-013 or the other rows line by line. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-017.md in full; the verdict and finding headings of readiness-013 to readiness-016 (to keep the severity scale the same). To check what the packet cites: .discovery/I-002/MANIFEST.md lines 18, 105, 106 and 484 to 488, and a search for v020, v021, the three quoted decisions, "Docker" and the candidate hash (it matches line 106 and the dispatch); evidence/I002-TASK-010/sitting.md in full (45 lines); .agent-pipeline/tasks/T-027.md searched for TASK-013, Docker, step 19, resume and komy; .discovery/I-001/MANIFEST.md searched for 2026-12-09 and 2026-12-10 (no row). The build clone /home/user/nakuru-poultry-platform (read-only) was read with file reads only: deploy/server/compose.yaml, update.sh, setup.sh, Caddyfile, Dockerfile and .gitignore in full; tests/ searched for override, glob, listdir, iterdir and COMPOSE_FILE, and tests/test_planner_logs.py lines 300 to 324 read. Not checked, because I have no shell: the aggregate hash, refs/heads/main's commit, `git ls-remote`, the working tree, CI, and any Docker, Compose or PostgreSQL run. The lead's Docker fact (2026-12-09T23:54Z: daemon started, `docker run --rm postgres:16 postgres --version` printed 16.16, one Docker Hub answer 429) comes from the dispatch and the packet. The relay record's line 44 confirms only "confirmed postgres:16 runs". The dispatch held no drafts or author reasoning; I used its summary only as a list of things to check.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208

Also named here, outside the Residual-risks field because none has a RISK id. These are not accepted by this review:
- The widened exposure with no end date (komy's v018 approval). It is recorded in an approval row, not as a RISK entry.
- Until TASK-013 is on the copy, the planner is public. Any failing planner database statement writes a visitor's answers into the db container log, which is kept 5 days in the journal and 5 rotations in syslog. This rests on komy's "Fix it, planner stays on (Recommended)" (relay record line 43). The packet names it under "Named exposure" within RISK-201.
- New in v021: TASK-013 AC3's remaining exposure. An error's own primary message can carry a submitted value that validation does not stop (for example the invalid-input message). The packet routes this to komy as data-owner at the merge approval. It is a decision still to come, not a risk accepted now.
- RISK-214 (Q-097), in prose, as before.

READY WITH ACCEPTED RISKS means no finding below forces the building planner to invent a business or architecture decision. F-049 and F-050 are medium findings about the local build environment, the same kind as readiness-015 F-037. The building planner can bound them in the task record, as T-028 did for F-037. Fixing them in the packet first is cheaper. It is the lead's and komy's call. This review approves nothing.

## What v021 changed, checked

- **F-041 (Docker).**
  - Constraints now require a working Docker daemon and quote the lead's fact. They name `SKIP_HOST=1` as required and `SKIP_PULL=1` as optional, with the checkout moved by git first, and say these are the only extras allowed.
  - If Docker, its daemon or an image pull is not available, the task stops, and nothing is quietly substituted. The local PostgreSQL 16 binaries are explicitly not a stand-in for the compose and update.sh paths.
  - AC1 (b) now names the two switches.
  - This closes the finding as raised. What is still open is listed below (F-049 to F-052).
- **The logging-driver override (new, local only).** It is safe for AC1 if it is used in the same way throughout.
  - The override changes only the services' logging driver. PostgreSQL writes the same stderr whatever driver collects it, so `docker logs` with a json-file or local driver sees what journald would see on the copy. AC2 to AC4 read the same text.
  - AC1 reads `current_setting` through new sessions and compares data. A logging driver cannot change either.
  - The weak points are how the override is applied and when (F-052). If it is added between the Base-sha start and the update.sh run, the db container is recreated because of the override, not because of TASK-013's change. AC1 (b) would then pass without showing that update.sh picks up the new settings by itself. In practice Compose always notices a change to `command:`, so this is a gap in the proof, not a likely false pass.
- **The allowance for a service that fails to start (new, local only).** It does not touch AC1's settings and data checks. But it is wider than its example, and it leaves out how update.sh behaves (F-051).
  - update.sh has `set -euo pipefail`, so a failure at line 20 (`compose up -d web worker caddy`) ends the script with an error and without "Updated.".
  - "A service unrelated to the database" does not clearly exclude web and worker, and both use the database.
  - Nothing requires web and worker to be shown running after the upgrade. Yet TASK-010's deploy depends on exactly that, with the planner on.
- **F-042.** The Outcome now promises only what the settings deliver: no STATEMENT, DETAIL, HINT, QUERY or CONTEXT line, and the primary message still logged. AC3 forces at least three planner classes and one platform class. It lists each primary message, records whether validation stops a value before any statement, and holds the merge for komy's data-owner decision. The Outcome and AC3 now agree. What happens if komy says no is still open (F-053).
- **F-043.**
  - The rerun window opens when AC7 passes. That is after the db container has been recreated and the settings are shown in effect, so the minutes while the web image rebuilds fall outside it.
  - Lines dated before the window are reported and are not a stop, in two groups: the known line, and the gap.
  - The gap count comes from the host journal by container name across both container ids, not from `docker logs`. It counts `STATEMENT` or `DETAIL` lines.
  - AC2's evidence is stated as the first step 19 search together with the rerun.
  - AC2's Tolerance carries the same rule. I found no remaining case where one line gets two outcomes.
- **F-044.** The known line is identified by its D19 facts: 2026-12-09T10:23:37Z, tag 0cfb38edafb5[3801], length 934, and the seven fingerprints. These match the relay record lines 40 to 42 character for character. Its CONTAINER_NAME is checked if the whole journal history is read. No live container is needed.
- **F-045.** AC4 now aims at ERROR, STATEMENT and DETAIL lines and at lines holding a submitted value. Routine checkpoint, autovacuum and start-up lines are allowed and listed by type.
- **F-046.** Prohibited-paths and S5 limit the compose allowance to `log_min_error_statement`, `log_error_verbosity` and any further `log_*` parameter that is strictly needed and reduces what the server writes. Non-logging parameters and logging parameters that add output are S5. One corner is still open (F-053).
- **F-047.** TASK-010 Constraints carry the hand-off note: I-001's new day 0 comes after the second-resume deploy, and I-001 is to cite komy's v018 decision and scope its S6. I-001's MANIFEST still has no row for 2026-12-09 or 2026-12-10. That is I-001's step, and as before it does not block this packet.
- **F-048.** The header now gives one source for all three decisions: the relay record, line 43 for "Fix it" and line 44 for the other two. The quoted words match those lines. The packet says plainly that MANIFEST row 484 only paraphrases the first decision and that none has its own receipt yet. One small inconsistency remains in the source the packet now cites. Relay line 43 dates "Fix it" "about 23:4x UTC", but MANIFEST row 484 (2026-12-09T23:33:15Z) already records it. The relay time is approximate and the MANIFEST row is the timed record. Nothing in execution depends on this.
- **Unchanged parts.** I spot-checked TASK-010 AC1, AC4, AC5, AC6 and AC7: they read the same as in v020. Base-sha b7fd1c8, Task order, S7, Clean-tree-policy and "Finished tasks at the final head" are consistent with each other. TASK-013 has 5 criteria and TASK-010 has 7. Blocking questions: none. No source file is prescribed and no estimate is given.

## Findings

### F-049 - [medium] The Docker fact covers pulling and running postgres:16, not the Compose plugin or building the app image, and the stop rule does not say what a failed build means
- Where: TASK-013 Constraints ("a working Docker daemon on the build machine is required ... if Docker, its daemon or an image pull is not available ... the task stops"); AC1 (b) ("moved to the final head by `deploy/server/update.sh` as it stands"); AC1 (a). Against: deploy/server/update.sh lines 9 and 17 (`docker compose ...`, `compose build web`); Dockerfile lines 4 and 8 (`FROM python:3.12-slim`, `RUN pip install --no-cache-dir -r requirements.txt`).
- Problem:
  1. AC1 (b) runs update.sh as it stands, which needs the `docker compose` plugin. It rebuilds the web image at line 17, and no `SKIP_BUILD` is allowed. The first build pulls python:3.12-slim from Docker Hub, which already answered 429 once. It also runs `pip install` inside the build, through the session's TLS-intercepting proxy, without that proxy's settings or CA unless they are passed in. AC1 (a) and the Base-sha start also need the web image, to run `create_planner_database` and `migrate`.
  2. The lead's fact shows only that `docker run` of postgres:16 works. It does not show `docker compose version` or a successful build of the web image.
  3. The stop rule names "Docker, its daemon or an image pull". A missing Compose plugin, or a build that fails at `pip install`, fits none of these exactly.
  4. The fact's exact output (16.16, the 429) is recorded only in the packet. The relay record has one line ("confirmed postgres:16 runs").
- Why it matters: If the build fails, the builder has to choose between stopping, building the image beforehand with proxy settings, or adding `SKIP_BUILD=1`, which the "only things allowed" sentence excludes. That is the same kind of choice F-041 asked the packet to settle.
- Requested change: Before or at the start of TASK-013, show that `docker compose version` and a build of the web image at Base-sha work in the build session, and record both. Say that a missing Compose plugin or a failed image build is a stop like an unavailable pull. Say whether building the image beforehand, with the proxy settings recorded and never committed, is allowed before the update.sh run. Confirm that `SKIP_BUILD` is not allowed.

### F-050 - [medium] How the local copies are first started is not limited: setup.sh as root changes the build machine, and Caddy may ask a public certificate service for a certificate
- Where: TASK-013 Constraints ("the db service is started from deploy/server/compose.yaml ... with local .env and app.env holding made-up values only"; the `SKIP_HOST=1` rule, written for update.sh only); AC1 (a) and (b). Against: deploy/server/setup.sh lines 24 to 66 and 120; deploy/server/Caddyfile lines 3 to 8; Build-test-constraints ("no outbound connection on any copy, in any test or run"; "komy's authenticator link ... written as [REDACTED:secrets]").
- Problem:
  1. AC1 (b) needs a working copy at Base-sha, and the repository's own way to start one is setup.sh. Run as root without `SKIP_SYSTEM=1`, setup.sh installs packages, turns on the ufw firewall, runs `apply-host.sh settings` (the journald and logrotate changes the packet keeps away from the build machine for update.sh), and may add swap and edit /etc/fstab.
  2. setup.sh only accepts a web address shaped like a domain, which becomes SITE_ADDRESS. The Caddyfile notes that CADDY_GLOBAL "stays empty on a real server; tests set it to local_certs". With a made-up domain and CADDY_GLOBAL empty, Caddy starts and tries to get a certificate from a public certificate service. That is an outbound connection the packet forbids.
  3. setup.sh line 120 prints a (made-up) authenticator link, which the packet lists as a secret.
  4. The packet does not say whether setup.sh may be used, or with which switches.
- Why it matters: The packet's own rule that the build machine's log and firewall settings are never touched can be broken by the obvious first step, and so can its rule of no outbound connection. The builder has to work out the safe route alone.
- Requested change: Name how the Base-sha and fresh local copies are started: setup.sh with `SKIP_SYSTEM=1`, or the same compose steps by hand, recorded. Require `CADDY_GLOBAL=local_certs` (as the Caddyfile says tests do) or a local-only site address, so that no certificate request leaves the machine. Require any printed authenticator link to be redacted.

### F-051 - [low] The allowance for a service that fails to start is wider than its example, and it does not require web and worker to be shown running after the upgrade
- Where: TASK-013 Constraints ("a service unrelated to the database that cannot start locally (for example Caddy, for its ports) is recorded and does not fail AC1 provided update.sh's db recreate and migrate steps completed"). Against: update.sh lines 5 and 20 (`set -euo pipefail`; `compose up -d web worker caddy`).
- Problem:
  1. "Unrelated to the database" can be read to cover web or worker, and both connect to the database.
  2. Under `set -e`, any failure at line 20 ends update.sh with a non-zero exit status and no "Updated.". The packet does not say what the tester records in that case.
  3. Nothing in TASK-013 shows that web and worker come back up after the db container is recreated. TASK-010's deploy depends on exactly that, with the planner on.
- Requested change: Limit the allowance to Caddy by name. Require the tester to record update.sh's exit status and the line that failed, and to show web and worker running (and healthy where a check exists) after the run, for example with `compose ps`. Any other service that fails is a stop.

### F-052 - [low] How the logging-driver override is applied, and when, is not stated
- Where: TASK-013 Constraints ("one local-only compose override that changes nothing but the services' logging driver ... its full text recorded in the evidence and never committed"; "both are recorded and are the only things allowed besides 'no other command typed'"). Against: update.sh line 9 (`docker compose --project-directory "$HERE"`, no `-f`); .gitignore (covers `.env` and `*.env`, not an override file).
- Problem:
  1. update.sh will read an untracked `compose.override.yaml` in deploy/server/ by itself, but .gitignore does not cover that file, so "never committed" rests on care alone. The other way, a `COMPOSE_FILE` variable, would be a third extra next to `SKIP_HOST` and `SKIP_PULL`, which the "only things allowed" sentence excludes.
  2. The packet does not require the override to be in place, word for word the same, from the Base-sha start through the update.sh run and the AC2 before-state runs. If it is added in between, the db container is recreated because of the override, and AC1 (b) no longer shows that TASK-013's change alone makes update.sh recreate the db.
- Requested change: Name the method: the untracked override file in deploy/server/, listed in the evidence with its full text and removed afterwards, or else allow `COMPOSE_FILE` by name. Require the same override from the first Base-sha start to the end of every local run. Record the db container id before and after update.sh, and the definition difference that caused the recreate.

### F-053 - [low] AC3's decision by komy has no path for a refusal, and the logging allowance could admit a setting that hides the error line the Outcome keeps
- Where: TASK-013 Outcome ("the server still logs that an error happened, with the error's own primary message"; "which komy as data-owner decides at the merge approval"); AC3 ("the merge waits for that decision"); Prohibited-paths' TASK-013 allowance ("another `log_*` parameter only if it is strictly needed to keep submitted values out of the server's log and reduces what the server writes").
- Problem:
  1. If komy does not accept a remaining exposure, the packet does not say what follows: a stop to the lead, a further setting, or a change to validation.
  2. Raising `log_min_messages` above `error` reduces output and keeps values out, so it fits the allowance's words. It would also remove the primary message that the Outcome and the Risk-class-rationale ("too much hides errors") keep. A builder trying to avoid the refusal case could reach for it.
- Requested change: State that a refusal by komy at the merge approval is S9, routed to the lead with the class's evidence, and that the builder does not pick a fix. Exclude from the allowance any setting that stops the error line itself (for example `log_min_messages` above `error`).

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
| F-008 | 001 | fixed | Put-back discipline in TASK-010 AC1 and AC6. Rollback names the commit before the second resume (b7fd1c8), or 1edc74c or ead8dee. |
| F-009 | 001 | fixed | TASK-004 AC6, checked by someone other than the builder, re-checked under "Finished tasks at the final head". |
| F-010 | 002 | fixed | S10 unchanged. |
| F-011 | 003 | fixed | SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | S3 still says no re-run rule applies. |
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
| F-025 | 010 | fixed | "Finished tasks at the final head" binds TASK-013's tester against b7fd1c8. |
| F-026 | 011 | fixed | The inspection criteria are still listed with their triggers. |
| F-027 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-028 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-029 | 013 | fixed | As readiness-014 recorded. |
| F-030 | 013 | fixed | As readiness-016 recorded; no switch-off is planned. |
| F-031 | 013 | fixed | "What komy accepted, in full" unchanged. |
| F-032 | 013 | fixed | TASK-010 names one end state. AC6 reads the same as in v020. |
| F-033 | 014 | fixed | As readiness-015 recorded. Its I-001 part was carried in F-047. |
| F-034 | 014 | fixed | As readiness-015 recorded. The packet still says main's run 48337501715 was "in progress when read"; not re-checked. |
| F-035 | 014 | fixed | As readiness-015 recorded; unchanged. |
| F-036 | 015 | fixed | As readiness-016 recorded. Its I-001 part was carried in F-047. |
| F-037 | 015 | fixed | Closed for TASK-012. It recurred for TASK-013 as F-041, closed below. |
| F-038 | 015 | fixed | As readiness-016 recorded; unchanged. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | A Docker daemon is required, `SKIP_HOST=1` is required and `SKIP_PULL=1` is allowed, unavailability is a stop, and no stand-in is used. The gaps the rework left or introduced are new findings F-049 to F-052. |
| F-042 | 017 | fixed | The Outcome and AC3 agree. A value-carrying primary message goes to komy as data-owner before the merge. AC3 forces a platform-database class. What happens on a refusal is F-053. |
| F-043 | 017 | fixed | The window starts at AC7's pass. Earlier lines are reported, not a stop. The gap count comes from the journal by container name across both ids and counts DETAIL lines. AC2's evidence combines both searches. |
| F-044 | 017 | fixed | The known line is identified by its D19 facts, which match the relay record. CONTAINER_NAME is checked if the whole history is read. |
| F-045 | 017 | fixed | AC4 aims at ERROR, STATEMENT and DETAIL lines and value lines. Routine lines are listed by type. |
| F-046 | 017 | fixed | The allowance is limited to the two parameters and any strictly needed `log_*` parameter that reduces output. The `log_min_messages` corner is F-053. |
| F-047 | 017 | fixed | The hand-off note is in TASK-010 Constraints. I-001 still records nothing for 2026-12-09 or later; that is I-001's step and does not block. |
| F-048 | 017 | fixed | All three decisions are cited to the relay record lines 43 and 44, whose words match. The missing receipts are stated, to come with komy's next approval. The relay's "about 23:4x UTC" for "Fix it" is earlier-looking in MANIFEST row 484 (23:33:15Z); noted, not a finding. |

Verdict: READY WITH ACCEPTED RISKS
