# Review - readiness pass 029

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 029
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v032
Candidate-hash: sha256:97a233d54f506b7dc4e20307ddecd02f4dcaba1d611fbabed15ce32be836e6a2
Inputs: .discovery/I-002/baselines/handoff/v032/artifacts/07-execution-handoff.md. Read: lines 460 to 559 (the v030 and v031 rework paragraphs, with the v032 paragraph new at 476 to 494; Progress; sensitive profile; Packet with Clean-tree-policy at 530 and Prohibited-paths at 531; the start of "Repository and base"), 800 to 833 (the new "Drift assessment 593bcaf to 1756d3c" at 803 to 817, and the 8c5f960 to 593bcaf assessment), 1119 to 1243 (Blocking questions, Accepted non-blocking uncertainties, Approvals and residual-risk acceptance, Change control S1 to S10, Existing tests, Finished tasks, Task order) and 1643 to 1715 (TASK-015 and TASK-016 in full). Searched v032 for `v032`, `v031`, `F-092`, `F-093`, `readiness-028`, `1756d3c`, `48575693406`, `Base-sha` and `database planner`. For comparison, handoff v031 lines 1654 to 1661 and the TASK-016 criterion rows. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-028.md in full. To check what the packet cites: .discovery/I-002/MANIFEST.md rows 121 to 123 (row 123 holds this hash as the handoff/v032 candidate; row 122 shows v031 invalidated), the Risks rows 310 to 337, the transition rows 584 and 586 to 588; evidence/I001-TASK-014/sitting.md lines 30 to 38; evidence/I002-TASK-010/sitting.md lines 51 to 62. Build clone /home/user/nakuru-poultry-platform, read-only, file reads only: .git/HEAD, .git/refs/heads/main and .git/refs/remotes/origin/main (both 1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad; the remote-tracking ref only as of the clone's last fetch); apps/farmers/migrations/0006_notice_platform_wording.py; apps/planner/migrations/0006_limits_check_and_counts.py; apps/planner/routers.py; apps/core/routers.py (by search); config/settings/base.py (by search); apps/planner/apps.py; apps/planner/limitsgate.py; apps/planner/views.py (by search); deploy/server/update.sh; deploy/server/compose.yaml; deploy/server/initdb/01-roles.sh; a search of apps/ for default privileges and grants; Dockerfile; .dockerignore; docs/evidence/TASK-015-evidence.md (by search). Not checked, because I have no shell: the aggregate hash, `git diff` between v031 and v032 or in the clone, `git log` and the merge's parents, any CI run, and any run on the hosted copy. The dispatch stated that main CI run 48575693406 on 1756d3c completed with success, as the lead's confirmation. I did not use that statement as evidence. I relied only on what the frozen packet records (line 811) and on MANIFEST row 588, and I could verify neither.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208, RISK-215

The residual risks above are those the packet links (line 1169). MANIFEST rows 310 to 337 show each one accepted by komy as risk-owner. This verdict only names them; it accepts nothing. Outside the field, as before and not accepted by this review: the widened exposure with no end date (lines 1173 to 1185); the PANIC-with-statement residual (accepted at the v024 approval, no RISK id, line 1187); RISK-214 in prose (Q-097, line 1189).

READY WITH ACCEPTED RISKS. v032 is the packet-only drift refresh it says it is. What it says about 1756d3c, the two migrations TASK-016 will meet and how they route matches the clone. TASK-016's two preconditions are met as recorded. Its safety with the planner on and with visitors, and the hand-off of the I-001 window restart, are unchanged from v031 and still hold. There are three new low findings, all about TASK-016's wording. None makes the planner invent a business or architecture decision, so none blocks komy's decision:

- **F-094 (low).** On the hosted copy the drift-check status will read "release unknown". The image has no git data and nothing sets `NAKURU_RELEASE`, and TASK-016 may not add a setting. The packet says to wait for a pass "with its time and release".
- **F-095 (low).** The wait for the first pass is tied to "before AC3 starts". AC2's form GET, if run earlier, gets the busy page and would fail for no real reason.
- **F-096 (low).** Two bare citations, "relay record line 54" and "relay record line 62", follow citations of a different relay record that has only 38 lines.

readiness-028's F-092 and F-093 are closed as withdrawn: TASK-015 is done and its merged code does what both asked (see the closure table). This review approves nothing and accepts no risk.

## What v032 changed, checked

- **Candidate and scope of change.**
  - MANIFEST row 123 lists handoff/v032 as the candidate with this hash. Row 122 shows v031 invalidated. Row 586 records execution's S7 rejection of v031 for the move to 1756d3c, and row 588 the v032 freeze.
  - The v032 paragraph (lines 476 to 494) lists the changes "and only these". Base-sha is now 1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad (line 529). The baselines are unchanged (lines 523 to 525).
  - Every line I compared after the paragraph sits 39 lines later than in v031. For example, TASK-016 Out-of-scope moved from 1655 to 1694, and its AC1 from 1670 to 1709. That fits the new paragraph, the new drift assessment and the restated sections. I could not diff the two versions. I compared TASK-016's In-scope, Constraints, Migration and Rollout with v031 and found only the listed changes: the named migrations, the expected commit 1756d3c, and the reading precondition marked met (the clause "if that record is missing, TASK-016 does not start" is dropped because the record now exists). TASK-016's criterion rows read the same in both versions.
- **Drift assessment (lines 803 to 817).**
  - The clone's local main and its remote-tracking main are both 1756d3c, and HEAD is refs/heads/main. I could not run `git ls-remote`, `git status` or `git log`.
  - The changed paths listed at line 813 match the clone. The new files exist (both 0006 migrations, limitsgate.py and the others named), and apps.py, routers.py and views.py hold TASK-015's code. The listed paths all fall within TASK-015's Prohibited-paths.
  - The packet's description of `planner.0006_limits_check_and_counts` is right. It holds two CreateModel operations (LimitsCheckStatus, keyed by fingerprint, and LimitsCount, keyed by day). "One index" is the index Django adds for the varchar primary key. There is no other operation.
  - CI on main: line 811 records run 48575693406 as "in progress when read", with the lead's confirmation of success before freezing. MANIFEST row 588 says "main CI 48575693406 success". This is the same pattern the packet accepted for b7fd1c8 (line 1209). The branch-head run 48574077680 ("1211 passed, 5 skipped") and the empty `git diff 2217212 1756d3c` support it. I did not verify either, and I raise no finding.
  - Verdict "packet-only": agreed. The only merge is this packet's own TASK-015, which S7 named as expected. Nothing under config/, deploy/, templates/web/ or .github/workflows/ changed.

## TASK-016 readiness on the hosted copy, checked

- **Expected migrations (In-scope line 1693, Migration line 1699).**
  - The copy runs 8c5f960. Pull request 28 (farmers.0006) and TASK-015 (planner.0006) both came after it. These are the only two new migrations the drift assessments list for 8c5f960 to 593bcaf and 593bcaf to 1756d3c. So update.sh line 19's `migrate` on the default database applies exactly these two.
  - On the planner database, nothing runs and nothing is created:
    - planner.0006: its CreateModel operations carry model names in `PlannerRouter.PLATFORM_MODELS` ("limitscheckstatus", "limitscount", routers.py line 16), so `allow_migrate` returns True only for "default".
    - farmers.0006: it is a RunPython. Django checks `allow_migrate` for it with app label "farmers". The planner router returns None, and `AuditRouter.allow_migrate` returns `db == "default"` (apps/core/routers.py line 19), so the data step is skipped on the planner database.
    - Both are only recorded there. The read-only table listing (planner_plan and Django's migration record only) remains the real check, as the packet says.
  - The planner database was last migrated at 8c5f960 ("No migrations to apply", evidence/I002-TASK-010/sitting.md line 54), which supports "every migration new since 8c5f960".
  - `migrate --database planner` is not in update.sh. It is the separate owner step TASK-010 ran (lines 1129 to 1131, F-078), not a new step.
- **Rights for the new tables.** The worker writes the status record as nakuru_worker, and the web process writes the counts as nakuru_web. Both new tables are created by the owner's `migrate`. core.0002 set `ALTER DEFAULT PRIVILEGES ... GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO nakuru_app, nakuru_retention` on the platform database (apps/core/migrations/0002 line 32), and both login roles are in nakuru_app (01-roles.sh lines 15 and 16). So both processes get the rights they need with no deploy change. The packet does not state this, but no criterion needs it stated.
- **Preconditions (Constraints line 1697).**
  - Merge and refresh: pull request 29 is merged as 1756d3c (sitting record line 37), and the packet carries that Base-sha. Met.
  - Re-authorization follows komy's approval of this packet. It is correctly left as a step for after approval.
  - Reading: evidence/I001-TASK-014/sitting.md line 36 records komy's pre-merge "Approve (Recommended)" on the 16 English and 16 Swahili lines, "read naturally and say the same in both languages". Line 33 holds the delivery question 9 answer. Met.
- **Safety with the planner on and with visitors.**
  - The start-up check runs only in the worker. `startup_decision` (apps.py lines 39 to 57) needs `NAKURU_PROCESS` "worker" (compose.yaml line 61) together with the command "worker" (compose.yaml line 62). The web service sets "web", and update.sh's migrate sets "owner" and is excluded by `NO_CHECK_COMMANDS`. A `compose exec worker python manage.py <other>` has the wrong command, so it does not run the check either.
  - The ready step never raises (apps.py lines 137 to 155).
  - `execute` (limitsgate.py lines 197 to 233) catches each step. It still attempts the alert whenever submits stay closed, and it never raises.
  - `submits_open` closes only the form GET and the submit (views.py lines 150 and 180) and treats any read error as closed. Other pages, plan links and jobs are untouched.
  - The measured check is 0.23 seconds on the made-up tables (TASK-015 evidence lines 109 to 111). So the busy window after the restart is the container start plus well under a second, far inside the 6-minute bound.
  - Visitors during that window get the busy message and are counted as turned away. AC3 and AC4 already record visitor activity and counts before the pass separately and never as failures.
  - S6 does not apply to visitors' plans (line 1202), and the tester touches none.
  - compose.yaml is unchanged, so the db service is not recreated, and the three log settings (line 31) stay as AC5 expects.
  - The image copies apps/ in full (Dockerfile line 9; .dockerignore excludes only .git, env files and caches), so the answer-limits copy and the tables are in the image.
- **I-001 window restart.**
  - The hand-off note (line 1697) says I-001's new day 0 falls after this deploy's end time, recorded in UTC by the server's clock. AC6 (line 1714) records that time and hands it over. Task order (line 1243) repeats it.
  - No I-001 file or record is changed (Out-of-scope line 1694).
  - I-001's current day 0, 10 Dec, is in evidence/I002-TASK-010/sitting.md line 62. Which record that line belongs to is F-096.

## Findings

### F-094 - [low] TASK-016 waits for a pass "with its time and release", but on the hosted copy the release will read "unknown"
- Where:
  - TASK-016 In-scope (line 1693): "the tester waits for it to show a pass with its time and release".
  - Documentation (line 1703): "the drift-check status record for the new fingerprint (pass or fail, time, release)".
  - AC1 (line 1709) and Constraints (line 1697): app.env and .env gain no entry.
- Checked against the clone:
  - `limitsgate.release()` (line 76) returns `NAKURU_RELEASE` or "unknown".
  - Nothing in the repository sets `NAKURU_RELEASE`. compose.yaml gives web and worker only `NAKURU_PROCESS`.
  - .dockerignore excludes `.git`, so the image has no commit information.
  - komy's page therefore shows "release unknown" (limitsgate.py line 283). TASK-015's evidence (line 108) says so; the packet does not.
  - The page's time is in EAT (line 281), while the packet records deploy times in UTC.
- Problem: a tester following the packet literally may read "release unknown" as a missing release and stop under S9. Worse, a guided session might "fix" it by adding `NAKURU_RELEASE` to app.env, which would fail AC1 and break Out-of-scope. The real identification does not need the release. At 8c5f960 the status table did not exist, so any record for the current fingerprint was written by the new worker. Its time after the worker start shows that, and AC6 checks the commit on the copy itself.
- Why it matters: it could cause a needless stop or a forbidden settings change during a live sitting with the planner public.
- Requested change: say that on the hosted copy the release reads "unknown" (no setting may be added). Say that the pass is identified by the current fingerprint and a check time after the worker's start, with the page's EAT time converted to UTC in the evidence, and that the commit is shown by AC6.

### F-095 - [low] The wait for the first pass is placed "before AC3", but AC2's form GET also needs it
- Where: In-scope (line 1693): "the worker's first pass for the new fingerprint is observed before AC3 starts". AC2 (line 1710): "After the deploy, GET of the Swahili and the English form with no session answers 200; the budget band offers exactly ...".
- Checked against the clone: `form` (views.py lines 150 to 154) returns the busy message page, not the form, while `submits_open()` is false. That page also answers 200 but holds no budget choices or length and width inputs.
- Problem: AC2 run right after the deploy and before the pass would find no choices and fail for no real reason, or lead to an S9 report. The same In-scope sentence does go on to wait for the pass and then check "that the form GET returns the form", so a careful reader would do the right thing. But the stated boundary is AC3. AC2's T-032 front-page part does not depend on the pass.
- Why it matters: a spurious failure or stop on the live copy. It is small, because the window is short.
- Requested change: say that the form part of AC2 (and every form GET or submit in AC2 to AC4) runs only after the first pass is observed. Say that form GETs made during the wait are recorded as part of the wait, not as AC2.

### F-096 - [low] Bare "relay record line 54" and "line 62" in TASK-016 point to a record other than the one cited just before them
- Where:
  - TASK-016 In-scope (line 1693): "since its last run at 8c5f960 (relay record line 54)".
  - Constraints (line 1697): first "relay record `evidence/I001-TASK-014/sitting.md` line 36", then "(same record, line 33)", then "relay record line 62".
- Checked: evidence/I001-TASK-014/sitting.md ends at line 38. The cited facts (the planner migrate at 8c5f960; I-001's day 0 "Today, 10 Dec (Recommended)") are at lines 54 and 62 of evidence/I002-TASK-010/sitting.md, the record the Progress paragraph calls "relay record above" (line 507).
- Problem: read in order, "relay record line 62" follows two citations of the I001-TASK-014 record, so a reader looks for a line that does not exist.
- Why it matters: only how easily the facts can be traced. The tester or the lead could lose time in the sitting. No decision depends on it.
- Requested change: give the path for both bare citations, evidence/I002-TASK-010/sitting.md.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | SLICE-001 matter, recorded in handoff v006, not carried. |
| F-002 | 001 | fixed | Thread values still come only through the environment. TASK-016 changes no compose, app.env or .env line (lines 1694, 1697). |
| F-003 | 001 | fixed | Closed by TASK-004 (merged). The rest stays within RISK-003. |
| F-004 | 001 | fixed | TASK-010 is done (relay record "Second resume"). Not repeated. |
| F-005 | 001 | fixed | The waiting address does not come back (line 1158). |
| F-006 | 001 | fixed | TASK-009 AC5 (done). |
| F-007 | 001 | fixed | SLICE-001 matter, not carried. |
| F-008 | 001 | fixed | TASK-016 Rollback names 8c5f960 by the existing route, with the notice row (line 1701). |
| F-009 | 001 | fixed | As readiness-025 recorded; unchanged. |
| F-010 | 002 | fixed | S10 unchanged (line 1206). |
| F-011 | 003 | fixed | SLICE-001 matter, not carried. |
| F-012 | 003 | fixed | SLICE-001 matter, not carried. |
| F-013 | 004 | fixed | As readiness-025 recorded; unchanged. |
| F-014 | 004 | fixed | RISK-214 is still named in prose, citing Q-097 (lines 516, 1189). |
| F-015 | 005 | withdrawn | Moot, as readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017, as readiness-006 recorded. |
| F-017 | 006 | fixed | The 2026-12-04T18:36:23Z transition row is still cited (line 514). |
| F-018 | 006 | fixed | Only TASK-016 is to be run (lines 509, 510, 1243). |
| F-019 | 007 | fixed | As readiness-025 recorded; Q-104 unchanged (line 1143). |
| F-020 | 007 | fixed | Unchanged (line 1144). |
| F-021 | 007 | fixed | As readiness-025 recorded; unchanged. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-025 recorded. "Finished tasks at the final head" now covers TASK-016 against 1756d3c (line 1212). |
| F-026 | 011 | fixed | As readiness-025 recorded; unchanged. |
| F-027 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-028 | 012 | fixed | As readiness-013 recorded; unchanged. |
| F-029 | 013 | fixed | As readiness-014 recorded. TASK-015 AC7 kept both makemigrations checks (line 1678), and TASK-015 is done. |
| F-030 | 013 | fixed | As readiness-016 recorded; no switch-off is planned (line 1185). |
| F-031 | 013 | fixed | As readiness-025 recorded; unchanged (lines 1177 to 1183). |
| F-032 | 013 | fixed | TASK-010 is done with one end state; TASK-016 leaves the switch on (AC6, line 1714). |
| F-033 | 014 | fixed | As readiness-015 recorded. |
| F-034 | 014 | fixed | As readiness-015 recorded; not verified here. |
| F-035 | 014 | fixed | As readiness-015 recorded; unchanged. |
| F-036 | 015 | fixed | As readiness-016 recorded. |
| F-037 | 015 | fixed | Closed for TASK-012; unchanged (line 1129). |
| F-038 | 015 | fixed | As readiness-016 recorded; unchanged. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-018 recorded. TASK-015 needed no Docker copy and is done. |
| F-042 | 017 | fixed | As readiness-018 recorded. |
| F-043 | 017 | fixed | Applied in TASK-010, which is done. |
| F-044 | 017 | fixed | Applied in TASK-010, which is done. |
| F-045 | 017 | fixed | As readiness-018 recorded; unchanged. |
| F-046 | 017 | fixed | As readiness-018 recorded. TASK-016 has no compose exception (lines 1201, 1694). |
| F-047 | 017 | fixed | TASK-016's hand-off note to I-001 names the deploy's end time and the unchanged db log content (line 1697). |
| F-048 | 017 | fixed | As readiness-018 recorded. |
| F-049 | 018 | fixed | As readiness-019 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056, as readiness-019 recorded. |
| F-051 | 018 | withdrawn | Superseded by F-057, as readiness-019 recorded. |
| F-052 | 018 | withdrawn | Superseded by F-058, as readiness-019 recorded. |
| F-053 | 018 | withdrawn | Superseded by F-059, as readiness-019 recorded. |
| F-054 | 019 | fixed | As readiness-020 recorded; carried unchanged. komy's acceptance has no RISK id, so this is not closed as accepted-risk. |
| F-055 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-056 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-057 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-058 | 019 | fixed | As readiness-020 recorded; carried unchanged. |
| F-059 | 019 | fixed | As readiness-020 recorded; unchanged. |
| F-060 | 020 | fixed | As readiness-021 recorded. TASK-016 AC5 rechecks `log_min_messages` at `log` (line 1713); compose.yaml line 31 still sets it. |
| F-061 | 020 | fixed | As readiness-021 recorded; the acceptance record was F-066. |
| F-062 | 020 | fixed | As readiness-021 recorded; unchanged. |
| F-063 | 020 | fixed | As readiness-021 recorded; unchanged. |
| F-064 | 020 | fixed | As readiness-021 recorded. TASK-016's hand-off note restates the db log content (line 1697). |
| F-065 | 020 | fixed | As readiness-021 recorded; applied in TASK-010. |
| F-066 | 021 | fixed | As readiness-022 recorded. It has no RISK id, so this is not closed as accepted-risk. |
| F-067 | 021 | fixed | As readiness-022 recorded. |
| F-068 | 021 | fixed | As readiness-022 recorded. |
| F-069 | 022 | withdrawn | Superseded by F-077, as readiness-023 recorded. F-077 is fixed. |
| F-070 | 022 | withdrawn | Superseded by events, as readiness-023 recorded: TASK-010 AC7 passed on the copy with all three settings. |
| F-071 | 023 | withdrawn | Superseded by F-078, as readiness-024 recorded. F-078 is fixed. |
| F-072 | 023 | fixed | As readiness-024 recorded; TASK-016 AC3 and AC4 unchanged (lines 1711, 1712). |
| F-073 | 023 | fixed | As readiness-024 recorded; held by TASK-015's merge (line 813: `Q057`, `BUDGET_BANDS` and the engine's tests unchanged; lines 531, 1660, 1678). |
| F-074 | 023 | fixed | As readiness-024 recorded. Its remaining points, F-092 and F-093, are closed below. |
| F-075 | 023 | fixed | As readiness-024 recorded; unchanged (lines 1692, 1701, 1710). |
| F-076 | 023 | fixed | The reading record exists (sitting record line 36), and TASK-016's precondition is marked met against it (line 1697). |
| F-077 | 023 | fixed | As readiness-024 recorded; unchanged. |
| F-078 | 024 | fixed | TASK-016 now names both migrations on each database (lines 1693, 1699). Routing checked in the clone: both are recorded only on the planner database. |
| F-079 | 024 | fixed | Built as fixed in TASK-015 (apps.py `startup_decision`; limitsgate.py `execute`, `daily`), merged at 1756d3c. |
| F-080 | 024 | fixed | TASK-015 AC7's `sqlmigrate` expectations were met (TASK-015 evidence line 155; line 815). |
| F-081 | 024 | fixed | komy's page shows the latest status record (limitsgate.py `status_text`). TASK-016 waits for the pass and stops 6 minutes after the worker's start (line 1693). The wording points are F-094 and F-095. |
| F-082 | 025 | fixed | As readiness-026 recorded; built (views.py lines 150, 180) and unchanged in the packet (lines 1655, 1660, 1675, 1692, 1693). |
| F-083 | 025 | fixed | As readiness-026 recorded. Both alerts carry the kind-and-date key with a 24-hour window (limitsgate.py lines 168, 187). |
| F-084 | 025 | fixed | As readiness-026 recorded; unchanged (Constraints (iv), (v); AC4 line 1675). |
| F-085 | 025 | fixed | As readiness-026 recorded; unchanged (lines 1699, 1701). |
| F-086 | 026 | fixed | As readiness-027 recorded; unchanged (Constraints (ii), (ix); AC4; line 1693). |
| F-087 | 026 | fixed | As readiness-027 recorded; built as `fallback_applies` (limitsgate.py lines 99 to 105). |
| F-088 | 026 | fixed | As readiness-027 recorded; unchanged (Constraints (iii), (vi), (x)). |
| F-089 | 027 | fixed | As readiness-028 recorded; built (apps.py lines 137 to 155; limitsgate.py `execute`, `daily`). |
| F-090 | 027 | fixed | As readiness-028 recorded; built (`NO_CHECK_COMMANDS`, apps.py line 25). |
| F-091 | 027 | fixed | As readiness-028 recorded; built (limitsgate.py line 168). |
| F-092 | 028 | withdrawn | Superseded by TASK-015's merge at 1756d3c. komy accepted F-092 with the v031 approval (MANIFEST row 584) with no RISK id, so it is not closed as accepted-risk. The packet text is kept word for word as the record (line 1660). The merged `limitsgate.execute` (lines 197 to 233) attempts the alert once whenever submits stay closed, after a check error included, with the same dedupe key and window, and catches the alert's own error. That is what F-092 asked. |
| F-093 | 028 | withdrawn | Superseded by TASK-015's merge at 1756d3c. Accepted by komy with the v031 approval (MANIFEST row 584) with no RISK id. The merged code logs through a module logger under the planner's own name (`logging.getLogger(__name__)`, limitsgate.py line 40; the same name in apps.py line 154), with the step name and the exception class only. Line 813 records no change under config/, so logging configuration is unchanged. |

Verdict: READY WITH ACCEPTED RISKS
