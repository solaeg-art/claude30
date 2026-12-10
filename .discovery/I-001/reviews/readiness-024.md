# Review - readiness pass 024

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 024
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v026
Candidate-hash: sha256:2d983a12aac46f71d6be27694291c70c387efd4f19c81525c160bd6abff2dce5
Repository: /home/user/nakuru-poultry-platform (read-only), Base-sha 1756d3c5e3c9eb47913f6513d4eab1c386cfd8ad
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v026/artifacts/07-execution-handoff.md, read in full. Other inputs: the charter .discovery/_toolkit/roles/independent-challenger.md, CLAUDE.md, reviews/readiness-023.md (whose closure table carries passes 001 to 022), and these lines of .discovery/I-001/MANIFEST.md: Latest-handoff (line 18), the v024 and v025 approval rows (lines 150 and 151), the Baselines rows for v024 and v025 (lines 343 to 346), and the gate history rows 515 to 523. To check the TASK-016 facts I read `.agent-pipeline/tasks/T-034.md` and `evidence/I002-TASK-016/sitting.md` in full. To check the day-0 rule against T-031 I read `evidence/I001-TASK-014/sitting.md` in full and `evidence/I001-TASK-014/evidence.md` lines 300 to 389 plus a search for its day-0 lines. In the clone, read-only: .git/HEAD, refs/heads/main, refs/remotes/origin/main, the HEAD reflog lines 100 to 104, apps/planner/apps.py lines 110 to 156, apps/farmers/migrations/0006_notice_platform_wording.py, the field list of apps/planner/migrations/0006_limits_check_and_counts.py, apps/core/jobs.py (job list and heartbeat lines), the existence of the seven new test files, driftcheck.py, answer_limits.csv and docs/evidence/TASK-015-evidence.md, and searches of apps/ for REMOTE_ADDR, X-Forwarded, META, client-address fields, logger calls and alert calls. I had no shell, so I did not recompute the hash or run `git diff`, `git status`, pytest or `pex.sh check-drift`; the 40-path list, the line counts and the clean tree rest on the lead's `pex.sh check-drift` and on the T-034 deploy output (K8: "40 files changed (3475+, 127-)"), which agree with the packet. The dispatch held the task, a summary of what changed, what to check and the closure rule. It held no drafts or author reasoning. I treated its summary as a list to check, not as evidence. One search listed .discovery/I-001/drafts/07-execution-handoff.md among its hits; I did not open it or use it.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-013, RISK-102

## Findings

### F-065 - [medium] (carries F-060) TASK-013 Status still says only the guide's values change and their review is the building team's choice; AC3 still has no rule telling a rebuild from a switch recreation
- Where: TASK-013 Status ("reuses the reviewed guide and script, with the day-0 values ... replaced by TASK-014's; how the changed values are reviewed is the building team's choice"); TASK-013 AC3 ("if the copy was rebuilt"); TASK-014 AC1 (records no image ids); "Accepted non-blocking uncertainties", the readiness-023 bullet.
- Problem: Unchanged from F-060. The rework now points at the T-031 list "What the day-8 guide must change" and says its values come from the repeated sitting, and TASK-014 Status says the repeated sitting records container ids, image ids and creation times again. That helps, but the binding text is unchanged: TASK-013 Status still limits the change to values, and the image-id record sits in a Status paragraph, not in TASK-014 AC1. The T-034 deploy sharpens this: the app image was rebuilt at about 16:01Z, so the T-031 list's item 1 (app image sha256:990c99d1f359) is now wrong for the new window and must be replaced by the repeated sitting's record.
- Why it matters: Without an AC-level record of the new app image id and creation time, TASK-013 AC3 still has no oracle to tell a recorded planner switch recreation (komy: "Still counts") from a rebuild (void). Not blocking for TASK-014; must be settled before TASK-013's sitting.
- Requested change: As in F-060. At minimum, have TASK-014 AC1 record each container's image id and the app image's creation time, and have TASK-013 AC3 compare against them.

### F-066 - [low] (carries F-061) The sending-address identification rule and the task title are unchanged
- Where: "Day-0 markers and the day-8 rule"; TASK-014 AC2; TASK-014 title ("komy sends a fresh scripted visit"); S6.
- Problem: As in F-061. The rule "an address counts as the sending address only on an entry that also carries this run's run id" is in the T-031 evidence, not in the packet. The title still says komy sends the visits, while S6 and T-031 say the lead's cloud session sends them through its proxy. The same proxy egress also sent I-002 TASK-016's requests at 16:09Z and 16:14Z, so a line holding only that address can now exist in the window before the run.
- Why it matters: Small; it should not be left to the runner to guess which address is the sender's.
- Requested change: As in F-061.

### F-067 - [low] (carries F-062) S6's visitor-content clause has no observable trigger; two lines still say "made-up data" only
- Where: S6; "Owner's standing rules"; TASK-013 Risk-class-rationale; TASK-012 Risk-class-rationale.
- Problem and requested change: As in F-062, unchanged.

### F-068 - [low] (carries F-063) Prohibited-paths (1) exception edges
- Where: Prohibited-paths (1); S7; "Existing tests TASK-011 touches".
- Problem and requested change: As in F-063 (and F-053, F-058), unchanged. Pull requests 28 and 29 add no pin on compose.yaml.

### F-069 - [low] (carries F-064 (a) to (c)) Traceability
- Where: header, "Task order and timing", TASK-013 Status and TASK-014 Fixed-decisions (komy's stop "of 2026-12-09"); "Drift assessment (5c2df1c to 5f8cca0)"; "Drift assessment (3d1aca6 to 8c5f960)" effect (ii).
- Problem: (a) T-025 dates komy's stop 2026-12-08, and the T-031 evidence (evidence.md lines 369 to 370) itself says the 2026-12-09 wording must not be repeated; the packet repeats it in four places. (b) and (c) as in F-064, unchanged. F-064 (d) is fixed (see the closure table).
- Requested change: As in F-064 (a) to (c).

### F-070 - [low] The 8c5f960 to 1756d3c drift text overstates which pages TASK-016 checked
- Where: "Drift assessment (8c5f960 to 1756d3c)", pull request 28 bullet: "The pages TASK-012 AC2 lists still answer 200 on the copy (I-002 TASK-016 L3: front page and sign-in 200)".
- Problem: TASK-012 AC2 lists /signin/, /learn/sw/, /learn/en/ and /test-phones/ (200 with its password form). The relay record's L3 (sitting.md line 48) checked the front page and /signin/ only. /learn/ and /test-phones/ were not checked after the deploy, and pull request 28 changed seven pages under templates/web/, sign-in among them.
- Why it matters: Small. The packet-only verdict does not depend on it, and TASK-014 AC2's scripted visits will request these pages again, as T-031 did. But the sentence cites evidence for more than it shows.
- Requested change: Say that L3 showed the front page and /signin/ at 200, and that the other pages are seen again in TASK-014's visits. Or add the four TASK-012 AC2 pages to TASK-014 AC1.

### F-071 - [low] Words written as komy's that are the lead's, and a day-0 date listed as a fixed decision before komy gives it
- Where: "Accepted non-blocking uncertainties", readiness-023 bullet ("accepted by komy with handoff v025, receipt user-turn:2026-12-10-approve-i001-v025: \"the day-8 guide is revised before 2026-12-18\""); TASK-014 Fixed-decisions ("the day-0 date (2026-12-11 or later), which komy confirms with the approval of this packet").
- Problem: (1) In MANIFEST.md line 151, komy's words are "Approve (Recommended)" with the four answers. "the day-8 guide is revised before 2026-12-18" is the lead's role-meaning note in the same row, not komy's words, but the packet quotes it under the receipt as if it were. Its date is also stale now that day 8 falls on 2026-12-19 or later. (2) The packet is otherwise careful: the date is "to be confirmed", "the planning team picks no date", and the 2026-12-11 lower bound follows from the review and approval timing, not from a choice. But Fixed-decisions is the field a TASK-014 planner copies as decided, and it lists a decision komy has not yet given. The source of the restart itself is right: sitting.md line 25 records komy's "Add as soon as ready" with "the I-001 8-day test then restarts from that day", and MANIFEST.md line 521 has the same. Note "from that day" against the packet's "after that deploy".
- Why it matters: Small, but a fixed decision must trace to words komy gave. If the approval record does not carry the confirmed date, TASK-014's planner has a fixed decision with no source.
- Requested change: (1) Cite the note as the lead's record of the risk-owner meaning, or quote komy's own words. (2) Keep the day-0 date out of Fixed-decisions until approval, or have the approval row carry komy's confirmed date (or "2026-12-11 or later, as the sitting falls") in words.

## Residual risks named (explanation of the Residual-risks line)
- RISK-013 (logs keep reader addresses longer than 7 days; the hosting company's own logs are accepted with honest disclosure). Acceptance owner: komy, as risk-owner. Receipt user-turn:2026-11-29, as in readiness-023.
- RISK-102 (a log store we control keeps reader addresses beyond 7 days because the timer or settings stop working, or a production host cannot provide time-limited deletion). Acceptance owner: komy, as risk-owner. Receipt user-turn:2026-12-08/Accept RISK-102, unchanged.
- The live planner's exposure stays I-002's (I-002 v018). The packet accepts no risk for it, and none is named here.
- This review names these risks. It accepts none and approves nothing. The new day-0 date is komy's to confirm at approval (F-071).

## Observations (not findings)
- Drift against the clone (check a). HEAD is `ref: refs/heads/main`. refs/heads/main and refs/remotes/origin/main both hold 1756d3c. The HEAD reflog shows 8c5f960 → 593bcaf (fast-forward pull) and then 593bcaf → 1756d3c (fast-forward pull after branch t-033-i002-task015), as the packet says. What I read of the changed paths matches the assessment. farmers.0006 is a RunPython data migration that publishes notice v2.0 (request route text only), with no schema change and no address field. planner.0006 creates LimitsCheckStatus (fingerprint key, passed, checked_at, reason, release) and LimitsCount (day, two counters): no address field. The only new log line is "limits check step %s failed: %s" with the exception class name (apps/planner/apps.py line 154, limitsgate.py line 178). There are no REMOTE_ADDR, META, X-Forwarded or IP-field reads anywhere under apps/planner/. The existing address reads in apps/sms/adapter.py and the stand-ins are outside the diff (apps/sms changed only catalogue.py). apps/core/jobs.py still holds log_age and planner_sweep unchanged, and the drift check's alerts go through the existing `alerts.send` with kinds other than log-age or heartbeat. The path grouping adds up to 40 (14 + 26), and the new test files are present. Nothing I read touches log settings, deploy/server, Caddy, address-bearing stores or the protected tests. Packet-only is the right verdict.
- TASK-016 facts (check b). Each fact in the packet matches sitting.md and T-034: deploy start 16:01:29Z (K7), end 16:07:41Z (K11, the time read after komy's paste, so slightly late and therefore conservative), web and worker created at about 16:01 to 16:02Z, db not recreated (cf9011434b0b, K6 = K14), caddy Up 2 days (K10), host step "Log settings installed", clean-up 0/0, vacuum 0B (K8), .env and app.env fingerprints identical before and after (K3 = K33; the app.env whole-file hash was first recorded at K3, so "unchanged" means across this deploy, not against T-031's 22-line hash), log settings log/panic/terse as nakuru_web (K27), run window 16:14:40Z to 16:14:45Z, plans f0a7a46cb8b1 and 3a56d9b6278b, db 0 ERROR/WARNING/STATEMENT/DETAIL, the 4471 / 2.4001 false stop and komy's "Accept and close (Recommended)". The rejection row the packet cites (19:25:53Z) is MANIFEST.md line 521.
- Day-0/day-8 rule (check c). The rule is consistent. "Task order and timing" defines day 0 as the Africa/Nairobi date of the cut-off and maps "the run's date" in TASK-012 AC4, TASK-014 AC2 and TASK-013 AC1 onto it. The 2026-12-19 earliest day 8 for a 2026-12-11 day 0 appears the same way in the header, the uncertainties, Task order, TASK-013 Status and TASK-014. The T-031 evidence (evidence.md line 377) already reads day 0 as "the Nairobi date of the cut-off", so the claim that it settles F-064 (d) "as the T-031 evidence already read it" holds. The MANIFEST.md rejection-route row 522 says "2026-12-18 or later"; that is the lead's row, and the frozen candidate correctly says 2026-12-19.
- Re-run executability (check d). TASK-014's criteria can be run as written. AC1's "no deployment ... since the deploy that ended 16:07:41Z" is checked against creation times that all come before that end: web and worker about 16:01 to 16:02Z, db 07:33:46Z, caddy 2026-12-08. The entry-name rule (TASK-012's names plus the two planner names) still holds (K32). AC2's old key file (11:08:10Z) exists to be removed. AC3's db count from 07:34:32Z is sound because the db container is continuous since then, and the window stays inside the 5-day journal. The known pre-fix line may by then have rotated to syslog.2.gz, and the "or that it is gone" clause covers that. The one gap is F-065: AC1 does not require the new image ids that TASK-013 AC3 will need.
- komy's decisions (check e). The new date is consistently written as "to be confirmed with the approval". Apart from F-071, I found nothing written as komy's decision that komy has not given. The three carried 2026-12-10 answers and "Add as soon as ready" trace to MANIFEST.md line 151 and sitting.md line 25.
- Carried findings (check f). F-060 to F-063 still make sense against v026 and are restated as F-065 to F-068. F-064 (d) is fixed by the cut-off rule; (a) to (c) are restated as F-069. The packet's note on rare markers (from TASK-016) is a useful addition for the day-8 guide.
- Shape: 4 tasks with 7, 6, 4 and 4 criteria. Each criterion has verification, environment, fixtures, tolerance, method and evidence owner. Blocking questions: none. There are no estimates. Repository, Target-branch and Base-sha are present. The lead should run `pex.sh check-drift I-001` before export, before the repeated TASK-014 sitting, and before TASK-013's planning.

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
| F-057 | 022 | fixed | Closed in pass 023. |
| F-058 | 022 | withdrawn | Closed in pass 023, superseded by F-063. |
| F-059 | 022 | withdrawn | Closed in pass 023, superseded by F-064 (b). |
| F-060 | 023 | withdrawn | Superseded by F-065. The packet now points at the T-031 guide-change list and says the repeated sitting records the new ids, but TASK-013 Status and AC3 are unchanged. The app-image rebuild at the T-034 deploy makes the id record more needed. |
| F-061 | 023 | withdrawn | Superseded by F-066: packet text unchanged; the rule lives only in the T-031 evidence. |
| F-062 | 023 | withdrawn | Superseded by F-067: unchanged. |
| F-063 | 023 | withdrawn | Superseded by F-068: unchanged. |
| F-064 | 023 | withdrawn | Superseded by F-069 for parts (a) to (c). Part (d) is fixed: "Task order and timing" defines day 0 as the Africa/Nairobi date of the sitting's cut-off and applies it to TASK-012 AC4, TASK-014 AC2 and TASK-013 AC1. |

VERDICT: READY WITH ACCEPTED RISKS
