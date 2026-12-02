# Execution handoff packet

> Author: delivery slicer. Covers the Now slice only (SLICE-001: the two
> technical tests, SPIKE-004 and SPIKE-002, on their own, Q-084 A). This is a
> contract, not implementation micromanagement: it fixes outcomes,
> constraints, interfaces, and accepted decisions, and never prescribes
> source files, classes, algorithms, or estimates unless an approved ADR
> makes them contractual. The execution planner owns file scope and
> estimates. Each task has 1 to 7 acceptance criteria.
>
> Sensitive profile, `sensitive_workflows=fail-closed`: this packet can be
> written, frozen and reviewed, but it cannot be authorized for handoff to
> the building team until the project enables sensitive work (MANIFEST.md
> "Profile"; `pex.config`).

## Packet
Initiative: I-002
Requirements-baseline: v012 sha256:e4247b602d1fe8c577638dadef2d96931ffaf100fb3d6664a5b322f2f6305ef9
Design-baseline: v002 sha256:7a77129f5231f24893b3b7e5516188bb4cfa756c9897a419f9ed73c8c5348c5f
Delivery-baseline: v001 sha256:45a5945cfd32f68df90a19dcd34ed1688de82d1d0ef94a48a86d06782f37aa70
Slice: SLICE-001
Repository: /home/user/nakuru-poultry-platform
Target-branch: main
Base-sha: caa931d839459d1e98657627053669b0752766c0
Clean-tree-policy: Execution starts from a clean working tree checked out at Base-sha, which is main both in the clone (local main, checked out, HEAD) and on the remote (origin refs/heads/main, read with git ls-remote); work happens on new branches from that commit. Anything merged back to main adds new files only. Any spike-only build put on the hosted test copy for TASK-002 is never merged to main (see Q-089). The branch ccr-647dda21-ltic1h (315ec4d, runbook text only) is not the base and is not merged by this work. For the toolkit's drift check to pass, the clone at Repository must have HEAD at Base-sha when the packet enters readiness review and when it is exported (see "Repository and base").
Prohibited-paths: changes to or deletion of any file that exists at Base-sha, for anything merged to main (new files may be added only for the number reader, its sentence set, new tests and evidence). In particular, never changed on any branch or copy: deploy/ (deploy/server/compose.yaml with its gunicorn command, Caddyfile, setup.sh, update.sh, initdb/, inventory.example.json); every file under tests/ at Base-sha, including tests/test_server_deploy_files.py, conftest.py and factories.py; .github/workflows/; requirements.txt, Dockerfile and pyproject.toml; config/settings/ and config/urls.py; apps/core/buildchecks.py; every existing migration. On the hosted test copy the only allowed change is new lines for the web process's thread and timeout values in its server-side settings file (the one setup.sh writes and git never holds), plus what Q-089's answer allows for the duration of the measurement.
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8
Build-test-constraints: Django 5.2 on Python 3.12, PostgreSQL 16 and gunicorn as pinned in requirements.txt at Base-sha; the build is the existing CI workflow (python -m pytest --create-db with the throwaway CI roles and synthetic data); every test and build check present at Base-sha must pass unchanged (CON-001, VER-013, compared with caa931d8 as the design states); no new runtime or test dependency (the design chose own code for the number reader, not a library); no Anthropic key, no AI key and no outbound call on any copy, in any test or in the spike (CON-004, RISK-208, VER-205); no real names, phone numbers, plan texts or personal data anywhere: tests, fixtures, sentences, evidence, the hosted test copy (CON-004 and the data handling policy); no SMS-provider, payment, credit-bureau or messaging-app integration (CON-002); no planner page, route, link, tab, table, migration or database on any copy (delivery v001 SLICE-001), except the temporary waiting address Q-089 asks about; secrets of the hosted test copy (its settings files, tokens in addresses, the test-phones password, komy's authenticator link) never appear in evidence or model context and are written as [REDACTED:secrets]
Handoff-consumption: git-reference

## Repository and base
Read on 2026-12-02 with read-only commands in /home/user/nakuru-poultry-platform.

| Ref | Commit | Relation to Base-sha |
| --- | --- | --- |
| Remote main (git ls-remote origin, at writing time) | caa931d839459d1e98657627053669b0752766c0 | Equal: no drift on the target branch |
| Remote HEAD (same call) | caa931d839459d1e98657627053669b0752766c0 | Equal |
| Clone HEAD (`.git/HEAD` is `ref: refs/heads/main`; working tree clean) | caa931d839459d1e98657627053669b0752766c0 | Equal |
| Clone's local main and origin/main refs | caa931d839459d1e98657627053669b0752766c0 | Equal |
| Branch ccr-647dda21-ltic1h (local and remote) | 315ec4d183cbc7462bb1879853dd63a9d5f98ce9 | One commit after the base, runbook text only; assessed packet-only before (I-001 Gate 5, I-002 delivery map "Repository drift"); not the base |
| refs/pull/1/head (remote) | 12638bdb89227f05db0938396eb337e92e7b0564 | Already inside the base's history (git merge-base --is-ancestor): no drift |

Address used and why (as I-001's packet did): the packet's `Repository` is
the local clone path `/home/user/nakuru-poultry-platform`, because the
toolkit's drift check (run by `pex.sh transition ... readiness-review`,
`check-drift` and `export`) reads this field and needs a local Git
directory; a web address there makes that check refuse. The clone's
`origin` is `https://github.com/solaeg-art/nakuru-poultry-platform`, which
answered from this session and holds Base-sha on main. MANIFEST.md names
`https://github.com/solaeg-art/kenya-poultry`; the platform's own commit
315ec4d says the repository was renamed to that name. From this session the
new address asked for credentials, so it could not be checked here. An
execution session elsewhere clones either address and checks out Base-sha;
they are the same repository by the platform's own record, not by a check
made here. MANIFEST.md is unchanged.

I-001's SLICE-001 packet is exported (I-001 handoff v002) but not merged:
main at Base-sha holds none of its pages. If I-001 work is merged to main
before this packet is executed, main has moved and stop condition S7
applies.

## Blocking questions
- Q-089 (proposed; product-owner and architect; the lead records it and decides whether answer A is a recorded reading of delivery v001 or needs a Gate 5 reopen). **A waiting address for the website-speed test.** SPIKE-004's hosted part (VER-202) must hold 4 "planner requests" that wait 60 seconds on a stand-in, and turn a fifth away with a busy answer, while sign-in and group-buying pages are timed. A request can only wait inside the web process if some address receives it. Today no such address exists, and delivery v001 says no planner page or route reaches any copy in this slice. The packet cannot fill this gap by its own reading. Options for komy: (A) allow one temporary, test-only waiting address, only on the hosted test copy and only for the measurement: switched on by a setting on that copy alone, holding no data, contacting nothing outside, linked from no page, never merged to main, and gone once the copy is put back (recommended: it is the smallest thing that makes the approved test possible, and a "no" still comes before any planner is built); (B) move the hosted measurement to SLICE-002, where real planner pages exist (that slice already lists VER-202 "with real planner pages"); SLICE-001 then runs only the local part of SPIKE-004, and a hosted "no" would arrive after the first planner slice is built, which Q-084 A was meant to avoid (needs a Gate 5 change). TASK-002 is written for answer A. Until Q-089 is answered and this section reads `none`, the packet cannot be frozen for readiness review.

## Accepted non-blocking uncertainties
- Q-084 (answered A): the two tests are handed over on their own first, as this slice.
- Q-086 (answered A): komy himself deploys to the hosted test copy and changes its settings, guided step by step by an AI building session (TASK-002). The building team's tester still owns the evidence.
- Q-072 (answered a): both tests are the building team's first job, with stop-and-return to planning if either fails (stop conditions S1 and S2).
- Q-063 (answered, design): the deploy-files test is not changed; reaching the thread values without changing deploy files is part of SPIKE-004's question (delivery v001 packet-watch).
- Q-085, Q-087 and Q-088 (answered A) do not apply to this slice: they bind SLICE-006, SLICE-007 and the SLICE-004 packet. ADR-015's reopen (Q-088) is not needed here, because this slice edits no shared file.
- Q-025 (non-blocking, open): how long a farmer may wait for a plan. Not settled here; the 60-second stand-in delay is VER-202's test condition, not a target.
- Q-090 (proposed, non-blocking, product-owner): whether komy reads a sample of the Swahili sentences before SPIKE-002's result counts. Until answered, TASK-003 runs without it and its evidence says the sentences were written by the building team and not checked by a Swahili speaker.
- Coverage of the sentence set: SPIKE-002 shows the reader handles the made-up sentences in the set. Whether that set covers how Claude actually writes Swahili is shown only later by the NFR-006 test set (VER-023, SLICE-002 and SLICE-007). This is inside RISK-012 as accepted; it is not a new risk.
- Network time on the hosted test: the 2-second limit is measured from a client outside the server, so internet delay counts toward it. A no-load baseline is recorded first; if the baseline alone is over 2 seconds, the measurement is invalid, not a "no" (stop condition S8).

## Approvals and residual-risk acceptance
- requirements/v012 sha256:e4247b602d1fe8c577638dadef2d96931ffaf100fb3d6664a5b322f2f6305ef9: approved by komy (product-owner) on 2026-12-01T17:37:04Z
- design/v002 sha256:7a77129f5231f24893b3b7e5516188bb4cfa756c9897a419f9ed73c8c5348c5f: approved by komy (architect) on 2026-12-01T19:03:26Z
- design/v002 sha256:7a77129f5231f24893b3b7e5516188bb4cfa756c9897a419f9ed73c8c5348c5f: approved by komy (risk-owner) on 2026-12-01T19:03:27Z
- design/v002 sha256:7a77129f5231f24893b3b7e5516188bb4cfa756c9897a419f9ed73c8c5348c5f: approved by komy (data-owner) on 2026-12-01T19:03:58Z
- delivery/v001 sha256:45a5945cfd32f68df90a19dcd34ed1688de82d1d0ef94a48a86d06782f37aa70: approved by komy (product-owner,delivery-rep) on 2026-12-02T03:58:19Z

Residual risks accepted by komy as risk-owner (MANIFEST.md "Risks"), linked to this slice: RISK-003, RISK-012, RISK-203, RISK-208. No new residual risk is introduced by this packet. If Q-089 is answered A, the temporary waiting address is reachable from the internet while it is switched on and could be used to fill request slots on the hosted test copy for that time; the copy holds made-up data only and the address is gone afterwards (TASK-002 AC6). Whether that needs a risk entry is for komy as risk-owner, through the lead. Execution never accepts a risk.

## Change control
Material requirement or design changes found during execution return to the owning gate through the pre-execution lead (`pex.sh reject` / `pex.sh invalidate`). Execution never absorbs them silently.

### Stop-and-return conditions
Execution stops the affected task and reports to the pre-execution lead, with the evidence, without working around it, when any of these occurs:

- S1 (SPIKE-004 "no"; DEC-012, ADR-006, RISK-203): any of these: the thread and timeout values cannot reach the web process without changing the compose file, the deploy-files test or setup.sh; any existing test or build check fails, or the set of passing tests differs from Base-sha, with the values present; under 4 waiting requests any timed sign-in or group-buying request takes longer than 2.0 seconds or does not return its normal status; the fifth request is not turned away; the web process logs a server error, a worker timeout or a crash during the measurement; the worker process is affected. Building stops. The work returns to planning for DEC-012's fallback (Option B, a separate planner process), which changes the deploy-files test that Q-063 excluded, so it needs a new sponsor answer. Not to be worked around: no change to platform code, Caddy, deploy files or existing settings to make the test pass.
- S2 (SPIKE-002 "no"; DEC-007, ADR-004, RISK-003, RISK-012): the reader misses a number, finds an extra one, gives a wrong value in any sentence, or finds a number in any number-free sentence, in either language, on the frozen sentence set. Building stops. The work returns to planning for DEC-007 Option B (a second, model-based review that can only stop text), which needs a new risk-owner decision. Not to be worked around: no sentence is removed, no number form is dropped, and no expected value is changed to match the reader (a genuine fixture mistake is corrected only as TASK-003 AC1 allows, and listed).
- S3 (CON-001, VER-013): any test or build check that passes at Base-sha fails, or would pass only if an existing test, test helper, build check or existing file were changed. Existing tests this packet allows to change: none. Do not edit the test; stop.
- S4 (delivery v001 SLICE-001): meeting a criterion needs a planner page, route, link, tab, table, migration or database on any copy, or a change to any existing page or behaviour, beyond what Q-089's answer allows.
- S5: any new runtime or test dependency, new permission, new outside service or outbound connection is needed. This packet allows none.
- S6 (CON-004): any step needs real data, or the hosted test copy is found to hold anything that is not made-up.
- S7: `pex.sh check-drift I-002` reports drift before execution planning (for example after I-001 work is merged to main). Reject to readiness rework; the slicer assesses the changed paths. Never substitute a SHA.
- S8 (measurement validity, not a "no"): the hosted test copy is not available, komy cannot carry out a hosted step, or the no-load baseline is already over 2 seconds from the chosen client. Report to the lead; the local parts (TASK-001, TASK-003) are unaffected.
- S9: the approved design does not say something a criterion needs and no delegated choice covers it. Ask through the lead; do not guess.

### Existing tests (CON-001)
Checked read-only at Base-sha: `tests/test_server_deploy_files.py` reads `deploy/server/compose.yaml` and `setup.sh` and asserts the four services (db, web, worker, caddy), the web and worker blocks and the hosted-staging settings line in setup.sh; the web command in compose.yaml is `gunicorn config.wsgi --bind 0.0.0.0:8000 --workers 2`, with no thread or timeout option, and both app processes read the same server-side settings file. None of these may change. **Existing tests this packet allows to change: none.** Every file under `tests/` at Base-sha stays byte-identical; new tests go in new files.

### Owner's standing rules
- Made-up data only, everywhere this work builds or tests: sentences, fixtures, tests, evidence and the hosted test copy (CON-004).
- No SMS-provider, payment, credit-bureau or messaging-app integration (CON-002). Sign-in codes on the hosted test copy go to its existing test-phones page, as today.
- Every existing test stays unchanged (CON-001, VER-013).
- Nothing is sent to Anthropic; no key exists on any copy (VER-205).

### Task order
TASK-001 and TASK-003 can start at once and run in either order; neither needs the hosted test copy. TASK-002 starts only after TASK-001 passes and Q-089 is answered A. The slice's result is two written answers: SPIKE-004 is "yes" only if TASK-001 and TASK-002 both pass; SPIKE-002 is "yes" only if TASK-003 passes. On a "no", S1 or S2 applies and nothing else in I-002 is built.

## TASK-001 - SPIKE-004 local part: thread settings through the environment only, existing suite unchanged
Owning-gate: 6
Links: SLICE-001, NFR-002, CON-001, RISK-203, ADR-006
Verification: VER-013, VER-202
Problem: DEC-012 calls Claude inside the farmer's own request, which needs the web process to run with threads and a longer worker timeout. Today the web process starts with 2 workers, no threads and gunicorn's default timeout, fixed in the compose file, and the deploy-files test checks that file. Whether the thread and timeout values can be given through the process environment alone, and whether every existing test still passes with them, is the first half of the slice's riskiest assumption.
Actor: komy (as architect) and the building team, who need a recorded answer before any planner code is written
Outcome: recorded evidence that the web process, started from the unchanged compose file, runs with threads and the longer timeout set only in its environment; that every existing test and build check passes with those values present, exactly as at Base-sha; and that removing the values puts the process back as it was
Business-value: confirms or refutes DEC-012 Option A before anything is built on it (OUTCOME-001)
Risk-class: standard
Risk-class-rationale: it changes no code and no file, but its answer decides whether the approved design holds; a "no" returns to planning
Smallest-viable-slice: environment values only, the existing suite and build checks run twice (at Base-sha, then with the values), and the running process's settings inspected once with and once without the values
Why-not-smaller: running the suite alone would not show the values reach gunicorn without the compose file; inspecting gunicorn alone would not show the existing code still passes
Blast-radius: none for users; only the copies used for the spike get the values, and removing them is the rollback
In-scope: the thread and timeout values in the web process's environment; the two suite runs and their comparison; the inspection of the running web process's worker type, worker count, thread count and timeout; the worker process shown unaffected; rollback by removing the values
Out-of-scope: any change to the compose file, Caddy, setup.sh, update.sh, the deploy-files test, settings files or platform code; the hosted timing (TASK-002); any planner code
Fixed-decisions: DEC-012 Option A and ADR-006 (the web process keeps its 2 workers and gets threads, about 8 each, and a 120-second worker timeout, set in its environment, not the compose file); Q-063 (the deploy-files test is not changed); design "Base for existing tests unchanged" (VER-013 compares with caa931d8); delivery v001 packet-watch (if the values cannot be reached without changing the compose file or the deploy-files test, that is a SPIKE-004 "no")
Delegated-choices: how the values are passed through the environment; the exact thread count and timeout within ADR-006 (design "Delegated to implementation"), provided every run is reported and a pass with values other than 8 threads and 120 seconds is reported as such; where the local inspection runs; test and evidence layout
Constraints: CON-001 (no existing file changed; every existing test unchanged); CON-004 (made-up data only); RISK-203 (thread safety of platform code); VER-205 (no key, no outbound call)
Permissions-and-dependencies: none
Migration: none
Rollout: values only on the copies used for the spike; whether they stay is decided with SLICE-002 (delivery v001)
Rollback: remove the environment values and restart the web process
Observability: none beyond the recorded evidence
Documentation: the evidence: both suite runs with counts and test ids, the values used, the inspection output with secrets redacted, and the rollback check
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The full existing test suite and build checks are run at Base-sha (run 1) and at the spike branch head with the thread and timeout values present in the test process's environment (run 2). Run 2 has zero failures and zero errors, and the set of passed test ids in run 2 equals the set in run 1 (none newly skipped, deselected or missing) | VER-013 | test environment (CI settings, PostgreSQL 16) | the existing synthetic CI data and factories, unchanged | zero failures; zero difference between the two sets of passed test ids | automated: the existing CI command run twice, results compared | tester (building team) |
| AC2 | `git diff --name-status <Base-sha> <spike branch head>` lists no modified, deleted or renamed path; in particular deploy/server/compose.yaml, deploy/server/setup.sh and tests/test_server_deploy_files.py are byte-identical to Base-sha | VER-013 | the repository | none | zero modified, deleted or renamed paths | git diff inspection | tester (building team) |
| AC3 | A web process started from the unchanged compose file's web command, with the values only in its environment, reports the threaded worker type, 2 workers, the chosen thread count and the chosen timeout; the same start without the values reports the previous worker type, no threads and the previous timeout; the worker process, which reads the same server-side settings file, starts and runs its job loop as before | VER-202 | a copy started from the unchanged compose file (the hosted test copy may be used, run by komy with guidance, Q-086 A) | made-up data only | exact match to the chosen values; worker unchanged | inspection of the running processes' startup output and settings, secrets redacted | tester (building team) |

## TASK-002 - SPIKE-004 hosted part: sign-in and group-buying stay quick while 4 plans wait
Owning-gate: 6
Links: SLICE-001, NFR-002, CON-001, CON-004, RISK-203, RISK-208, ADR-006
Verification: VER-202, VER-205
Problem: With threads, waiting plans hold request slots. The design allows at most 4 Claude calls at once out of 16 slots and turns a fifth away with the busy message. Whether sign-in and group-buying pages still answer quickly on a real hosted copy, behind the unchanged front door, while 4 requests wait 60 seconds, is the second half of SPIKE-004.
Actor: a made-up helper signing in and using group-buying pages on the hosted test copy while 4 made-up planner requests wait; komy, who carries out the hosted steps guided by an AI building session (Q-086 A)
Outcome: recorded timings showing sign-in and group-buying pages answer within 2 seconds while 4 requests wait 60 seconds on a stand-in and a fifth gets a busy answer at once, with no server error, and the hosted test copy put back afterwards
Business-value: confirms or refutes that DEC-012 Option A keeps the rest of the platform usable while plans wait (OUTCOME-001, RISK-203)
Risk-class: standard
Risk-class-rationale: it changes an internet-reachable test copy's settings and, under Q-089 A, briefly adds a test-only address there; the copy holds made-up data only
Smallest-viable-slice: one baseline run and one loaded run of the same timed requests, one fifth request, a log check, and the copy put back
Why-not-smaller: without the baseline, network delay cannot be told apart from slow pages; without the fifth request, the concurrency limit is not shown; without the log check, a thread-safety failure could hide behind good timings
Blast-radius: the hosted test copy only (made-up data); while the waiting address is on, its request slots can be filled from the internet; production and the clone's main are untouched
In-scope: the thread values from TASK-001 on the hosted test copy; under Q-089 A, a temporary waiting address with a stand-in that delays 60 seconds and a limit of 4 waiting requests across both web workers, beyond which it gives a busy answer at once; timed requests from a client outside the server through the existing HTTPS front door; the web and worker logs during the runs; putting the copy back
Out-of-scope: any real planner page, form, route, link, tab, table or database; real Claude or any outside service; changes to the Caddy file, the compose file, setup.sh, update.sh or platform code; the approved busy-message wording (it arrives with SLICE-002's wording list); performance tuning of existing pages
Fixed-decisions: DEC-012 Option A and ADR-006 (at most 4 calls at once across both workers, the busy answer beyond; threads and timeout from the environment); VER-202 (4 waiting requests on a stand-in delayed 60 seconds; sign-in and group-buying within 2 seconds; a fifth gets the busy answer); Q-086 A (komy deploys and changes the hosted copy's settings himself, guided); Q-089 (the waiting address, once answered); delivery v001 (Caddy, compose file and database-roles script unchanged)
Delegated-choices: how the waiting address and its 4-request limit across the two workers are built, within Q-089's answer, without a new dependency, table or migration; which group-buying pages are timed (at least the order list and one order's page for a made-up signed-in helper) and how many timed requests are made (at least 10 per page per run); the timing tool and client, the same client for both runs; how komy is guided; how the spike build reaches the hosted copy and how the copy is put back
Constraints: CON-001 (existing pages behave as at Base-sha; existing sign-in limits unchanged); CON-004 and RISK-208 (made-up accounts and numbers only; no key on the copy; the stand-in makes no outbound connection); CON-002 (sign-in codes only to the existing test-phones page); data handling policy (secrets redacted in all evidence)
Permissions-and-dependencies: none (komy already holds access to the hosted test copy; Q-086 A)
Migration: none
Rollout: the spike build and the values only on the hosted test copy, only for the measurement
Rollback: put the copy back on main at Base-sha (or the commit it ran before, recorded) and remove the waiting address's setting; thread values removed or kept as recorded (decided with SLICE-002)
Observability: the web and worker logs for the measurement window, read for errors, redacted
Documentation: the evidence: the copy's commit before and after, the values used, baseline and loaded timings per request, the fifth request's answer, the log findings, the VER-205 inspection, the put-back check, and the written SPIKE-004 yes or no with TASK-001's result
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Baseline, with the thread values on and nothing waiting: at least 10 timed requests each of GET /signin/, the sign-in phone step posted for a made-up number, the order list and one order's page as a made-up signed-in helper, from a client outside the server through the HTTPS front door, each return its normal status; every time is recorded | VER-202 | hosted test copy with made-up data, unchanged Caddy file | made-up helper, made-up numbers, made-up group and order created in the back office | all statuses as at Base-sha; if any baseline time is over 2.0 seconds the run is invalid (S8) | timed HTTP requests; komy carries out the server steps, guided | tester (building team) |
| AC2 | The same timed requests, made while 4 requests are held on the waiting address for 60 seconds, each return the same status as in AC1 within 2.0 seconds | VER-202 | as AC1 | as AC1, plus 4 waiting requests | every request at or under 2.0 seconds; no status differs from AC1 | timed HTTP requests during the hold | tester (building team) |
| AC3 | A fifth request to the waiting address, sent while the 4 are held, gets the busy answer within 2.0 seconds and does not wait; the 4 held requests each end after about 60 seconds with the stand-in's answer, none cut off by the worker timeout | VER-202 | as AC1 | as AC2 | exactly 4 held, the fifth turned away; zero held requests cut off | timed HTTP requests | tester (building team) |
| AC4 | For the whole measurement window, the web process logs no server error, no worker timeout, no worker restart and no traceback, and the worker process's job loop keeps running | VER-202 | as AC1 | none | zero such log lines | log reading, secrets redacted | tester (building team) |
| AC5 | The hosted copy's settings files hold no Anthropic key and no other AI key; the waiting address and its stand-in make no outbound connection; requirements.txt is unchanged | VER-205 | hosted test copy | none | zero keys; zero outbound calls; zero dependency changes | inspection of the settings files (names only, values never shown) and of the spike code | data-owner (komy), with the tester |
| AC6 | After the measurement, the hosted copy runs main at Base-sha (or the recorded commit it ran before), the waiting address answers as an unknown address does, every page timed in AC1 still returns its AC1 status, and the written SPIKE-004 result says yes only if TASK-001 AC1 to AC3 and this task's AC2 to AC5 all hold; otherwise no, and S1 applies | VER-202 | hosted test copy | none | waiting address gone; result follows the rule exactly | HTTP check, commit read on the copy, written result | tester (building team) |

## TASK-003 - SPIKE-002: a rule-based reader finds and values every number in Swahili and English plan sentences
Owning-gate: 6
Links: SLICE-001, FR-003, NFR-006, CON-001, CON-004, RISK-003, RISK-012, ADR-004
Verification: VER-003, VER-013
Problem: DEC-007 rests on a fixed check that reads every number in Claude's text however it is written: figures, English or Swahili words, mixed forms and amount words. No library known to the designer reads Swahili number words, so the planner needs its own reader. Whether one can find and value every number, and invent none, is the slice's other riskiest assumption.
Actor: komy (as risk-owner) and the building team, who need a recorded answer before the check is built
Outcome: a recorded yes or no, over a frozen set of at least 100 made-up plan sentences per language and at least 50 number-free sentences per language, that a rule-based reader finds every number with its correct value and finds none in the number-free sentences
Business-value: confirms or refutes DEC-007 Option A, which the safety check of every plan depends on (OUTCOME-001, RISK-003, RISK-012)
Risk-class: standard
Risk-class-rationale: no data and no page are touched, but its answer decides whether the approved check holds; a "no" returns to planning
Smallest-viable-slice: the reader behind one function, the frozen sentence set with hand-written expected values, and one scored run per language
Why-not-smaller: fewer sentences or fewer number forms would not test the forms FR-003 names; without number-free sentences, invented numbers would go unseen
Blast-radius: none for users; the reader is reachable from no page, route, job or setting
In-scope: the reader for figures, English and Swahili number words, mixed forms and amount words; the sentence set and expected values; the scored runs; the written result
Out-of-scope: comparing numbers with rule outputs, the reply layout and slots, the word lists, the money-path check, the NFR-006 good and bad text set (all SLICE-002); any page, route, job, table or setting
Fixed-decisions: DEC-007 Option A and ADR-004 (a fixed rule-based reader covering figures, English and Swahili number words, mixed forms and amount words); design "Number reader" (own code, not a library; it sits behind one function); FR-003 (the forms that count as numbers, including "5 hundred", "mia 5", "half", "double", "a dozen", "nusu", "mara mbili"); Q-072 a (stop-and-return on failure)
Delegated-choices: how the reader works; how a value is represented (whole numbers, fractions, ranges, multipliers), provided each expected value is written in the set before the scored run; the sentences themselves within AC1; whether the reader and the set are merged to main now as new files (reachable from nothing) or kept on a branch until SLICE-002; who writes the set (written and committed before the reader is built, or by the tester rather than the builder)
Constraints: CON-001 (new files only; the existing no-fee and money-path build checks pass unchanged on the new code); CON-002 (no banned terms in code); CON-004 (made-up sentences only, no real farmer text or real plan); VER-205 (no outbound call, no key)
Permissions-and-dependencies: none
Migration: none
Rollout: none on its own; the reader is first used by SLICE-002's check
Rollback: remove the new files
Observability: none beyond the recorded result
Documentation: the evidence: the set's commit, the counts per form and language, the scored output per sentence, every fixture correction with its reason, and the written SPIKE-002 yes or no
Open-questions: Q-090 (proposed, non-blocking): whether komy reads a sample of the Swahili sentences before the result counts

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The sentence set is committed before the scored run and holds, per language, at least 100 made-up plan sentences with numbers, each number's expected value written by hand, and at least 10 sentences each with figures, number words, mixed forms and amount words; it includes at least "mia tatu na hamsini" (350), a Swahili thousands form with "elfu", "5 hundred", "mia 5", "half", "nusu", "double", "a dozen" and "mara mbili"; and, per language, at least 50 number-free sentences, at least 10 of them with words that contain a number word inside them (for example "miaka", "sababu", "mkutano"; "someone", "often") | VER-003 | the repository | the set itself, made-up only | counts are minimums; after the first scored run no sentence is removed and no expected value changed, except to correct a fixture mistake, listed with its reason | inspection of the committed set and its history | tester (building team) |
| AC2 | Over every English sentence with numbers, the reader returns exactly the expected numbers, in number and in value | VER-003 | test environment | the frozen set | 100 percent: zero missed, zero extra, zero wrong value | automated scored run | tester (building team) |
| AC3 | Over every Swahili sentence with numbers, the reader returns exactly the expected numbers, in number and in value | VER-003 | test environment | the frozen set | 100 percent: zero missed, zero extra, zero wrong value | automated scored run | tester (building team) |
| AC4 | Over every number-free sentence in both languages, the reader finds no number | VER-003 | test environment | the frozen set | zero numbers found | automated scored run | tester (building team) |
| AC5 | The reader adds no dependency, makes no outbound call, is reachable from no page, route, job or setting, and changes no existing file; the existing build checks, including no-fee and money-path, pass unchanged with it present | VER-013 | test environment (CI settings) | none | zero dependency changes; zero existing files changed; zero build-check failures | git diff and the existing CI command | tester (building team) |
| AC6 | The written SPIKE-002 result says yes only if AC2, AC3 and AC4 all hold on the frozen set; otherwise no, listing every missed, extra or wrong number, and S2 applies | VER-003 | test environment | the scored output | the result follows the rule exactly | written result checked against the scored output | tester (building team) |
