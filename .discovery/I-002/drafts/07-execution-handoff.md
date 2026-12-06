# Execution handoff packet

> Author: delivery slicer. Covers the Now slice only (SLICE-001: the two
> technical tests, SPIKE-004 and SPIKE-002, on their own, Q-084 A). This is a
> contract, not implementation micromanagement: it fixes outcomes,
> constraints, interfaces, and accepted decisions, and never prescribes
> source files, classes, algorithms, or estimates unless an approved ADR
> makes them contractual. The execution planner owns file scope and
> estimates. Each task has 1 to 7 acceptance criteria.
>
> Sensitive profile: the project now enables sensitive work
> (`.discovery/pex.config` `sensitive_workflows=enabled`, komy, commit
> 2aa7731, recorded in MANIFEST.md "Latest-handoff"), so this packet can be
> frozen, reviewed and, once komy approves it, authorized for handoff.
>
> Refresh of handoff v003 (sha256:3ff52c7c39f1ef8c021737e4cf930140669455a11adf01c280e94d335d474766)
> for repository drift: platform main moved from caa931d8 to 8888047 when
> I-001's SLICE-001 (the Learn add-on) was merged, and then to 3d70a84 when
> the separate sign-in fix (Q-093 A; building-team task T-011, pull request
> 11) was merged. Komy chose to wait for the fix before freezing (Q-094,
> "Sign-in fix first"). Both drifts are assessed below as packet-only. Other
> content changes: readiness-003 F-011 and F-012 settled (TASK-001 AC4, AC5,
> Delegated-choices, Documentation, S1, S10); the Learn reader pages, now on
> main, added to the threaded run (TASK-001 AC4); the Q-093 A precondition
> recorded as met at Base-sha (Task order, S7, S10, TASK-001); T-011
> reviewer notes carried as notes ("Notes from the sign-in fix (T-011)").
>
> Refresh of handoff v005 (sha256:711b3642b9da6ca35305648fea93cb3eb24964483324e9c1fda7f7176919d81a),
> rejected by execution on 2026-12-06 under S7: platform main moved from
> 3d70a84 to 92c84b4 (pull request 12, two runbook documents only). Assessed
> packet-only in "Drift assessment (3d70a84 -> 92c84b4)". TASK-001 and
> TASK-002 were executed at 3d70a84 before the move (T-012, T-013, done;
> SPIKE-004 yes); see "Tasks already executed at 3d70a84". Content changes
> limited to: Base-sha and "Repository and base"; the new drift section;
> references to Base-sha in Prohibited-paths, Build-test-constraints (one
> secret added to the redaction list), the Q-093 precondition text, Task
> order, S7, S10 and "Existing tests". No criterion, decision, constraint,
> delegated choice or stop condition changes in substance.

## Packet
Initiative: I-002
Requirements-baseline: v012 sha256:e4247b602d1fe8c577638dadef2d96931ffaf100fb3d6664a5b322f2f6305ef9
Design-baseline: v002 sha256:7a77129f5231f24893b3b7e5516188bb4cfa756c9897a419f9ed73c8c5348c5f
Delivery-baseline: v002 sha256:53f084194fca5a9c2f6d69aa05edfe3073753af087beabf0ca097b67cb3a2ced
Slice: SLICE-001
Repository: /home/user/nakuru-poultry-platform
Target-branch: main
Base-sha: 92c84b474287759a276fac1188cbcce53afbb25f
Clean-tree-policy: Execution starts from a clean working tree checked out at Base-sha, which is main both in the clone (local main, checked out, HEAD) and on the remote (origin refs/heads/main, read with git ls-remote); work happens on new branches from that commit. Anything merged back to main adds new files only. Any spike-only build put on the hosted test copy for TASK-002 is never merged to main (Q-089 A). The branch ccr-647dda21-ltic1h (315ec4d, runbook text only) is not the base and is not merged by this work. For the toolkit's drift check to pass, the clone at Repository must have HEAD at Base-sha when the packet enters readiness review and when it is exported (see "Repository and base").
Prohibited-paths: changes to, renaming or deletion of any file that exists at Base-sha, on any branch or copy, including the never-merged spike branch used for TASK-002. New files may be added only: for anything merged to main, for the number reader, its sentence set, new tests and evidence; on the never-merged spike branch, also for the spike-only start configuration, waiting address and stand-in described in "Waiting address on the hosted test copy". Named so there is no doubt: deploy/ (deploy/server/compose.yaml with its gunicorn command, Caddyfile, setup.sh, update.sh, initdb/, inventory.example.json); every file under tests/ at Base-sha, including tests/test_server_deploy_files.py, conftest.py, factories.py, the eleven tests/test_content_*.py files I-001 merged and tests/test_codes_concurrency.py, merged with the sign-in fix; I-001's Learn code and pages (apps/content/, templates/content/) and the shared files it changed (templates/web/landing.html, templates/web/_nav.html, templates/web/_styles.html); apps/core/codes.py (changed only by the separate sign-in fix under Q-093 A, merged before Base-sha in 3d70a84; this slice never changes it); .github/workflows/; requirements.txt, Dockerfile and pyproject.toml; everything under config/ (config/settings/, config/urls.py, config/urls_hosted_staging.py, config/wsgi.py); apps/web/urls.py; apps/core/buildchecks.py; every existing migration; every existing file under docs/, including docs/runbooks/README.md and docs/runbooks/droplet-deploy.md as changed on main in 539872a (merged as Base-sha 92c84b4). On the hosted test copy, the server-side settings file (app.env, the one setup.sh writes and git never holds) may receive new entries only, for the duration of the measurement only: the web process's thread and timeout values, and the waiting-address switch with its secret (see "Waiting address on the hosted test copy"); no existing entry is changed or removed, DJANGO_SETTINGS_MODULE included. Everything is removed at put-back (TASK-002 AC6).
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8
Build-test-constraints: Django 5.2 on Python 3.12, PostgreSQL 16 and gunicorn as pinned in requirements.txt at Base-sha; the build is the existing CI workflow (python -m pytest --create-db with the throwaway CI roles and synthetic data); every test and build check present at Base-sha must pass unchanged (CON-001, VER-013). The design states that VER-013 compares with caa931d8 and that I-001's merged tests are treated as unchangeable too (design v002 "Base for existing tests unchanged", ADR-015, RISK-207); Base-sha (92c84b4; every file under tests/ byte-identical to 3d70a84) holds every test file of caa931d8 byte-identical plus I-001's eleven new test files and the sign-in fix's new tests/test_codes_concurrency.py (50 files under tests/; 441 tests collected, 375 from 8888047 plus 66 new, all passing per T-011's tester run and main CI after the merge), so comparing over the test ids at Base-sha covers all of them; no new runtime or test dependency (the design chose own code for the number reader, not a library); no Anthropic key, no AI key and no outbound call on any copy, in any test or in the spike (CON-004, RISK-208, VER-205); no real names, phone numbers, plan texts or personal data anywhere: tests, fixtures, sentences, evidence, the hosted test copy (CON-004 and the data handling policy); no SMS-provider, payment, credit-bureau or messaging-app integration (CON-002); no planner page, route, link, tab, table, migration or database on any copy (delivery v002 SLICE-001), except the one temporary, test-only waiting address Q-089 A allows on the hosted test copy; secrets of the hosted test copy (its settings files, tokens in addresses, the test-phones password, komy's authenticator link, and the private half of the read-only GitHub deploy key at /root/.ssh/github_deploy that the Base-sha runbook docs/runbooks/droplet-deploy.md names) never appear in evidence or model context and are written as [REDACTED:secrets]
Handoff-consumption: git-reference

## Repository and base
Read on 2026-12-06 with read-only commands in /home/user/nakuru-poultry-platform
(a fresh clone made in this cloud session with --depth 50; origin
https://github.com/solaeg-art/kenya-poultry).

| Ref | Commit | Relation to Base-sha |
| --- | --- | --- |
| Remote main (git ls-remote origin, at writing time) | 92c84b474287759a276fac1188cbcce53afbb25f | Equal: no drift on the target branch |
| Remote HEAD (same call) | 92c84b474287759a276fac1188cbcce53afbb25f | Equal |
| Clone HEAD (`git symbolic-ref HEAD` is `refs/heads/main`; `git status --porcelain` empty) | 92c84b474287759a276fac1188cbcce53afbb25f | Equal |
| Clone's local main and origin/main refs | 92c84b474287759a276fac1188cbcce53afbb25f | Equal |
| Previous frozen base (handoff v005, executed for TASK-001 and TASK-002) | 3d70a84c1dfb80278ca5a67ac576834a3b9ff460 | First parent of Base-sha (ancestor); changes assessed in "Drift assessment (3d70a84 -> 92c84b4)" |
| Branch claude/affectionate-euler-9v3iod and refs/pull/12/head (remote) | 539872a22dcdd1d7ce27f4656e624f3113f68fee | The runbook commit; second parent of the merge 92c84b4, so inside Base-sha's history |
| Branch t-013-spike004 (remote; TASK-002's never-merged spike branch) | ca0a38f69f8d66b1793931d96c695b6d94a0450e | Not in Base-sha's history (`git log 3d70a84..92c84b4` shows only 539872a and 92c84b4): still not merged to main, as TASK-002 AC7 requires |
| Branch claude/eager-allen-80yv41 and refs/pull/13/head (remote; pull request 13, open, not merged) | f1ca0669d0e26a735c2213808e0f9b3c93c7b325 | Not in Base-sha's history; not part of this drift. Its files (GitHub REST read): docs/evidence/SLICE-003-evidence.md, tests/test_task001_access.py, tests/test_task008_ops.py. If merged before execution planning, S7 applies; see the note for the lead in the drift section |
| Previous draft base (v004/v005 first pass) | 8888047de0ed579b11f8f6a7bdef2a6cff67ca4f | Ancestor of Base-sha (git merge-base --is-ancestor); changes assessed in "Drift assessment (8888047 -> 3d70a84)" |
| Previous frozen base (handoff v003) | caa931d839459d1e98657627053669b0752766c0 | Ancestor of Base-sha; changes assessed in both drift sections |
| Branch ccr-647dda21-ltic1h (remote) | 315ec4d183cbc7462bb1879853dd63a9d5f98ce9 | Not in Base-sha's history; one commit after caa931d8, runbook text only; assessed packet-only before (I-001 Gate 5, I-002 delivery map "Repository drift"); not the base and not merged by this work |
| refs/pull/1/head to refs/pull/10/head (remote) | 12638bd, c27e43b, 3d34ae6, 1cd6840, c687b9e, 1658679, 9d4480b, 9f7a07a, e0fee58, 6eb7f20 | Every one already inside Base-sha's history: no drift |
| refs/pull/11/head and branch t-011-signin-race (remote) | 115616be653f438dc7445cef30c828314a5f6744 | The sign-in fix commit; parent of the merge commit 3d70a84, so inside Base-sha's history |
| I-001 task branches t-001 to t-010 (local; t-003, t-009, t-010 also remote) | their heads are the pull-request heads above | Already inside Base-sha's history |

Address used and why (as I-001's packet did): the packet's `Repository` is
the local clone path `/home/user/nakuru-poultry-platform`, because the
toolkit's drift check (run by `pex.sh transition ... readiness-review`,
`check-drift` and `export`) reads this field and needs a local Git
directory; a web address there makes that check refuse. The clone's
`origin` is now `https://github.com/solaeg-art/kenya-poultry`, the address
MANIFEST.md names; it answered `git ls-remote` from this session and holds
Base-sha on main. This settles the address note of handoff v003 (where
origin was the older name and the new address could not be checked).
MANIFEST.md is unchanged.

Precondition (Q-093 A; receipt user-turn:2026-12-02/Q-093 A, push): the
existing sign-in race in apps/core/codes.py (see "Approvals and
residual-risk acceptance") is fixed first, as a small separate platform fix
by the building team with its own test, and that fix is merged to main
before SLICE-001 executes. The fix is not part of this packet; this packet
does not describe how it is made.

Status at Base-sha (checked read-only, not assumed): **met.** The fix was
made as building-team task T-011 (record `.agent-pipeline/tasks/T-011.md`,
status done) and merged by pull request solaeg-art/kenya-poultry#11 as merge
commit 3d70a84c1dfb80278ca5a67ac576834a3b9ff460 (fix commit 115616b), which
was handoff v005's Base-sha and is the first parent of Base-sha 92c84b4; main CI passed on the merge (T-011 Decisions log, 2026-12-05).
Evidence recorded in T-011 (tester run 1 and review pass 1, verdict PASS):
- the change is apps/core/codes.py only, plus the new test file
  tests/test_codes_concurrency.py (`git diff --name-status 8888047 3d70a84`,
  read here: `M apps/core/codes.py`, `A tests/test_codes_concurrency.py`);
  `check()` now runs inside one database transaction and reads the code row
  with a row lock, so simultaneous checks of one code take turns; `issue`,
  `MAX_ATTEMPTS = 5`, the 15-minute life and the callers are unchanged;
- the new tests fail on the old code and pass on the fix: on the old
  codes.py the exact-count test (4 simultaneous wrong codes, stored count
  must be 4) failed 20 of 20 (stored 1 or 2) and the limit test (12
  simultaneous wrong codes, at most 5 may be answered "wrong") failed 20 of
  20 (all 12 answered "wrong"); on the fix all 66 tests in the file passed
  (6 one-at-a-time cases plus 20 repeats each of the exact-count, limit and
  correct-code-used-once tests);
- the full suite passed with the fix: 441 tests collected and passed (375
  present at 8888047 plus the 66 new), zero failures.

This is the fix this packet waited for: no more refresh is needed for it.
Base-sha 92c84b4 includes the fix (3d70a84 is its first parent; apps/core/
and tests/ are byte-identical between the two). "Base-sha" in TASK-003's
criteria means 92c84b4; in TASK-001's and TASK-002's criteria, already
judged, it means 3d70a84, the base they were executed on (see "Tasks
already executed at 3d70a84"). The
T-011 tests ran codes.check directly in the test process, with the fast
test password hasher; they do not replace TASK-001 AC5, which checks the
limit through the sign-in pages on a running copy, threaded and not (see
"Notes from the sign-in fix (T-011)").

I-001's SLICE-001 is merged too (pull requests 2 to 10, I-001 tasks T-001 to
T-010): main at Base-sha holds the Learn pages, komy's content back office
and their tests. Any further merge to main after Base-sha 92c84b4 before
TASK-003's execution planning moves main again and stop condition S7
applies.

## Drift assessment (caa931d8 -> 8888047)
`pex.sh check-drift I-002` (read-only, 2026-12-04) reported DRIFT: HEAD
8888047 differs from handoff v003's Base-sha caa931d8. `git diff
--name-status caa931d8 8888047` lists 39 paths, all from I-001's SLICE-001
(commits c27e43b to 6eb7f20, merged by pull requests 2 to 10):

| Paths | Kind | Bearing on I-002 |
| --- | --- | --- |
| apps/content/ (14 files, including migrations 0001 and 0002), templates/content/ (9 files) | added | I-001's own module and pages. I-002 approved records name them only as I-001's (design v002 "Reuse of I-001", ADR-015). No I-002 outcome, constraint or interface is defined on them |
| tests/test_content_*.py (11 files) | added | I-001's tests. Design v002 already treats I-001's merged tests as unchangeable and passing (RISK-207, ADR-015); they join the existing suite of TASK-001 AC1 and the prohibited paths. No test file present at caa931d8 changed |
| config/settings/base.py | modified (+1 line: `apps.content` in the installed apps) | Exactly I-001's change as listed in ADR-015 and design v002 "Order of edits to shared files". SLICE-001 does not edit this file. The waiting-address facts in this packet still hold (no setting adds an address; DJANGO_SETTINGS_MODULE and the hosted settings module are unchanged) |
| config/urls.py | modified (+2 lines: `/learn/` and `/komy/content/`) | `/learn/` is as ADR-015 lists; `/komy/content/` is I-001's back-office route, not one of the paths ADR-015 says I-002 adds or must avoid. config/urls_hosted_staging.py is unchanged and includes these routes, so the hosted test copy serves Learn pages once it runs Base-sha; this packet adds the Learn reader pages to TASK-001 AC4's threaded run |
| templates/web/landing.html | modified (I-001's "Learn" link with class `lp-learn`, its below-860-pixel display rule, and a second I-001 rule tightening the bar's spacing at or below 420 pixels) | The link and the 860 rule are as ADR-015 records. The 420-pixel rule is an I-001 rule ADR-015 does not list (I-001 owner's S4 answer). ADR-015's decision covers it unchanged: I-002 edits none of I-001's lines and repeats the width check with its own link present, stopping on failure. SLICE-001 edits no shared file |
| templates/web/_nav.html | modified (one "Learn" tab per role's menu) | As ADR-015 records |
| templates/web/_styles.html | modified (signed-in tabs now shown from 1152 pixels, the bottom menu below that; padding and narrow top-bar spacing) | Not in ADR-015's list of I-001 changes, and not a file I-002 may change. It changes how the signed-in menu, and later the planner tab, is laid out; it changes no I-002 decision. SLICE-001 edits no shared file |

Not changed between the two commits (checked with `git diff` per path):
apps/core/ (including codes.py, jobs.py, buildchecks.py), apps/parties/,
apps/sms/, apps/web/, apps/ops/, apps/testphones/, deploy/, .github/,
requirements.txt, Dockerfile, pyproject.toml, config/settings/hosted_staging.py,
config/urls_hosted_staging.py, config/wsgi.py, and every one of the 38 test
files present at caa931d8.

Verdict: **packet-only.** No changed path touches an approved I-002
outcome, constraint or interface. The approved design anticipated exactly
this merge: ADR-015's ordering rule says I-002's packet starts from a commit
that already contains every I-001 change merged when it is cut, and design
v002 treats I-001's merged tests as unchangeable. Every fact this packet
relies on (the compose web command, the deploy-files test, setup.sh and the
app.env route, the hosted settings module and its address list, the sign-in
code check, the build checks, the dependency list) is byte-identical at
8888047. Changes made in this packet because of the drift: Base-sha and the
"Repository and base" table; prohibited paths and the existing suite now
include I-001's files; TASK-001 AC4's threaded mix includes the Learn reader
pages, because the threaded web process now serves them (RISK-203).

For the lead, not for this slice (no Next-slice detail is written here):
I-001's 420-pixel landing rule and its `_styles.html` change are not in
ADR-015's record of I-001's edits. They change no I-002 decision, but they
bear on the later slice that adds the "Farm planner" link and tab (RISK-207;
ADR-015's width check; delivery v002 SLICE-002 packet-watch), whose packet
should read them at its own base.

## Drift assessment (8888047 -> 3d70a84)
`pex.sh check-drift I-002` (read-only, 2026-12-05) reported DRIFT: HEAD
3d70a84 differs from the frozen handoff v003's Base-sha caa931d8 (the check
compares with the last frozen packet, not with this draft). It listed 41
changed paths: the 39 assessed above plus apps/core/codes.py and
tests/test_codes_concurrency.py. `git diff --name-status 8888047 3d70a84`
lists exactly those two; `git log 8888047..3d70a84` shows only 115616b
("T-011: sign-in code 5-try limit holds under simultaneous tries") and its
merge 3d70a84 (pull request 11).

| Path | Kind | Bearing on I-002 |
| --- | --- | --- |
| apps/core/codes.py | modified (+26/-15: `check()` wrapped in one transaction, code row read with a row lock; docstring) | This is the change Q-093 A asked for and this packet waited for (precondition in "Repository and base"; S10; TASK-001 AC5). It is a prohibited path for SLICE-001 and stays one. No I-002 outcome, constraint or interface is defined on it; MAX_ATTEMPTS, the 15-minute life, `issue`, the result values and the callers' messages are unchanged (T-011 review pass 1, AC1), so every AC5 oracle (code deleted after the fifth wrong try, right code refused, stored count of wrong tries) reads the same as before, now on fixed code |
| tests/test_codes_concurrency.py | added (180 lines, 66 tests) | The fix's own test. It becomes an existing test for this packet: prohibited path, part of TASK-001 AC1's Base-sha test ids, unchanged (CON-001). It starts threads on separate database connections that call codes.check directly; this changes the statement in TASK-001 that no existing test starts threads (corrected there); it is still not a test of the web process under threads |

Not changed between the two commits: everything else, including deploy/,
config/, .github/, requirements.txt, Dockerfile, pyproject.toml, apps/ apart
from apps/core/codes.py, templates/, and every one of the 49 test files
present at 8888047.

Verdict: **packet-only.** The two changed paths are exactly the sign-in
check and its new test, as the earlier draft required for a packet-only
refresh; they touch no approved I-002 outcome, constraint or interface, and
they settle the Q-093 A precondition. Changes made in this packet because
of the drift: Base-sha and the "Repository and base" table; the
precondition marked met; Task order, S7 and S10 no longer wait for the fix;
TASK-001 AC5 reads "Base-sha" as the fixed code; the existing-test counts
and prohibited paths include tests/test_codes_concurrency.py; TASK-001's
statements about threads in the existing suite corrected; T-011's reviewer
notes carried as notes below.

### Notes from the sign-in fix (T-011)
Carried from T-011 review pass 1 for the building team's planner and
tester. They are notes, not new scope: no criterion, stop condition or
delegated choice changes because of them, and none threatens a packet
criterion, for the reasons given.

- F-2 (minor), the password check runs while the code row is locked. In
  `check()` the code's hash is verified inside the locked transaction.
  With Django's default PBKDF2 password hasher (every settings module except
  the test settings, which use a fast MD5 hasher), simultaneous checks of
  one code take turns at about one hash each, each holding a request thread
  and a database connection while it waits, and PostgreSQL's default lock
  and statement timeouts are off, so nothing cuts the wait short. Bearing:
  TASK-001 AC5 configuration (iii) sends 20 codes at once for one code on
  the threaded copy during the AC4 run, so for a few seconds a burst can
  fill some or all of the 16 request slots and AC4 requests can wait. This
  threatens no criterion: AC4 and AC5 judge statuses, error lines and code
  state, not speed; the longest wait is about 20 hash checks, far below the
  120-second worker timeout of ADR-006; and a server error, worker timeout
  or status difference that does appear is still judged exactly as AC4,
  AC5, S1 and S10 say. TASK-002's timed requests send no sign-in code (only
  GET /signin/ and the phone step), so F-2 does not enter its 2-second
  measurement. Practical points within existing delegated choices: the
  tester records which settings module, and so which password hasher, the
  local copy runs (with the test settings F-2 does not show at all); and
  the request scripts' own client timeouts are set long enough (at least
  the chosen worker timeout) that a client giving up is not mistaken for a
  status difference. Fixing F-2 (verify before locking, or a lock timeout)
  is a platform change outside this slice; it is not needed for SLICE-001.
- Finding for docs, `codes.issue` is not atomic: it deletes and creates in
  two separate steps, so two simultaneous issues for one account and
  purpose could leave two live codes, of which `check` consumes only one.
  Bearing: none on a criterion. At Base-sha `issue` is called only by the
  SMS worker while sending a queued code message (apps/sms/outbox.py), one
  message at a time; TASK-001 AC5 uses one fresh account and one issued code
  per burst with no code send waiting at its start (its isolation rule), so
  two live codes cannot arise there. In AC4, where sign-in steps for one
  made-up account may repeat, a wrong code and a missing code get the same
  answer at Base-sha (status 400, "The code is wrong or has expired. Ask for
  a new code."), so a second live code could not change a status AC4
  compares.
- Finding for docs, lock order: the SMS worker locks the outbox row and
  then, through `issue`, the code row; no path locks a code row before an
  outbox row, so there is no deadlock today. Bearing: none on a criterion.
  During AC4 the worker's `issue` for an account can wait briefly behind a
  check holding that account's code row (F-2); TASK-001 AC3 and TASK-002
  AC4 only require that the worker keeps running its job loop. SLICE-001
  adds no code that takes either lock. For the lead (not this slice): later
  planner slices that touch sign-in or the send queue should keep this
  order; their packets should read it at their own base.

## Drift assessment (3d70a84 -> 92c84b4)
Execution rejected handoff v005 on 2026-12-06 under S7 (TASK-003
preflight; `pex.sh check-drift I-002` reported DRIFT). `git diff
--name-only 3d70a84 92c84b4`, read here, lists exactly two paths;
`git log 3d70a84..92c84b4` shows only 539872a ("Runbook: update the test
Droplet from the DigitalOcean browser console") and its merge 92c84b4
(pull request 12, first parent 3d70a84).

| Path | Kind | Bearing on I-002 |
| --- | --- | --- |
| docs/runbooks/README.md | modified (+1/-1: the droplet-deploy row now says "from the browser console or from your PC") | Index text only. No I-002 outcome, constraint or interface names it. It existed at 3d70a84, so it was already a prohibited path and stays one (now named explicitly) |
| docs/runbooks/droplet-deploy.md | modified (+86/-9) | Operator guide for the hosted test copy. It adds a second way to update the copy, from the DigitalOcean browser console, in which the server pulls GitHub `main` with a read-only GitHub deploy key (private half at /root/.ssh/github_deploy on the server, recorded as already set up in December 2026) and runs `SKIP_PULL=1 bash deploy/server/update.sh`; the existing PC route (git bundle over SSH) stays, renamed under "Updating from your PC". No I-002 outcome, constraint or interface is defined on this file; it changes no deploy file, setting, test or code. Bearing checked item by item below |

Checked for each fact the packet relies on:
- CON-001, VER-013 and TASK-001 AC1: `git diff --quiet 3d70a84 92c84b4 --
  tests deploy config apps templates .github requirements.txt Dockerfile
  pyproject.toml` is clean; 50 files under tests/ at 92c84b4, as at
  3d70a84. The existing build checks (apps/core/buildchecks.py) scan only
  apps/**/*.py, templates/**/*.html and requirements.txt, not docs/, so the
  runbook text cannot change a build-check result. The Q-096 one-re-run
  rule's two tests are unchanged on main.
- Prohibited-paths: both changed files existed at 3d70a84 and were already
  covered by "any file that exists at Base-sha"; now named. TASK-003 adds
  new files only and touches neither.
- TASK-002's hosted-copy steps and the waiting-address route (c): the
  compose file and its web command, setup.sh, update.sh, app.env handling,
  config/settings/hosted_staging.py and config/urls_hosted_staging.py are
  byte-identical, so every read-only fact in "Waiting address on the hosted
  test copy" and "Existing tests (CON-001)" still holds. How the spike
  build reached the copy and how it was put back was a delegated choice;
  the new browser route deploys GitHub `main` only, which cannot carry a
  never-merged spike branch, and adds no route the packet forbids or
  requires. TASK-002 is done (T-013): put back to the commit the copy ran
  before (caa931d8, recorded before and after, app.env fingerprint equal),
  as AC6 allows. No remaining task uses the hosted copy.
- CON-002 and CON-004: the runbook adds no SMS-provider, payment,
  credit-bureau or messaging integration and no real data ("Made-up people
  and numbers only" kept).
- Data handling (secrets): the runbook names one secret that did not appear
  in the packet's redaction list, the deploy key's private half. It is
  added to that list under the existing rule; this is not a new constraint.
  The key is a platform operations change made outside I-002; this packet
  neither relies on it nor needs it (Permissions-and-dependencies stays
  none).
- Runbook references: the packet cites no section of droplet-deploy.md;
  T-013's carried docs findings point at docs/runbooks/hosted-staging.md,
  which is unchanged.

Verdict: **packet-only.** No changed path touches an approved I-002
outcome, constraint or interface; every file the slice's criteria, oracles
and stop conditions read is byte-identical at 92c84b4. Changes made because
of the drift are listed in the header note.

### Tasks already executed at 3d70a84
TASK-001 and TASK-002 were executed under handoff v005 at Base-sha
3d70a84 (T-012 and T-013, both status done; spike branches cut from
3d70a84; SPIKE-004 written yes). This refresh does not re-open or re-run
them: their criteria, results and evidence stand as judged at 3d70a84, and
"Base-sha" in their criteria means 3d70a84. Read literally against
92c84b4, TASK-001 AC2 and TASK-002 AC7 (`git diff --name-status <Base-sha>
<spike head>`) would list the two runbook files as modified, only because
the spike branches predate pull request 12; that is an effect of the base
move, not a change by the spike, and nothing those criteria protect
differs between the two commits. The tasks stay in the packet unchanged so
the trace (SLICE-001, SPIKE-004, `pex.sh map`) remains complete. TASK-003
(SPIKE-002) is the only task still to run, from Base-sha 92c84b4. Whether
the building team records TASK-001 and TASK-002 as carried over from the
v005 authorization is for the lead (proposed question below).

### For the lead (proposed questions; no decision taken here)
- Carry-over: please confirm with komy, through the readiness review, that
  TASK-001 and TASK-002 stand as executed at 3d70a84 and are not re-run
  under this packet (non-blocking for TASK-003, which needs neither).
- Pull request 13 (open, "Base tests: flock-size check ignores digits
  inside UUIDs (needs komy's approval)") changes tests/test_task001_access.py
  and tests/test_task008_ops.py, the two tests named in the Q-096 one-re-run
  rule, which are existing tests under CON-001 and VER-013. It is not on
  main and is not part of this drift. If it merges before TASK-003's
  execution planning, S7 applies again, and that drift would likely be
  material (CON-001, VER-013, Q-096 wording in TASK-001 AC1, S1, S3). A
  question for komy in the manner of Q-094: merge pull request 13 before
  this packet is frozen, or hold it until TASK-003 is done.
- The read-only deploy key now on the internet-reachable test copy is a
  platform operations matter outside I-002; the lead may wish to make the
  data-owner aware. No I-002 risk entry is proposed.

## Blocking questions
none

## Accepted non-blocking uncertainties
- Q-089 (answered A, blocking until answered; receipt user-turn:2026-12-02/Q-089 A, Q-090 yes): one temporary, test-only waiting address is allowed for SPIKE-004's hosted measurement (VER-202), on the hosted test copy only, switched on by a setting there, keeping no data, contacting nothing outside, linked from nowhere, never merged to main, and removed when the copy is put back. The delivery map was reopened at Gate 5 for SLICE-001 to say so (MANIFEST.md "Invalidations"). TASK-002 is built on this answer.
- Q-084 (answered A): the two tests are handed over on their own first, as this slice.
- Q-086 (answered A): komy himself deploys to the hosted test copy and changes its settings, guided step by step by an AI building session (TASK-002). The building team's tester still owns the evidence.
- Q-072 (answered a): both tests are the building team's first job, with stop-and-return to planning if either fails (stop conditions S1 and S2).
- Q-063 (answered, design): the deploy-files test is not changed; reaching the thread values without changing deploy files is part of SPIKE-004's question (delivery v002 packet-watch).
- Q-085, Q-087 and Q-088 (answered A) do not apply to this slice: they bind SLICE-006, SLICE-007 and the SLICE-004 packet. ADR-015's reopen (Q-088) is not needed here, because this slice edits no shared file.
- Q-025 (non-blocking, open): how long a farmer may wait for a plan. Not settled here; the 60-second stand-in delay is VER-202's test condition, not a target.
- Q-090 (answered yes; receipt user-turn:2026-12-02/Q-089 A, Q-090 yes): komy, or a Swahili speaker he trusts, reads about 20 of the Swahili sentences before SPIKE-002's result counts. TASK-003's evidence records the reading (who read, which sentences, and any sentence found unnatural, with what was done about it); until it is recorded, the SPIKE-002 result is not used.
- Q-093 (answered A, blocking until answered; receipt user-turn:2026-12-02/Q-093 A, push): the existing sign-in race is fixed first by a separate platform fix with its own test, and SLICE-001 runs against the fixed code (precondition in "Repository and base"; TASK-001 AC5). Met: the fix (T-011) is merged as 3d70a84, the first parent of Base-sha 92c84b4, with its tests shown to fail on the old code and pass on the fix, and the full suite of 441 passing.
- Q-094 (answered "Sign-in fix first"; receipt user-turn:2026-12-04/Sign-in fix first (Recommended)): the refreshed packet is frozen only after the sign-in fix merges, to avoid a second drift refresh. The fix is now merged, and this packet is cut on it.
- Coverage of the sentence set: TASK-003 AC1 requires every kind of number listed in requirements v012 "Kinds of number in a plan" in both languages (sizes with units and "by", counts, ages and periods, step numbers, ranges, figures with thousands separators, Swahili large-number words such as "laki" and "elfu", decimals and fractions). What remains is that Claude may write a number in a form or spelling the set does not contain. The reader may not recognise it; a number it does not recognise is not compared, so a wrong number in that form could reach the farmer. That is RISK-003 (the AI text contains an invented number) and bears on NFR-006's rule that 100 percent of bad texts are withheld; it is tested later by the NFR-006 test set (VER-023, SLICE-002 and SLICE-007), whose bad texts carry numbers in words and mixed forms in both languages. It falls within RISK-003's statement, which komy accepted as risk-owner (MANIFEST.md "Risks"). It is not a RISK-012 matter (RISK-012 is the check blocking too many good plans) and it is not a new risk.
- Network time on the hosted test: the 2-second limit is measured from a client outside the server, so internet delay counts toward it. Each measurement attempt records a no-load baseline right before its loaded run; if the baseline alone is over 2 seconds, that attempt is invalid, not a "no". A single slow loaded request is handled by TASK-002's attempt rule (in its Constraints), which never relaxes the 2-second limit (VER-202).

## Approvals and residual-risk acceptance
- requirements/v012 sha256:e4247b602d1fe8c577638dadef2d96931ffaf100fb3d6664a5b322f2f6305ef9: approved by komy (product-owner) on 2026-12-01T17:37:04Z
- design/v002 sha256:7a77129f5231f24893b3b7e5516188bb4cfa756c9897a419f9ed73c8c5348c5f: approved by komy (architect) on 2026-12-01T19:03:26Z
- design/v002 sha256:7a77129f5231f24893b3b7e5516188bb4cfa756c9897a419f9ed73c8c5348c5f: approved by komy (risk-owner) on 2026-12-01T19:03:27Z
- design/v002 sha256:7a77129f5231f24893b3b7e5516188bb4cfa756c9897a419f9ed73c8c5348c5f: approved by komy (data-owner) on 2026-12-01T19:03:58Z
- delivery/v002 sha256:53f084194fca5a9c2f6d69aa05edfe3073753af087beabf0ca097b67cb3a2ced: approved by komy (product-owner,delivery-rep) on 2026-12-02T11:38:58Z

Residual risks accepted by komy as risk-owner (MANIFEST.md "Risks"), linked to this slice: RISK-003, RISK-012, RISK-203, RISK-208.

One further residual exposure is named here, with komy (risk-owner) as its acceptance owner. While the waiting address is switched on during TASK-002 (only for the measurement, on the hosted test copy only, which holds made-up data only), it is reachable from the internet. This packet reduces it: the address answers only requests that carry the secret set with its switch in the copy's server-side settings file (never written in evidence); every other request gets the same answer as an unknown address (TASK-002 AC3), and the address is gone after put-back (TASK-002 AC6). What remains is that someone who has the secret, or a fault in the stand-in, could fill request slots on the test copy for that time. That would skew or invalidate the measurement (an invalid attempt under TASK-002's attempt rule, S8); it cannot reach real data, production or main. RISK-203 and RISK-208 do not cover it. Q-091 (answered B by komy as risk-owner; receipt user-turn:2026-12-02/Q-091 B, push): no separate risk entry is needed; the protection is enough (the address answers only requests carrying a secret kept on the test server, the copy holds made-up data only, and the address is removed when the copy is put back). That exposure therefore needs no RISK entry of its own. Execution never accepts a risk.

A further residual risk, named here for its owner (readiness-004 F-014); proposed id RISK-214, the next free id (RISK-001 to RISK-015 and RISK-201 to RISK-213 are in use in MANIFEST.md "Risks" and the I-002 baselines and drafts). Statement: `sensitive_workflows=enabled` was set in .discovery/pex.config by komy on 2026-12-04 without the toolkit's documented live sensitive acceptance run (SYSTEM.md non-negotiable 11). So for this sensitive initiative the planning team's role write boundaries and the independence of its reviewers are instructions, not observed enforcement: the guard hook and reviewer separation have not been shown to hold in a live run, and the building team's permission limits remain unverified (SYSTEM.md "Honest limits"). This packet's authorization relies on that setting (header, "Sensitive profile"). Effect if it happens: an agent could write outside its role or a review could be less independent than recorded, without the toolkit detecting it; the packet's content and approvals would then rest partly on agent-written text. What reduces it: every approval, answer and acceptance is recorded by the lead with pex.sh from komy's own words (user-turn receipts); reviews are written by a separate fresh-context reviewer; and komy reads the frozen packet before approving. Likelihood: low. Impact: medium. Treatment: accept. Acceptance owner: komy (risk-owner). Residual: yes. Acceptance: accepted by komy (risk-owner) as MANIFEST.md Q-097 (blocking, gate 6, answered "Yes, I accept this risk"; receipt user-turn:2026-12-05/Yes, I accept this risk), a direct human receipt as readiness-004 F-014 allows; this packet only cites it and records no acceptance itself. RISK-214 is kept in prose here, not as a RISK node and not as a Residual-risks entry: it is a project-policy condition (how the toolkit is run for this project), not a design or delivery risk of I-002, so it sits outside `pex.sh risk accept` and needs no gate reopen (lead decision, 2026-12-05).

Existing platform defect, named for its owner (readiness-002 F-010), now fixed: the sign-in code check in apps/core/codes.py at caa931d8, unchanged at 8888047, read a code's attempt count, added 1 and saved it with no lock (MAX_ATTEMPTS = 5), and its caller added none, so wrong codes sent at the same moment could be miscounted and the 5-try limit beaten. Owner: komy (architect and risk-owner). Under Q-093 A (receipt user-turn:2026-12-02/Q-093 A, push) it was fixed before SLICE-001 executes, as a small separate platform fix by the building team with its own test (T-011, merged as 3d70a84, an ancestor of Base-sha 92c84b4; evidence in "Repository and base"). That fix is not part of SLICE-001 or of this packet. TASK-001 AC5 checks the fixed limit on running copies; if a one-at-a-time or unthreaded burst fails there, S10 applies. The fix's remaining review notes (F-2 and two findings for docs) are named in "Notes from the sign-in fix (T-011)"; none is a new risk for this slice and none needs acceptance here.

## Change control
Material requirement or design changes found during execution return to the owning gate through the pre-execution lead (`pex.sh reject` / `pex.sh invalidate`). Execution never absorbs them silently.

### Stop-and-return conditions
Execution stops the affected task and reports to the pre-execution lead, with the evidence, without working around it, when any of these occurs:

- S1 (SPIKE-004 "no"; DEC-012, ADR-006, RISK-203): any of these: the thread and timeout values cannot reach the web process without changing the compose file, the deploy-files test or setup.sh; any existing test or build check fails, or a test that passes at Base-sha does not pass, with the values present (TASK-001 AC1, judged after its one re-run rule under Q-096: a lone assertion failure of tests/test_task001_access.py::test_ac2_supplier_scope or tests/test_task008_ops.py::test_ac1_alert_payloads_and_health_page_carry_no_personal_data, with nothing else failing, that passes on one full `--create-db` re-run of the whole suite counts as passing, both runs recorded; otherwise this condition applies as written); the threaded run of platform pages under concurrent made-up requests shows a server error, traceback, worker timeout, restart, a status that differs from the one-at-a-time run, other than a difference that the same run without threads also shows, which is S10 (TASK-001 AC4); on the fixed sign-in code (Q-093 A), any burst on the threaded copy that does not meet its TASK-001 AC5 oracle (limit bursts: the code deleted and the right code refused; exact-count bursts: the stored count of wrong tries equal to 4, then the right code accepted, or a fifth wrong code deleting it), while every one-at-a-time and unthreaded burst meets its oracle (TASK-001 AC5); under 4 waiting requests, TASK-002's attempt rule ends in "no" (a timed sign-in or group-buying request over 2.0 seconds that is not cleared by two clean repeat attempts, or any status that differs from the baseline); the fifth request does not get the busy answer; the web process logs a server error, a worker timeout or a crash during the measurement; the worker process is affected. Building stops. The work returns to planning for DEC-012's fallback (Option B, a separate planner process), which changes the deploy-files test that Q-063 excluded, so it needs a new sponsor answer. Not to be worked around: no change to platform code, Caddy, deploy files or existing settings to make the test pass.
- S2 (SPIKE-002 "no"; DEC-007, ADR-004, RISK-003, RISK-012): the reader misses a number, finds an extra one, gives a wrong value in any sentence, or finds a number in any number-free sentence, in either language, on the frozen sentence set. Building stops. The work returns to planning for DEC-007 Option B (a second, model-based review that can only stop text), which needs a new risk-owner decision. Not to be worked around: no sentence is removed, no number form is dropped, and no expected value is changed to match the reader (a genuine fixture mistake is corrected only as TASK-003 AC1 allows: listed, and confirmed by komy or, for a Swahili sentence, by the Q-090 reader, before the re-score; an unconfirmed correction does not count).
- S3 (CON-001, VER-013): any test or build check that passes at Base-sha fails, or would pass only if an existing test, test helper, build check or existing file were changed. Existing tests this packet allows to change: none. Do not edit the test; stop. One exception, for judging only (Q-096 yes, komy as architect; receipt user-turn:2026-12-05/Yes, allow one re-run (Recommended)): a lone failure of tests/test_task001_access.py::test_ac2_supplier_scope or tests/test_task008_ops.py::test_ac1_alert_payloads_and_health_page_carry_no_personal_data at its one assertion, with nothing else failing, counts as passing if the full suite passes on one full `--create-db` re-run, both runs recorded (TASK-001 AC1); in every other case, including a failure on that re-run, S3 applies as written. The tests themselves still never change.
- S4 (delivery v002 SLICE-001): meeting a criterion needs a planner page, route, link, tab, table, migration or database on any copy, or a change to any existing page or behaviour, beyond the waiting address Q-089 A allows.
- S5: any new runtime or test dependency, new permission, new outside service or outbound connection is needed. This packet allows none.
- S6 (CON-004): any step needs real data, or the hosted test copy is found to hold anything that is not made-up.
- S7: `pex.sh check-drift I-002` reports drift before execution planning (any merge to main after Base-sha 92c84b4, for example further I-001 work, another platform fix or pull request 13). Reject to readiness rework; the slicer assesses the changed paths. Never substitute a SHA.
- S8 (measurement validity, not a "no"): the hosted test copy is not available; komy cannot carry out a hosted step; the waiting address cannot be made to answer by the route fixed in "Waiting address on the hosted test copy" (no other route may be tried and no fallback is pre-approved: Q-092 A, komy: building stops and the lead asks komy what to do next); or TASK-002's attempt rule ends "invalid" (five attempts without a valid result, for example because every baseline is over 2 seconds from the chosen client). Report to the lead; the local parts (TASK-001, TASK-003) are unaffected.
- S9: the approved design does not say something a criterion needs and no delegated choice covers it. Ask through the lead; do not guess.
- S10 (Q-093 A; existing platform defects, not a "no"): the code being executed does not contain the separate sign-in fix (Base-sha 92c84b4 does, through 3d70a84; a main without it would also be drift, S7); in TASK-001 AC5 any one-at-a-time or unthreaded burst does not meet its oracle (the fix does not hold on a running copy); or TASK-001 AC4 finds a difference that the same run without threads also shows. Stop and report to the lead with the evidence. SPIKE-004 is written neither yes nor no until komy decides. Such a defect is fixed, if he so decides, by a separate job as under Q-093 A, never inside this slice.

### Existing tests (CON-001)
Checked read-only at Base-sha: `tests/test_server_deploy_files.py` reads `deploy/server/compose.yaml` and `setup.sh` and asserts the four services (db, web, worker, caddy), the web and worker blocks and the hosted-staging settings line in setup.sh; the web command in compose.yaml is `gunicorn config.wsgi --bind 0.0.0.0:8000 --workers 2`, with no thread or timeout option, and both app processes read the same server-side settings file. None of these may change; all of them are byte-identical at 92c84b4, 3d70a84, 8888047 and caa931d8. Base-sha also holds I-001's eleven tests/test_content_*.py files (design v002, RISK-207) and the sign-in fix's tests/test_codes_concurrency.py (Q-093 A, T-011), which are existing tests for this packet: 50 files under tests/, 441 tests collected (T-011 tester run 1: 375 present at 8888047 plus 66 new, all passing). The suite runs inside the test process, not in gunicorn; one existing file, tests/test_codes_concurrency.py, starts threads that call the sign-in code check directly on separate database connections, with the fast test password hasher. **Existing tests this packet allows to change: none.** Every file under `tests/` at Base-sha stays byte-identical; new tests go in new files.

### Waiting address on the hosted test copy (Q-089 A, delivery v002 SLICE-001)
Read-only facts at Base-sha: the hosted test copy's address list is fixed by `ROOT_URLCONF = "config.urls_hosted_staging"` in config/settings/hosted_staging.py; installed apps and middleware are fixed in config/settings/base.py; the web and worker processes both read the copy's server-side settings file app.env (compose `env_file`), which setup.sh writes with `DJANGO_SETTINGS_MODULE=config.settings.hosted_staging`; only the web process starts gunicorn; the image's working folder is /app. No existing setting adds an address. So a new address can answer only by (a) editing an existing file, (b) pointing DJANGO_SETTINGS_MODULE at another settings module, or (c) putting the address in front of the platform from the web process's gunicorn, through a start configuration selected from the environment.

Fixed route: (c). Exactly this may differ, and nothing else:
- The never-merged spike branch adds new files only: the spike-only start configuration, the waiting address with its stand-in and its 4-request limit, and their tests. Every file that exists at Base-sha stays byte-identical on that branch (TASK-002 AC7). With the switch absent, a copy running the spike branch behaves exactly as main at Base-sha. Note for the builder: gunicorn automatically loads a file named gunicorn.conf.py from its working folder (/app in the image) when no other configuration is given, so a spike-only start configuration with that name, there, would switch itself on without the switch. It must have a name and place gunicorn does not pick up by itself, and load only when the switch selects it.
- The copy's app.env receives new entries only: the web process's thread and timeout values (TASK-001), and one switch that selects the spike-only start configuration for the web process and carries the waiting address's secret. They may share one line if the chosen way of passing values to gunicorn needs it. No existing entry is changed or removed; DJANGO_SETTINGS_MODULE stays `config.settings.hosted_staging`. The worker process reads the same file, does not start gunicorn, and ignores these entries (TASK-002 AC4 checks it keeps running).
- The waiting address answers only requests carrying the secret; every other request, and every request once the switch is removed, gets the same answer as an unknown address. Django's address list, settings, installed apps and middleware are not changed.
- If the waiting address cannot be made to answer this way, that is S8 (the measurement cannot run), not a SPIKE-004 "no", and no other route is tried.

Why not the others: (b) changes an existing setting, which delivery v002 SLICE-001 forbids ("no change to ... any existing setting other than the web process's thread and timeout values in its environment"), and would also change the worker process's settings. (a) is not ruled out by Q-089 A, but it breaks this packet's rule that no file existing at Base-sha changes on any branch, and it would put changed platform code on an internet-reachable copy. Only komy (product-owner, through the lead) can allow (a) as a fallback; (b) would need a Gate 5 reopen.

### End state of the hosted test copy after TASK-002
In every case, yes or no, the copy is put back to exactly its state before the test: main at Base-sha (or the commit it ran before, recorded), and app.env holding exactly the entries it held before, with no thread, timeout or waiting-address entry (TASK-002 AC6). The thread values do not stay. This matches delivery v002 ("thread settings only on the copies used for the spike; whether they stay is decided with SLICE-002") and design v002 (threads arrive with the planner, through the environment, once SPIKE-004 confirms them): SLICE-002's packet decides whether and when they go back on, together with the planner code that needs them. The same holds for any local copy used in TASK-001.

### Owner's standing rules
- Made-up data only, everywhere this work builds or tests: sentences, fixtures, tests, evidence and the hosted test copy (CON-004).
- No SMS-provider, payment, credit-bureau or messaging-app integration (CON-002). Sign-in codes on the hosted test copy go to its existing test-phones page, as today.
- Every existing test stays unchanged (CON-001, VER-013).
- Nothing is sent to Anthropic; no key exists on any copy (VER-205).

### Task order
The precondition in "Repository and base" holds at Base-sha 92c84b4: the separate sign-in fix is merged (3d70a84). TASK-001 and TASK-002 were executed at 3d70a84 under handoff v005 (T-012, T-013, done; SPIKE-004 yes) and are not re-run (see "Tasks already executed at 3d70a84"); TASK-003 remains. As for any packet, no task starts until this refreshed packet is frozen, reviewed and authorized, and `pex.sh check-drift I-002` shows no drift (S7). Then TASK-001 and TASK-003 can start at once and run in either order; neither needs the hosted test copy. TASK-002 starts only after TASK-001 passes (Q-089 is answered A). The slice's result is two written answers: SPIKE-004 is "yes" only if TASK-001 and TASK-002 both pass; SPIKE-002 is "yes" only if TASK-003 passes. On a "no", S1 or S2 applies and nothing else in I-002 is built.

## TASK-001 - SPIKE-004 local part: thread settings through the environment only, platform pages safe under threads, existing suite unchanged
Owning-gate: 6
Links: SLICE-001, NFR-002, CON-001, RISK-203, ADR-006
Verification: VER-013, VER-202
Problem: DEC-012 calls Claude inside the farmer's own request, which needs the web process to run with threads and a longer worker timeout. Today the web process starts with 2 workers, no threads and gunicorn's default timeout, fixed in the compose file, and the deploy-files test checks that file. Whether the thread and timeout values can be given through the process environment alone, and whether every existing test still passes with them, is the first half of the slice's riskiest assumption.
Actor: komy (as architect) and the building team, who need a recorded answer before any planner code is written
Outcome: recorded evidence that the web process, started from the unchanged compose file, runs with threads and the longer timeout set only in its environment; that platform pages served by that threaded process answer many made-up requests at once with no error and the same results as one at a time; that every existing test and build check still passes with the values present, exactly as at Base-sha; and that removing the values puts the process back as it was
Business-value: confirms or refutes DEC-012 Option A before anything is built on it (OUTCOME-001)
Risk-class: standard
Risk-class-rationale: it changes no code and no file, but its answer decides whether the approved design holds; a "no" returns to planning
Smallest-viable-slice: environment values only; the existing suite and build checks run twice (at Base-sha, then with the values); one threaded run of platform pages under concurrent made-up requests, compared with the same requests one at a time and with the same concurrent run without threads; the running process's settings inspected once with and once without the values
Why-not-smaller: the existing suite runs inside the test process (Django's test client under `python -m pytest --create-db`; no test at Base-sha starts gunicorn or a live server; the only one that starts threads, tests/test_codes_concurrency.py from the sign-in fix, calls the sign-in code check directly, not through the web process), so it cannot show the web process's thread safety by itself; the threaded run is the part that does (RISK-203, DEC-012's named risk). Without the suite runs, a change in existing behaviour could hide; without the inspection, the values might not reach gunicorn
Blast-radius: none for users; only the copies used for the spike get the values, and removing them is the rollback
In-scope: the thread and timeout values in the web process's environment; the two suite runs and their comparison; the threaded run of platform pages under concurrent made-up requests on a local copy, its one-at-a-time and unthreaded comparisons, and its log reading; the inspection of the running web process's worker type, worker count, thread count and timeout; the worker process shown unaffected; rollback by removing the values
Out-of-scope: any change to the compose file, Caddy, setup.sh, update.sh, the deploy-files test, settings files or platform code; the hosted timing (TASK-002); any planner code
Fixed-decisions: DEC-012 Option A and ADR-006 (the web process keeps its 2 workers and gets threads, about 8 each, and a 120-second worker timeout, set in its environment, not the compose file); Q-063 (the deploy-files test is not changed); design "Base for existing tests unchanged" (VER-013 compares with caa931d8, and I-001's merged tests are unchangeable too; every test file of caa931d8 is byte-identical at Base-sha, so AC1 over the test ids at Base-sha covers both); delivery v002 packet-watch (if the values cannot be reached without changing the compose file or the deploy-files test, that is a SPIKE-004 "no")
Delegated-choices: how the values are passed through the environment; the exact thread count and timeout within ADR-006 (design "Delegated to implementation"), provided every run is reported and a pass with values other than 8 threads and 120 seconds is reported as such; where the local inspection runs; the request tool and script for the threaded run, within AC4 and AC5 (it adds no dependency to requirements.txt; a tool used only on the tester's machine is recorded in the evidence); how the AC5 burst accounts are kept out of the AC4 script and how that isolation is recorded, within AC5; how the tester learns each burst's right code (for example the local send queue or the existing test-phones page), never written in evidence; which existing settings module the local copy runs (an existing one, unchanged); how the made-up data for the threaded run is created (with the existing factories or the back office, unchanged); test and evidence layout
Constraints: CON-001 (no existing file changed; every existing test unchanged); CON-004 (made-up data only); RISK-203 (thread safety of platform code); VER-205 (no key, no outbound call). What AC1 shows and does not show (F-001): AC1 runs the existing suite inside the test process, not in gunicorn (one existing file, tests/test_codes_concurrency.py, starts its own threads to call the sign-in code check directly); the thread and timeout values do not change how it runs. It shows that the values' presence and the spike branch break nothing existing (VER-013). It does not show thread safety; AC4 and AC5 do, by running platform pages in a threaded gunicorn process with many requests at once. No criterion is to be described as "the suite run under threads"
Permissions-and-dependencies: none
Migration: none
Rollout: values only on the copies used for the spike, and removed from each at the end (packet "End state of the hosted test copy after TASK-002"); SLICE-002's packet decides whether they go back on (delivery v002)
Rollback: remove the environment values and restart the web process
Observability: none beyond the recorded evidence
Documentation: the evidence: both suite runs with counts and test ids, and the new tests reported separately; the values used; the threaded run's script, request counts, concurrency, duration, per-request statuses compared with the one-at-a-time and unthreaded runs, and the web log reading; for every AC5 burst, its kind and configuration, the stored count of wrong tries read after each exact-count burst, the code state and the right-code answer at its end, and its isolation record (the account's reservation, no other request naming it, no waiting send at the start, start and end times within the code's life), with codes and secrets never shown; the inspection output with secrets redacted; and the rollback check
Open-questions: none. Q-096 (non-blocking, answered by komy as architect: "Yes, allow one re-run (Recommended)"; receipt user-turn:2026-12-05/Yes, allow one re-run (Recommended); readiness-004 F-013): the one-re-run rule for the two known intermittent existing tests, tests/test_task001_access.py::test_ac2_supplier_scope and tests/test_task008_ops.py::test_ac1_alert_payloads_and_health_page_carry_no_personal_data, is now part of AC1, S1 and S3 (the same rule komy allowed in T-010 and T-011)

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The full existing test suite and build checks are run with the existing CI command at Base-sha (run 1) and at the spike branch head with the thread and timeout values present in the test process's environment (run 2); this run is inside the test process, not in gunicorn, and is not a thread-safety check of the web process (see Constraints). Over the test ids that exist at Base-sha (441 at 3d70a84, including the 66 in tests/test_codes_concurrency.py): every id that passes in run 1 passes in run 2 (none failing, erroring, newly skipped, deselected or missing). Tests added on the spike branch are listed separately with their results and are not part of this comparison | VER-013 | test environment (CI settings, PostgreSQL 16) | the existing synthetic CI data and factories, unchanged | zero failures and zero errors among the Base-sha test ids in run 2; zero Base-sha test ids that pass in run 1 and not in run 2. One re-run rule (Q-096 yes, komy as architect, receipt user-turn:2026-12-05/Yes, allow one re-run (Recommended)): if a run (run 1 or run 2) has exactly one failing test, and it is tests/test_task001_access.py::test_ac2_supplier_scope or tests/test_task008_ops.py::test_ac1_alert_payloads_and_health_page_carry_no_personal_data failing at its one assertion, with nothing else failing, erroring, newly skipped, deselected or missing, that run is repeated once in full with the same CI command (`--create-db`), on the same commit with the same values; if the full suite passes on that one re-run, the re-run stands for that run and the lone failure counts as passing. Both runs are recorded (the failing run and the re-run, with counts, test ids and the failure output). Otherwise (any other failure or error, both tests failing, a failure not at that assertion, or a failure on the re-run) no further re-run is made and the zero tolerance above applies as written (S1, S3) | automated: the existing CI command run twice, results compared by test id; at most one full re-run per run, only under the one re-run rule | tester (building team) |
| AC2 | `git diff --name-status <Base-sha> <spike branch head>` lists no modified, deleted or renamed path; in particular deploy/server/compose.yaml, deploy/server/setup.sh and tests/test_server_deploy_files.py are byte-identical to Base-sha | VER-013 | the repository | none | zero modified, deleted or renamed paths | git diff inspection | tester (building team) |
| AC3 | A web process started from the unchanged compose file's web command, with the values only in its environment, reports the threaded worker type, 2 workers, the chosen thread count and the chosen timeout; the same start without the values reports the previous worker type, no threads and the previous timeout; the worker process, which reads the same server-side settings file, starts and runs its job loop as before | VER-202 | a copy started from the unchanged compose file (the hosted test copy may be used, run by komy with guidance, Q-086 A) | made-up data only | exact match to the chosen values; worker unchanged | inspection of the running processes' startup output and settings, secrets redacted | tester (building team) |
| AC4 | Threaded run of platform pages. A local copy (not the hosted test copy) is started with the unchanged compose file's web command (2 workers) and the thread and timeout values in its environment, on PostgreSQL 16 with made-up data. A made-up request script sends at least 2,000 requests from at least 16 clients at once (the 16 request slots), for at least 2 minutes, mixing at least: GET /, GET /signin/, the sign-in phone step posted for made-up numbers, the sign-in code step with wrong codes, the Learn reader pages merged by I-001 (GET /learn/sw/, GET /learn/en/, and the blog and academy list pages in both languages), and, as made-up signed-in helpers, the order list, one order's page and the farmer list. The sign-in steps in this mix use only made-up accounts and numbers that belong to no AC5 burst (readiness-003 F-012). Each request returns the status the same request returns when the same script is run one request at a time against the same copy; the web output for the run shows no server error, traceback, worker timeout or worker restart | VER-202 | local copy started from the unchanged compose web command; PostgreSQL 16; no outbound connection | made-up helpers, numbers, group and orders only | zero responses with a status that differs from the one-at-a-time run; zero 5xx responses; zero such log lines. The same concurrent script is also run against the same copy without the values (no threads). A difference that also appears there is an existing platform defect, not a thread result: it is recorded, TASK-001 stops and the lead takes it to komy (S10), following Q-093 A (an existing defect is fixed first by a separate job, and SLICE-001 then runs against the fixed code); it is neither counted as a thread failure nor ignored. Sign-in code limits are judged by AC5 | automated concurrent request script, results compared per request; reading of the web output, secrets redacted | tester (building team) |
| AC5 | Sign-in limit on the fixed code (Q-093 A). Against Base-sha 3d70a84, which contains the separate sign-in fix (T-011, pull request 11), two kinds of burst are sent in each of three configurations: (i) one at a time; (ii) all of a burst's codes at the same moment to the copy started without the values (2 workers, no threads); (iii) all of a burst's codes at the same moment to the threaded copy, during the AC4 run. Limit bursts, 10 per configuration: 20 wrong codes for one made-up account's current sign-in code; afterwards the code row no longer exists and the right code is refused (the platform's 5-try limit, MAX_ATTEMPTS = 5). Exact-count bursts, 10 per configuration (readiness-003 F-011): 4 wrong codes for one made-up account's current sign-in code; afterwards the code still exists and its stored count of wrong tries, as the fixed code stores it, read from the database read-only, equals exactly 4; then, in exact-count bursts 1, 3, 5, 7 and 9, the right code is sent alone and is accepted, and in bursts 2, 4, 6, 8 and 10 one more wrong code is sent alone, after which the code row no longer exists and the right code is refused. Isolation (readiness-003 F-012): every burst uses a fresh made-up account and code reserved for that burst alone; from the code's issue to the end of the burst no other request names that account (the AC4 script and every other client exclude it); when the burst starts, its code has been issued and no code send for that account is waiting; the burst ends within the code's 15-minute life. Each burst's isolation is recorded | VER-202 | as AC4 | one fresh, reserved made-up account and code per burst | 60 of 60 bursts meet their oracle (limit: code gone, right code refused; exact count: stored count 4 and code present, then right code accepted, or fifth wrong code deleting it and right code refused). Combination, unchanged from v003: all 60 pass, AC5 holds; any burst in (i) or (ii) fails, the fix does not hold, AC5 is not judged and S10 applies (not a "no"); all bursts in (i) and (ii) pass and any burst in (iii) fails, a thread failure and S1 applies. No burst is repeated or dropped, with one exception: a burst whose isolation record shows another request naming its account, a waiting send at its start, or a code past its life is invalid; it is recorded with the reason, is neither a pass nor a fail, and is replaced by a new burst of the same kind on a fresh account. Every burst, valid or invalid, is recorded | automated bursts, then the code state and stored count read through the sign-in pages and the database read-only; isolation shown from the request scripts' logs and the send queue read read-only | tester (building team) |

## TASK-002 - SPIKE-004 hosted part: sign-in and group-buying stay quick while 4 plans wait
Owning-gate: 6
Links: SLICE-001, NFR-002, CON-001, CON-004, RISK-203, RISK-208, ADR-006
Verification: VER-202, VER-205, VER-013
Problem: With threads, waiting plans hold request slots. The design allows at most 4 Claude calls at once out of 16 slots and turns a fifth away with the busy message. Whether sign-in and group-buying pages still answer quickly on a real hosted copy, behind the unchanged front door, while 4 requests wait 60 seconds, is the second half of SPIKE-004.
Actor: a made-up helper signing in and using group-buying pages on the hosted test copy while 4 made-up planner requests wait; komy, who carries out the hosted steps guided by an AI building session (Q-086 A)
Outcome: recorded timings showing sign-in and group-buying pages answer within 2 seconds while 4 requests wait 60 seconds on a stand-in and a fifth gets a busy answer at once, with no server error, and the hosted test copy put back afterwards
Business-value: confirms or refutes that DEC-012 Option A keeps the rest of the platform usable while plans wait (OUTCOME-001, RISK-203)
Risk-class: standard
Risk-class-rationale: it changes an internet-reachable test copy's settings and, under Q-089 A, briefly adds a test-only address there; the copy holds made-up data only
Smallest-viable-slice: one measurement attempt (a baseline run and a loaded run of the same timed requests, a fifth request in each hold), a log check, and the copy put back; repeat attempts only as the attempt rule allows
Why-not-smaller: without the baseline, network delay cannot be told apart from slow pages; without the fifth request, the concurrency limit is not shown; without the log check, a thread-safety failure could hide behind good timings
Blast-radius: the hosted test copy only (made-up data); while the waiting address is on, it answers only requests carrying its secret, and anyone holding the secret could fill its request slots (packet "Approvals and residual-risk acceptance"); production and the clone's main are untouched
In-scope: the thread values from TASK-001 on the hosted test copy; under Q-089 A and by the route fixed in "Waiting address on the hosted test copy", a temporary waiting address with a stand-in that delays 60 seconds and a limit of 4 waiting requests across both web workers, beyond which it gives the busy answer at once; the waiting address's secret; timed requests from a client outside the server through the existing HTTPS front door; the web and worker logs during the runs; putting the copy back to its state before the test
Out-of-scope: any real planner page, form, route, link, tab, table or database; real Claude or any outside service; any change to a file that exists at Base-sha, on any branch including the spike branch (among them the Caddy file, the compose file, setup.sh, update.sh, config/, apps/web/urls.py and all other platform code); any change to an existing entry of the copy's app.env, including DJANGO_SETTINGS_MODULE; the approved busy-message wording (it arrives with SLICE-002's wording list); performance tuning of existing pages
Fixed-decisions: DEC-012 Option A and ADR-006 (at most 4 calls at once across both workers, the busy answer beyond; threads and timeout from the environment); VER-202 (4 waiting requests on a stand-in delayed 60 seconds; sign-in and group-buying within 2 seconds; a fifth gets the busy answer); Q-086 A (komy deploys and changes the hosted copy's settings himself, guided); Q-089 A (one temporary, test-only waiting address on the hosted test copy only, switched on by a setting there, keeping no data, contacting nothing outside, linked from nowhere, never merged to main, removed when the copy is put back); delivery v002 (Caddy, compose file and database-roles script unchanged)
Delegated-choices: how the spike-only start configuration, the waiting address, its stand-in and its 4-request limit across the two workers are built, within the route fixed in "Waiting address on the hosted test copy", without a new dependency, table or migration; how the secret is carried in a request (for example a header or a part of the address) and how it is generated (at least 128 random bits); which group-buying pages are timed (at least the order list and one order's page for a made-up signed-in helper) and how many timed requests are made (at least 10 per page in the baseline and at least 10 counted per page in the loaded run); which made-up numbers the sign-in phone step uses, chosen so that no existing sign-in limit is reached (a request that reaches one makes that attempt invalid); the timing tool and client, the same client for every baseline and loaded run; how komy is guided; how the spike build reaches the hosted copy and how the copy is put back
Constraints: CON-001 (existing pages behave as at Base-sha; existing sign-in limits unchanged); CON-004 and RISK-208 (made-up accounts and numbers only; no key on the copy; the stand-in makes no outbound connection); CON-002 (sign-in codes only to the existing test-phones page); data handling policy (secrets, including the waiting address's secret, redacted in all evidence as [REDACTED:secrets]). Busy answer (F-007): the busy answer is HTTP status 503 with a body that contains the fixed text `SPIKE-004 BUSY`; a held request's answer is HTTP status 200 with a body that contains the fixed text `SPIKE-004 DONE`; neither text appears in any platform or Caddy page, so a quick error page cannot pass for either. Timing (F-004): a request's time is measured by the client from sending to the last byte received; timed requests are sent one at a time from one client, never in parallel. Hold window (F-004): a hold starts when 4 requests are sent to the waiting address; its window opens when the fifth request has received the busy answer (AC3) and closes 50 seconds after the first of the 4 was sent, or earlier if any of the 4 ends. A timed request counts for the loaded run only if it starts and ends inside a window; requests outside a window are recorded and do not count. Holds are repeated, each with its own fifth request, until every timed page has at least 10 counted requests; all holds together form one loaded run. Attempt rule (F-004): an attempt is one baseline run (AC1) followed at once by one loaded run (AC2, AC3). An attempt is invalid if any baseline time is over 2.0 seconds, any baseline status is not the normal one, an existing sign-in limit is reached, or the 4 held requests could not be set up; it passes if every counted loaded request returns its baseline status within 2.0 seconds; otherwise it fails. Any status that differs from the baseline, any AC4 log line or a fifth request not turned away is a "no" at once, with no repeat. If the first valid attempt passes, AC2 holds. If it fails only by times over 2.0 seconds, two more valid attempts are made (an invalid one is repeated, within the five-attempt total): AC2 holds only if both pass; if either fails, the result is "no". Invalid attempts are repeated up to five attempts in all; with no valid outcome by then, S8 applies (not a "no"). Every attempt and every time is recorded; none is dropped. The 2.0-second limit (VER-202) is never relaxed. Start configuration (readiness-002): gunicorn loads gunicorn.conf.py from its working folder (/app) by itself, so the spike-only start configuration must not use that name there and must load only when the switch selects it. Route failure (Q-092 A, komy): if the waiting address cannot be made to answer by the route fixed in "Waiting address on the hosted test copy", TASK-002 stops under S8 and the lead asks komy; no other route (editing an existing file, or another settings module) is tried
Permissions-and-dependencies: none (komy already holds access to the hosted test copy; Q-086 A)
Migration: none
Rollout: the spike build and the values only on the hosted test copy, only for the measurement
Rollback: put the copy back on main at Base-sha (or the commit it ran before, recorded) and remove every entry added to app.env (the thread and timeout values and the waiting-address switch with its secret), so the copy is exactly as before the test, whatever the result (packet "End state of the hosted test copy after TASK-002"); restart the web process
Observability: the web and worker logs for the measurement window, read for errors, redacted
Documentation: the evidence: the copy's commit before and after; the names of app.env's entries and the file's sha256 fingerprint before the test, during it and after put-back (values never shown); the values used; every attempt with its baseline and loaded timings per request, each hold's start, window and fifth-request answer, which requests counted, and the attempt outcome under the attempt rule; the log findings; the VER-205 inspection; the spike branch diff; the put-back check; and the written SPIKE-004 yes or no with TASK-001's result
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Baseline of each attempt, with the thread values on, the waiting address switched on and nothing waiting: at least 10 timed requests each of GET /signin/, the sign-in phone step posted for a made-up number (its form token taken from a GET /signin/ that is itself timed), the order list and one order's page as a made-up signed-in helper, sent one at a time from a client outside the server through the HTTPS front door, each return its normal status; every time is recorded | VER-202 | hosted test copy with made-up data, unchanged Caddy file | made-up helper, made-up numbers, made-up group and order created in the back office | all statuses as at Base-sha; any baseline time over 2.0 seconds makes that attempt invalid (attempt rule in Constraints) | timed HTTP requests; komy carries out the server steps, guided | tester (building team) |
| AC2 | Loaded run of each attempt: the same timed requests, sent one at a time inside hold windows (Constraints: a window opens when the fifth request of that hold has had the busy answer and closes 50 seconds after the first of the 4 held requests was sent, or when any of them ends), repeated over as many holds as needed until each page has at least 10 counted requests; each counted request returns the same status as in AC1 within 2.0 seconds. AC2 holds or fails only as the attempt rule in Constraints says | VER-202 | as AC1 | as AC1, plus 4 held requests per hold | every counted request at or under 2.0 seconds; no status differs from AC1; requests outside a window recorded and not counted; outcome by the attempt rule only | timed HTTP requests inside the hold windows | tester (building team) |
| AC3 | In every hold: a fifth request to the waiting address carrying the secret, sent once the 4 are held, gets HTTP 503 with a body containing `SPIKE-004 BUSY` within 2.0 seconds; each of the 4 held requests ends between 58 and 65 seconds after it was sent with HTTP 200 and a body containing `SPIKE-004 DONE`, none cut off by the worker timeout; and, once per attempt, a request to the waiting address without the secret gets the same status and body as a request to a made-up unknown address | VER-202 | as AC1 | as AC2 | in every hold exactly 4 held and the fifth turned away with the busy answer; zero held requests cut off or ended outside 58 to 65 seconds; the request without the secret answered as an unknown address | timed HTTP requests, status and body marker checked | tester (building team) |
| AC4 | From the start of the first attempt to the end of the last held request of the last attempt, the web process logs no server error, no worker timeout, no worker restart and no traceback, and the worker process's job loop keeps running | VER-202 | as AC1 | none | zero such log lines | log reading, secrets redacted | tester (building team) |
| AC5 | The hosted copy's settings files hold no Anthropic key and no other AI key; the waiting address and its stand-in make no outbound connection; requirements.txt is unchanged | VER-205 | hosted test copy | none | zero keys; zero outbound calls; zero dependency changes | inspection of the settings files (names only, values never shown) and of the spike code | data-owner (komy), with the tester |
| AC6 | After the last attempt, whatever the result: the hosted copy runs main at Base-sha (or the recorded commit it ran before); its app.env holds exactly the entry names it held before the test, with no thread, timeout or waiting-address entry, and its sha256 fingerprint equals the one recorded before the test; the running web process reports the worker type, worker count, thread count and timeout it reported before the test; the waiting address, with or without the secret, answers as a made-up unknown address does; every page timed in AC1 returns its AC1 status. The written SPIKE-004 result says yes only if TASK-001 AC1 to AC5 and this task's AC2 to AC5 and AC7 all hold; "invalid" if the attempt rule ends invalid (S8); otherwise no, and S1 applies | VER-202 | hosted test copy | the entry names, fingerprint and process settings recorded before the test | entry names and fingerprint equal to before; process settings equal to before; waiting address gone; result follows the rule exactly | inspection on the copy (entry names only, values never shown), HTTP check, commit read on the copy, written result | tester (building team) |
| AC7 | `git diff --name-status <Base-sha> <commit run on the copy during the measurement>` lists added paths only (no modified, deleted or renamed path), and none of the added paths is merged to main | VER-013 | the repository | none | zero modified, deleted or renamed paths; zero spike-branch paths on main | git diff inspection, and main's history read | tester (building team) |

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
Why-not-smaller: fewer sentences or fewer number forms would not test the forms FR-003 names and the kinds of number a plan carries; without number-free sentences, invented numbers would go unseen. The remaining coverage gap (forms or spellings outside the set) is RISK-003, tested later by the NFR-006 set (packet "Accepted non-blocking uncertainties")
Blast-radius: none for users; the reader is reachable from no page, route, job or setting
In-scope: the reader for figures, English and Swahili number words, mixed forms and amount words; the sentence set and expected values; the scored runs; the written result
Out-of-scope: comparing numbers with rule outputs, the reply layout and slots, the word lists, the money-path check, the NFR-006 good and bad text set (all SLICE-002); any page, route, job, table or setting
Fixed-decisions: DEC-007 Option A and ADR-004 (a fixed rule-based reader covering figures, English and Swahili number words, mixed forms and amount words); design "Number reader" (own code, not a library; it sits behind one function); FR-003 (the forms that count as numbers, including "5 hundred", "mia 5", "half", "double", "a dozen", "nusu", "mara mbili"); requirements v012 "Kinds of number in a plan" (the kinds a plan carries, which AC1 requires in both languages); Q-072 a (stop-and-return on failure)
Delegated-choices: how the reader works; how a value is represented (whole numbers, fractions, ranges, multipliers), provided each expected value is written in the set before the scored run; the sentences themselves within AC1; whether the reader and the set are merged to main now as new files (reachable from nothing) or kept on a branch until SLICE-002; who writes the set (written and committed before the reader is built, or by the tester rather than the builder)
Constraints: CON-001 (new files only; the existing no-fee and money-path build checks pass unchanged on the new code); CON-002 (no banned terms in code); CON-004 (made-up sentences only, no real farmer text or real plan); VER-205 (no outbound call, no key)
Permissions-and-dependencies: none
Migration: none
Rollout: none on its own; the reader is first used by SLICE-002's check
Rollback: remove the new files
Observability: none beyond the recorded result
Documentation: the evidence: the set's commit, the counts per form class and kind of number and per language, the scored output per sentence, every fixture correction with its reason and its confirmation (who confirmed, when, which sentence; AC7), the Q-090 reading of about 20 Swahili sentences by komy or a Swahili speaker he trusts (who read, which sentences, any sentence found unnatural and what was done), and the written SPIKE-002 yes or no
Open-questions: none (Q-090 answered yes: see Documentation and AC6)

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The sentence set is committed before the scored run and holds, per language, at least 100 made-up plan sentences with numbers, each number's expected value written by hand, each sentence labelled with the form classes it contains. Per language: (1) at least 10 sentences each with figures, number words, mixed forms and amount words; (2) at least 5 sentences for each kind of number in requirements v012 "Kinds of number in a plan": sizes with units, including "by" and areas (for example "manure shed 3 m by 2 m", "60 square metres", "1 m high", "10 m downhill"; "mita 3 kwa mita 2", "mita za mraba 60"), counts of birds and equipment ("300 birds", "8 feeders"; "kuku 300", "vyombo 8 vya chakula"), ages and periods ("at 18 weeks", "for 3 weeks", "every 2 days"; "wiki ya 18", "kwa wiki 3", "kila siku 2"), step numbers and counts of steps, including ordinals ("Step 3 of 8", "the third step"; "Hatua ya 3 kati ya 8", "hatua ya tatu"), ranges ("KES 200,000 to 500,000", "between 5 and 8"; "KES 200,000 hadi 500,000", "kati ya 5 na 8"), figures with thousands separators and a currency prefix ("200,000", "KES 1,500"), large-number words, including the Swahili ones a budget repeated back would use ("laki mbili" 200,000, "laki 5", "elfu ishirini", "milioni moja"; "two hundred thousand", "half a million"), and decimals and fractions other than half ("1.5 m", "a quarter", "one third"; "mita 1.5", "robo", "theluthi moja"); (3) at least "mia tatu na hamsini" (350), "5 hundred", "mia 5", "half", "nusu", "double", "a dozen" and "mara mbili"; and, per language, at least 50 number-free sentences, at least 10 of them with words that contain a number word inside them (for example "miaka", "sababu", "mkutano"; "someone", "often") | VER-003 | the repository | the set itself, made-up only | counts are minimums; one sentence may count toward several classes; after the first scored run no sentence is removed and no expected value changed, except to correct a fixture mistake as AC7 allows | inspection of the committed set, its class labels and its history | tester (building team) |
| AC2 | Over every English sentence with numbers, the reader returns exactly the expected numbers, in number and in value | VER-003 | test environment | the frozen set | 100 percent: zero missed, zero extra, zero wrong value | automated scored run | tester (building team) |
| AC3 | Over every Swahili sentence with numbers, the reader returns exactly the expected numbers, in number and in value | VER-003 | test environment | the frozen set | 100 percent: zero missed, zero extra, zero wrong value | automated scored run | tester (building team) |
| AC4 | Over every number-free sentence in both languages, the reader finds no number | VER-003 | test environment | the frozen set | zero numbers found | automated scored run | tester (building team) |
| AC5 | The reader adds no dependency, makes no outbound call, is reachable from no page, route, job or setting, and changes no existing file; the existing build checks, including no-fee and money-path, pass unchanged with it present | VER-013 | test environment (CI settings) | none | zero dependency changes; zero existing files changed; zero build-check failures | git diff and the existing CI command | tester (building team) |
| AC6 | The written SPIKE-002 result says yes only if AC2, AC3 and AC4 all hold on the frozen set and the Q-090 reading of about 20 Swahili sentences by komy or a Swahili speaker he trusts is recorded (any sentence found unnatural is corrected or replaced before the scored run, or, if found after it, the run is repeated on the corrected set); otherwise no, listing every missed, extra or wrong number, and S2 applies | VER-003 | test environment | the scored output | the result follows the rule exactly | written result checked against the scored output | tester (building team) |
| AC7 | Every expected value or sentence changed after the first scored run is listed with the sentence, the old and new value and the reason, and carries a recorded confirmation, made before the re-score, that the change follows what the sentence plainly says and not what the reader returned: by komy, or, for a Swahili sentence, by the Q-090 reader (komy or the Swahili speaker he trusts). The person who built the reader never confirms a correction | VER-003 | the repository and TASK-003's evidence | the set's history | every post-run change has a confirmation by a named person who is not the reader's builder; a change without one does not count, and the original expected value is scored | inspection of the set's history against the confirmation records | tester (building team) |
