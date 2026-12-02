# Review - readiness pass 003

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 003
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v003
Candidate-hash: sha256:3ff52c7c39f1ef8c021737e4cf930140669455a11adf01c280e94d335d474766
Inputs: .discovery/I-002/baselines/handoff/v003/ (artifacts/07-execution-handoff.md, artifacts/decisions/DEC-007.md, artifacts/decisions/DEC-012.md, MANIFEST.md); .discovery/I-002/MANIFEST.md (only to check Q-089 to Q-093 with their receipts, the risk acceptances, and the frozen hash in Latest-handoff, the bundle table and the 2026-12-02T12:23:18Z transition row); charter .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/discovery-flow.md (Gate 6, "After handoff" drift rule); template .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; earlier passes reviews/readiness-001.md and readiness-002.md; platform repository /home/user/nakuru-poultry-platform read-only (.git/HEAD, refs/heads/main and refs/remotes/origin/main all at caa931d839459d1e98657627053669b0752766c0; apps/core/codes.py, apps/core/models.py OneTimeCode, apps/parties/auth.py, apps/sms/outbox.py). The aggregate hash could not be recomputed here (no shell); it matches the dispatch and MANIFEST.md. The dispatch's one-line summary of komy's Q-093 answer was checked against the MANIFEST.md row and not otherwise relied on. No drafts or author reasoning were used.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-003, RISK-012, RISK-203, RISK-208

Checks that hold: header, repository, target branch and Base-sha (caa931d8) are present and the clone still reads caa931d8 on HEAD, local main and origin/main; blocking questions are none, and Q-093 (blocking) is answered A by komy as architect with receipt user-turn:2026-12-02/Q-093 A, push; every task has 5 to 7 criteria, each with exact inputs, observable output, environment, fixtures, tolerance, method and evidence owner, and each traces to SLICE-001, its requirements and VER ids; no source file or estimate is prescribed; the sensitive fail-closed limit is stated; linked residual risks RISK-003, RISK-012, RISK-203 and RISK-208 are accepted by komy as risk-owner in MANIFEST.md "Risks"; the waiting-address exposure is decided by Q-091 B; the existing sign-in defect is named with komy as owner. All ten earlier findings are closed as fixed.

What this verdict means here: the packet says itself (Repository and base, Task order, S10) that no task runs at caa931d8. It waits for the separate sign-in fix (Q-093 A); main then moves and the drift rule requires a refreshed packet on the new commit, a new readiness pass and a new authorization. So this verdict covers the content of v003 only. It does not cover the refreshed packet, which must be reviewed again, and the sensitive fail-closed setting still prevents authorization for handoff. The two new findings below do not block the human decision on v003, but they should be settled in the refreshed packet, and the next pass will close them by number.

## Findings

### F-011 - [medium] TASK-001 AC5 checks only that the code is gone at the end, not that the 5-try limit held
- Where: .discovery/I-002/baselines/handoff/v003/artifacts/07-execution-handoff.md, TASK-001 AC5 (criterion and tolerance); S1 ("does not end with the code deleted after 5 tries")
- Problem: AC5 sends 20 wrong codes per burst and passes when "the code row no longer exists and the right code is refused". In the code at caa931d8 (apps/core/codes.py `check()`), the row is deleted as soon as the stored count reaches 5, and a wrong code and a missing code give the same sign-in answer. With 20 wrong codes, a check that still loses some updates under threads, but less badly, will still reach 5 at some point and delete the row. More than 5 guesses would then have been checked against a live code, and AC5 would still pass. AC5 can only catch a severe lost update (for example 16 threads all reading 0), not a partial one. The criterion is named "deleted after 5 tries", but it does not observe that.
- Why it matters: AC5 is the only criterion that tests a counter under threads, and a "yes" on SPIKE-004 rests on it (TASK-002 AC6). A fix that holds with 2 unthreaded workers but leaks a little under 16 threads would pass (i), (ii) and (iii). That would record "safe under threads" for the very weakness Q-093 was raised about. The fix's own test belongs to the separate job, not to this slice, so nothing in this packet catches it.
- Requested change: In the refreshed packet, give AC5 an oracle that shows the exact count, not just that the row is gone in the end. For example, add simultaneous bursts of fewer than 5 wrong codes, after which the stored count, read through the database read-only, must equal the number sent and the right code must still work. Alternatively, show in some other observable way that no more than 5 wrong codes were checked against a live code. Keep the burst counts per configuration and the combination rule (S1 vs S10) as they are.

### F-012 - [low] AC5's threaded bursts run during AC4 with nothing keeping AC4's sign-in requests away from the burst accounts
- Where: 07-execution-handoff.md, TASK-001 AC4 (the mix includes "the sign-in phone step posted for made-up numbers"), AC5 (iii) ("during the AC4 run"), Delegated-choices (request script)
- Problem: At caa931d8 the sign-in phone step only queues a message. The worker process makes the code when it sends that message (apps/sms/outbox.py, `codes.issue`), and `issue()` deletes any existing code for that account and creates a new one with a count of 0. If AC4's script posts the phone step for an account that an AC5 burst is using, or a send for that account is still waiting when the burst starts, the worker swaps in a fresh code during the burst. The burst then ends with a code row still there, and AC5 (iii) records a thread failure, which is a SPIKE-004 "no" under S1. Bursts (i) and (ii) do not run during AC4, so they would not show the same thing.
- Why it matters: A clash between test fixtures could send I-002 back to planning for Option B and a new sponsor answer. The packet does not tell the tester to keep the accounts apart.
- Requested change: State that the accounts used in AC5 bursts get no other sign-in request (from AC4 or anything else) and have no waiting code send when their burst starts. Record this in the evidence.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Still fixed in v003: TASK-001 Constraints and Why-not-smaller say AC1 is single-threaded and not a thread-safety check, and no criterion may be called "the suite run under threads". AC4 (threaded gunicorn, at least 16 clients, at least 2,000 requests, compared with one-at-a-time and unthreaded runs) and AC5 run platform code under concurrency. |
| F-002 | 001 | fixed | Still fixed: "Waiting address on the hosted test copy" fixes route (c), allows new files only on the spike branch and new app.env entries only, leaves DJANGO_SETTINGS_MODULE unchanged, and avoids gunicorn.conf.py auto-loading. Q-092 A (no fallback; S8) is carried. Prohibited-paths, TASK-002 Out-of-scope, AC6 and AC7 agree. |
| F-003 | 001 | fixed | Still fixed: TASK-003 AC1 (2) requires at least 5 sentences per language for every kind in requirements v012 "Kinds of number in a plan", including laki/elfu/milioni and decimals and fractions. The remaining gap is filed under RISK-003 and NFR-006 (accepted by komy), not RISK-012. |
| F-004 | 001 | fixed | Still fixed: TASK-002 Constraints define client-side timing, sequential timed requests, the hold window, repeated holds and the attempt rule (invalid, pass, fail, two confirming attempts, at most five, S8), and keep the 2.0-second limit. |
| F-005 | 001 | fixed | Still fixed: the exposure is named with komy as owner, and Q-091 B (receipt user-turn:2026-12-02/Q-091 B, push, in MANIFEST.md) records his decision that no separate RISK entry is needed. There is no contradiction left. |
| F-006 | 001 | fixed | Still fixed: TASK-001 AC1 compares only test ids that exist at Base-sha and lists new tests separately. |
| F-007 | 001 | fixed | Still fixed: the busy answer is HTTP 503 with `SPIKE-004 BUSY` and a held request gets 200 with `SPIKE-004 DONE`, both checked in TASK-002 AC3. |
| F-008 | 001 | fixed | Still fixed: "End state of the hosted test copy after TASK-002" puts the copy back to its earlier commit and app.env with no thread values left on, checked by TASK-002 AC6 (entry names, fingerprint, process settings). |
| F-009 | 001 | fixed | Still fixed: TASK-003 AC7 requires a confirmation before the re-score for every post-run change, by komy or (for Swahili) the Q-090 reader, and never by the reader's builder. |
| F-010 | 002 | fixed | komy (architect) answered Q-093 A, receipt user-turn:2026-12-02/Q-093 A, push, recorded in MANIFEST.md and cited in the packet: the race is fixed first by a separate platform job with its own test, and SLICE-001 runs only after a refresh on the fixed main (precondition in "Repository and base", Task order, S7, S10). AC5 now runs 10 bursts in each of three configurations on fresh accounts, with no repeats or drops and a fixed combination rule: a failure in (i) or (ii) means S10 (not a "no"), and a failure only in (iii) means S1. AC4's "also shown without threads" case now goes to S10 and komy instead of being judged by the tester. The security weakness is named as an existing platform defect with komy as owner. A weakness that remains in the new AC5 oracle is raised separately as F-011. |
