# Review - readiness pass 017

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 017
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v018
Candidate-hash: sha256:7df0cc15388cb8a5a367e1dfba3d7ac469f33f4f447fbca4313e17162706f3e1
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v018/ (MANIFEST.md, plus artifacts/07-execution-handoff.md and artifacts/decisions/DEC-005.md, each read in full). Other inputs: the charter .discovery/_toolkit/roles/independent-challenger.md, the review template .discovery/_toolkit/templates/initiative/REVIEW.md, CLAUDE.md, .discovery/pex.config, and .discovery/I-001/MANIFEST.md (Status, Repository, Baselines, Approvals, Questions Q-038, Q-051, Q-054, Q-073, Q-080, Q-086 and Q-090 to Q-093, and the Risks rows). I also read reviews/readiness-016.md, whose closure table carries passes 001 to 015, and checked the verdict lines of readiness-014 and readiness-015. As in pass 016, I made one read-only read of the approved parent design v008 ADR-005 (baselines/design/v008/artifacts/adr/ADR-005.md) to check what the packet carries from it. The MANIFEST.md row handoff/v018 (state: candidate) shows the same aggregate hash as the one reviewed. I had no shell, so I did not recompute the hash, run git or `pex.sh check-drift`, or open the execution repository. That means I did not check the recorded pins of `tests/test_server_deploy_files.py`, the /test-phones/ response, or the host's files against the source. The dispatch held no drafts, author reasoning or discussion summary.
Verdict: NOT READY
Residual-risks: none

## Findings

### F-034 - [high] The day-8 check of the scripted visits cannot tell an old marker from a new visit, and does not say whether the sending machine's own address is a marker
- Where: baselines/handoff/v018/artifacts/07-execution-handoff.md: TASK-013 AC1 ("finds none of the day-0 markers"; tolerance "0 occurrences in every store"); TASK-012 Delegated-choices (markers include "failed secure-connection handshakes and requests the firewall blocks"); S6 (the sending machine's address "is never written into evidence in clear, only as a hash prefix"); TASK-012 AC4 ("markers searched by hash prefix"); "Task order and timing" ("Other work may use the copy, including I-002's TASK-010 sitting"); Constraints, NFR-003 ("0 occurrences of any scripted address").
- Problem: Made-up addresses carried in headers, paths and user-agent strings only show up where a store records those fields. No access log exists, so they test little. The case that matters for NFR-003 is the real client address that Caddy or gunicorn error output records, for example from the failed handshakes the packet itself names. That address belongs to the sending machine: the building session's, or komy's own. The packet never says whether that real address is one of the "day-0 markers" TASK-013 AC1 searches for.
  - If it is not, the handshake and firewall exercises leave nothing to search for on day 8, and a real address kept past 7 days goes unseen (a false "yes").
  - If it is, the same machine can reach the copy again during the 8 days, and the packet expects it to: komy uses his own browser, and the guided I-002 TASK-010 sitting may run from the same building-session address. A later visit puts the address back into recent log entries. TASK-013 AC1's "0 occurrences in every store" then fails even though deletion worked (a false "no", which triggers S3 and a return to Gate 4).
  Neither AC1 nor its tolerance limits the search to entries written at or before the end of the day-0 run.
- Why it matters: TASK-013 AC1 decides SPIKE-003's yes or no, so it decides whether the slice is done. The tester would have to decide on day 8, after the 8-day wait, what counts as a marker and which occurrences count. That is a verification decision that belongs to the data-owner and the architect.
- Requested change: State whether the sending machine's real address is a day-0 marker, recorded only as a hash prefix. Then give TASK-013 AC1 a rule that separates day-0 entries from later ones. For example: count only entries timestamped at or before the end of the day-0 run, and say what to do for a store without timestamps. Or require that the sending address does not reach the copy during the window, and say who makes sure of that. Keep the tolerance exact.

### F-035 - [medium] The packet narrows ADR-005's "any text log files are rotated daily keeping 5" to store (c) without an architect decision, and its Fixed-decisions line still states the wider rule
- Where: TASK-011 Fixed-decisions ("text logs rotated daily keeping 5", no scope given); TASK-011 In-scope ("text log files under /var/log that could receive kernel or firewall lines") and Out-of-scope ("/var/log files outside the address-bearing stores (they keep the host's settings)"); "Stores in scope (CON-006)" ("These files are outside CON-006 and keep the host's own settings"; "ADR-005 ... keeps rotated text logs for 5 daily rotations"). Parent: design v008 ADR-005 Decision ("firewall logging is off on hosts we set up and any text log files are rotated daily keeping 5").
- Problem: ADR-005 says any text log files. The packet decides that auth.log, cloud-init logs, dpkg.log, apt logs and the rest keep the host's default rotation, which is usually several weeks. That is a defensible reading, because ADR-005's context is reader addresses. It is still a narrowing of an approved Gate 4 decision, made during slicing. The packet never presents it as a reading that needs the architect. Inside the packet, Fixed-decisions repeats the wide rule while In-scope and Out-of-scope apply the narrow one. auth.log does hold other people's internet addresses (machines trying SSH). The packet calls them "not readers", which places them outside CON-006 but does not put them outside ADR-005's wording.
- Why it matters: The packet itself routes the opposite case to Gate 4: a clean-up that might go "beyond ADR-005" goes to komy as architect and data-owner before approval. Narrowing ADR-005 deserves the same treatment. Otherwise a reviewer in the building team can read Fixed-decisions literally and fail TASK-011 for leaving auth.log on weekly rotation, or the planner has to pick between two lines of the same packet.
- Requested change: Make Fixed-decisions match the scope actually built, and say plainly that keeping the other /var/log files on host settings is a reading of ADR-005. Have komy, as architect, confirm that reading in his own words at or before handoff approval. If he does not confirm it, extend daily rotation keeping 5 to every text log under /var/log.

### F-036 - [medium] RISK-102 is still not accepted in komy's own words (re-raises F-031)
- Where: "Approvals and residual-risk acceptance" ("Until that receipt exists, this packet's residual-risk basis for RISK-102 is incomplete"); MANIFEST.md Risks row RISK-102 (Receipt "user-turn:2026-12-04/I approve design v008 sha256:e8fba842") and Approvals row design/v008 (same receipt); ADR-005 Consequences ("the residual part of RISK-102 must be accepted knowing this").
- Problem: The packet now describes the gap correctly and asks the lead to collect the words. The record has not changed, though. MANIFEST.md still shows no receipt in which komy says he accepts RISK-102 knowing that the 7-day promise now depends on the daily deletion timer and its alert.
- Why it matters: RISK-102 is one of the packet's two residual risks, and it is the risk this slice exists to treat. A READY WITH ACCEPTED RISKS verdict, or a handoff approval resting on it, needs that acceptance on record.
- Requested change: As in F-031. The lead asks komy, and before or with the handoff approval MANIFEST.md shows a receipt in komy's own words to the effect "Accept RISK-102: the 7-day promise now depends on the daily deletion timer and its alert." That makes this finding fixed. The packet needs no change for it.

### F-037 - [low] TASK-012 AC3's "other /var/log files ... are not changed" cannot be checked as written
- Where: TASK-012 AC3 ("the other /var/log files are listed by name with their oldest-entry dates and are not changed"; tolerance "other files unchanged").
- Problem: auth.log, the journal-independent host logs and similar files keep growing during the sitting. komy's own console sign-in, for example, adds a line to auth.log. So "not changed" is false in a literal reading. The criterion also asks for no "before" listing, so there is nothing to compare against.
- Why it matters: The tester has to decide what "unchanged" means. This sits in the one sitting that has a deadline (Q-092).
- Requested change: Say what is being checked. For example: the host step and its clean-up do not delete, truncate or rotate any of those files, shown by a listing of names (and oldest-entry dates) taken before the step and again after it.

## Residual risks named (explanation of the Residual-risks line)
- The verdict is NOT READY, so the header line reads none. The packet itself names RISK-013 and RISK-102 as its residual risks. The acceptance owner for both is komy, as risk-owner. RISK-013's receipt (2026-11-29) is in komy's own words. RISK-102's receipt is not; see F-036. This review accepts no risk.

## Observations (not findings)
- Base: Repository, Target-branch (main) and Base-sha 5c2df1c33439b992c7eb8421dfcf0308b7bd21fc are present and equal MANIFEST.md "Base-sha". The stale sentence about the manifest still reading 0fcc222, noted in pass 016, is gone.
- Shape: 3 tasks with 7, 6 and 4 criteria. Each criterion has verification, environment, fixtures, tolerance, method and evidence owner. Blocking questions: none. Q-093 stays non-blocking and TASK-012 AC1 answers it before any change. No estimates; the allowed paths are a boundary, not a file plan.
- One-time clean-up (the question the packet puts to "the lead or the reviewer"): in my reading it applies ADR-005's own limits to content that already exists: the 5-day journal, 5 daily rotations, and no json-file or local driver. It stays inside the address-bearing stores. I do not judge it beyond ADR-005. This is not approval; komy as data-owner can still decide otherwise.
- The clean-up deletes whole rotated copies that hold any line older than 5 days. On a host that rotated weekly, those copies hold lines of mixed ages, so some lines 5 days old or younger go too. That is safe for privacy and the step text says so. TASK-011 AC3's "every line of 5 days or less kept" holds for its fixture, which uses single-age copies only. The planner should not read that tolerance as a rule for the real host.
- The worker's status-file mount: if the shared `x-app` anchor already defines `volumes:`, a service-level `volumes:` on the worker replaces the anchor's list instead of adding to it, so the worker would lose its existing mounts. The planner and reviewer should check this at Base-sha. The existing tests may not catch it, and CON-001 forbids the behaviour change.
- TASK-011 AC5 says "none of these four places" after naming five (the Caddyfile, the Dockerfile, apps/planner/logs.py, the web `command:` line, and `LOGGING`). All five are held identical to Base-sha, so this does not change the result.
- The allowed paths mention "its new migration if one is needed" under apps/content/. TASK-011's Migration line and In-scope say no migration, and TASK-012's Migration line keeps "unless TASK-011 added one". These are leftovers, and In-scope governs.
- TASK-012 AC2 expects /test-phones/ to answer 200 with its password form when requested without the password. I could not confirm that the page's protection is a form and not an HTTP-level prompt, which would answer 401. If the answer at the sitting is a refusal page, the guiding session should stop and ask rather than reinterpret the criterion.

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
| F-027 | 016 | fixed | "Stores in scope (CON-006)" names the address-bearing stores (a) to (c) and gives the rule for every other /var/log file. TASK-011's repeatable step adds an idempotent one-time clean-up, tested by TASK-011 AC3. TASK-012 AC3 is limited to the address-bearing stores, and S4 covers markers found elsewhere. Whether the clean-up goes beyond ADR-005 is routed to Gate 4 before approval; see Observations for my reading. The narrowing of ADR-005's text-log rule is raised separately as F-035. |
| F-028 | 016 | fixed | TASK-011 AC4 now requires every job run to record the oldest-entry age, the timer run time it read (or "missing") and whether it alerted, in the existing job-run record, with no records removed. TASK-013 AC2 reads that history. |
| F-029 | 016 | fixed | TASK-011 AC5 names the Caddyfile, the Dockerfile and apps/planner/logs.py as byte-identical, and the web `command:` line as identical. It compares the `LOGGING` value as a dictionary, so the comment correction is allowed. |
| F-030 | 016 | fixed | "Existing tests TASK-011 touches" records what the compose and planner tests pin, how the additions keep them passing, and why the driver is set in compose.yaml (VER-104). A host-wide default is allowed in addition. I could not check the recorded pins against the repository. |
| F-031 | 016 | withdrawn | The packet now states the gap and asks the lead to collect the words, but the receipt in MANIFEST.md is unchanged. Withdrawn here and re-raised as F-036, which is closed by the receipt, not by a packet change. |
| F-032 | 016 | fixed | TASK-012 AC2 now expects /test-phones/ to answer 200 with its password form, requested without the password, and no password typed or shown. See Observations for one point I could not check. |
| F-033 | 016 | fixed | "Task order and timing" and TASK-013 AC3 now list the window's deployments from the server's own record and the container creation times, compare the one-command check with TASK-012 AC2, and restart the window on a change. A self-updating copy leads to komy's pause decision. |
