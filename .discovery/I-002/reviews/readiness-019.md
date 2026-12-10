# Review - readiness pass 019

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 019
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v022
Candidate-hash: sha256:0f2ddb56535813e15dd79345eb5a5025a18377b553ec5acd00ff02a1d5e62a00
Inputs: .discovery/I-002/baselines/handoff/v022/artifacts/07-execution-handoff.md. I read lines 1 to 60, 195 to 284 (the v022 rework note, Packet, Prohibited-paths, Build-test-constraints) and 360 to 369 in full, and lines 1130 to 1209 (end of TASK-012, all of TASK-013, TASK-010 through AC5) in full. Against v021 (.discovery/I-002/baselines/handoff/v021/artifacts/07-execution-handoff.md) I compared, with file reads and searches only (I have no shell, so no `diff`): the total line counts (1200 in v021, 1211 in v022); v021 lines 196 to 225 against v022 lines 196 to 236 (v022 adds one 11-line paragraph, lines 213 to 223); v021 lines 1147 to 1153 against v022 lines 1158 to 1164 (TASK-013 Constraints changed; Permissions-and-dependencies, Migration, Rollout, Rollback, Observability and Documentation read the same); and, as a check that nothing else moved, the line positions of every match for Dockerfile, override, SKIP_, requirements.txt, PIP_, .gitignore and git-ignored (all v021 lines reappear exactly 11 lines later in v022, plus the new matches in the Constraints line), the count of criterion rows (63 in both), of lines naming a RISK id (31 in both) and of lines naming b7fd1c8 (35 and 37; the two new ones are the rework note's line 222 and the Constraints line). I did not compare the remaining lines one by one. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-018.md in full, and the closure rows for F-033 to F-041 in readiness-015 to readiness-018 (to keep the closure practice the same). To check what the packet cites: .discovery/I-002/MANIFEST.md searched for v021, v022, "local tweak" and the candidate hash (row 107 holds this hash as the v022 candidate; rows 493, 494, 496 and 497 read); evidence/I002-TASK-010/sitting.md in full (46 lines; line 45 is the written copy of komy's 2026-12-10 decision). The build clone /home/user/nakuru-poultry-platform (read-only), file reads only: deploy/server/update.sh, deploy/server/compose.yaml, Dockerfile, .gitignore and .dockerignore in full. Not checked, because I have no shell: the aggregate hash, refs/heads/main's commit, the working tree, CI, `docker compose version`, and any Docker or Compose run. The lead's scratch-copy build fact (CA copied into the build context, a Dockerfile variant adding only a COPY of the CA and ENV PIP_CERT after WORKDIR, `--network host`, the proxy as a build argument) comes from the dispatch; the packet itself records only the failing build, and the relay record's line 45 says only "proved a local-only workaround on a scratch copy". The dispatch held no drafts or author reasoning; I used its summary only as a list of things to check.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208

Also named here, outside the Residual-risks field because none has a RISK id. These are not accepted by this review:
- The widened exposure with no end date (komy's v018 approval), unchanged.
- Until TASK-013 is on the copy, the planner is public and any failing planner database statement writes a visitor's answers into the db container log (5 days in the journal, 5 rotations in syslog). Unchanged; "Named exposure" within RISK-201.
- TASK-013 AC3's remaining exposure (an error's own primary message can carry a value that validation does not stop), routed to komy as data-owner at the merge approval. Unchanged; a decision still to come.
- F-056 to F-059, which restate readiness-018's F-050 to F-053 against v022. komy accepted those with the v021 approval (MANIFEST row 493), against v021's hash and without a RISK id. The lead should put F-056 to F-059 to komy with the v022 approval.
- RISK-214 (Q-097), in prose, as before.

READY WITH ACCEPTED RISKS means no finding below forces the building planner to invent a business or architecture decision. The new allowance is tight in what it may change, and it does not change what AC1 to AC4 prove. The two findings new in substance are low: one is the likely next stop (the fix was proven with `docker build`, not through Compose), and one is about leak paths that rest on care rather than on a check. F-056 (medium) and F-057 to F-059 (low) carry readiness-018's F-050 to F-053 forward, updated for v022. They are about the local build environment and how the building planner bounds it. This review approves nothing.

## What v022 changed, checked

- **Scope of the change.** Two places only: a new rework note in the header (lines 213 to 223) and TASK-013's Constraints line (line 1158). Everything else I located sits exactly 11 lines later than in v021, with the same text where I compared it. Base-sha b7fd1c8, the 63 criterion rows, Prohibited-paths, Build-test-constraints and TASK-013's other fields are unchanged. TASK-013's Documentation field was **not** updated (see F-055).
- **What the allowance permits.** Four local-only things: an untracked copy of the session's CA file in the build context; an untracked Dockerfile variant that differs from the tracked Dockerfile "only by two added lines after WORKDIR" (copy the CA, set `PIP_CERT`), with its full diff in the evidence; build network `host`; the proxy as build arguments. "Nothing else differs." These go through the one override file, which may hold only these and the logging driver. The tracked Dockerfile, requirements.txt and every other tracked file stay as Prohibited-paths says (Dockerfile is named there as byte-identical), and any change to them is S5. This matches the lead's fact and komy's words (relay line 45; header lines 216 to 219).
- **It cannot change what AC1 to AC4 prove about the db settings.**
  - The override does not touch the db service. The db settings live in compose.yaml's db definition, which is what AC1 reads with `current_setting` and what update.sh line 18 recreates.
  - The image change is limited to a CA file and an environment variable that only pip reads. The app code is copied by the tracked Dockerfile's unchanged `COPY . .` (line 9). gunicorn, the worker, the planner's logging and its redaction filter run the same. AC2 to AC4 read the db server's output, which the web image cannot alter.
  - The CA is put in the certificate folder but nothing in the variant runs a trust-store update, and the app makes no outbound call (AI stand-in). So the running processes trust nothing new in practice.
- **It cannot change what AC1 (b) proves about the update.sh path.**
  - SKIP_BUILD stays out. "No pre-built image is used and the build still runs inside update.sh" keeps update.sh line 17 (`compose build web`) in the path. This settles readiness-018 F-049's question about building beforehand.
  - "Applied the same way from the first start at b7fd1c8 through the update.sh run" means the override does not appear between the two ends, so it cannot be what causes the db recreate. That answers half of readiness-018 F-052's second point (now F-058).
  - Because the override is now needed for *every* build here, leaving it out at any step makes the build fail and stops the task. It cannot pass quietly.
  - The untracked files survive `git checkout` from b7fd1c8 to the final head. TASK-013 may not touch the Dockerfile, so the variant is still "tracked Dockerfile plus two lines" at both ends.
- **It fits Compose and update.sh at b7fd1c8.**
  - update.sh line 9 calls `docker compose --project-directory "$HERE"` with no `-f`. So an untracked `compose.override.yaml` in deploy/server/ is read on its own, and no new environment variable is needed.
  - Compose merges an override's `build:` keys (`dockerfile`, `network`, `args`) into compose.yaml's `build: {context: ../..}` for web (line 12, via the `x-app` anchor).
  - Docker's predefined proxy build arguments (`HTTP_PROXY`, `HTTPS_PROXY`, `NO_PROXY` and lower-case forms) need no `ARG` line, which fits "only two added lines". They are also kept out of the image history by default.
  - worker shares the image `nakuru-platform:local`. update.sh builds web only, and line 20 reuses that image, so overriding web's build is enough.
  - Two things are not shown: Compose's handling of `network: host` on this machine, and the effect of an explicit `-f` at the first start. See F-054 and F-056.
- **Proxy credential.** The Constraints line forbids any secret or proxy credential in the evidence. But the evidence must hold the override's "full text", and nothing says the proxy has to be written as a variable rather than as its value (F-055).
- **Stop rule.** "The app image's build fails even with the local build allowance" is now a named stop, reported to the lead as under S3. This closes the main part of F-049. A missing Compose plugin is still not named (F-054).
- **The outbound-connection rule.** Build-test-constraints forbids an outbound connection "on any copy, in any test or run". The build's pip install was already implied by update.sh line 17 in v021, and the CI installs the same way. The allowance only lets that existing step pass through the session proxy. I read the rule as covering running copies and the AI key (CON-004, RISK-208, VER-205), not image builds. No finding.
- **Decision source.** The header gives "direct user turn, 2026-12-10, relayed by the lead". The relay record's line 45 holds the same words. As with the three 2026-12-09 decisions (F-048), there is no receipt or MANIFEST approval row for it yet. Row 496 cites it in the rejection. It should come with komy's v022 approval. Noted, not a finding.

## Findings

### F-054 - [low] The fix was proven with `docker build` on a scratch copy, not through `docker compose build` with the override, and a missing Compose plugin is still not a named stop
- Where: TASK-013 Constraints, local build allowance ("the build network `host`, and the proxy passed as build arguments"; "the override is applied the same way ... so `update.sh`'s own build step builds the image"; "or the app image's build fails even with the local build allowance, the task stops"). Against: update.sh lines 9 and 17; relay record line 45; the dispatch's description of the scratch build (`--network host`, the proxy as a build argument).
- Problem:
  1. The packet records only the failing build (`docker build` at b7fd1c8 fails at `pip install`). The successful scratch build comes from the dispatch and the relay's one sentence. It was a plain `docker build` with command-line flags.
  2. TASK-013 must get the same result through `docker compose build web`, inside update.sh, using an override's `build.network: host`, `build.dockerfile` and `build.args`. Compose's build path (BuildKit or bake, depending on the Compose version) treats host networking differently from `docker build --network host`. On some versions it asks for a `network.host` entitlement. Nobody has shown this path working on the build machine, or `docker compose version`.
  3. A missing Compose plugin is still not in the stop list (readiness-018 F-049 point 3).
- Why it matters: The stop rule is clear, so the builder will not have to invent anything. But this is the most likely next stop, and each stop costs a packet loop and another approval from komy. If the Compose path needs one more setting (for example an entitlement, or a builder choice), the allowance's "nothing else differs" sentence would exclude it.
- Requested change: Before TASK-013 starts, the lead or the building planner runs `docker compose version` and one `docker compose build web` on a scratch copy at b7fd1c8, using the override as the allowance describes, and records both in the packet or the task record. Name a missing Compose plugin as a stop. If Compose needs anything beyond the four listed items, bring it back to komy rather than letting the builder add it.

### F-055 - [low] "Never committed" and "no proxy credential in evidence" rest on care, not on a check, and the evidence list was not updated
- Where: TASK-013 Constraints ("The CA file, the Dockerfile variant and the override file are never committed (the evidence shows `git status` before the commit and `git diff --name-status b7fd1c8 <final head>` without them ...)"; "its full text recorded in the evidence"); TASK-013 Documentation (unchanged from v021: "any logging-driver override in full"); Prohibited-paths and TASK-013 AC5 ("new files" allowed). Against: .gitignore (covers `.env` and `*.env` only); .dockerignore (excludes `.git`, the two env files and `**/*.env`, not a CA file, a Dockerfile variant or `compose.override.yaml`); Dockerfile line 9 (`COPY . .`).
- Problem:
  1. Prohibited-paths and AC5's diff check allow any new file. A committed CA file, Dockerfile variant or `compose.override.yaml` would pass AC5. Only the Constraints sentence and a human reading the `git status` output would catch it. Nothing in .gitignore stops a `git add -A`.
  2. .dockerignore does not exclude the three files, so `COPY . .` puts all three into the local image under /app. That is harmless while the image stays local and the CA is public. But if the override writes the proxy's value literally, any credential in it lands in an image layer. And the override's "full text" must go in the evidence, so the builder must redact it by hand.
  3. If the proxy values are passed with the update.sh command, that is an extra next to SKIP_HOST and SKIP_PULL, which "the only things allowed" excludes. If they are inherited from the session's environment and read through interpolation in the override, it is not. The packet does not say which.
  4. The Documentation field still lists only "any logging-driver override in full". It does not list the CA file's path, the Dockerfile variant's diff, the build network or the build arguments that the Constraints line requires in the evidence.
- Why it matters: A leak would be a committed file on main or a credential in the evidence. Either could happen without any criterion failing. The fixes cost a few words.
- Requested change: Require the override to name the proxy only by interpolation (for example `${HTTPS_PROXY}`), using Docker's predefined proxy argument names, so its full text can be recorded word for word with no credential. Say the values come from the session's existing environment and are not an added command-line extra. Require the three paths to be listed in the clone's local `.git/info/exclude` (never committed), or named in the evidence's `git diff --name-status` check as absent. Bring the Documentation field into line with the Constraints line.

### F-056 - [medium] How the local copies are first started is not limited: setup.sh as root changes the build machine, Caddy may ask a public certificate service for a certificate, and an explicit `-f` would skip the override (restates readiness-018 F-050 for v022)
- Where: TASK-013 Constraints ("the db service is started from deploy/server/compose.yaml ... with local .env and app.env holding made-up values only"; the `SKIP_HOST=1` rule, written for update.sh only; the override "applied the same way from the first start at b7fd1c8 through the `update.sh` run"); AC1 (a) and (b). Against: deploy/server/setup.sh lines 24 to 66 and 120; deploy/server/Caddyfile lines 3 to 8; update.sh line 9 (no `-f`); Build-test-constraints ("no outbound connection on any copy, in any test or run"; "komy's authenticator link ... written as [REDACTED:secrets]"). Unchanged in v022 apart from the override point.
- Problem:
  1. AC1 (b) needs a working copy at Base-sha, and the repository's own way to start one is setup.sh. Run as root without `SKIP_SYSTEM=1`, setup.sh installs packages, turns on the ufw firewall, runs `apply-host.sh settings` (the journald and logrotate changes the packet keeps away from the build machine), and may add swap and edit /etc/fstab.
  2. setup.sh accepts only a web address shaped like a domain, which becomes SITE_ADDRESS. With CADDY_GLOBAL empty (the Caddyfile says tests set it to `local_certs`), Caddy tries to get a certificate from a public certificate service. That is an outbound connection the packet forbids.
  3. setup.sh line 120 prints a (made-up) authenticator link, which the packet lists as a secret.
  4. New in v022: the override must be in place "from the first start". If that start is made by hand with an explicit `-f compose.yaml`, Compose does not read `compose.override.yaml`. The build then fails and stops the task, not by design.
  5. The packet does not say whether setup.sh may be used, or with which switches.
- Why it matters: The obvious first step can break the packet's own rules: that the build machine's log and firewall settings are never touched, and that no outbound connection is made. And the new allowance can fail at its first step. The builder has to work out the safe route alone.
- Requested change: Name how the Base-sha and fresh local copies are started: setup.sh with `SKIP_SYSTEM=1`, or the same compose steps by hand, recorded. Either way, use the same file discovery as update.sh (no `-f`; from deploy/server/ or with `--project-directory`), so the override applies. Require `CADDY_GLOBAL=local_certs` or a local-only site address, so that no certificate request leaves the machine. Require any printed authenticator link to be redacted.

### F-057 - [low] The allowance for a service that fails to start is wider than its example, and it does not require web and worker to be shown running after the upgrade (restates readiness-018 F-051, unchanged in v022)
- Where: TASK-013 Constraints ("a service unrelated to the database that cannot start locally (for example Caddy, for its ports) is recorded and does not fail AC1 provided update.sh's db recreate and migrate steps completed"). Against: update.sh lines 5 and 20 (`set -euo pipefail`; `compose up -d web worker caddy`).
- Problem:
  1. "Unrelated to the database" can be read to cover web or worker, and both connect to the database.
  2. Under `set -e`, any failure at line 20 ends update.sh with a non-zero exit status and no "Updated.". The packet does not say what the tester records in that case.
  3. Nothing in TASK-013 shows that web and worker come back up after the db container is recreated. TASK-010's deploy depends on exactly that, with the planner on.
- Requested change: Limit the allowance to Caddy by name. Require the tester to record update.sh's exit status and the line that failed, and to show web and worker running (and healthy where a check exists) after the run, for example with `compose ps`. Any other service that fails is a stop.

### F-058 - [low] How the override is applied is still not named, and the db recreate's cause is not recorded (restates readiness-018 F-052, partly answered in v022)
- Where: TASK-013 Constraints ("one local-only compose override file is allowed, its full text recorded in the evidence and never committed"; "The override is applied the same way from the first start at b7fd1c8 through the `update.sh` run"; "both are recorded and are the only things allowed besides 'no other command typed'"). Against: update.sh line 9 (`docker compose --project-directory "$HERE"`, no `-f`); .gitignore (covers `.env` and `*.env`, not an override file).
- Answered in v022: the override is applied the same way from the first b7fd1c8 start through the update.sh run. Since every build now needs it, leaving it out fails loudly. So the override can no longer be what causes the db recreate between the two ends.
- Problem:
  1. The method is still not named. In practice it can only be the untracked `compose.override.yaml` in deploy/server/, which update.sh reads by itself, because a `COMPOSE_FILE` variable would be an extra that the "only things allowed" sentence excludes. .gitignore does not cover that file (see F-055).
  2. The db container id before and after update.sh, and the definition difference that caused the recreate, are not required in the evidence.
- Requested change: Name the method (the untracked override file in deploy/server/, listed in the evidence with its full text and removed afterwards). Record the db container id before and after update.sh, and the definition difference that caused the recreate.

### F-059 - [low] AC3's decision by komy has no path for a refusal, and the logging allowance could admit a setting that hides the error line the Outcome keeps (restates readiness-018 F-053, unchanged in v022)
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
| F-002 | 001 | fixed | Thread values come only through the environment. TASK-013's allowance keeps the compose web command byte-identical, and the build allowance does not touch compose.yaml. |
| F-003 | 001 | fixed | Closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 keeps the timing, hold window and attempt rule. Its attempts are done and not repeated. |
| F-005 | 001 | fixed | The waiting address does not come back. |
| F-006 | 001 | fixed | TASK-009 AC5 (done). |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | Put-back discipline in TASK-010 AC1 and AC6. Rollback names b7fd1c8, 1edc74c or ead8dee. |
| F-009 | 001 | fixed | TASK-004 AC6, re-checked under "Finished tasks at the final head". |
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
| F-032 | 013 | fixed | TASK-010 names one end state; unchanged. |
| F-033 | 014 | fixed | As readiness-015 recorded. Its I-001 part was carried in F-047. |
| F-034 | 014 | fixed | As readiness-015 recorded; not re-checked. |
| F-035 | 014 | fixed | As readiness-015 recorded; unchanged. |
| F-036 | 015 | fixed | As readiness-016 recorded. Its I-001 part was carried in F-047. |
| F-037 | 015 | fixed | Closed for TASK-012. It recurred for TASK-013 as F-041. |
| F-038 | 015 | fixed | As readiness-016 recorded; unchanged. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-018 recorded; unchanged in v022. |
| F-042 | 017 | fixed | As readiness-018 recorded; unchanged. |
| F-043 | 017 | fixed | As readiness-018 recorded; unchanged. |
| F-044 | 017 | fixed | As readiness-018 recorded; unchanged. |
| F-045 | 017 | fixed | As readiness-018 recorded; unchanged. |
| F-046 | 017 | fixed | As readiness-018 recorded; the `log_min_messages` corner stays open, now as F-059. |
| F-047 | 017 | fixed | As readiness-018 recorded; unchanged. |
| F-048 | 017 | fixed | As readiness-018 recorded. The new 2026-12-10 decision follows the same pattern: its words are in the relay record's line 45, with no receipt yet. |
| F-049 | 018 | fixed | The failed build happened as predicted. v022 answers it. A build failure even with the allowance is a named stop. Building beforehand is excluded ("no pre-built image ... the build still runs inside update.sh"), so SKIP_BUILD stays out. The way to build here is bounded to four listed local-only items, by komy's decision. Not yet shown: the Compose path itself and `docker compose version`; and a missing Compose plugin is still not a named stop. Both are carried as F-054. |
| F-050 | 018 | withdrawn | Superseded by F-056 (medium), which restates it against v022 and adds the explicit `-f` point. Not accepted by this review. komy's acceptance with the v021 approval (MANIFEST row 493) was against v021's hash and has no RISK id. |
| F-051 | 018 | withdrawn | Superseded by F-057 (low), which restates it unchanged against v022. Not accepted by this review. komy's acceptance with the v021 approval (row 493) was against v021's hash and has no RISK id. |
| F-052 | 018 | withdrawn | Superseded by F-058 (low), which restates it against v022 with the part v022 answered. Not accepted by this review. komy's acceptance with the v021 approval (row 493) was against v021's hash and has no RISK id. |
| F-053 | 018 | withdrawn | Superseded by F-059 (low), which restates it unchanged against v022. Not accepted by this review. komy's acceptance with the v021 approval (row 493) was against v021's hash and has no RISK id. |

Verdict: READY WITH ACCEPTED RISKS
