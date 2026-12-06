# Execution handoff packet

> Author: delivery slicer. Covers the Now slice only: SLICE-002 of delivery
> v003 (a farmer on a test copy fills the planner form, reads the notice,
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
> here continue from TASK-004 so no id is reused. Only the tasks below are
> to be planned and run (readiness-006 F-018).
>
> Sensitive profile: komy set `sensitive_workflows=enabled` in
> `.discovery/pex.config` (commit 2aa7731), recorded in the MANIFEST.md
> transition row of 2026-12-04T18:36:23Z (readiness-006 F-017), and
> accepted the risk of doing so without the toolkit's live acceptance run
> (Q-097; RISK-214 in prose under "Approvals and residual-risk acceptance").
> So this packet can be authorized once komy approves it. MANIFEST.md
> "Profile-rationale" still shows the 2026-11-27 wording (fail-closed); the
> lead says so to komy when he is asked to approve.
>
> Not ready to freeze: one question for komy is open under "Blocking
> questions". Everything else is written as if it is answered with the
> recommended option (A); the places that change under (B) are named there.

## Packet
Initiative: I-002
Requirements-baseline: v012 sha256:e4247b602d1fe8c577638dadef2d96931ffaf100fb3d6664a5b322f2f6305ef9
Design-baseline: v002 sha256:7a77129f5231f24893b3b7e5516188bb4cfa756c9897a419f9ed73c8c5348c5f
Delivery-baseline: v003 sha256:111e72c6c85097609fce8f7c568e069a3358d54e8285ecf1b5c77810d6af0d1e
Slice: SLICE-002
Repository: /home/user/nakuru-poultry-platform
Target-branch: main
Base-sha: 7d076b3f88de15704e8e3352cf4dde0948ad658b
Clean-tree-policy: Execution starts from a clean working tree checked out at Base-sha, which is main both in the clone (local main checked out, HEAD) and on the remote (origin refs/heads/main, read with git ls-remote). Every task works on its own new branch cut from main and merges back to main through a pull request with the existing CI passing. Merges of this packet's own tasks are expected and are not drift; any other merge to main after Base-sha is drift (S7). For the toolkit's drift check, the clone at Repository must have HEAD at Base-sha when the packet enters readiness review and when it is exported (see "Repository and base").
Prohibited-paths: changing, renaming or deleting any file that exists at Base-sha, except exactly these: (1) under ADR-015, adding I-002's own lines, and changing none of I-001's, in templates/web/landing.html (the "Farm planner" link and its own display rule), templates/web/_nav.html (one planner tab per role's menu), apps/core/jobs.py (the planner's hourly job entry only), config/settings/base.py (the planner app, the planner database alias with defaults needing no new value in the build, and the planner router ahead of the audit router, nothing else) and config/urls.py (the /planner/ and /komy/planner/ routes); (2) under Q-102 B, apps/numreader/reader.py and apps/numreader/__init__.py (any change that keeps the one public function and the standard-library-only rule), and in tests/test_numreader_score.py only the test test_nothing_outside_the_package_imports_the_reader, which may be narrowed so that the planner module, and nothing else outside apps/numreader, may import the reader; (3) requirements.txt, by exactly one added line pinning Anthropic's Python library to one exact version (design v002 "Stack selection"). Named so there is no doubt, these stay byte-identical: SLICE-001's record (apps/numreader/sentence_set/en.json and sw.json, tests/test_numreader_set.py, docs/evidence/SPIKE-002-evidence.md); every other file under tests/, including tests/test_content_learn_links.py, tests/test_front_page.py, tests/test_content_reader_cookies.py, tests/test_server_deploy_files.py, tests/test_codes_concurrency.py, conftest.py, factories.py, and tests/test_task001_access.py and tests/test_task008_ops.py as merged by pull request 13; templates/web/_styles.html; every other template under templates/; apps/ops/inventory.py (its exception path is SLICE-007); apps/core/codes.py, apps/core/buildchecks.py, apps/web/urls.py and all other existing application code; every existing migration; config/settings/ files other than base.py (test.py, local.py, staging.py, hosted_staging.py, production.py, demo.py), config/urls_hosted_staging.py, config/urls_demo.py, config/wsgi.py, config/envfile.py; deploy/ (compose.yaml with its gunicorn command, Caddyfile, setup.sh, update.sh, initdb/, inventory.example.json); .github/workflows/; Dockerfile; pyproject.toml; every existing file under docs/. On the hosted test copy (TASK-010 only), the server-side settings file app.env may receive new entries only (the web process's thread and timeout values, the planner switch, and any test-copy-only setting TASK-010 allows); no existing entry is changed or removed, DJANGO_SETTINGS_MODULE included.
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8
Build-test-constraints: Django 5.2 on Python 3.12, PostgreSQL 16 and gunicorn as pinned in requirements.txt at Base-sha; the build is the existing CI workflow (`python -m pytest --create-db`, test settings config.settings.test, throwaway CI roles, synthetic data); every test and build check present at Base-sha passes, and every one of them is unchanged except the one test of tests/test_numreader_score.py named in Prohibited-paths (CON-001, VER-013; see "Existing tests (CON-001)"); new tests go in new files; one new runtime dependency only, Anthropic's Python library pinned exactly, and no other runtime or test dependency; no Anthropic key, no AI key and no outbound connection on any copy, in any test or run (CON-004, RISK-208, VER-205): every copy uses the AI stand-in; no real names, phone numbers, plan texts, answers or personal data anywhere: tests, fixtures, rule tables, word lists, wordings, sentences, evidence, any copy (CON-004 and the data handling policy); no SMS-provider, payment, credit-bureau or messaging-app integration (CON-002); rule tables, word lists and wordings are made up, marked unchecked or unapproved, and live only in this repository; secrets (settings files, tokens in addresses, plan-link tokens, the test-phones password, komy's authenticator link, the deploy key's private half at /root/.ssh/github_deploy) never appear in evidence or model context and are written as [REDACTED:secrets]; made-up plan-link tokens used for log searches are recorded only as a short hash prefix
Handoff-consumption: git-reference

## Repository and base
Read on 2026-12-06 with read-only commands in /home/user/nakuru-poultry-platform
(clone made with --depth 50; origin https://github.com/solaeg-art/kenya-poultry,
the address MANIFEST.md records).

| Ref | Commit | Relation to Base-sha |
| --- | --- | --- |
| Remote main and HEAD (`git ls-remote origin`) | 7d076b3f88de15704e8e3352cf4dde0948ad658b | Equal: no drift on the target branch |
| Clone HEAD (`git symbolic-ref HEAD` is refs/heads/main; `git status --porcelain` empty) | 7d076b3f88de15704e8e3352cf4dde0948ad658b | Equal |
| Clone's local main and origin/main | 7d076b3f88de15704e8e3352cf4dde0948ad658b | Equal |
| Merge of pull request 14 (`t-014-spike002`, head 99b901f) | 7d076b3 | Base-sha itself; first parent 805d476, second parent 99b901f |
| Merge of pull request 13 (`claude/eager-allen-80yv41`, head f1ca066) | 805d47655bfddf2732f286a3449f3f3d7242c356 | First parent of Base-sha; its first parent is 92c84b4 |
| Handoff v006 base (SLICE-001) | 92c84b474287759a276fac1188cbcce53afbb25f | Ancestor of Base-sha |
| `t-013-spike004` (SPIKE-004's never-merged spike build) | ca0a38f69f8d66b1793931d96c695b6d94a0450e | Not in Base-sha's history, by design (Q-089 A) |
| `ccr-647dda21-ltic1h` (runbook text only) | 315ec4d183cbc7462bb1879853dd63a9d5f98ce9 | Not in Base-sha's history; assessed packet-only before; not merged by this work |
| refs/pull/1 to refs/pull/14 heads | as listed by `git ls-remote` | Every one inside Base-sha's history; pull requests 12, 13 and 14 are merged as 92c84b4, 805d476 and 7d076b3 |

Main CI on Base-sha, read with `gh run list` and `gh run view --log`
(read-only): run 47682449343 on 7d076b3, success, "462 passed"; run
47682118716 on 805d476, success, "441 passed". 52 files under tests/ (the
50 of 92c84b4 plus tests/test_numreader_set.py and
tests/test_numreader_score.py).

What changed since the last frozen base (92c84b4), from `git diff
--name-status 92c84b4 7d076b3`, and why each was expected:

| Path | Kind | Source | Bearing |
| --- | --- | --- | --- |
| tests/test_task001_access.py | modified | pull request 13 (Q-100, merged first) | The flock-size checks of test_ac2_helper_scope and test_ac2_supplier_scope now ignore digits inside longer runs of letters and digits (UUIDs, tokens) through a new helper `_shows_number`. An existing test at Base-sha: unchanged by this work |
| tests/test_task008_ops.py | modified | pull request 13 | Imports `_shows_number` for the same check on alert payloads. Existing test, unchanged by this work |
| docs/evidence/SLICE-003-evidence.md | modified | pull request 13 | Records the cause of the intermittent failure (random UUIDs containing "200") and the checks run. Documentation only |
| apps/numreader/__init__.py, apps/numreader/reader.py | added | pull request 14 (Q-102 B) | SPIKE-002's reader. Existing files at Base-sha, which this packet explicitly allows to change (Prohibited-paths (2)) |
| apps/numreader/sentence_set/en.json, sw.json; tests/test_numreader_set.py | added | pull request 14 | SPIKE-002's frozen set f869375 and its shape test: SLICE-001's record, unchanged |
| tests/test_numreader_score.py | added | pull request 14 | Scored tests over the frozen set and two import tests. One import test may be narrowed (Prohibited-paths (2)) |
| docs/evidence/SPIKE-002-evidence.md | added | pull request 14 | SLICE-001's record, unchanged |

Facts read at Base-sha that this packet relies on:
- I-001 at Base-sha: its SLICE-001 (Learn pages, merged in 8888047) is on
  main; its SLICE-002 (log deletion, the log-age job) is not: apps/core/jobs.py
  holds no log-age job. Under ADR-015, I-002 adds its lines to the shared
  files as they are at Base-sha, and whichever merges second keeps the
  other's lines.
- Q-095 at Base-sha: templates/web/landing.html carries I-001's Learn link
  (class `lp-learn`), its below-860-pixel rule
  (`.lp-top nav a:not(.lp-learn){display:none}`), and the 420-pixel rule
  that tightens the top bar's spacing; templates/web/_styles.html shows the
  signed-in tabs only from 1152 pixels (`@media (min-width:1152px)`) and the
  bottom bar below that, where each entry takes an equal share of the width.
  tests/test_content_learn_links.py asserts all three rules and
  `page.count('class="lp-learn"') == 1`. None of this is in ADR-015's record
  of I-001's edits; it changes no I-002 decision, and I-002 edits none of it
  (TASK-009 checks the planner link and tab against it).
- F-015 email fact at Base-sha: no file under config/ or apps/ sets `ADMINS`
  or configures an admin-email handler. Django's default logging still sends
  unhandled request errors to its admin-email handler, which sends nothing
  while `ADMINS` is empty. TASK-008 AC5 makes the outcome independent of that
  fact.
- Settings at Base-sha: `SESSION_SAVE_EVERY_REQUEST = True`; the CSRF and
  session middleware run on every request; I-001's
  tests/test_content_reader_cookies.py fixes the cookie behaviour of the
  Learn reader root for every visitor state, which TASK-005 reuses as its
  oracle.
- The hosted test copy runs caa931d8 after SLICE-001's put-back (T-013), with
  no thread values and no waiting address.

## Blocking questions
Q-103 (proposed; answer-owner komy as architect, with product-owner; needed before this packet is frozen). The automatic tests and the new "Farm planner" link. Two of the blog-and-academy tests (tests/test_content_learn_links.py: test_ac1_front_page_section_bar_shows_the_learn_link and test_ac2_every_role_menu_shows_the_learn_tab_last_with_base_entries_unchanged) check that the front-page bar and every signed-in menu hold exactly today's entries plus "Learn". When the planner's switch is on, the "Farm planner" link and tab are added, so those two tests would fail. The approved design says those tests must not change (ADR-015) and that test copies run with the switch on (ADR-014). (A) Recommended: the automatic test run keeps the planner switch at its normal setting, off, as on the live site until launch, so those two tests run unchanged and still pass; new planner tests switch it on and check the full bar and menus (today's entries and "Learn" unchanged and in order, then "Farm planner"); every copy people use for testing (the team's machines, the internet test server) runs with the switch on. Nothing in the approved plan changes; it reads "test copies" in ADR-014 as the copies people open, not the automatic test run. (B) Change those two tests to also expect "Farm planner": this needs a small reopen of the design (ADR-015) before this packet. (C) Neither: building stops and returns to planning. Under (B), "Existing tests (CON-001)", Prohibited-paths and TASK-009 AC1 and AC5 change.

## Accepted non-blocking uncertainties
- Q-101 (answered A; receipt user-turn:2026-12-06/A: wait for log deletion (Recommended)): the three hosted checks (SPIKE-005's log inventory, VER-201's hosted cases, VER-202 with real planner pages) wait until I-001's SLICE-002 log deletion is on the hosted test copy; SLICE-002 is finished only when they pass. They are TASK-010; see its precondition.
- Q-102 (answered B; receipt user-turn:2026-12-06/B: merge now with #13): the reader is on main as existing files; this packet allows changing the reader and the one import test (Prohibited-paths (2)); the frozen set and its shape test stay as SLICE-001's record.
- Q-100 (answered "Merge #13 first"; receipt user-turn:2026-12-06/Merge #13 first (Recommended)): done; pull request 13 is in Base-sha's history.
- Q-096 (answered yes for TASK-001 AC1 of SLICE-001): not carried. Pull request 13 removed the cause of both intermittent failures (random UUIDs containing the made-up flock size 200; its evidence records 300 fresh fixture worlds with no false failure under the new check and repeated passing runs), and main CI passed on 805d476 and 7d076b3. Every existing test is therefore judged without a re-run (S3). If either test fails again, that is reported to the lead under S3, not re-run.
- Q-095 (answered yes, note for the slice adding the link and tab; receipt user-turn:2026-12-06/Yes, note for stage 2 (Recommended)): read at Base-sha in "Repository and base"; checked in TASK-009 AC1 and AC2.
- Q-086 (answered A): komy deploys to the hosted test copy and changes its settings himself, guided step by step by an AI building session (TASK-010). The building team's tester owns the evidence.
- Q-090 (answered yes, for SPIKE-002): the same practice is used for TASK-004's new Swahili sentences (TASK-004 AC6).
- Q-071 (answered yes): the link and tab open the Swahili planner first; every planner page links to the other language.
- Q-070 (answered yes): komy approves the planner's fixed wordings as one two-language list. On test copies every wording is made up and marked unapproved; the approval and its startup check are SLICE-007.
- Q-063 (answered): the deploy-files test is not changed; the planner database on test copies is created by a planner command as the existing schema owner (ADR-002).
- Q-025 (open, non-blocking): how long a farmer may wait. NFR-002's 60 seconds is reported (TASK-007 AC7), not used as a stop.
- Q-026 and Q-027 (open, non-blocking): a farmer who loses his link starts again; no tick box before a plan is built (the warning is on the form and the plan).
- Q-084, Q-089, Q-091, Q-092, Q-093, Q-094, Q-097, Q-098, Q-099: SLICE-001 matters, settled; the waiting address of Q-089 does not come back.
- Q-085, Q-087, Q-088: bind SLICE-006, SLICE-004 and SLICE-007; nothing here.
- Reader coverage (RISK-003): forms or spellings that neither the frozen set nor TASK-004's tests contain may still be missed; a number the reader does not find is not compared. The NFR-006 set (TASK-007 AC3 at a starting size, SLICE-007 at the agreed size) is the measure. This is within RISK-003 as komy accepted it; it is not a new risk.

## Approvals and residual-risk acceptance
- requirements/v012 sha256:e4247b602d1fe8c577638dadef2d96931ffaf100fb3d6664a5b322f2f6305ef9: approved by komy (product-owner) on 2026-12-01T17:37:04Z
- design/v002 sha256:7a77129f5231f24893b3b7e5516188bb4cfa756c9897a419f9ed73c8c5348c5f: approved by komy (architect) on 2026-12-01T19:03:26Z
- design/v002 sha256:7a77129f5231f24893b3b7e5516188bb4cfa756c9897a419f9ed73c8c5348c5f: approved by komy (risk-owner) on 2026-12-01T19:03:27Z
- design/v002 sha256:7a77129f5231f24893b3b7e5516188bb4cfa756c9897a419f9ed73c8c5348c5f: approved by komy (data-owner) on 2026-12-01T19:03:58Z
- delivery/v003 sha256:111e72c6c85097609fce8f7c568e069a3358d54e8285ecf1b5c77810d6af0d1e: approved by komy (product-owner,delivery-rep) on 2026-12-06T17:52:15Z

Residual risks accepted by komy as risk-owner (MANIFEST.md "Risks"), linked to this slice: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-008, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-201, RISK-203, RISK-206, RISK-208. RISK-207 (I-001 and I-002 edits undoing each other) is not an accepted residual risk; it is treated by ADR-015 and checked here (TASK-009). Execution never accepts a risk.

Named exposure, owner komy (risk-owner and data-owner): during TASK-010's sitting the planner is switched on on the internet-reachable hosted test copy, so a stranger could type real answers into the form. What reduces it: answers are fixed choices and numbers with no name or phone field; every plan text comes from the stand-in, so nothing leaves the copy; the copy shows its "Pilot test copy" banner; the switch is on only for the sitting and off at its end (TASK-010 constraint, from CON-004); and TASK-010 AC6 compares the plans on the copy with the tester's own and reports any other one under S6. No new RISK entry is proposed; RISK-208 covers the Anthropic path, which the stand-in closes. If komy wants this as its own risk entry, the lead records it before approval.

RISK-214 (prose, as in handoff v006): `sensitive_workflows=enabled` was set without the toolkit's live sensitive acceptance run, so the planning team's write boundaries and reviewer independence are instructions, not observed enforcement. Accepted by komy (risk-owner) as MANIFEST.md Q-097 (receipt user-turn:2026-12-05/Yes, I accept this risk). This packet cites it and records no acceptance itself.

## Change control
Material requirement or design changes found during execution return to the owning gate through the pre-execution lead (`pex.sh reject` / `pex.sh invalidate`). Execution never absorbs them silently.

### Stop-and-return conditions
Execution stops the affected task and reports to the pre-execution lead, with the evidence, without working around it, when any of these occurs:

- S1 (reader; DEC-007, ADR-004, RISK-003, RISK-012): after TASK-004, the reader still misses a number, finds an extra one or gives a wrong value in any sentence of the frozen set f869375 or of TASK-004's new tests, or a form (1) to (5) cannot be read without breaking a frozen-set sentence; or the Swahili reader of TASK-004 AC6 finds that the delivery map's expected value for "laki moja na tano" (105000) is not what the words plainly mean. Not to be worked around: no sentence removed, no expected value changed except as TASK-004 AC6 allows, no form dropped.
- S2 (the check; FR-003, NFR-006): TASK-007 AC3 shows any bad text shown, or more than 1 in 10 good texts withheld, in either language, after the check is complete. Stop; the lead takes it to komy (risk-owner). Not to be worked around: no text removed from the set, and no threshold relaxed.
- S3 (CON-001, VER-013): any test or build check present at Base-sha fails, or would pass only if an existing test, helper, fixture, build check or other existing file outside Prohibited-paths' allowed list were changed. Existing tests this packet allows to change: only test_nothing_outside_the_package_imports_the_reader in tests/test_numreader_score.py, as Prohibited-paths (2) states. No re-run rule applies (see Q-096 under "Accepted non-blocking uncertainties").
- S4 (ADR-015, RISK-207): the front-page width check or the signed-in menu check of TASK-009 AC2 fails with I-002's own lines alone, or the link or tab cannot be added without editing an I-001 line, templates/web/_styles.html or another file outside ADR-015's list. Building stops and returns to planning.
- S5: any new runtime or test dependency other than Anthropic's Python library, any new permission, any new outside service or outbound connection, or any change to deploy files, Caddy, the compose file, setup.sh or update.sh is needed.
- S6 (CON-004): any step needs real data, or any copy is found to hold anything that is not made up.
- S7: `pex.sh check-drift I-002` reports drift that is not a merge of this packet's own tasks (for example I-001's SLICE-002, a platform fix, or a pull request from outside this packet). Reject to readiness rework; the slicer assesses the changed paths. Never substitute a SHA. I-001's SLICE-002 reaching main is expected before TASK-010 and is handled this way (TASK-010 precondition).
- S8 (hosted measurement validity, not a failure): the hosted test copy or komy is not available; TASK-010's attempt rule ends invalid. Report to the lead; local tasks are unaffected.
- S9: the approved design does not say something a criterion needs and no delegated choice covers it. Ask through the lead; do not guess.
- S10 (VER-202, ADR-006, RISK-203): with the planner's thread and timeout values present, an existing test fails, a threaded local run of planner and platform pages shows a server error, traceback, worker timeout or restart, or TASK-010 AC3 or AC4 ends in a failure under its attempt rule. Building stops and the lead takes it to komy; SPIKE-004's "yes" was for the platform without planner pages.

### Existing tests (CON-001)
Checked read-only at Base-sha: 52 files under tests/, 462 tests passing on main CI (run 47682449343). The design treats every test present at caa931d8, I-001's merged tests and every later merged test as unchangeable (design v002 "Base for existing tests unchanged", ADR-015, RISK-207). At Base-sha that means all 462 test ids, including pull request 13's changed tests/test_task001_access.py and tests/test_task008_ops.py and pull request 14's two numreader test files. **Existing tests this packet allows to change: one**, test_nothing_outside_the_package_imports_the_reader in tests/test_numreader_score.py, which at Base-sha fails the moment any file outside apps/numreader imports the reader; it may be narrowed so that the planner module, and nothing else, may import it (Q-102 B). The scored tests over the frozen set in the same file stay unchanged and must keep passing with the changed reader. Under Q-103 (A), the build's test settings leave the planner switch off, so tests/test_content_learn_links.py runs unchanged and passes; the planner's own tests switch it on.

### Owner's standing rules
- Made-up data only, everywhere this work builds or tests (CON-004).
- No SMS-provider, payment, credit-bureau or messaging-app integration (CON-002).
- Every existing test stays unchanged except the one named above (CON-001, VER-013).
- Nothing is sent to Anthropic; no key exists on any copy (VER-205).
- Production receives each release with the planner switched off (DEC-016); no production host exists yet (platform LP-1), so no production deployment is part of this slice.

### Slice-wide fixed decisions and carried items
- Decisions fixed for every task: DEC-002 and ADR-001 (a new planner module inside the platform; public planner views never read `request.user`, the session or the account, never call the policy module's role checks and never write events; the module imports only the shared pieces design v002 "Containers and boundaries" names, and the number reader, which is the planner's own component behind one function (design "Number reader"), now in its own package by Q-102 B); DEC-003 and ADR-002 (a separate planner database; on test copies and in the build a second database in the existing server, created by a planner command as the existing schema owner; counts in the platform database by additive migrations, holding nothing about any farmer); DEC-006 and ADR-003 (versioned, fingerprinted comma-separated rule tables, one per kind of number, made up and marked unchecked on test copies; the rule engine is the only source of plan numbers); DEC-007 and ADR-004 (fixed sectioned reply layout with named number slots, the two-language reader, the word lists, the money-path pattern by reference; withheld text not retried); DEC-008 and ADR-005 (light link page, buttons post the token in the body, 200 for every visitor answer, redaction filter); DEC-011 and ADR-008 (the notice sentence chosen by the recorded arrangement); DEC-012 and ADR-006 (Claude called inside the farmer's request, threads and timeout from the environment, at most 4 calls at once, 90-second budget); DEC-016 and ADR-014 (production switch off by default); ADR-015 (shared-file edits).
- Not built in this slice, and not to be built ahead of it: money (DEC-017, ADR-007: no hold, set-aside, ledger, cost entry or exchange rate), daily limits and the visitor-address rule (DEC-015, ADR-013), refusal classes and alerts (a) to (c), the short-failure retry (in this slice every refusal, error or silence ends in the busy message with no retry, which ADR-006's "at most one retry" allows), confirm and final design, rights section and delete-now, harm pause and remakes, sign-off records and production startup checks, the inventory exception. Where design v002 flow 2 orders a step that belongs to one of these, the step is absent here and the remaining steps keep design order.
- Reply layout, slots and prompt: one non-streaming request per plan, built only from the twelve allowed inputs, the language and the rule outputs; no user identifier or metadata; client library retries off.
- F-015 (review design-002), carried by delivery v003 and settled here: with the switch on, every path under /planner/ that matches no planner address answers the same fixed 200 page as an unknown plan link, and the ADR-005 redaction filter also replaces any token-shaped value in a planner path on Django's request and security loggers; an unhandled error on a planner POST sends no email holding the token or any answer, whatever `ADMINS` is set to (TASK-008 AC5), and the evidence also records that no settings module sets `ADMINS`. VER-201 and SPIKE-005 carry both cases (TASK-008 AC5, TASK-010 AC2).
- SPIKE-002's known limits and further forms read at Base-sha (TASK-004): delivery v003 carries (1) a Swahili remainder under laki, elfu or milioni ("laki moja na tano" = 105000), (2) ordinals above "tenth", (3) a decimal figure under a scale word ("elfu 1.5" = 1500). A read-only reading of apps/numreader/reader.py at Base-sha shows two more forms the frozen set does not contain, under the same FR-003 rule ("a number is a number however it is written"), RISK-003, RISK-012 and NFR-006, so they are closed in the same task: (4) English number words with no scale word, which the reader does not read at all ("eight feeders", "twelve weeks", "eighteen", "twenty-five", "twenty five"; the reader reads English words only together with hundred, thousand or million, and hyphenated compounds not at all), and (5) Swahili numbers below one hundred with no scale word, which it reads as separate numbers ("kumi na mbili" gives 10 and 2, not 12; "ishirini na tano" gives 20 and 5, not 25). Form (3) also covers English ("1.5 million" gives 1000000 at Base-sha). The evidence's second example for (1), "elfu moja na hamsini", is not used: the reader's code already reads it as 1050. No requirement, decision or design changes.
- The "eleventh-hour" question (T-014), settled: the reader reads an ordinal inside a hyphenated idiom as its number ("eleventh-hour" gives 11), the safe side under ADR-004 (a found number that matches nothing withholds the plan). Its effect on good texts is counted within NFR-006's 1 in 10 (TASK-007 AC3).
- From the sign-in fix's review notes (T-011, carried in handoff v006): sign-in stays in TASK-010's timed set with 4 plans waiting; planner code takes no lock on the send queue or sign-in code rows, and any later planner code that does keeps the existing order (send-queue row, then code row).

### Task order
Every task starts only after this packet is frozen, reviewed and authorized and `pex.sh check-drift I-002` shows no drift. TASK-004 (reader) comes first or in parallel with TASK-005 and TASK-006; TASK-007 (the check) starts only after TASK-004 is merged, because no farmer-facing check may rely on the reader before its limits are closed. TASK-008 needs plans from TASK-005 to TASK-007. TASK-009 needs the form from TASK-005. The planner may order the rest within these dependencies. TASK-010 runs last, after every other task has passed, and only when its precondition holds. SLICE-002 is finished only when TASK-010 passes (Q-101 A).

## TASK-004 - The number reader reads the forms it is known to miss, without breaking the frozen set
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
In-scope: reader changes for forms (1) to (5) and the ordinal-in-idiom reading; new reader tests; the narrowing of the one import test
Out-of-scope: the check itself, the NFR-006 set, any page, route, job or setting; any change to the frozen set, its shape test or SPIKE-002's evidence
Fixed-decisions: DEC-007 and ADR-004; design "Number reader" (own code, one function); Q-102 B (reader and its tests may change); delivery v003 "Carries" (forms (1) to (3) and "laki moja na tano" = 105000)
Delegated-choices: how the reader works; how "one" as a number is told from "one" as a pronoun, provided the tests carry both and each pronoun read as a number counts against good texts in TASK-007 AC3; new test layout; who writes the new sentences, provided they are committed before the reader change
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
| AC1 | New reader tests, committed before the reader is changed, hold made-up plan sentences with hand-written expected values: per form at least 5 sentences in each language where the form exists: (1) Swahili remainder under laki, elfu or milioni, including "laki moja na tano" = 105000; (2) ordinals above tenth ("eleventh", "twelfth", "twentieth", "twenty-first"; "hatua ya kumi na moja" = 11, "ya ishirini" = 20); (3) a decimal figure under a scale word ("elfu 1.5" = 1500, "laki 2.5" = 250000, "1.5 million" = 1500000); (4) English number words with no scale word, including teens and hyphenated and spaced compounds ("eight feeders" = 8, "twelve weeks" = 12, "eighteen" = 18, "twenty-five" = 25, "twenty five" = 25, "twenty-five thousand" = 25000), with at least 3 sentences where "one" is a number and 3 where it is a pronoun ("no one", "each one"; no number); (5) Swahili numbers below one hundred with no scale word read as one number ("kumi na mbili" = 12, "ishirini na tano" = 25, "kuku thelathini na sita" = 36); and per language at least 10 number-free sentences with words that contain a newly read number word inside them | VER-003 | the repository | the new sentences, made up | counts are minimums; the commit holding the sentences precedes every reader change (git history) | inspection of the committed sentences and history | tester (building team) |
| AC2 | Over every new sentence with numbers, in both languages, the changed reader returns exactly the expected numbers, in number and in value; over every new number-free sentence it returns none | VER-003 | test environment | AC1's sentences | 100 percent: zero missed, zero extra, zero wrong value | automated scored run | tester (building team) |
| AC3 | The existing scored tests over the frozen set f869375 (113 English and 113 Swahili sentences with numbers, 56 plus 56 number-free) pass unchanged with the changed reader, and apps/numreader/sentence_set/en.json, sw.json, tests/test_numreader_set.py and docs/evidence/SPIKE-002-evidence.md are byte-identical to Base-sha | VER-003 | test environment (CI settings) | the frozen set | zero failures; zero changed bytes in those four files | the existing CI command and git diff | tester (building team) |
| AC4 | "The eleventh-hour repair saved the roof." returns one number, 11; a Swahili sentence with an ordinal above tenth inside a phrase returns that ordinal; the reader still reads every multiplier and amount word of FR-003 ("half", "double", "a dozen", "nusu", "mara mbili") as at Base-sha | VER-003 | test environment | AC1's sentences plus these | exact | automated test | tester (building team) |
| AC5 | `git diff --name-status <Base-sha> <task head>` shows, among files existing at Base-sha, modifications only to apps/numreader/reader.py, apps/numreader/__init__.py and tests/test_numreader_score.py, and the diff of tests/test_numreader_score.py touches only test_nothing_outside_the_package_imports_the_reader; the reader and its package import only the standard library; requirements.txt is unchanged by this task; the full existing suite and build checks pass | VER-013 | test environment (CI settings) | none | zero other modified, renamed or deleted paths; zero failures among the 462 Base-sha test ids | git diff inspection and the existing CI command | tester (building team) |
| AC6 | Before the scored run, komy or a Swahili speaker he trusts reads every new Swahili sentence with its expected value (as Q-090) and records that it reads naturally and that the value is what the words plainly mean; an expected value or sentence changed after the first scored run is listed with the old and new value and the reason, and is confirmed before the re-score by komy or, for a Swahili sentence, by that reader; the reader's builder never confirms a correction | VER-003 | the repository and the task evidence | AC1's sentences and their history | every Swahili sentence read before it counts; every post-run change confirmed by a named person who is not the builder, otherwise the original value is scored; a disagreement with "laki moja na tano" = 105000 is S1 | inspection of the reading record and the set's history | product-owner (komy), with the tester |

## TASK-005 - A farmer with no account opens the planner, sees only the allowed fields and the notice, and gets a plain message when his inputs do not fit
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
Fixed-decisions: FR-001's field list and choices; FR-011's notice content and the Q-066 sentence; ADR-008 (arrangement record in the platform database with two values; sentence chosen by it); ADR-005 (no cookie for visitors; CSRF exempt only on the public planner POST addresses; form token claimed once); Q-071 (Swahili first)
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
| AC4 | A client with no session, and each visitor state of tests/test_content_reader_cookies.py (half-finished sign-in, expired or revoked sessions, ended party, unknown session cookie, signed-in parties), gets on GET of both form pages and on the submit POST the same Set-Cookie result that GET /learn/sw/ gives for that state at Base-sha (zero Set-Cookie headers for every visitor who is not signed in); planner pages load no outside resource and carry the same-origin referrer policy | VER-001 | test copy | the visitor states built with the existing factories, unchanged | exact equality with the Learn root's result per state | automated test | tester (building team) |
| AC5 | Each form page's first load, the page and every resource it loads, is at most 100 KB, in both languages | VER-010 | test copy | none | at most 100 KB each | page-weight measurement | tester (building team) |
| AC6 | Two submits carrying the same form token, sent one after the other and sent at the same moment, produce exactly one plan row and exactly one stand-in request; the second shows the plan, or the busy message while the first runs | VER-007 | test copy with a slowed stand-in | made-up valid inputs | exactly one plan and one request per token | automated test, sequential and simultaneous | tester (building team) |

## TASK-006 - The preliminary plan carries only rule numbers, the warning and both notes, and follows every extra answer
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

## TASK-007 - Claude's words are checked before a farmer sees them, through one client that sends only allowed fields and never leaves a test copy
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
| AC3 | The NFR-006 starting set, committed before the check's first scored run and run by the build, holds per language at least 20 bad and 20 good texts, of which at least 5 bad and 5 good carry their numbers in words or mixed forms; every AC1 category appears among the bad texts at least once per language; for each of TASK-004's forms (1) to (5), in each language where it exists, one bad text carries a wrong number written that way and one good text a right number written that way; across the good texts every choice of the four extra inputs appears at least once; the English good texts include one with "eleventh-hour"; the build fails when the result misses the tolerance | VER-023 | test environment (CI settings) | the set, made up | 100 percent of bad texts withheld and at most 10 percent of good texts withheld, per language; the report lists each withheld good text (the "eleventh-hour" text included) | automated run reporting shares per language | tester (building team); review by risk-owner |
| AC4 | Every request the stand-in records over AC1 to AC3 and TASK-006's fixtures holds only the twelve allowed inputs, the language and the rule outputs, with no token, address, account, session, user identifier or metadata; the configured AI service is Anthropic's Messages API only, with library retries off and no Files, Batch or Safeguards feature and no Covered Model | VER-007 | test copy with the stand-in | the fixture sets | zero disallowed fields; exactly one configured service | automated test over recorded requests; inspection of the client configuration | tester (building team); inspection by data-owner |
| AC5 | No settings module in the repository holds or defaults an Anthropic or other AI key; under the test settings and every test-copy settings module (local, staging, hosted staging) the client uses the stand-in and no key is configured; an automated test that blocks and records every outbound connection submits plans through the full flow and records none; requirements.txt differs from Base-sha by exactly the one pinned line | VER-205 | test environment and each local test copy | none | zero keys; zero outbound connections; one added line | automated test; inspection of settings by name only | data-owner (komy), with the tester |
| AC6 | On a local copy started from the unchanged compose web command with the thread values in its environment (2 workers), with the stand-in delayed 60 seconds: 4 planner submits hold; a fifth, on either worker, gets the busy message within 2 seconds and counts as turned away by concurrency; a stand-in that never answers ends in the busy message no later than 95 seconds after the submit, counted as not made, with no retry | VER-202 | local copy, PostgreSQL 16, no outbound connection | made-up inputs | exactly 4 running; fifth turned away within 2 seconds; budget end within 95 seconds | timed automated run with the slowed stand-in | tester (building team) |
| AC7 | With the stand-in delayed by a recorded made-up distribution between 10 and 55 seconds, at least 40 plans are timed from submit to page; each time is recorded in the plan-time histogram with no plan id, and the 95th percentile is reported against NFR-002's 60 seconds | VER-011 | test copy | made-up inputs | every plan timed and recorded; a 95th percentile above 60 seconds is reported to the lead, not a stop (NFR-002 is a should; Q-025 open) | timed automated run | tester (building team) |

## TASK-008 - The farmer comes back by private link; only his own visits move the clock; plans are gone 30 days after the last visit; no link or answer reaches a log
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
| AC5 | On a local copy with the switch on, a scripted run submits plans, opens, presses, mistypes, uses the unmatched paths of AC1, lets plans expire, and forces an unhandled error on a planner POST with ADMINS set to a made-up address and the local-memory email backend; the captured Django, gunicorn (and Caddy, where the local copy runs it) output and every captured email are searched for the made-up tokens and answers; the run is repeated with the switch off after made-up plans exist, where every planner address answers the same 200 not-available page; the evidence also records that no settings module under config/settings/ sets ADMINS | VER-201 | local copy started from the unchanged compose web command, PostgreSQL 16 | made-up plans, tokens and answers | zero matches in every log line and email | automated run and search | tester (building team); inspection by data-owner |
| AC6 | The link page and the plan page each load at most 100 KB at first load, in both languages | VER-010 | test copy | made-up plans | at most 100 KB each | page-weight measurement | tester (building team) |
| AC7 | Planner requests in AC1 to AC5 add no row to the platform's event log or access log, and no planner warning or log line holds an input, token or internet address | VER-201 | test copy | made-up plans | zero rows; zero such lines | automated test reading the logs and tables | tester (building team) |

## TASK-009 - The link and tab appear only with the switch on, fit beside I-001's, komy sees counts only, and the platform stays as it was
Owning-gate: 6
Links: SLICE-002, FR-001, FR-012, FR-013, BR-005, BR-009, NFR-002, CON-001, CON-002, CON-006, RISK-203, RISK-207, ADR-001, ADR-006, ADR-014, ADR-015
Verification: VER-001, VER-204, VER-022, VER-013, VER-202
Problem: farmers and signed-in roles need a way in, beside I-001's "Learn", without breaking any existing page or test; production must stay closed; komy needs counts without ever seeing a plan; and the thread values must come back with the planner without harming the platform.
Actor: farmers on the front page; signed-in helpers, suppliers, pickup agrovets and komy; komy reading counts
Outcome: with the switch on, the front page shows "Farm planner" after I-001's entries and every role's menu shows its planner tab after "Learn"; both fit at the checked widths; with the switch off nothing of the planner shows and every planner address answers the not-available page; komy's planner page shows daily and monthly counts and no plan; plans made in signed-in sessions hold no identity; every existing test passes; the web process runs with threads from its environment
Business-value: the planner is reachable without changing the platform (OUTCOME-001, CON-001)
Risk-class: standard
Risk-class-rationale: edits shared existing pages under ADR-015's rule; production stays closed by default
Smallest-viable-slice: the link and tab lines, the switch, komy's counts page, the counters, and the thread values in the environment
Why-not-smaller: without the switch production would open the planner (BR-009); without the width checks a narrow phone could lose a link
Blast-radius: every visitor of the front page and every signed-in role's menu on copies with the switch on; production unchanged while the switch is off
In-scope: the "Farm planner" link in the section bar with its own display rule (shown below 860 pixels too), opening /planner/sw/; one tab per role's menu (komy's opening komy's planner page at /komy/planner/, the others /planner/sw/); the production switch off by default; komy's planner page behind the existing back-office sign-in, second factor and komy check, showing daily and monthly counts (requested, withheld, not made, turned away by concurrency, invalid inputs); counters in the platform database; the thread and timeout values through the web process's environment on local copies
Out-of-scope: any edit to I-001's lines, templates/web/_styles.html or any other existing page; komy's actions (later slices); alerts; production deployment
Fixed-decisions: ADR-015 (own lines only, own display rule, ordering rule, width check, stop on failure); ADR-014 (switch off by default; with it off, no link, tab, form or plan, every planner address the same 200 page, jobs and filter running, komy's page available); ADR-001 and FR-013 (no identity read or stored); ADR-006 and SPIKE-004's route (2 workers, 8 threads, 120 seconds through the environment; compose file and deploy-files test unchanged); Q-071; Q-103 (A) as proposed
Delegated-choices: how the link, rule and tab lines are written (selectors, icons; labels from the wording list); how the switch is read; counter layout; back-office labels
Constraints: CON-001 (only ADR-015's files, own lines; existing tests unchanged except Prohibited-paths (2)); CON-002 and CON-006 (the existing no-fee and money-path build checks pass on planner code); RISK-207
Permissions-and-dependencies: none
Migration: additive platform-database migration for the counters
Rollout: test copies with the switch on; production receives the release with it off
Rollback: redeploy the previous image; turning the switch off hides the planner at once; removing I-002's lines leaves I-001's as approved; remove the thread values from the environment
Observability: the counts on komy's planner page
Documentation: evidence: screenshots per width, the diff of the two templates showing added lines only, the switch-off checks, komy's page, the suite runs, the process inspection
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | With the switch on: the front page's section bar lists the four existing entries and "Learn" exactly as tests/test_content_learn_links.py fixes them, in order, then "Farm planner" opening /planner/sw/; every role's menu (komy after the second factor, helper, supplier, pickup agrovet), in both placements, lists its existing entries and "Learn" exactly as that file fixes them, then the planner tab (komy's opening /komy/planner/, the others /planner/sw/); following each with no session or as that role reaches its page with status 200; only "Learn" carries the class `lp-learn`; `git diff <Base-sha>` of templates/web/landing.html and templates/web/_nav.html shows added lines only | VER-001 | test copy | the existing factories, unchanged | exact lists; zero removed or changed lines in the two templates | automated test and git diff | tester (building team) |
| AC2 | Width check with the switch on, in a real browser: on the front page at 360, 600, 800 and 1280 CSS pixels, "Learn", "Farm planner" and "Sign in" are on screen without sideways scrolling and the four existing section links show or hide as at Base-sha; on each role's signed-in page at 360, 600, 800, 1151, 1152 and 1280 CSS pixels, every menu entry, the planner tab included, is on screen without sideways scrolling in the placement shown at that width (bottom bar below 1152, tabs from 1152); the front page at 320 pixels is recorded for the lead | VER-001 | local copy, a current mobile and desktop browser engine | made-up roles | all items visible at each checked width; any failure is S4 | screenshots and a scripted horizontal-overflow check per width | tester (building team) |
| AC3 | With the switch off (its default, and the value under production settings): the front page and every menu show no planner link or tab; every planner address, GET or POST, in both languages, including a plan link of an existing made-up plan, answers the same 200 not-available page, reads nothing from the request, counts nothing and makes no stand-in request; komy's planner page stays available to komy; the hourly job still runs | VER-204 | test environment with production settings and with test settings | made-up plans | identical page for every address; zero counts and requests | automated test | tester (building team) |
| AC4 | Plans made from signed-in made-up sessions of each role hold no account, party, phone, role or session id; as made-up komy, no back-office or admin page lists, searches or opens a plan, its answers, text or link; komy's planner page shows daily and monthly counts equal to the known numbers of a made-up run (requested, withheld, not made, turned away by concurrency, invalid inputs) and nothing else about any plan | VER-022 | test copy with the stand-in | made-up sessions and a scripted run with known outcomes | zero identity fields; zero plan views; counts exact | automated test | tester (building team) |
| AC5 | The full existing suite and build checks run with the existing CI command at Base-sha (run 1) and at the slice's final head (run 2): every one of the 462 Base-sha test ids that passes in run 1 passes in run 2, none missing, skipped or deselected; `git diff --name-status <Base-sha> <final head>` shows, among files existing at Base-sha, modifications only to the files Prohibited-paths allows, and in tests/ only the one allowed test | VER-013 | test environment (CI settings, PostgreSQL 16) | the existing synthetic CI data, unchanged | zero failures among Base-sha test ids; zero other modified paths; no re-run | the existing CI command twice and git diff | tester (building team) |
| AC6 | A local copy started from the unchanged compose web command with the thread and timeout values only in its environment reports the threaded worker type, 2 workers, 8 threads and a 120-second timeout (or the values chosen within ADR-006, reported as such); the full existing suite passes with the values present; a threaded run of at least 2,000 requests from at least 16 clients over at least 2 minutes, mixing planner submits on the slowed stand-in with GET /, sign-in steps, Learn pages and group-buying pages, shows no server error, traceback, worker timeout or restart, and each non-planner request returns the status it returns one at a time | VER-202 | local copy, PostgreSQL 16, no outbound connection | made-up helpers, numbers, orders and inputs | exact values; zero failures; zero such log lines; zero status differences (otherwise S10) | inspection of the running process; automated runs | tester (building team) |

## TASK-010 - On the internet test server: no link or answer in any log, and the site stays quick while real planner pages wait
Owning-gate: 6
Links: SLICE-002, FR-006, NFR-002, BR-005, CON-001, CON-004, RISK-010, RISK-201, RISK-203, RISK-208, ADR-005, ADR-006
Verification: VER-201, VER-202, VER-205, VER-014
Problem: the log promise and the responsiveness of the site behind the real front door can only be shown on the hosted test copy, which may carry SLICE-002's code only together with I-001's log deletion (I-001 Q-080 a; Q-101 A).
Actor: komy, carrying out the server steps guided by an AI building session (Q-086 A); made-up helpers and farmers on the hosted test copy
Outcome: SPIKE-005's inventory lists every place the hosted copy keeps logs, none holds a made-up token or answer after the scripted run; with 4 real planner requests waiting 60 seconds on the stand-in, sign-in and group-buying pages answer within 2 seconds and a fifth plan gets the busy message; the copy holds made-up data only and no AI key; the planner switch is off again at the end
Business-value: the 31-day and no-link-in-logs promises and the site's responsiveness hold on a real server (OUTCOME-001, RISK-201, RISK-203)
Risk-class: sensitive
Risk-class-rationale: an internet-reachable copy with the planner briefly public; made-up data only
Smallest-viable-slice: one deployment of main to the hosted copy, one scripted log run with the inventory, one measurement attempt under the attempt rule, the inspections, switch off
Why-not-smaller: the log inventory is SPIKE-005's only proof of what Caddy and gunicorn keep; the timing is VER-202's hosted part
Blast-radius: the hosted test copy only; the planner public on it only during the sitting
In-scope: deploying main (with I-001's SLICE-002) to the hosted copy by komy; the planner database there created by the planner command as the schema owner; new app.env entries only: the thread and timeout values (which stay), the planner switch (on for the sitting, off at the end), the stand-in delay, and if used a test-copy-only way to force an unhandled error on a planner POST that cannot be on under production settings; the scripted run and log inventory; the timed measurement; the inspections
Out-of-scope: VER-203's hosted part (SLICE-005); any change to Caddy, compose, setup.sh, update.sh or existing app.env entries; real Claude
Fixed-decisions: Q-101 A; Q-086 A; VER-202 (4 waiting on a stand-in delayed 60 seconds; 2 seconds; fifth busy); ADR-005; ADR-006; ADR-014 (test copies run with the switch on: here only for the sitting, from CON-004, see "Approvals and residual-risk acceptance")
Delegated-choices: the timing tool and client (one client outside the server for every run); the pages timed (at least GET /signin/, the sign-in phone step, the order list and one order's page as a made-up helper); how komy is guided; how the error is forced
Constraints: precondition: TASK-004 to TASK-009 have passed and are merged; I-001's SLICE-002 log deletion is merged to main and running on the hosted copy; the resulting drift of main has been assessed and this packet refreshed and re-authorized (S7); only then does this task start. Timing as in SLICE-001 TASK-002 (handoff v006): client-side time from sending to the last byte, timed requests one at a time; a hold starts when 4 planner submits are sent; its window opens when the fifth has had the busy message and closes 50 seconds after the first of the 4 was sent or when any of them ends; only requests inside a window count. Attempt rule: an attempt is a no-load baseline followed by a loaded run; invalid if any baseline time exceeds 2.0 seconds, a baseline status is abnormal, an existing sign-in limit is reached or the 4 holds could not be set up; it passes if every counted request returns its baseline status within 2.0 seconds; a status difference, a log line of AC4 or a fifth not turned away fails at once; a failure only by time gets two more valid attempts, both of which must pass; up to five attempts in all, otherwise S8; the 2.0-second limit is never relaxed. CON-004; CON-002 (sign-in codes only to the test-phones page); secrets redacted
Permissions-and-dependencies: none (komy holds access to the hosted copy; Q-086 A)
Migration: the planner command creates the planner database on the hosted copy; platform migrations run by the existing step
Rollout: the hosted copy runs main with the planner; the switch on only for the sitting
Rollback: turn the switch off; if needed, put the copy back on the commit it ran before (recorded) by the existing route; existing app.env entries never change
Observability: the web and worker logs for the sitting, redacted
Documentation: evidence: the copy's commit before and after; app.env entry names before and after (values never shown); the inventory table (place, what it keeps, keeping period); search terms as hash prefixes and results; every attempt and time; log findings; inspections; the switch state at the end
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Before the sitting's runs and after them, the hosted copy's settings files hold no Anthropic or other AI key, the planner client is set to the stand-in, and app.env holds every entry it held before the sitting with no existing entry changed, plus only the new entries this task names | VER-205 | hosted test copy | the entry names recorded before | zero keys; zero changed existing entries | inspection by name only, guided | data-owner (komy), with the tester |
| AC2 | SPIKE-005: the inventory lists every place the hosted copy keeps logs (host journal per container, Caddy, gunicorn, Django, any log file or table) with what each keeps and for how long; after a scripted run with the switch on (submit, link GET, "Open my plan", "Open for help", expired, mistyped and unmatched paths, a forced unhandled error on a planner POST) and a run with the switch off, every place is searched for the made-up tokens and answers; visitor addresses are kept nowhere longer than 7 days | VER-201 | hosted test copy behind the unchanged Caddy file | made-up plans, tokens and answers | zero matches in every place; every place listed with its period; no period over 7 days for visitor addresses | log inventory and search, komy guided | tester (building team); inspection by data-owner |
| AC3 | Timed run under the attempt rule: in each attempt, a baseline of at least 10 timed requests per timed page with nothing waiting, then holds of 4 real planner submits on the stand-in delayed 60 seconds; inside the hold windows at least 10 counted requests per page each return the baseline status within 2.0 seconds; in every hold a fifth planner submit gets the busy message within 2.0 seconds, and each of the 4 held submits ends between 58 and 65 seconds after it was sent with its plan shown | VER-202 | hosted test copy behind the unchanged Caddy file, thread values on | made-up helper, numbers, group and order; made-up planner inputs | outcome by the attempt rule only; 2.0 seconds never relaxed | timed HTTP requests from one client outside the server | tester (building team) |
| AC4 | From the first attempt to the end of the last hold, the web process logs no server error, traceback, worker timeout or restart, the worker's job loop keeps running, and the planner's hourly job completes a run | VER-202 | hosted test copy | none | zero such lines; job run recorded | log reading, redacted | tester (building team) |
| AC5 | The running web process reports the threaded worker type, 2 workers, 8 threads and a 120-second timeout (or TASK-009 AC6's reported values), started from the unchanged compose web command | VER-202 | hosted test copy | none | exact | inspection of the running process, redacted | tester (building team) |
| AC6 | At the end of the sitting: every plan on the copy is one the tester made (count and creation times against the scripted runs), any other is deleted and reported under S6; the copy holds made-up data only; the planner switch is off and every planner address answers the not-available page | VER-014 | hosted test copy | the tester's run records | zero plans not made by the tester, or S6; switch off confirmed | inspection on the copy and HTTP check, guided | data-owner (komy), with the tester |
