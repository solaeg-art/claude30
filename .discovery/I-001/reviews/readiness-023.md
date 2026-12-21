# Review - readiness pass 023

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 023
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v025
Candidate-hash: sha256:85e581f2baed4068b31af672c0f6f071903d8907a9962eebc661cfcf14a5796a
Repository: /home/user/nakuru-poultry-platform (read-only), Base-sha 8c5f96020960c0ad9e9f309ce403512e22b3e5a1
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v025/ (MANIFEST.md and artifacts/07-execution-handoff.md read in full; DEC-005.md listed with the same hash as in v024, 082bb3d0...). Other inputs: the charter .discovery/_toolkit/roles/independent-challenger.md, CLAUDE.md, and these lines of .discovery/I-001/MANIFEST.md: Status, Latest-handoff, Base-sha, Current-handoff, the Baselines rows handoff/v024 and v025, the v021, v023 and v024 approval rows, the RISK-013 and RISK-102 rows, and the gate history rows for the v024 freeze, approval, export and rejection and the v025 freeze. I read reviews/readiness-022.md, whose closure table carries passes 001 to 021. To see what changed I compared the candidate line by line with the frozen previous packet, baselines/handoff/v024/artifacts/07-execution-handoff.md. To check the stop, the go-live and the new day 0 I read `.agent-pipeline/tasks/T-025.md` in full, `.agent-pipeline/tasks/T-027.md` lines 1 to 80, `evidence/I002-TASK-010/sitting.md` in full (lines 53 to 62 are the second resume, the end state and komy's four answers), `evidence/I001-TASK-013/guide.md` lines 20 to 263 plus a search of the rest, `evidence/I001-TASK-012/evidence.md` (the sending-address lines only), the I-002 handoff v025 TASK-010 Constraints (the hand-off note to I-001) and its Prohibited-paths field, and the headings of I-002 readiness-016 F-040 and readiness-017 F-047. In the clone, read-only: .git/HEAD, refs/heads/main, refs/remotes/origin/main, the HEAD reflog lines 80 to 96, deploy/server/compose.yaml, tests/test_planner_db_error_log.py, apps/planner/migrations/0005_planner_database_rights.py, the listings of tests/test_planner_*.py, apps/planner/migrations/ and docs/evidence/, and searches of apps/planner/ for the 30-day deletion and for counters that a GET could change. I had no shell, so I did not recompute the hash or run `git diff`, `git status`, pytest or `pex.sh check-drift`. The MANIFEST.md row handoff/v025 (state: candidate) shows the reviewed aggregate hash, and MANIFEST.md "Base-sha" equals the packet's. The dispatch held the task, a summary of what changed, what to check, and the closure rule. It held no drafts or author reasoning. I treated its summary, including "direct user turns relayed by the lead", as a list to check, not as evidence. One search of the whole repository listed the path .discovery/I-001/drafts/07-execution-handoff.md among its hits; I did not open it or use it.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-013, RISK-102

## Findings

### F-060 - [medium] "Reuse the reviewed guide with the day-0 values replaced" understates the change: the T-025 guide's rules, not only its values, conflict with komy's 2026-12-10 answers and the live planner
- Where: TASK-013 Status ("the building team reuses the reviewed guide and script, with the day-0 values (marker set, run window, cut-off, sending-address result, key file, deployment list, earliest date) replaced by TASK-014's; how the changed values are reviewed is the building team's choice"); TASK-013 AC3 ("if the copy was rebuilt"); "Accepted non-blocking uncertainties", planner switch-off ("Still counts (Recommended)"); TASK-013 Constraints and Documentation (the db container's line counts by kind); S6. Evidence: `evidence/I001-TASK-013/guide.md` lines 42 to 43, 58, 132 to 147, 246 to 251, 257 to 262 and 487.
- Problem: The guide reviewed for T-025 encodes rules that the new window changes. (a) Its step 3 stop rule voids the window if "any container was created after" the run started (lines 143 to 147, 487). komy's answer says a planner switch-off or switch-on recreates web and worker and does not restart the window. Run as written, the guide stops on exactly the event komy said still counts. (b) Its rule 2 says "The copy holds made-up test data. If you see anything that looks real, stop" (lines 42 to 43). With the planner public, the copy may hold real visitors' plans (komy's I-002 v018 data-owner decision), and S6 now says they are not an I-001 stop. (c) Step 7b counts log-age and heartbeat alerts and makes "any alert after the day-0 test one" a stop (lines 246 to 262). Its baseline is the 2026-12-08 test alert. Any alert raised between 2026-12-08 and the new day 0 (I-002's sitting recreated containers several times) would stop the new sitting unless the baseline moves to TASK-014's run. (d) The guide and script have no step for the db container's counts by kind, which TASK-013 Constraints and Documentation now require, and no step for S6's "record only the store, the entry date and a count" rule. (e) The expected commit (ead8dee, line 58) and the comparison record (TASK-012 AC2) change too. Only some of these are "values". Separately, AC3's oracle has no stated way to tell a switch recreation (same commit, same image, cause recorded) from a rebuild, because in the old guide container creation time was the proxy for both.
- Why it matters: TASK-013 gives SPIKE-003's yes or no. If only the listed values are swapped, and only they are reviewed, the day-8 sitting can wrongly void a valid window (a), stop on visitor content that S6 excludes (b, c), or miss a record the packet asks for (d). The TASK-013 criteria themselves are right. The risk is in the reuse instruction. It does not block the decision on v025 or TASK-014 today, but it must be settled before TASK-013's sitting.
- Requested change: In TASK-013 Status, say that the guide's rules change as well as its values: the step-3 stop rule (a container recreated by a recorded planner switch, with the clone's commit and the app image unchanged, is listed and is not a stop), the made-up-data rule (scoped by S6), the alert baseline (alerts after TASK-014's run), the db counts by kind and the S6 recording rule. Require the changed steps, not only the values, to be reviewed before the sitting. In TASK-013 AC3, state how "rebuilt" is told apart from a switch recreation, for example the app image's creation time or id is before day 0 (or equal to one recorded in TASK-014 AC1). If the id route is chosen, have TASK-014 AC1 record the image ids today.

### F-061 - [low] With the planner live, nothing says how the sending address is identified, and the task title says komy sends the visits
- Where: "Day-0 markers and the day-8 rule" (the sending address "only if a store we control recorded it during the run"); TASK-014 AC2 ("the sending address's keyed hash prefix or 'not captured', whether any line holds only the sending address"); TASK-014 title ("komy sends a fresh scripted visit"); S6 ("sent from the building session's cloud machine ... never from a person's own connection"). Evidence: `evidence/I001-TASK-012/evidence.md` line 182 (on 2026-12-08 "captured" meant an address in the Caddy output for the window).
- Problem: On 2026-12-08 the copy was quiet, so any address in the window's Caddy output could only be the sender's. Now real visitors reach the copy throughout. Caddy's error output, for example during a switch recreation, can carry a visitor's address in the same window. The packet gives no rule for deciding which address is the sending machine's. A runner could hash a visitor's address as the "sender", or record "no line holds only the sending address" without a way to know. Separately, the title says komy sends the visits, while S6 and TASK-012's way of working say the building session's cloud machine sends them. komy only runs console steps.
- Why it matters: The sending address is not expected to be captured (no access log, firewall logging off), so the effect is small. But the rule should not leave room to record a real visitor's address, even as a keyed prefix, or to guess.
- Requested change: State that an address counts as the sending address only on an entry that also carries this run's run id. Any other address is neither hashed nor recorded, and if no such entry exists the result is "not captured". Reword the TASK-014 title so the cloud machine sends the scripted visits and komy guides the console.

### F-062 - [low] S6's rule for meeting visitors' planner content has no observable trigger, and two lines still say the copy holds made-up data only
- Where: S6 ("If an I-001 search of a store we control meets content that looks like a visitor's planner answers, the evidence records only the store, the entry date and a count"); "Owner's standing rules" ("Made-up data only, everywhere this work builds or tests"); TASK-013 Risk-class-rationale ("a test copy with made-up data").
- Judgment on the S6 handling asked about. The scoping is sound. Visitors' plans are I-002's exposure, accepted by komy as data-owner in I-002 v018, and they stay in the planner database, which is not a log store. Leaving them to the planner's own deletion matches the code: apps/planner/plans.py has KEEP_FOR = 30 days after last_visit, and the hourly job deletes them. I-001's tasks neither open nor count plans. TASK-014 asks only for planner pages that submit nothing, and I found no counter that a GET changes (the counters in limits.py and plans.py move only on a POST). The day-8 failure stays tied to day-0 markers.
- Problem: I-001's searches match markers and print counts, never line content, so a runner never "meets content that looks like" planner answers unless someone reads lines, which the same rule forbids. The one observable sign is the db container's lines that can carry a statement (STATEMENT, and a PANIC with its statement, which I-002 accepted), which TASK-014 AC3 and TASK-013 Constraints already count. The standing rule and TASK-013's rationale were not scoped for the live planner.
- Why it matters: Small. An unobservable trigger invites someone to read log lines in order to apply it.
- Requested change: Tie S6's clause to the counted db lines (any STATEMENT or PANIC line of the db container in the window, and the known pre-fix line) rather than to how content looks. Scope the standing rule and TASK-013's rationale to "except visitors' planner plans while the planner is public (S6)".

### F-063 - [low] The Prohibited-paths (1) exception text still leaves three edges open (F-058 carried), and new pins now narrow follow-ups further
- Where: Prohibited-paths (1), the exception (word for word as in v023 and v024); S7 ("Further fixes of that kind ... are the expected drift"); "Existing tests TASK-011 touches", the paragraph added for 8c5f960.
- Problem: As in F-058: the exception does not say that imports, helpers and fixtures used only by added tests are allowed, that a rename changes the name only, or that a revived test that fails is reported and not edited. The new paragraph rightly adds that tests/test_planner_db_error_log.py pins `driver:` exactly 4 times and `command:` exactly 3 times, and an exactly-one `logging:` / `driver: journald` pair per service. I checked these pins in the clone (lines 74 to 79). They hold at Base-sha.
- Why it matters: Small. The next follow-up's planner reads the packet, not T-024.
- Requested change: As in F-053 and F-058.

### F-064 - [low] Traceability: the date of komy's stop, two parts of F-059, the db claim's evidence, and a day-0 edge
- Where: header, TASK-013 Status, TASK-014 Fixed-decisions ("komy's instruction of 2026-12-09"); "Drift assessment (5c2df1c to 5f8cca0)"; "Stores in scope (CON-006)"; "Drift assessment (3d1aca6 to 8c5f960)" effect (ii); "Task order and timing" ("the date of its run (Africa/Nairobi) is day 0").
- Problem: (a) The building record T-025 dates komy's stop instruction 2026-12-08 (Decisions log row and "Blocked since: 2026-12-08"), and I-002 handoff v025 also says "komy, 2026-12-08". The packet says 2026-12-09 in three places. (b) Not taken up from F-059 (2) and (3): the 5c2df1c to 5f8cca0 drift text still says "Every path is inside TASK-011's allowed paths", which includes docs/evidence/I001-TASK-011-evidence.md, but the Allowed list has no docs/evidence/. The Q-094 boundary sentence on the logrotate rewrite is still missing. (c) Effect (ii) says that "since that deploy" the db container's output "holds no ERROR, WARNING, STATEMENT or DETAIL lines". The relay record's 19R covers 07:38:34Z to 07:43:09Z only (sitting.md line 57). The claim is the expected result, which TASK-014 AC3 measures from 07:34:32Z. (d) If TASK-014's run starts before 21:00Z and its cut-off falls after it, the run crosses midnight in Nairobi and "the date of its run" is ambiguous. That would move TASK-013's earliest date.
- Why it matters: Each part is small. (a) is a fixed decision quoted with the wrong date. (d) is an edge case, but today's sitting is time-limited.
- Requested change: (a) Use the date T-025 records, or cite the source of 2026-12-09. (b) As in F-056. (c) Say "is expected to hold ... (19R, 07:38:34Z to 07:43:09Z: 0 of each)". (d) Say that day 0 is the Nairobi date of the cut-off, or that the run and cut-off must both fall before 21:00Z on 2026-12-10.

## Residual risks named (explanation of the Residual-risks line)
- RISK-013 (logs keep reader addresses longer than 7 days; the hosting company's own logs are accepted with honest disclosure). Acceptance owner: komy, as risk-owner. MANIFEST.md Risks row: receipt user-turn:2026-11-29 ("Accept RISK-001, ..., RISK-013, ...").
- RISK-102 (a log store we control keeps reader addresses beyond 7 days because the timer or settings stop working, or a production host cannot provide time-limited deletion). Acceptance owner: komy, as risk-owner. MANIFEST.md Risks row unchanged: Wording "Accept RISK-102", Receipt user-turn:2026-12-08/Accept RISK-102, digest sha256:4e5b40e8.... The v024 approval row repeats "RISK-013 and RISK-102 stay accepted as before".
- The exposure of the live planner is I-002's, accepted by komy there (I-002 v018). The packet accepts no risk for it, and none is named here.
- This review names these risks. It accepts none and approves nothing. komy's four answers of 2026-12-10 are written into the packet as decided, and the packet says "the lead records them with a receipt at this packet's approval". So that the TASK-013 and TASK-014 planners can rely on them, the approval record should name the data-owner role (sending-address rule, visitors' plans) and carry the four answers' words, as the v024 row did for the F-052 rule. The handoff decision remains komy's.

## Observations (not findings)
- What changed from v024. (1) The header gains a refresh note. (2) Base-sha, Clean-tree-policy and the Repository table move to 8c5f960, with 3d1aca6 as previous base. (3) A new section, "Drift assessment (3d1aca6 to 8c5f960)", with a paragraph on the copy outside the repository. (4) Prohibited-paths (1) names tests/test_planner_db_error_log.py, and (3) adds the db `command:` line and its comment. The Allowed list narrows compose.yaml to "the `logging:` entry of each service". (5) The uncertainties gain the planner's no-end-date exposure and komy's four 2026-12-10 answers, and Packet-watch (5) names 8c5f960. (6) S6 is rewritten (cloud sender, keyed hash, visitors' plans). S7 names the fourth firing and TASK-014. S9 covers every guided sitting. (7) The day-0 section names the cloud sender, "no store, setting or capture is added", TASK-014 as the day-0 task, and the year rule's previous-year clause. (8) "Stores in scope" names TASK-014 AC2. (9) "Existing tests TASK-011 touches" gains the 8c5f960 paragraph. (10) "Task order and timing" is rewritten for the stopped window and the new day 0. (11) TASK-011 and TASK-012 Status gain one sentence each. (12) TASK-013 Status, Outcome, In-scope, Out-of-scope, Fixed-decisions, Constraints, Documentation and AC1 and AC3 now point at TASK-014. AC1's and AC3's wording otherwise is unchanged, and AC2 and AC4 are unchanged. (13) A new TASK-014 with 4 criteria. TASK-011's and TASK-012's criteria are word for word as in v024.
- Drift against the clone. HEAD is `ref: refs/heads/main`. refs/heads/main and refs/remotes/origin/main both hold 8c5f960. The HEAD reflog shows four fast-forward pulls of main after 3d1aca6: 1edc74c, b7fd1c8, 246c188 and 8c5f960, each after an I-002 branch (t-026 to t-030). compose.yaml matches the assessment: a seven-line comment plus one `command:` line in db (8 added lines), the four journald pairs, the worker's read-only mount and the web command as before. The 0005 migration holds only grants and their reverse. The three new test files and the four I-002 evidence files are present, and docs/evidence/I001-TASK-011-evidence.md is still there. The test pins quoted in the packet match tests/test_planner_db_error_log.py. "Packet-only" is the right verdict: no path touches an I-001 outcome, constraint or interface, and the deploy/server/ change rightly voids the old window and places the new day 0 after 07:34:32Z. I could not run `git diff` or `git status`. The path count (11), the line counts and the clean tree are for the lead's `pex.sh check-drift`.
- The new day 0 is checkable and safe. TASK-014 has no deployment, rebuild, host step, clean-up or setting change. Its only writes are the scripted lines and the swapped key file, both named in Blast-radius and Rollout. AC1 makes "no later deployment" a precondition, with container creation times and causes. AC3 records the db container's new content by kind, with no line content, and records the known pre-fix line by file, date, tag and length only. Those facts match sitting.md 6R, 19R, 20R, 21R and the final settings check (8c5f960, the 07:34:32Z deploy end, GUNICORN_CMD_ARGS and NAKURU_PLANNER_PUBLIC as the only new names, 22 tester plans, one non-tester plan deleted). The fallback if the run slips past 2026-12-10 goes back to komy, and the planning team picks no date. F-061 and F-064 (d) are small edges.
- F-057's three parts are carried out. (a) The rule now gives the age-check reason, the address-only-line fact, and the AC4 note. (b) The v024 approval row records the data-owner role and the rule's words, and the packet cites that receipt. The new window's rule is komy's 2026-12-10 answer. (c) The restart clause is replaced by "no store, setting or capture is added (S2)". S6 and the day-0 section now name the keyed hash and the cloud sender.
- SPIKE-003 is still listed as "8 days, quiet copy". With the planner public the copy is less quiet, by komy's own instruction. The time-based mechanism under test (daily rotation before the vacuum, 5-day journal) is unchanged, so I do not raise this. The architect may want the record to say that the quiet-copy condition now includes ordinary planner visitors.
- The MANIFEST.md rejection row of 2026-12-10T08:38:26Z cites "I-002 readiness-019 F-047". The packet's citation, readiness-017 F-047, is the right one. That row is the lead's, not the candidate's.
- Shape: 4 tasks with 7, 6, 4 and 4 criteria. Each criterion has verification, environment, fixtures, tolerance, method and evidence owner. Blocking questions: none. There are no estimates. Repository, Target-branch and Base-sha are present. The lead should run `pex.sh check-drift I-001` before export, before TASK-014 starts today, and before TASK-013's planning.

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
| F-010 | 002 | withdrawn | Withdrawn in pass 003, superseded by F-012. |
| F-011 | 003 | fixed | Closed in pass 004. |
| F-012 | 003 | withdrawn | Withdrawn in pass 004, superseded by F-013. |
| F-013 | 004 | withdrawn | Withdrawn in pass 005, superseded by F-015. |
| F-014 | 004 | withdrawn | Withdrawn in pass 005, superseded by F-016. |
| F-015 | 005 | fixed | Closed in pass 006. |
| F-016 | 005 | withdrawn | Withdrawn in pass 006, superseded by F-018. |
| F-017 | 005 | fixed | Closed in pass 006. |
| F-018 | 006 | withdrawn | Withdrawn in pass 007. |
| F-019 | 008 | fixed | Closed in pass 009. |
| F-020 | 009 | fixed | Closed in pass 010. |
| F-021 | 009 | fixed | Closed in pass 010. |
| F-022 | 010 | fixed | Closed in pass 011. |
| F-023 | 011 | fixed | Closed in pass 012. |
| F-024 | 014 | fixed | Closed in pass 015. |
| F-025 | 015 | fixed | Closed in pass 016. |
| F-026 | 015 | withdrawn | Withdrawn in pass 016. |
| F-027 | 016 | fixed | Closed in pass 017. |
| F-028 | 016 | fixed | Closed in pass 017. |
| F-029 | 016 | fixed | Closed in pass 017. |
| F-030 | 016 | fixed | Closed in pass 017. |
| F-031 | 016 | withdrawn | Withdrawn in pass 017, superseded by F-036. |
| F-032 | 016 | fixed | Closed in pass 017. |
| F-033 | 016 | fixed | Closed in pass 017. |
| F-034 | 017 | fixed | Closed in pass 018. |
| F-035 | 017 | fixed | Closed in pass 018. |
| F-036 | 017 | fixed | Closed in pass 018. |
| F-037 | 017 | fixed | Closed in pass 018. |
| F-038 | 018 | withdrawn | Withdrawn in pass 019, superseded by F-040. |
| F-039 | 018 | withdrawn | Withdrawn in pass 019, superseded by F-041. |
| F-040 | 019 | withdrawn | Withdrawn in pass 020, superseded by F-048. |
| F-041 | 019 | withdrawn | Withdrawn in pass 020, superseded by F-049. |
| F-042 | 019 | withdrawn | Withdrawn in pass 020, superseded by F-050. |
| F-043 | 019 | withdrawn | Withdrawn in pass 020, superseded by F-051. |
| F-044 | 020 | withdrawn | Closed in pass 021 (overtaken by execution). |
| F-045 | 020 | withdrawn | Closed in pass 021 (addressed in the evidence). |
| F-046 | 020 | fixed | Closed in pass 021. |
| F-047 | 020 | fixed | Closed in pass 021; carried out by T-024 (3d1aca6). |
| F-048 | 020 | withdrawn | Closed in pass 021, superseded by F-052. |
| F-049 | 020 | withdrawn | Closed in pass 021, superseded by part (1) of F-056. |
| F-050 | 020 | withdrawn | Closed in pass 021, superseded by part (2) of F-056. |
| F-051 | 020 | withdrawn | Closed in pass 021, superseded by part (3) of F-056. |
| F-052 | 021 | withdrawn | Closed in pass 022, superseded by F-057. |
| F-053 | 021 | withdrawn | Closed in pass 022, superseded by F-058. |
| F-054 | 021 | fixed | Closed in pass 022. |
| F-055 | 021 | fixed | Closed in pass 022. |
| F-056 | 021 | withdrawn | Closed in pass 022, superseded by F-059. |
| F-057 | 022 | fixed | (a) TASK-013 Constraints now give the age-check reason, say that only the other /var/log files go without a sender check, record that day 0 found no address-only lines, and AC4's line carries "sending address not captured; covered by the age checks". (b) The v024 approval row names the data-owner role and the rule's words (user-turn:2026-12-08-approve-v024), the packet cites it for the stopped window, and the new window's rule is komy's 2026-12-10 answer "Yes, same rule (Recommended)". (c) The restart clause is replaced by "No store, setting or capture is added to record the sending address (S2)". S6 and the day-0 section name the keyed hash and the cloud sender. |
| F-058 | 022 | withdrawn | Superseded by F-063: exception text unchanged, carried with the new compose pins noted. |
| F-059 | 022 | withdrawn | Superseded by F-064 (b). Part (1), the year rule's previous-year clause, is written into store (c). Part (2) is half done: TASK-013's and TASK-014's evidence locations are stated, but the drift sentence about docs/evidence/ is unchanged. Part (3), the Q-094 sentence, is not taken up. |

VERDICT: READY WITH ACCEPTED RISKS
