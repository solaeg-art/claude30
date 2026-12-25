# Review - readiness pass 045

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 045
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v052
Candidate-hash: sha256:ba765232453f573a2b4118c6758d50dabbe4ea97aff543de989ab219d886a3f4
Inputs: I read all of .discovery/I-002/baselines/handoff/v052/MANIFEST.md and artifacts/07-execution-handoff.md (637 lines). I checked the decision files and SRC-066 by name and hash only. From .discovery/I-002/MANIFEST.md I read: lines 10 to 59 (Status, Repository block, Baselines); row 211 (v052 is the candidate with the dispatch's hash); rows 208 to 210 (v051 invalidated, design v037 and delivery v019 approved); approval rows 288 to 291; Q-224 (row 519); the RISK-201 acceptance (row 596); and workflow rows 1136 to 1146 (the T-084 return and the reopen). I read the charter, CLAUDE.md and .discovery/pex.config, plus docs/standing-approval-2026-12-21-to-launch.md, which the packet cites. I read reviews/readiness-044.md in full and F-132 in readiness-042. I searched handoff v051 for the big-flock check. I have no shell, so I did not recompute any hash. I did not check the execution repository, CI, `update.sh`, the Caddyfile, `CADDY_GLOBAL` or the test file's patterns. The dispatch held no drafts or author reasoning. The session's memory index lists standing approvals; I used none of them. Where the standing approval matters, I read the project's own record instead.
Verdict: NOT READY
Residual-risks: (listed for the next pass; the packet's own list is at line 206) RISK-001, RISK-018, RISK-227, RISK-221, RISK-217, RISK-228, RISK-216, RISK-020, RISK-017, RISK-218, RISK-009, RISK-201 (pass-038 wording), RISK-203, RISK-206, RISK-207, RISK-208, RISK-209, RISK-211, RISK-222, RISK-213

v052 is v051 plus the following:
- TASK-055, the three Caddyfile lines and one I-001 test value.
- A new Base-sha, 139123d.
- Stop S16.
- (v052) steps added to TASK-032 and TASK-054.

The new task is tightly scoped. The allowance (Q-224), the design approval (v037) and the RISK-201 acceptance all have receipts in MANIFEST. One medium finding blocks. The packet says the front door may log real visitors' links during sitting B's own deploy. But it also asks two hosted criteria to find 0 such lines, and nobody has accepted that exposure in advance. There are also two low findings.

This review approves nothing and accepts no risk.

## What was checked and holds
- **Candidate and parents.** The parents are requirements v041, design v037 and delivery v019, and Previous is v051 (bundle MANIFEST lines 7 to 10). MANIFEST rows 209 and 210 mark design v037 and delivery v019 approved. Row 211 marks v052 as the candidate with the dispatch's hash, and row 208 marks v051 invalidated by the T-084 return (row 1138).
- **Approvals.** komy approved design v037 as architect and data-owner (row 289), and the data-owner row explicitly accepts that "the front door no longer records failed requests for the platform" (packet line 159). komy accepted RISK-201's pass-038 residual as risk-owner (rows 290 and 596). Q-224 is answered for exactly the two changes (row 519), and the packet repeats it as K10.
- **Repository.** The packet gives the repository, target branch `main` and Base-sha 139123d (lines 98 to 101). The Repository section lists the six merges from e9ba68d to 139123d, each one a v051 task, and the changed paths stay inside v051's allowed areas (lines 111 to 124).
- **Shape.** TASK-055 has 5 criteria. Each one's VER (VER-201 or VER-013) appears in its Verification line, and it links to SLICE-012, BR-005, RISK-201 and RISK-207. Prohibited-paths (1) to (4) and S16 match: exactly three lines, at most one comment line, and one test value. AC1, AC2 and AC5 can be checked by diff. AC3 includes a positive control, where the Base-sha Caddyfile must show both markers. AC4 rehearses the update path that sitting B will use. The packet gives no estimates. The only files it names are the contractual Caddyfile and test line. Blocking questions: none. Tasks 047 to 053 are marked done with their merge SHAs, and their text is v051's.
- **Test pattern.** The packet says `^\s*log\s*(\{|$)` does not match `log default {`. That is correct as a regex: after `log\s*` the next character is `d`, which is neither `{` nor the end of the line.

## Findings

### F-137 - [medium] The deploy's own old-configuration stretch can put real visitors' links in the front door's journal, while TASK-032 AC3 and TASK-054 AC2 require 0 matches, and nobody has accepted that exposure
- Where: 07-execution-handoff.md line 160 (accepted non-blocking uncertainty), TASK-032 In-scope (line 579), Delegated-choices (line 582), AC1 (line 595), AC3 (line 597), and TASK-054 AC2 (line 633).
- Problem: Line 160 says that after the deploy the running caddy container may still use the Base-sha Caddyfile. It also says that visitors' requests made while the web process was stopped "may be in the front door's journal for up to 5 days". Its only treatment is that the sitting records the window's times and the lead tells komy afterwards. TASK-032 AC1 records those times. But TASK-032 AC3 searches "the front door's output over the sitting" for any "marker, token or answer" with a tolerance of 0 matches. TASK-054 AC2 searches the front door's container journal "over the sitting, the restarts ... included", also with 0 matches. If a visitor opened a plan link or picture during that stretch, a real token is in the very output these criteria search. The packet does not say whether that fails AC3 or AC2, is excluded from them, or is recorded separately. It also does not say whether the tester should look for real tokens by pattern or only for the guide's markers. If the tester searches only for markers, AC3 would pass even though the packet expects a real token may be there.
- Why it matters: The tester would have to choose between two readings. Under one, a known, foreseen line fails the sitting. Under the other, a real visitor's link stays in the journal while the criterion says none does. Neither row 289 (data-owner) nor RISK-201's pass-038 wording (row 290: a later Caddy release, or a different production front door) covers this window. The standing approval (docs/standing-approval-2026-12-21-to-launch.md item 3) still reserves "risk acceptances not already given" for komy. Telling komy after the fact is not an acceptance, and the packet names no acceptance owner for this residual. That is a data decision execution would otherwise make by default.
- Requested change: Before sitting B, komy as data-owner and risk-owner decides one of two things, and the packet carries the decision:
  - (a) Accept the stretch as a named residual, with a RISK id or a RISK-201 rewording, and an acceptance row. Say what happens to any such lines: left to expire in 5 days, or cleared, guided. Then say how TASK-032 AC3 and TASK-054 AC2 treat lines from the recorded stretch (outside the 0-match tolerance and reported separately, or a fail), and how the tester looks for real tokens there.
  - (b) Require a deploy order that keeps the stretch closed, so the front door reads the final head's Caddyfile before the web process is first stopped. Make TASK-032 AC1 check it, and add a stop if it cannot be done without changing a file or runbook.
  
  TASK-055 AC4's local record will show which one is practical. The choice itself belongs to komy.

### F-138 - [low] The base-CI precondition for TASK-055 is stated three ways, and a recurrence of the known flaky test at TASK-055's head has no rule
- Where: Build-test-constraints (line 105), Task order 3a (line 269), TASK-055 Constraints (line 548), AC5 (line 564).
- Problem: Line 105 lets TASK-055 start once main's run at Base-sha is "rerun or the failure explained". Line 269 and line 548 say it starts once main's run "is green". AC5 measures skips "as main's green run at Base-sha", which has no reference if the failure was only explained. The failing test (`test_planner_task027.py ...[error]`) is read as a timing flake that no task of this packet may change. Nothing says whether a single failure of the same test in TASK-055's own CI is S1 (stop and return) or whether CI may be rerun once.
- Why it matters: The planner and tester would have to decide for themselves when TASK-055 may start and whether a flake at its head stops a three-line Caddy change. The risk is small, because S1's wording points to stopping.
- Requested change: State one rule. Either require a green run at Base-sha in all three places, or define what "explained" allows and what AC5 then compares against. Also say whether one rerun of TASK-055's CI is allowed when only that named test fails, and whether that rerun is recorded.

### F-139 - [low] (carries F-132) MANIFEST's Repository block still records Base-sha e9ba68d
- Where: .discovery/I-002/MANIFEST.md line 37. Packet line 100, S7 (line 220), Task order 3a (line 269), TASK-032 AC1 (line 595).
- Problem: The packet's base is 139123d, but MANIFEST still holds v051's e9ba68d. If `pex.sh check-drift I-002` compares main with MANIFEST's base, it will report v051's six merges (pull requests 63 to 68) as drift. That would happen when TASK-055 starts and again at TASK-032 AC1.
- Requested change: As in F-132. The lead either confirms that authorization or export sets MANIFEST's base to 139123d, or updates it, or S7 says it compares main with the packet's Base-sha.

### Observations (builder or lead settles; not findings)
- O-44. (carries O-37) Line 10 and line 44 still call the packet a "Draft for the next handoff freeze". The frozen text is v052.
- O-45. The Caddyfile's global block holds `{$CADDY_GLOBAL}`, filled from the hosted copy's setting. If that setting itself holds a `log` option, the added `log default` block could clash, and Caddy might refuse to start after the deploy. TASK-055's local proof will run with whatever value the local copy has. The guide may want komy to confirm by name only, before the deploy, that the hosted value holds no `log` option. Rollback is listed (line 552).
- O-46. Line 161 (the big-flock picture check moved to the first real pictures) cites a T-084 receipt that I did not find in MANIFEST. It also gives that open check no slice or node id. No criterion changed because of it (handoff v051 has no big-flock check in TASK-032 or TASK-054), so this is a record matter for the lead.
- O-47. (carries O-39) Delivery v019 was recorded under the standing approval (row 291). The receipt is from 2026-12-21 and covers "plans, task specs and merges". Whether that covers a Gate 5 baseline and a delivery-rep confirmation under `receipt_sources=user-turn` is for a human to say, not a readiness finding.
- O-48. The exclusion covers `http.log.error` and `http.handlers`. Caddy's other loggers, for example the standard-library logger's TLS handshake lines, can still carry a visitor's address independent of the stopped-web case. TASK-054 AC2's search over the whole front-door output will show whether any appear, and RISK-201's accepted residual points to VER-201's repeats.
- O-49. AC2 requires the whole test file to pass, which will show whether the three mandated lines trip any of `test_no_access_log_or_client_address_field_in_the_five_places`'s other banned patterns. If they do, that is S16 or S1 and goes back to the design, not to a reworded line.

## Closure of earlier findings
> Closures for F-001 to F-135 stand as readiness-044 recorded them. v052
> changes nothing they rest on, except F-132's subject, which has returned
> as F-139.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-044 recorded. |
| F-002 | 001 | fixed | As readiness-044 recorded. |
| F-003 | 001 | fixed | As readiness-044 recorded. |
| F-004 | 001 | fixed | As readiness-044 recorded. |
| F-005 | 001 | fixed | As readiness-044 recorded. |
| F-006 | 001 | fixed | As readiness-044 recorded. |
| F-007 | 001 | fixed | As readiness-044 recorded. |
| F-008 | 001 | fixed | As readiness-044 recorded. |
| F-009 | 001 | fixed | As readiness-044 recorded. |
| F-010 | 002 | fixed | As readiness-044 recorded. |
| F-011 | 003 | fixed | As readiness-044 recorded. |
| F-012 | 003 | fixed | As readiness-044 recorded. |
| F-013 | 004 | fixed | As readiness-044 recorded. |
| F-014 | 004 | fixed | As readiness-044 recorded. |
| F-015 | 005 | withdrawn | As readiness-044 recorded. |
| F-016 | 005 | withdrawn | As readiness-044 recorded. |
| F-017 | 006 | fixed | As readiness-044 recorded. |
| F-018 | 006 | fixed | As readiness-044 recorded. |
| F-019 | 007 | fixed | As readiness-044 recorded. |
| F-020 | 007 | fixed | As readiness-044 recorded. |
| F-021 | 007 | fixed | As readiness-044 recorded. |
| F-022 | 008 | withdrawn | As readiness-044 recorded. |
| F-023 | 009 | withdrawn | As readiness-044 recorded. |
| F-024 | 010 | withdrawn | As readiness-044 recorded. |
| F-025 | 010 | fixed | As readiness-044 recorded. |
| F-026 | 011 | fixed | As readiness-044 recorded. |
| F-027 | 012 | fixed | As readiness-044 recorded. |
| F-028 | 012 | fixed | As readiness-044 recorded. |
| F-029 | 013 | fixed | As readiness-044 recorded. |
| F-030 | 013 | fixed | As readiness-044 recorded. |
| F-031 | 013 | fixed | As readiness-044 recorded. |
| F-032 | 013 | fixed | As readiness-044 recorded. |
| F-033 | 014 | fixed | As readiness-044 recorded. |
| F-034 | 014 | fixed | As readiness-044 recorded. |
| F-035 | 014 | fixed | As readiness-044 recorded. |
| F-036 | 015 | fixed | As readiness-044 recorded. |
| F-037 | 015 | fixed | As readiness-044 recorded. |
| F-038 | 015 | fixed | As readiness-044 recorded. |
| F-039 | 016 | withdrawn | As readiness-044 recorded. |
| F-040 | 016 | withdrawn | As readiness-044 recorded. |
| F-041 | 017 | fixed | As readiness-044 recorded. |
| F-042 | 017 | fixed | As readiness-044 recorded. |
| F-043 | 017 | fixed | As readiness-044 recorded. |
| F-044 | 017 | fixed | As readiness-044 recorded. |
| F-045 | 017 | fixed | As readiness-044 recorded. |
| F-046 | 017 | fixed | As readiness-044 recorded. |
| F-047 | 017 | fixed | As readiness-044 recorded. |
| F-048 | 017 | fixed | As readiness-044 recorded. |
| F-049 | 018 | fixed | As readiness-044 recorded. |
| F-050 | 018 | withdrawn | As readiness-044 recorded. |
| F-051 | 018 | withdrawn | As readiness-044 recorded. |
| F-052 | 018 | withdrawn | As readiness-044 recorded. |
| F-053 | 018 | withdrawn | As readiness-044 recorded. |
| F-054 | 019 | fixed | As readiness-044 recorded. |
| F-055 | 019 | fixed | As readiness-044 recorded. |
| F-056 | 019 | fixed | As readiness-044 recorded. |
| F-057 | 019 | fixed | As readiness-044 recorded. |
| F-058 | 019 | fixed | As readiness-044 recorded. |
| F-059 | 019 | fixed | As readiness-044 recorded. |
| F-060 | 020 | fixed | As readiness-044 recorded. |
| F-061 | 020 | fixed | As readiness-044 recorded. |
| F-062 | 020 | fixed | As readiness-044 recorded. |
| F-063 | 020 | fixed | As readiness-044 recorded. |
| F-064 | 020 | fixed | As readiness-044 recorded. |
| F-065 | 020 | fixed | As readiness-044 recorded. |
| F-066 | 021 | fixed | As readiness-044 recorded. |
| F-067 | 021 | fixed | As readiness-044 recorded. |
| F-068 | 021 | fixed | As readiness-044 recorded. |
| F-069 | 022 | withdrawn | As readiness-044 recorded. |
| F-070 | 022 | withdrawn | As readiness-044 recorded. |
| F-071 | 023 | withdrawn | As readiness-044 recorded. |
| F-072 | 023 | fixed | As readiness-044 recorded. |
| F-073 | 023 | fixed | As readiness-044 recorded. |
| F-074 | 023 | fixed | As readiness-044 recorded. |
| F-075 | 023 | fixed | As readiness-044 recorded. |
| F-076 | 023 | fixed | As readiness-044 recorded. |
| F-077 | 023 | fixed | As readiness-044 recorded. |
| F-078 | 024 | fixed | As readiness-044 recorded. |
| F-079 | 024 | fixed | As readiness-044 recorded. |
| F-080 | 024 | fixed | As readiness-044 recorded. |
| F-081 | 024 | fixed | As readiness-044 recorded. |
| F-082 | 025 | fixed | As readiness-044 recorded. |
| F-083 | 025 | fixed | As readiness-044 recorded. |
| F-084 | 025 | fixed | As readiness-044 recorded. |
| F-085 | 025 | fixed | As readiness-044 recorded. |
| F-086 | 026 | fixed | As readiness-044 recorded. |
| F-087 | 026 | fixed | As readiness-044 recorded. |
| F-088 | 026 | fixed | As readiness-044 recorded. |
| F-089 | 027 | fixed | As readiness-044 recorded. |
| F-090 | 027 | fixed | As readiness-044 recorded. |
| F-091 | 027 | fixed | As readiness-044 recorded. |
| F-092 | 028 | withdrawn | As readiness-044 recorded. |
| F-093 | 028 | withdrawn | As readiness-044 recorded. |
| F-094 | 029 | withdrawn | As readiness-044 recorded. |
| F-095 | 029 | withdrawn | As readiness-044 recorded. |
| F-096 | 029 | withdrawn | As readiness-044 recorded. |
| F-097 | 030 | fixed | As readiness-044 recorded; K8 carried (line 194). |
| F-098 | 030 | fixed | As readiness-044 recorded; K8 carried (line 194). |
| F-099 | 030 | fixed | As readiness-044 recorded; K8 carried (line 194). |
| F-100 | 030 | fixed | As readiness-044 recorded; K8 carried (line 194). |
| F-101 | 030 | fixed | As readiness-044 recorded; K8 carried (line 194). |
| F-102 | 030 | fixed | As readiness-044 recorded; K8 carried (line 194). |
| F-103 | 030 | fixed | As readiness-044 recorded; K8 carried (line 194). |
| F-104 | 032 | fixed | The hosted-copy hold is restated for v052 (line 101), and S11 is unchanged. |
| F-105 | 032 | fixed | As readiness-044 recorded. |
| F-106 | 032 | fixed | Delivery v019 is cited with its hash and approval (lines 96, 198). |
| F-107 | 032 | fixed | As readiness-044 recorded. |
| F-108 | 034 | fixed | As readiness-044 recorded. |
| F-109 | 034 | fixed | As readiness-044 recorded. |
| F-110 | 038 | accepted-risk | RISK-207 is still listed (line 206) and accepted in MANIFEST. |
| F-111 | 038 | fixed | As readiness-044 recorded. |
| F-112 | 038 | fixed | As readiness-044 recorded. |
| F-113 | 038 | fixed | As readiness-044 recorded. |
| F-114 | 039 | fixed | As readiness-044 recorded. |
| F-115 | 039 | fixed | As readiness-044 recorded. |
| F-116 | 039 | fixed | As readiness-044 recorded. |
| F-117 | 039 | fixed | As readiness-044 recorded. |
| F-118 | 039 | fixed | As readiness-044 recorded. |
| F-119 | 039 | fixed | As readiness-044 recorded. |
| F-120 | 040 | withdrawn | As readiness-044 recorded. |
| F-121 | 040 | withdrawn | As readiness-044 recorded. |
| F-122 | 041 | withdrawn | As readiness-044 recorded. |
| F-123 | 041 | withdrawn | As readiness-044 recorded. |
| F-124 | 041 | withdrawn | As readiness-044 recorded. |
| F-125 | 041 | withdrawn | As readiness-044 recorded. |
| F-126 | 041 | withdrawn | As readiness-044 recorded. |
| F-127 | 042 | fixed | As readiness-044 recorded. |
| F-128 | 042 | fixed | As readiness-044 recorded. |
| F-129 | 042 | fixed | As readiness-044 recorded. |
| F-130 | 042 | fixed | As readiness-044 recorded. |
| F-131 | 042 | fixed | As readiness-044 recorded. |
| F-132 | 042 | fixed | Its fix held for e9ba68d. The same gap has come back for 139123d and is raised again as F-139. |
| F-133 | 042 | fixed | As readiness-044 recorded. |
| F-134 | 043 | fixed | As readiness-044 recorded; TASK-047's text is v051's word for word. |
| F-135 | 043 | fixed | As readiness-044 recorded; TASK-047's text is v051's word for word. |
| F-136 | 044 | withdrawn | TASK-047 ran on 2026-12-21 and is not to be rerun (line 277), and the key is recorded as removed and deleted (line 122). The requested change can no longer affect execution. The tester's record of AC1 should still say that the usage page shows billed requests only. |

Verdict: NOT READY
