# Review - readiness pass 016

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 016
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v017
Candidate-hash: sha256:4e3d1e4a2c7861ac112bd670e2df5fe241fc3e7d431cf5262377efb9b3a2a0da
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v017/ (MANIFEST.md, artifacts/07-execution-handoff.md read in full, artifacts/decisions/DEC-005.md read in full). Other inputs: the charter .discovery/_toolkit/roles/independent-challenger.md, CLAUDE.md, .discovery/pex.config, .discovery/I-001/MANIFEST.md (Status, Repository, Baselines, Approvals, Questions Q-051, Q-054, Q-073, Q-080 and Q-085 to Q-093, Decisions, Risks, Invalidations, Execution handoff receipts), reviews/readiness-015.md (whose closure table carries passes 001 to 014). To check what the packet carries from its parent, I made one read-only read of the approved design v008 ADR-005 (baselines/design/v008/artifacts/adr/ADR-005.md). The aggregate hash in MANIFEST.md (handoff/v017, state candidate) equals the one reviewed. I had no shell: I did not recompute the hash, run git or `pex.sh check-drift`, and I did not open the execution repository, so I did not read `tests/test_server_deploy_files.py` or the host's files. The dispatch held no drafts, author reasoning or discussion summary.
Verdict: NOT READY
Residual-risks: RISK-013, RISK-102

## Findings

### F-027 - [high] TASK-012 AC3 cannot pass on the hosted copy with what TASK-011 builds
- Where: baselines/handoff/v017/artifacts/07-execution-handoff.md, TASK-012 AC3; TASK-011 In-scope, Outcome and AC2 ("daily rotation keeping 5 for /var/log text files that can receive kernel or firewall lines"); "Accepted non-blocking uncertainties", the Q-092 entry.
- Problem: TASK-012 AC3 asks that, after the first timer run, no store we control, including "/var/log text files including rotated ones", holds an entry older than 6 days. The tolerance is 0 entries. TASK-011 only (a) vacuums the journal, which does remove old journal entries at once, and (b) changes text log rotation to daily, keeping 5. It does not do two things the criterion needs.
  1. Changing the rotation does not delete what is already rotated. Files an Ubuntu host rotated weekly before the change (for example syslog.2.gz to syslog.4.gz, kern.log and ufw.log) still hold lines weeks old on the day of the sitting. They age out only after five more daily rotations. Text log rotation also runs on the host's own schedule, not on "the timer".
  2. AC3 covers all /var/log text files. TASK-011 rotates only those that can receive kernel or firewall lines. Files such as auth.log (sign-in attempts with the senders' addresses), cloud-init.log, dpkg.log and the apt logs are outside that rotation, and on a copy set up some time ago they hold entries far older than 6 days.
  The packet sets no one-time removal step for the existing-copy route, gives no rule for which /var/log files are in AC3's scope, and has no stop condition for this case. S4 covers stores "that ADR-005's settings do not reach", which a package log with no addresses arguably is not.
- Why it matters: Q-092's acceptance rests on this. The packet tells the data-owner that AC3 "removes the logs kept during the gap". As written, AC3 fails at the sitting on a standard host, and the tester and the guiding session must then invent one of three answers: delete files by hand, narrow the criterion, or stop. Each is a data-handling choice that belongs to the data-owner or the architect, not to execution. TASK-012 AC3 is also what tells I-002's lead the precondition is met.
- Requested change: define AC3's store list as the stores that can hold a reader's or sender's address (name them, or give the rule), and state what happens to other /var/log files. Add to TASK-011's existing-copy route a one-time, idempotent removal of rotated and archived content older than the limit in those stores, with a build criterion, and say whether it also applies on a new copy. If removing them is outside ADR-005, say so and route the question to Gate 4 before approval rather than leaving it to the sitting.

### F-028 - [medium] TASK-013 AC2 needs a daily history that nothing in TASK-011 is required to keep
- Where: TASK-013 AC2 ("for each day from day 0 to the inspection, the status file history or the job's run rows show a completed timer run and an oldest journal entry of 6 days or less"); S3 ("the oldest journal entry is older than 6 days on any day of the 8, or the timer misses a daily run"); TASK-011 Observability, Migration ("if the job keeps no state, no database migration") and AC4.
- Problem: there are three possible sources for the day-by-day evidence, and none is guaranteed. The status file holds only the latest run. The journal entries of the timer's own runs for days 0 to 2 have been vacuumed by day 8, as designed. The job's run row is named under Observability, but no criterion requires it to keep the oldest-entry age and the timer's run time. The Migration line lets the job keep no state at all. If TASK-011 is built the minimal way, then on day 8 the tester cannot show "one run per day; 6 days or less every day". S3 also cannot be judged for the early days.
- Why it matters: SPIKE-003's yes or no answer, and so the slice's done state, depend on this criterion. The tester would have to invent the evidence source, or the planner would have to add state and a migration that no criterion asked for.
- Requested change: either add a TASK-011 criterion that each daily job run durably records the oldest-entry age and the timer run time it read, kept for at least the 8-day window plus margin, and is shown in a way komy can read; or replace the history in TASK-013 AC2 with readings taken and recorded each day of the window, naming who takes them and how.

### F-029 - [medium] TASK-011 AC5's "four files" is unnamed and clashes with the allowed changes
- Where: TASK-011 AC5 (criterion "all three unchanged from Base-sha ... and that I-002's planner filter is unchanged"; tolerance "zero changed bytes in the four files"); Prohibited-paths (3) and (6); TASK-011 AC1.
- Problem: the criterion names three settings (the Caddyfile, gunicorn's command line and Django's `LOGGING`) plus the planner filter. The tolerance asks for zero changed bytes in "the four files" without naming them. Two of these settings live in files this packet allows to change. Gunicorn's command line is in compose.yaml, which AC1 requires to change, and possibly also in the Dockerfile. `LOGGING` is in config/settings/base.py, where Prohibited-paths (6) allows its comment to be corrected. Read literally, AC5 fails whenever the allowed comment correction is made. If the files are taken to be compose.yaml or base.py, it fails on every possible build.
- Why it matters: the tester must guess which files are meant and whether "zero changed bytes" or "the value unchanged" is the test. This is the kind of criterion that ends in an argument at merge time.
- Requested change: name each file and the exact comparison. For example: the Caddyfile, the Dockerfile and apps/planner/logs.py byte-identical; the web `command:` line identical (as AC1 already says); the `LOGGING` value identical, with only its comment allowed to change.

### F-030 - [medium] TASK-011 may be stopped by S1 by design, and the packet does not say whether the slicer ruled that out
- Where: Change control S1 ("`tests/test_server_deploy_files.py`, which pins the exact shape of the web and worker service blocks"); TASK-011 In-scope ("journald log driver for every service in compose.yaml"; "the status file mounted read-only into the worker only"); TASK-011 AC1 ("the web and worker blocks still match `tests/test_server_deploy_files.py`") and AC3.
- Problem: the packet says the existing test pins the exact shape of the web and worker blocks. TASK-011 must add a logging setting to both blocks and a mount to the worker block, and ADR-005 makes that mount mandatory. If "exact shape" means the test compares the blocks' keys or values in full, TASK-011 cannot pass without editing a prohibited test. That is S1 on the first build, and the owner then has to decide under CON-001. The packet does not record what the test actually checks, or whether the additions pass it. AC1 also fixes the driver in compose.yaml. ADR-005 only says every container uses the journald driver, so the packet narrows a delegated mechanism (a host-wide Docker default would avoid touching the web block) without saying why.
- Why it matters: a stop that can be foreseen should be decided before handoff, not found by the builder. If the test does pin the blocks exactly, the owner's CON-001 decision is needed now. If it does not, the packet should say so, so the planner does not plan around a stop that will not come.
- Requested change: record what `tests/test_server_deploy_files.py` asserts about the web and worker blocks (read-only, at Base-sha), and state that adding a `logging:` entry and one read-only mount keeps it passing. If it does not, bring the CON-001 question to komy before approval. Either keep the compose-level driver with a reason, or leave the place where the journald driver is set as a delegated choice.

### F-031 - [medium] The receipt for RISK-102's current acceptance does not show the acceptance words
- Where: "Approvals and residual-risk acceptance" (RISK-102 "was accepted with design v008, knowing that DEC-005 Option A's premise no longer holds"); MANIFEST.md Risks row RISK-102 and Approvals row design/v008; design v008 ADR-005 Consequences ("the residual part of RISK-102 must be accepted knowing this").
- Problem: this is the same gap as F-025, now for one of this packet's two residual risks. In the RISK-102 row (risk digest sha256:4e5b40e8...), the Wording reads "... Accept RISK-101, RISK-102, ...". The Receipt, which points to komy's own turn, reads only "I approve design v008 sha256:e8fba842". RISK-102's explicit acceptances at design v003 and v005 came before ADR-005's new consequence, which asks the data-owner to accept the risk knowing that the promise now rests on the timer. F-025 was fixed for RISK-110 and RISK-111 by having the handoff v015 approval turn say the words. Nothing in the record does the same for RISK-102.
- Why it matters: the packet's residual-risk basis, and any READY WITH ACCEPTED RISKS verdict on it, needs RISK-102 accepted in komy's own words. This is the risk that SLICE-002 exists to treat.
- Requested change: the lead checks komy's design v008 turn. If it did not say "Accept RISK-102", komy accepts RISK-102 in plain words at or before the handoff approval: the 7-day promise now depends on the daily deletion timer and its alert. The receipt must show those words. RISK-013's receipt is fine as recorded.

### F-032 - [low] TASK-012 AC2 expects /test-phones/ to answer 200, but that page has a password
- Where: TASK-012 AC2 ("/signin/, /test-phones/, /learn/sw/ and /learn/en/ answering 200"); S9 ("a step would show a secret"); MANIFEST.md Q-038 (only the test-phones page has a password on the copy).
- Problem: a check without the password gets a refusal or a redirect, not 200. A check run in the console with the password would put a secret on the command line or on screen, which S9 forbids. The packet does not say how the 200 is reached.
- Why it matters: the guiding session must choose between failing AC2, weakening it, or handling a secret. This is small, but it falls in the one sitting that has a deadline (Q-092).
- Requested change: say what counts as passing for /test-phones/. Either komy opens it in his browser and enters the password himself, or the expected answer without credentials is the password prompt.

### F-033 - [low] Redeployments during the 8-day window are neither detected nor checked
- Where: "Task order and timing" ("Any redeployment in the window must keep the log settings and is recorded with its commit. If the settings are changed or removed, or the copy is rebuilt, the 8 days start again"); Q-093; TASK-013 AC1 to AC3.
- Problem: if TASK-012 AC1 finds that the copy updates itself from main, every merge to main during the window redeploys it without anyone recording it. That includes I-002's merges, which can change compose.yaml. No TASK-013 criterion asks for the window's deployments to be listed, or for the log settings to be confirmed unchanged on day 8. So the "restart the 8 days" rule has no check.
- Why it matters: a SPIKE-003 "yes" could rest on a window that should have restarted.
- Requested change: add to TASK-013 a check that lists the commits deployed in the window, with the one-command check confirming the settings at inspection. Or state that a self-updating copy must have self-updating paused for the window, and who does it.

## Residual risks named (explanation of the Residual-risks line)
- RISK-013 and RISK-102 are the packet's residual risks. Acceptance owner: komy, risk-owner. See F-031 for RISK-102's receipt. This review accepts no risk.

## Observations (not findings)
- Base: Repository, Target-branch (main) and Base-sha 5c2df1c33439b992c7eb8421dfcf0308b7bd21fc are present, and MANIFEST.md "Base-sha" now equals the packet value. The Clean-tree-policy still says the manifest "still reads 0fcc222 when this draft was written". That text is now stale but harmless.
- Shape: there are 3 tasks with 7, 6 and 3 criteria. Each has Links, Verification, environment, fixtures, tolerance, method and evidence owner. Blocking questions: none. Q-093 is open and non-blocking, and TASK-012 AC1 answers it before any change. Q-051 is not relied on. There are no estimates, and file scope is limited to an allowed boundary.
- ADR-005 is carried faithfully into TASK-011's Fixed-decisions and S2, including the rotate-before-vacuum order, the 6-day and 2-day alert thresholds, firewall logging off, and the snapshot limit (TASK-012 AC6). The packet records DEC-005 as unchanged in direction and repeats ADR-005's statement that Option A's premise no longer holds. That is a Gate 4 matter already approved; it is relevant here only through F-031.
- TASK-012 AC3 also counts "any remaining container log file". Exited one-off containers left from earlier runs (for example of the migrate step) would keep their old json-file logs after the four services are recreated. Fixing F-027's store list should cover them.
- TASK-011 AC4's thresholds (over 6 days 0 seconds; file missing; run time over 2 days) match ADR-005 exactly.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. |
| F-002 | 001 | fixed | Closed in pass 002. |
| F-003 | 001 | fixed | Closed in pass 002. |
| F-004 | 001 | fixed | Closed in pass 002. |
| F-005 | 001 | fixed | Closed in pass 002. |
| F-006 | 001 | fixed | Closed in pass 002. |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. |
| F-009 | 001 | fixed | Closed in pass 002. |
| F-010 | 002 | withdrawn | Withdrawn in pass 003, re-raised as F-012. |
| F-011 | 003 | fixed | Closed in pass 004. |
| F-012 | 003 | withdrawn | Withdrawn in pass 004, re-raised as F-013. |
| F-013 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-015. |
| F-014 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-016. |
| F-015 | 005 | fixed | Closed in pass 006. |
| F-016 | 005 | withdrawn | Withdrawn in pass 006, re-raised as F-018. |
| F-017 | 005 | fixed | Closed in pass 006. |
| F-018 | 006 | withdrawn | Withdrawn in pass 007. |
| F-019 | 008 | fixed | Closed in pass 009. |
| F-020 | 009 | fixed | Closed in pass 010. |
| F-021 | 009 | fixed | Closed in pass 010. |
| F-022 | 010 | fixed | Closed in pass 011. |
| F-023 | 011 | fixed | Closed in pass 012. |
| F-024 | 014 | fixed | Closed in pass 015. |
| F-025 | 015 | fixed | MANIFEST.md Approvals row handoff/v015 and Risks rows RISK-110 and RISK-111 now carry a receipt in komy's own words: "Accept RISK-110 and RISK-111 with the 51, 30, 0 and 0 pixel limits". The same gap for RISK-102 is raised separately as F-031. |
| F-026 | 015 | withdrawn | The SLICE-001 packet it concerned was invalidated on 2026-12-08. SLICE-001 is recorded done in delivery v005, TASK-010 is merged, and this packet has no TASK-010. Nothing is left to change. |
