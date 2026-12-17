# Review - readiness pass 020

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 020
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v023
Candidate-hash: sha256:111fdb27fd0763944c83c9e24ef212cb49f2a7929cf6786d6196749ed5335077
Inputs: .discovery/I-002/baselines/handoff/v023/artifacts/07-execution-handoff.md. Read in full: lines 1 to 340 (header with the v022 rework note at 246 to 283, Progress, Packet, Prohibited-paths, Build-test-constraints, start of "Repository and base"), 540 to 940 (drift assessment b7fd1c8 to 246c188, both defect subsections, Blocking questions, Accepted non-blocking uncertainties, Approvals, Named and Widened exposure, Change control with S1 to S10, Existing tests, Finished tasks at the final head, Owner's standing rules, Task order) and 1220 to 1332 (end of TASK-012, all of TASK-013, TASK-014 and TASK-010). Against v022 (.discovery/I-002/baselines/handoff/v022/artifacts/07-execution-handoff.md), with searches only (I have no shell, so no `diff`): criterion rows 63 in v022 and 68 in v023 (TASK-014's five added); v022's TASK-010 AC7 row (line 1211) read against v023's (line 1331). I did not compare the other lines one by one, so "word for word as in v022" for TASK-004 to TASK-013's criteria is taken from the header, not checked. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-019.md in full; the Verdict and Residual-risks lines of readiness-017 (the NOT READY format). To check what the packet cites: .discovery/I-002/MANIFEST.md searched (row 108 holds this hash as the v023 candidate; row 502 records komy's acceptance of F-054 to F-059 with the v022 approval, without a RISK id); evidence/I002-TASK-010/sitting.md lines 40 to 46 (line 46 is the written copy of komy's 2026-12-10 merge decisions); .agent-pipeline/tasks/T-029.md lines 84 to 95 and the matches for S9 and F-059 (how F-049 to F-059 were carried). The build clone /home/user/nakuru-poultry-platform (read-only), file reads only: .git/HEAD (refs/heads/main), .git/refs/heads/main (246c1887560a5656281835a14601549517626b4c), .git/refs/heads/t-029-i002-task013 (30566988006bed25080ceae9c37898c3cd579a71); deploy/server/compose.yaml, deploy/server/update.sh, deploy/server/host/check-logs.sh and tests/test_planner_db_error_log.py in full; docs/evidence/TASK-013-evidence.md lines 225 to 281 and its matches for log_min_messages, FATAL, PANIC, restart and duration; searches of deploy/server/host/, apps/content/logage.py and I-001's compose-reading tests for anything that reads db container log lines; .discovery/I-001 searched for db-container log reliance (none found). The PostgreSQL behaviour I rely on (the server-log rank of LOG, and when a statement is attached to a message) is from PostgreSQL 16's documented behaviour and its elog.c logic as I know it; I ran no server. Not checked, because I have no shell: the aggregate hash, `git diff` between any commits, CI runs, the remote ref, and any Docker or PostgreSQL run. The dispatch held no drafts or author reasoning; I used its context paragraph only as a list of things to check.
Verdict: NOT READY
Residual-risks: none named. This verdict is NOT READY. A later READY WITH ACCEPTED RISKS would name the same MANIFEST risks as readiness-019 (RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208), plus the exposures below.

Also named here, outside the Residual-risks field because none has a RISK id. These are not accepted by this review:
- The widened exposure with no end date (komy's v018 approval), unchanged.
- Until TASK-013 and TASK-014 are on the copy, the planner is public and the copy runs PostgreSQL's default error logging, so any failing planner database statement writes a visitor's answers into the db container log. v023 makes this window longer (TASK-010 now waits for TASK-014 as well). This follows komy's "Merge, then close gap (Recommended)" ("before the sitting finishes") and stays within "Named exposure" and RISK-201, but the lead should say so to komy with the approval.
- The PANIC-with-statement path of F-061, which no setting inside the allowance can close.
- RISK-214 (Q-097), in prose, as before.

NOT READY because of one high finding: the packet picks `fatal`, which removes more from the database log than komy agreed to lose, when another value (`log`) does exactly what komy chose. Its own Outcome and Delegated-choices also disagree on whether that value is allowed. That is a data-owner and operations decision made for komy. It needs komy's answer and a small text fix before TASK-014 is planned. F-061 (medium) corrects a false technical claim that komy's decision rests on. The rest is low. TASK-014 is otherwise well bounded: the allowance is narrow, AC2 and AC4 close the gaps TASK-013's evidence found, and the F-049 to F-059 handling carries over. This review approves nothing.

## What v023 changed, checked

- **Drift, b7fd1c8 to 246c188.** The clone's HEAD is refs/heads/main at 246c1887560a5656281835a14601549517626b4c. The task branch t-029-i002-task013 is at 30566988006bed25080ceae9c37898c3cd579a71, the second parent the packet names. compose.yaml at 246c188 has exactly the one five-line comment and one `command` line the drift table describes. Every other line I compared (image, environment, volumes, health check, the four journald lines, the web command, the volumes section) matches the pins that tests/test_planner_db_error_log.py and I-001's tests hold. tests/test_planner_db_error_log.py is the three-test file described. I could not run `git diff`, `git log` or `gh`, so "no other file changed", the empty `git diff 3056698 246c188` and CI success are taken from the packet. Packet-only verdict: agreed. The only merge is this packet's own TASK-013, inside its allowance.
- **What `log_min_messages = fatal` does.** For `log_min_messages` PostgreSQL ranks the levels debug5 to debug1, info, notice, warning, error, **log**, fatal, panic. LOG ranks above ERROR here (unlike `client_min_messages`). So:
  - `fatal` writes no ERROR, WARNING, NOTICE, INFO or LOG message. It keeps FATAL and PANIC. The packet's statement of this (lines 746 to 750, TASK-014 Outcome) is correct.
  - **`log` writes no ERROR or WARNING message either**, and keeps LOG, FATAL and PANIC. The packet does not consider it (F-060).
  - `log_min_messages` has superuser context, so setting it with `-c` on the server's command line is allowed. TASK-013's evidence (lines 115 to 118) shows nakuru_web and nakuru_worker can read `log_min_messages` with `current_setting`, so TASK-014 AC1 and TASK-010 AC7 can be checked by the logins they name.
- **Can a FATAL line carry a submitted value?** Not that I can find. FATAL messages come from connection start-up and authentication (role and database names, from settings, not from forms), from timeouts, from a lost client connection, from protocol errors and from shutdown ("terminating connection due to administrator command"). An ERROR becomes FATAL only when no error handler is set up (start-up or exit), not while a query runs. With `log_min_error_statement = panic` no statement is attached to a FATAL line, and with `terse` no DETAIL line, so a password-failure FATAL loses its pg_hba DETAIL line too. **PANIC is different** (F-061).
- **Consequences checked.**
  - The db health check is `pg_isready -U postgres` (compose.yaml line 42). update.sh's `up -d --wait db` waits on that check. Neither reads the log. The postgres role exists and local connections are trusted inside the image, so the check writes no FATAL line.
  - TASK-013 measured the restart duration with `pg_isready`, not from log lines (evidence line 146), so TASK-014 AC1 can do the same.
  - I-001's host scripts (check-logs.sh, log-age.sh, clean_logs.py) and logage.py read the oldest journal entry across all units and each container's log driver. None reads db container lines, so a db container that writes almost nothing changes no I-001 check. Only I-001's inventory description of the db container changes. The packet names that in TASK-014's Blast-radius but not in TASK-010's hand-off note to I-001 (F-064).
  - TASK-010 relies on db lines only for the gap count and the known line, both from before the new window. Both are unaffected.
- **The test pin change.** The allowance is narrow: add `log_min_messages` to the chosen set at its value, replace the "absent" assertion, and rename or reword the "only the two" test. Everything else stays (no other `-c`, no ALTER SYSTEM, `command:` count 3, the other pins). With `CHOSEN` carrying the value, the existing first test pins it exactly. One wording gap: "appears exactly once" (F-062).
- **TASK-010's ordering and AC7.** Correct in substance. TASK-013 never reached the copy, which still runs b7fd1c8 with default logging. The second-resume deploy recreates the db container once with all three settings. AC7 now reads all three as both logins on both databases, against the two evidence files. The new window starts at AC7's pass, after the recreate. In the new window, ERROR, WARNING, STATEMENT or DETAIL lines from the db container are S9, which makes the window itself a check that TASK-014 works on the copy. Waiting for TASK-014 before resuming is a fair reading of komy's "before the sitting finishes", and it saves one deploy and one I-001 window reset. The cost is the longer interim exposure named above. A stale sentence remains (F-064), and the gap count can be swamped (F-065).
- **F-049 to F-059 carried.** The TASK-014 Constraints sentence summarises T-029's handling (T-029 lines 86 to 91, read): the lead's Compose build fact and Compose v5.7.1, a missing plugin as a stop, the proxy only as a variable, `git status`, the safe first start, Caddy only, the exit status, web and worker shown running, the override in deploy/server/ word for word, container ids and definition difference, and refusal as S9. It then lifts F-053 and F-059's exclusion for `log_min_messages` only, by komy's decision. TASK-014 AC3 restates refusal as S9 for its own remaining exposure. That closes F-054 to F-059 (closure table).
- **Format and traceability.** TASK-014 has 5 criteria. Each names an environment, fixtures, tolerance, method and evidence owner. Links, verification (VER-201, VER-013), Base-sha, Target-branch, Repository, Prohibited-paths, S3, S5, S7, Task order and Finished tasks at the final head all cover TASK-014. Blocking questions: none. komy's 2026-12-10 decisions are cited to the relay record's last line (line 46, read) and the MANIFEST rejection row. As with the earlier relayed decisions, they have no receipt yet, and komy's v023 approval is expected to carry one. Noted, not a finding.

## Findings

### F-060 - [high] `fatal` throws away more than komy agreed to lose, `log` meets his choice exactly, and the packet contradicts itself on whether `log` is allowed
- Where: TASK-014 Outcome ("no ERROR- or WARNING-level message, and none of the routine LOG lines below FATAL in its order ... only FATAL and PANIC messages are still written"); TASK-014 Delegated-choices ("expected `log_min_messages = fatal` ... any other value is recorded with its reason and must leave no ERROR or WARNING line"); TASK-014 Observability, AC3 and AC4; "Database error log defect" lines 744 to 751; TASK-010 In-scope (3) ("the db container writes only FATAL and PANIC lines"). Against: komy's chosen option as the header quotes it ("add the setting that stops the database writing error lines entirely, knowing database error lines are then lost for diagnosis while the website's own logs stay"); relay record line 46 ("stops database error lines entirely"); PostgreSQL's `log_min_messages` rank (… warning, error, log, fatal, panic).
- Problem:
  1. komy agreed to lose **error lines**. `fatal` also removes every LOG-level line. That includes start-up and shutdown, checkpoints, autovacuum and, most importantly for diagnosis, crash and recovery lines ("server process … was terminated by signal 9", "all server processes terminated; reinitializing", "database system was not properly shut down; automatic recovery in progress"). With `fatal`, a database backend killed by the out-of-memory killer on a small rented server leaves **no line at all** in the db log, and the website only sees connection errors. The packet records this loss (line 749) but does not say komy accepted it, and komy was not offered it.
  2. `log_min_messages = log` writes no ERROR and no WARNING message, so a failing statement still leaves no line. It keeps LOG, FATAL and PANIC. Under the image's defaults, LOG lines carry no submitted value. Statement-logging parameters (`log_statement`, `log_min_duration_statement`, `log_duration`, `log_lock_waits`, `log_connections`) are all off. The crash line's "Failed process was running: <query>" is a DETAIL line, which TASK-013's `terse` already removes. `log_min_error_statement = panic` attaches no statement to a LOG line. So `log` does what komy chose with less loss.
  3. The packet is inconsistent. Delegated-choices allows "any other value" that leaves no ERROR or WARNING line, and that includes `log`. AC1 to AC5 would all pass with `log`. But the Outcome forbids LOG lines, so a builder who reads `pg_settings` (as Delegated-choices requires) and sees `log` must choose between two fields.
- Why it matters: Choosing how much database diagnosis to give up on the server that holds farmers' plans is komy's decision as data-owner and owner of the copy. The packet made it for him, beyond his words, and a less lossy option exists. The contradiction also leaves the builder to pick which field wins.
- Requested change: Put the choice to komy plainly before TASK-014 is planned. `log` keeps start-up, checkpoint and crash lines and drops error and warning lines. `fatal` also drops the start-up, checkpoint and crash lines. Then make the Outcome, Delegated-choices, Observability, AC3 and AC4, "Database error log defect" and TASK-010 In-scope (3) all say the same value, and record why. If komy picks `log`: TASK-010's new-window rule stays as written (ERROR, WARNING, STATEMENT and DETAIL lines are S9; LOG lines allowed and listed by type), and AC3 also lists the LOG classes and whether any can carry a submitted value.

### F-061 - [medium] "TASK-013's two settings keep statement text out of any PANIC message" is false: a PANIC during a planner statement still writes that statement with its values
- Where: TASK-014 Outcome ("TASK-013's two settings stay in effect beside the new one (they still keep statement text and detail lines out of any FATAL or PANIC message)"); TASK-014 AC3 ("expected: role or database names, never a form answer or field value"). Against: `log_min_error_statement`'s documented meaning (the statement is logged for any message at or above the set level, so `panic` still logs it for PANIC messages; panic is the highest value, so no setting can turn this off); TASK-013 evidence line 29 ("`panic` is above `error` and `fatal`", which is true and says nothing about PANIC itself).
- Problem:
  1. A PANIC raised while a backend runs a statement, for example a WAL write failure inside a critical section ("PANIC: could not write to file \"pg_wal/…\""), is written with a STATEMENT line holding that statement's text. On the planner database that is an INSERT with every submitted answer. The original incident showed the driver sends values as literals in the statement text. `terse` removes DETAIL lines, not STATEMENT lines. `log_min_messages` cannot rise above `panic`.
  2. So the Outcome's claim is wrong, and AC3's stated expectation tells the builder what to find instead of asking. If the builder finds this, it is a remaining exposure at the merge approval. komy refused a far more common exposure of the same kind ("Not acceptable"), and no setting inside the allowance can close this one. A refusal is then S9 and another loop. If the builder misses it, komy decides on a false assurance.
  3. It is rare: PANICs are rare, and a disk full enough to cause one may also stop journald writing. But the packet should not state the opposite.
- Why it matters: komy's data-owner decision on TASK-014 rests on what is still written. This path is the one place a whole statement with all its answers can still reach the log.
- Requested change: Correct the Outcome. Remove AC3's "expected … never a form answer". Name the PANIC-with-statement path now as a remaining exposure that no setting inside the allowance can close, so komy accepts or refuses it with the v023 approval and not at the merge. If he refuses, the lead decides the route before TASK-014 starts, for example a logging-driver or log-destination change for the db service, which is outside this allowance and S5 today.

### F-062 - [low] The test pin "appears exactly once" clashes with the allowed comment rewording
- Where: Prohibited-paths, TASK-014 allowance ("the comment block above that line may be reworded to say so"; "the assertion that `log_min_messages` is absent from the compose file is replaced by one that it appears exactly once at that value"); TASK-014 AC5. Against: tests/test_planner_db_error_log.py line 53 (`assert "log_min_messages" not in COMPOSE`, a whole-file check); compose.yaml lines 24 to 28 (the comment names each of TASK-013's settings by name).
- Problem: A comment reworded "to say so" in the style of TASK-013's will naturally name `log_min_messages=fatal`. Then a whole-file "exactly once" assertion fails. Two readings are possible, the file or the command line, and the builder must pick one. The command-line reading adds nothing: the first test already rejects a setting given twice. The module docstring and the comment inside the "only the two" test ("nothing that raises log_min_messages") also need rewording. The allowance names only "the test" for renaming or rewording.
- Requested change: Say which: for example "appears exactly once on the db `command` line at that value, and nowhere else in the file except the db comment block". Allow the docstring and that test's comment to be reworded to match.

### F-063 - [low] AC2's "zero lines" at the final head has no check in the same capture that the log is being read
- Where: TASK-014 AC2 (tolerance: "zero lines per failure at the final head; at 246c188 at least one ERROR line per class … otherwise the log output was not read"); AC3 (forced FATAL cases).
- Problem: The before-state proves the reading method works at 246c188. At the final head, "no line" is the expected result. So a broken capture (wrong container after the recreate, a logging-driver override that is never read, a wrong time window) looks like a pass. AC3's forced FATAL lines would prove the capture works, but AC2 does not tie them to the same capture or window.
- Requested change: For each AC2 run at the final head, require a forced FATAL line (for example a wrong made-up password) inside the same capture window, read by the same method. If that line is missing, the run is invalid, not passed.

### F-064 - [low] Stale and missing wording after TASK-014 was added
- Where: TASK-010 In-scope, second resume ("then, read-only, AC7's check that TASK-013's settings are in effect on the copy for both databases", where AC7 now checks all three); "Named exposure" (line 863, "until TASK-013 is on the copy"); TASK-010 Constraints, hand-off note to I-001 (covers the compose change and the window reset, not that the db container's log then holds only FATAL and PANIC lines, which TASK-014's Blast-radius names); "Accepted non-blocking uncertainties" line 823 and TASK-014 Constraints ("accepted by komy as risks", which have no RISK id; MANIFEST row 502).
- Problem: These are small disagreements between fields. The resume text could lead to a two-setting check, though AC7 governs. The exposure sentence understates how long the default logging lasts. I-001's next inventory would find a near-silent db container without being told why.
- Requested change: Change the In-scope sentence to "all three settings". Change "Named exposure" to "until TASK-013 and TASK-014 are on the copy". Add one clause to the I-001 hand-off note about the db container's log content after the deploy. Say "accepted by komy with the v021 and v022 approvals (no RISK id)".

### F-065 - [low] The gap count can be swamped by the worker's own STATEMENT and DETAIL lines, which hides what komy needs to know
- Where: TASK-010 In-scope (3), gap count ("every line containing `STATEMENT` or `DETAIL`, counts only … reported to the lead for komy as data-owner (such lines may hold a visitor's answers …)"). Against: TASK-013 evidence lines 238 to 244 (a running worker writes `one_run_per_slot` duplicate-key ERROR lines by design, 62 in about 15 seconds after a restart). On the copy, which still runs default logging, each of those also writes a DETAIL "Key (…)=(…)" line and a STATEMENT line.
- Problem: From @1796858560 to the new window's start, the copy may hold many worker job-slot lines, which never carry a visitor's answer. A single STATEMENT-or-DETAIL count then tells komy nothing about the planner. The search-term count only finds made-up terms, not a stranger's real answers.
- Requested change: Split the gap count, still counts only with no content shown, into lines that name the planner table (for example containing `planner_plan`) and all other lines. Report the first figure to komy as the one that can hold visitor answers.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values come only through the environment. TASK-014's allowance keeps the compose web command byte-identical. |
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
| F-018 | 006 | fixed | Only TASK-014 and then TASK-010 run. TASK-010 resumes from its deploy step. |
| F-019 | 007 | fixed | Unchanged. |
| F-020 | 007 | fixed | Unchanged. |
| F-021 | 007 | fixed | TASK-008 AC5's re-run trigger is carried to TASK-014's head. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | "Finished tasks at the final head" binds TASK-014's tester against 246c188. |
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
| F-041 | 017 | fixed | As readiness-018 recorded. TASK-014 uses the same local environment. |
| F-042 | 017 | fixed | As readiness-018 recorded. TASK-013's remaining exposure went to komy at the merge, as designed. |
| F-043 | 017 | fixed | The new window still starts at AC7's pass, now with all three settings. |
| F-044 | 017 | fixed | The known line is still identified by its D19 facts. |
| F-045 | 017 | fixed | As readiness-018 recorded; unchanged. |
| F-046 | 017 | fixed | As readiness-018 recorded. TASK-014's allowance is narrower still: `log_min_messages` only. |
| F-047 | 017 | fixed | The I-001 hand-off note now names the second-resume deploy. Its missing clause on db log content is new, as F-064. |
| F-048 | 017 | fixed | As readiness-018 recorded. The 2026-12-10 decisions follow the same pattern (relay record line 46, no receipt yet). |
| F-049 | 018 | fixed | As readiness-019 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056, as readiness-019 recorded. |
| F-051 | 018 | withdrawn | Superseded by F-057, as readiness-019 recorded. |
| F-052 | 018 | withdrawn | Superseded by F-058, as readiness-019 recorded. |
| F-053 | 018 | withdrawn | Superseded by F-059, as readiness-019 recorded. |
| F-054 | 019 | fixed | Lead's fact: `docker compose build web` with the untracked override built the image on a scratch copy at b7fd1c8, Compose v5.7.1 (T-029 line 86; MANIFEST row 502). A missing Compose plugin, or a Compose build needing more than the four items, is a stop. TASK-013 then built through update.sh. TASK-014 carries the same rule for 246c188. komy's acceptance (row 502) has no RISK id, so this is not closed as accepted-risk. |
| F-055 | 019 | fixed | Proxy only as `${HTTPS_PROXY}`, not typed on the command line; `git status` before the commit; no `git add -A`; evidence lists the CA path, the variant diff, the network and the argument names (T-029 line 87). TASK-014 carries it and its Documentation requires `git status`. |
| F-056 | 019 | fixed | No setup.sh system part; same file discovery as update.sh, no `-f`; `CADDY_GLOBAL=local_certs` or no Caddy; links redacted (T-029 line 88). Carried by TASK-014's Constraints. |
| F-057 | 019 | fixed | Caddy only, by name; update.sh's exit status and failing line recorded; web and worker shown running (T-029 line 89). Carried; TASK-014 AC4 also runs with web and worker running. |
| F-058 | 019 | fixed | Untracked `compose.override.yaml` in deploy/server/, no `COMPOSE_FILE`, removed afterwards; db container ids and definition difference recorded (T-029 line 90). Now also in TASK-014 AC1 and Documentation. |
| F-059 | 019 | fixed | Point 1: refusal at the merge is S9 (T-029 line 91; TASK-014 AC3). komy settled TASK-013's own refusal by choosing TASK-014. Point 2: the exclusion was lifted for `log_min_messages` only, by komy's 2026-12-10 decision, and kept for every other setting. Which value is right is a new question, F-060. |

Verdict: NOT READY
