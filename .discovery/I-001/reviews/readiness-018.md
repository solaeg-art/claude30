# Review - readiness pass 018

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 018
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v019
Candidate-hash: sha256:7afc72400e33d3b26b9d1e61313904a8c98f4df446f13e39ffa2cfbff8538e94
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v019/ (MANIFEST.md, plus artifacts/07-execution-handoff.md and artifacts/decisions/DEC-005.md, each read in full). Other inputs: the charter .discovery/_toolkit/roles/independent-challenger.md, the review template .discovery/_toolkit/templates/initiative/REVIEW.md, CLAUDE.md, .discovery/pex.config, and .discovery/I-001/MANIFEST.md (Status, Base-sha, Baselines row handoff/v019, Question Q-094, the Risks rows, and the gate history). I read reviews/readiness-017.md, whose closure table carries passes 001 to 016. To see whether earlier passes had discussed hash prefixes, I searched the reviews folder and the frozen v018 packet. The MANIFEST.md row handoff/v019 (state: candidate) shows the same aggregate hash as the one reviewed. I had no shell, so I did not recompute the hash, run git or `pex.sh check-drift`, or open the execution repository. The dispatch held no drafts, author reasoning or discussion summary.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-013, RISK-102

## Findings

### F-038 - [low] A plain hash prefix of the sending address does not keep that address out of the evidence
- Where: baselines/handoff/v019/artifacts/07-execution-handoff.md: S6 ("never written into evidence in clear, only as a hash prefix"); "Day-0 markers and the day-8 rule" (sending address "recorded only as a hash prefix"); TASK-012 Constraints and AC4 ("the evidence records ... the sending address's hash prefixes"; "markers searched by hash prefix"); TASK-013 AC1 and Documentation.
- Problem: An IPv4 address has only about 4 billion possible values. Anyone holding a plain (unkeyed) hash prefix of it, such as the first 8 hex characters of its SHA-256, can recover the address in seconds by hashing every possible address. The packet presents "hash prefix" as enough to keep the address out of the evidence, and it does not say how the hash is made. If the sending machine is komy's own (S6 allows that), the evidence committed to the repository and pushed to GitHub would then hold a recoverable form of komy's home address. That address is personal data under pex.config `prohibited_content` and CON-004.
- Why it matters: This slice exists to make a privacy promise true, and the evidence trail should not break the project's own data rule. The impact is limited. The address is one person's, that person is the data-owner, and CON-004 already binds the building team, so a careful planner would choose a safe method. That is why this finding does not block.
- Requested change: Say that the address is hashed with a secret key (salt) that never enters evidence, a chat or the repository, for example a key kept only on the copy for the 8 days and then deleted. Alternatively, say that the sending address must be the building session's cloud address and not a person's, or limit the prefix to a length that cannot identify one address. Whichever is chosen, it must still let the tester match the address on day 8.

### F-039 - [low] Taking the year from the file's modification time gives the wrong date for December lines read in January
- Where: "Day-0 markers and the day-8 rule", store (c) ("the year taken from the file's modification time"); TASK-013 AC1 (sending address counts only "in any entry dated at or before the cut-off").
- Problem: Traditional syslog lines carry no year. If day 0 falls in late December and the inspection, or the last write to a rotated copy, falls in January, the rule gives December lines the following year. That puts them about a year after the cut-off, so a leftover sending-address entry from day 0 would not count as found. This error leads to a false "yes". Run-id and documentation-range markers are not affected, because they count wherever they occur.
- Why it matters: TASK-012 is meant to happen "as early as possible" from 2026-12-08, so a window that crosses the new year is plausible. The case is narrow, and it only matters if deletion has already failed, so this finding does not block.
- Requested change: Add a rule for this case. For example, if the derived date is later than the file's modification time, use the previous year. Or treat lines whose year cannot be told for certain as undated, which counts them as found.

## Residual risks named (explanation of the Residual-risks line)
- RISK-013 (logs keep reader addresses longer than 7 days; the hosting company's own logs are accepted with honest disclosure). Acceptance owner: komy, as risk-owner. MANIFEST.md Risks row shows the 2026-11-29 receipt in his own words ("Accept RISK-001, ..., RISK-013, ...").
- RISK-102 (a log store we control keeps reader addresses beyond 7 days because the timer or settings stop working, or a production host cannot provide time-limited deletion). Acceptance owner: komy, as risk-owner. MANIFEST.md Risks row now shows Wording "Accept RISK-102", Receipt user-turn:2026-12-08/Accept RISK-102, risk digest sha256:4e5b40e8... (unchanged). The risk's own text names the dependence on the deletion timer.
- This review names these risks; it accepts none and approves nothing. The handoff decision remains komy's.

## Observations (not findings)
- Base: Repository, Target-branch (main) and Base-sha 5c2df1c33439b992c7eb8421dfcf0308b7bd21fc are present and equal MANIFEST.md "Base-sha". I could not run `pex.sh check-drift`, so the lead should run it before export, as the packet's S7 requires.
- Shape: 3 tasks with 7, 6 and 4 criteria. Each criterion has verification, environment, fixtures, tolerance, method and evidence owner. Blocking questions: none. Q-094, which MANIFEST.md lists as blocking, is answered by komy as architect. Q-093 and Q-051 remain non-blocking for the reasons the packet gives. There are no estimates, and the allowed paths set a boundary without planning files.
- The cut-off rule leaves entries from the sending address that were made before the scripted run (for example the guided checks in TASK-012 AC2, if sent from the same machine) as markers that count. That is consistent: they are older than the cut-off and must also be gone by day 8.
- TASK-012 AC3 checks that no other /var/log file is "rotated by the step". If the host's own logrotate run happens to fire during the step (it usually runs around midnight), auth.log could be rotated by the host and not by the step. If that happens, the guiding session should record the cause rather than fail the criterion or reinterpret it.
- Observations from pass 017 that still apply: (1) TASK-011 AC5's "five places" is now correct. (2) The leftover "its new migration if one is needed" wording under the allowed paths is now "no migration". (3) If a later base adds `volumes:` to the `x-app` anchor, the worker's list must repeat its entries; the packet now says so.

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
| F-025 | 015 | fixed | Closed in pass 016. |
| F-026 | 015 | withdrawn | Withdrawn in pass 016. |
| F-027 | 016 | fixed | Closed in pass 017. |
| F-028 | 016 | fixed | Closed in pass 017. |
| F-029 | 016 | fixed | Closed in pass 017. |
| F-030 | 016 | fixed | Closed in pass 017. |
| F-031 | 016 | withdrawn | Withdrawn in pass 017, re-raised as F-036. |
| F-032 | 016 | fixed | Closed in pass 017. |
| F-033 | 016 | fixed | Closed in pass 017. |
| F-034 | 017 | fixed | The new section "Day-0 markers and the day-8 rule" makes the sending address a day-0 marker (recorded only as a hash prefix). It fixes a cut-off (the run's end plus 10 quiet minutes, by the server's clock in UTC, recorded in TASK-012 AC4). It counts the sending address only in entries dated at or before the cut-off, counts undated occurrences as found, and says how each store's dates are read. TASK-013 AC1 and S3 use this rule, and the tolerance stays exactly 0. Remaining points about how the address is hashed and the year-boundary case are raised separately as F-038 and F-039. |
| F-035 | 017 | fixed | komy, as architect, answered Q-094 "Only logs with visitor addresses (Recommended)" (MANIFEST.md, user-turn:2026-12-08). The packet presents the narrowing as his reading of ADR-005, and Fixed-decisions, In-scope, Out-of-scope and TASK-011 AC2 now all state the same scope (store (c) only). |
| F-036 | 017 | fixed | MANIFEST.md Risks row RISK-102 now carries komy's own words "Accept RISK-102" (user-turn:2026-12-08), with the risk digest unchanged. The risk text itself names the dependence on the deletion timer. |
| F-037 | 017 | fixed | TASK-012 AC3 now takes a listing (path, size, mode, modification time, oldest-entry date) before and after the host step. It checks that no file is missing, smaller or replaced by a rotated copy, and it allows growth. |
