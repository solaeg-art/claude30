# Review - readiness pass 032

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 032
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v036
Candidate-hash: sha256:73588a494de5ff766632e6f4ebde06ebefce87a7a22b0ab99e66be074677aa6e
Inputs: .discovery/I-002/baselines/handoff/v036/MANIFEST.md and artifacts/07-execution-handoff.md in full (475 lines), compared line by line with handoff/v035's MANIFEST and 07-execution-handoff.md (456 lines). The decision files by hash only: all eleven are byte-identical to v035's (bundle MANIFESTs). Delivery v009 06-delivery-map.md lines 1 to 205 and 270 to 384, compared with delivery v008 lines 1 to 201 and 270 to 371, plus a search of both for Q-175, Q-176, I-001 and day 8. Both delivery bundle MANIFESTs: the decision files are identical. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-031.md in full, for the closure table and the format. To check what the packet cites, from .discovery/I-002/MANIFEST.md: rows 18 and 140 to 148; the Approvals rows 172 to 174, 191 and 192; the Q-090, Q-175 and Q-176 rows (286, 371, 372); the reopen row 504; and the state rows 786 to 799. From the build clone /home/user/nakuru-poultry-platform, read-only, file reads and searches only: .github/workflows/check.yml, deploy/server/update.sh, and a search of docs/ for `update.sh`. Not checked, because I have no shell: the aggregate hash, any `git` command, any CI run. I did not read I-001's records. The packet names I-001's re-planning as outside its scope, and those records are not inputs to this gate. The dispatch's description of what changed is the lead's summary. I used it only to know where to look, and checked every point against the frozen files.
Verdict: NOT READY
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-016, RISK-019, RISK-201, RISK-203, RISK-208, RISK-219, RISK-220, RISK-223, RISK-224 (as the packet lists them at line 101; unchanged from v035). The new exposure in F-104 is not among them and has no acceptance.

NOT READY. The timing change komy asked for in Q-176 is carried consistently. It appears in Clean-tree-policy, S4, S7, Task order, every Rollout line, TASK-020 AC4, TASK-024 and delivery v009, and nothing outside Q-176's reach changed. But moving the merges earlier removes a protection v035 had by construction, and v036 does not replace it. In v035, main never held a half-built planner, because all seven tasks merged together after day 8. In v036, main holds the new form and step 1 from TASK-019's merge onward. That state has unread Swahili lines and the old check lists, which the packet itself calls "not safe to put on the hosted copy" (TASK-021). The hosted copy's update script deploys whatever main holds. Only this packet's own tasks are barred from deploying (S4). So the claim that TASK-019's lines "reach no farmer before TASK-024" (line 79) rests on an unstated assumption (F-104, medium). Separately, the packet now lets TASK-019's Swahili lines merge before komy reads them. The approved delivery v009 still says he reads them "before merge" (F-105, medium). Two low findings concern stale or thinly evidenced text (F-106, F-107). Each fix is small, and none needs a new design decision. This review approves nothing and accepts no risk.

## What was checked and holds

- **Candidate and parents.** MANIFEST row 148 lists handoff/v036 as the candidate with this hash. Row 146 shows v035 withdrawn, and row 147 and Approvals row 192 show delivery v009 approved by komy (product-owner, delivery-rep) at 18:53:16Z. The bundle MANIFEST's parent hashes match packet lines 45 to 47. The state rows 795 to 799 show the order:
  1. readiness-031 READY WITH ACCEPTED RISKS on v035;
  2. the Q-176 Gate 5 reopen at 18:50:17Z (row 796; reopen row 504);
  3. delivery v009 frozen and approved;
  4. v036 frozen.

  I could not recompute the hash.
- **What changed from v035, and nothing else.** Only `07-execution-handoff.md` changed in the bundle. Within it, the changes are:
  - the preface;
  - Delivery-baseline (v008 to v009);
  - Clean-tree-policy;
  - the Q-175 bullet, the new Q-176 bullet that replaces the "I-001's test-copy freeze" bullet, and the stay-on, Wording and Delivery-baseline bullets;
  - the sponsor's allowance paragraph;
  - S4 and S7;
  - Task order;
  - the Rollout line of TASK-017 to TASK-023;
  - TASK-020 AC4;
  - in TASK-024: the title, Problem, Outcome, Blast-radius, Fixed-decisions, Constraints, Rollout, Rollback, AC1 and AC7.

  Everything else matches v035 word for word: Prohibited-paths, Build-test-constraints, S1 to S3, S5, S6, S8 to S10, "Planner tests at the base", the standing rules, the fixed decisions, and every other field and criterion of TASK-017 to TASK-024. The residual-risk list is also unchanged. Each task still has 5 to 7 criteria.
- **The timing change is consistent.**
  - **Clean-tree-policy (line 52).** Each of TASK-017 to TASK-023 merges once it passes, with CI green at its own head. TASK-024 starts after TASK-023's merge and the reading. There is no I-001 precondition.
  - **S4 (line 112).** No task but TASK-024 deploys or changes a setting. Nothing merges before passing or out of order. TASK-024 does not start before TASK-023's merge and the reading.
  - **S7 (line 115).** Drift is checked before each task and before the sitting, and only this packet's own merges are allowed.
  - **Task order (line 183)** matches these.
  - **Rollout lines.** Every one says "as soon as it passes, in task order (Q-176)" (lines 205, 242, 279, 315, 350, 386, 422).
  - **TASK-024.** It records that the 2026-12-11 I-001 run is void and that a new day 0 follows the deploy (AC1, line 468). It hands the deploy end time to I-001 (line 459).
  - **Delivery v009** says the same in its standing rule (lines 57 to 65), its Why now (lines 116 to 119), dependency rows 174 and 175, SLICE-009's Rollout and Dependencies (lines 195, 198) and "Questions for komy" (lines 287 to 307).
  - **Q-176 (MANIFEST row 372)** matches the packet's four points.
- **Delivery v009 against v008.** The only changes are these:
  - the I-001 standing rule;
  - the Why now sentence;
  - two SLICE-009 dependency rows;
  - SLICE-009's Actor-outcome parenthesis, Rollout and Dependencies;
  - "Within whatever I-001 window is then open" for SLICE-012's hosted parts and SLICE-013's dependency;
  - "Questions for komy" and "Readiness".

  The slices, links, order and SLICE-009's Includes are otherwise unchanged. Includes still contains the sentence F-105 concerns.
- **TASK-024 is coherent.** In v035, the "unless komy decides otherwise" clauses depended on a stay-on confirmation still to come. v036 drops them because that confirmation is now recorded (Q-176 row; see F-107). The Rollback path is still the switch off first. AC1 adds the void-run record and the deploy end time, and is still checkable in the sitting.
- **The deploy path itself.** `deploy/server/update.sh` runs `git pull --ff-only` on the branch the copy was cloned from (line 13), then migrates and restarts. TASK-024 uses it "as the runbooks at Base-sha describe". S7's check just before the sitting makes main equal TASK-023's merge. So the sitting deploys exactly the finished slice, and CI (check.yml) does not deploy anything. This is also why F-104 matters: any other run of the same script during the build window deploys whatever main holds at that moment.

## Findings

### F-104 - medium - a half-built planner can reach the public hosted copy through any other deploy, and nothing in the packet stops it
- **Where:** v036 Clean-tree-policy (line 52), Q-176 bullet (line 70), Wording (line 79), S4 (line 112), TASK-019 Rollout and Rollback (lines 279, 280), TASK-021 Why-not-smaller (line 341). Delivery v009 dependency row 175.
- **Problem:** From TASK-019's merge until TASK-023's, main holds a partial planner:
  - the new form and step 1 are live in the code;
  - komy has not read the Swahili lines;
  - the check lists and NFR-006 set are not yet rebuilt (TASK-021);
  - the gap and out-of-order paths and the counts are not yet built (TASK-022);
  - the retired machinery is still present (TASK-023);
  - TASK-019's migration, which deletes old-shape plans, is already on main.

  The hosted copy is public with the planner on (v018). Its deploy script deploys main's tip. S4 forbids only "a task other than TASK-024" from deploying. Nothing addresses a deploy of the same copy by anyone else in that window, such as I-001's re-planned work, a platform fix, or a repeat of a guided sitting. Line 79 states as fact that TASK-019's lines "reach no farmer before TASK-024", and line 70 that the tasks "never touch the hosted test copy". Both hold only if nobody else deploys. v035 never needed this assumption, because no SLICE-009 code reached main before all seven tasks were done.
- **Why it matters:**
  - By the packet's own reasoning, that state is not safe on the hosted copy: "Without any one of them, step 1 is not safe to put on the hosted copy" (line 341).
  - Strangers use that copy and may enter real farm details (v018).
  - A deploy there deletes visitors' plans, and the release can only roll forward (line 280).
  - Q-176 asked for the slice to go on the copy "in ONE guided sitting ... as soon as it is built and checked". An accidental partial deploy is the opposite of that decision.
  - This exposure is not among the residual risks, and no one has accepted it.
- **Requested change:** Remove the hidden assumption in one of three ways:
  1. State a condition the lead owns: from the first SLICE-009 merge that changes a page (TASK-019) until TASK-024, no one deploys main to the hosted test copy. That includes I-001 and any platform fix. Add a matching stop: if a hosted deploy becomes necessary or happens in that window, execution stops and reports, and komy decides (for example, switch the planner off first).
  2. Keep TASK-019 to TASK-023 off main until the last of them passes, which is what v035 did. That would need komy's confirmation that it still honours Q-176.
  3. Name the exposure as a residual risk for komy to accept as risk-owner.

  The packet must also make line 79's claim conditional on whichever choice is made. This needs no design change.

### F-105 - medium - the packet lets TASK-019's Swahili lines merge before komy reads them, against the approved delivery map
- **Where:** v036 Wording (line 79), TASK-020 AC4 (line 327), Clean-tree-policy (line 52). Delivery v009 SLICE-009 Includes (line 195): "komy reads the new Swahili lines before merge (the Q-090 practice)".
- **Problem:**
  - In v035, the reading came "before TASK-019 merges", which matched the delivery map. v036 moves it to "within TASK-020, before it merges". So TASK-019's new farmer-facing Swahili lines join main unread.
  - The re-approved delivery v009 kept "before merge" unchanged.
  - Q-176 (MANIFEST row 372) says nothing about the reading. It changes when code joins main, not when the Swahili lines are read.
  - The move is therefore the slicer's own reading, and it conflicts with an approved parent.
  - Q-090 itself (row 286) set no merge timing, so the "before merge" rule exists only in the delivery map.
  - A related narrowing: TASK-020 AC4 covers lines "from TASK-019 and this task". The delivery map says "the new Swahili lines". Any new Swahili line that TASK-021 to TASK-023 add would join main, and reach the hosted copy, without a reading. Before, all seven tasks were built before the reading.
- **Why it matters:** The planner cannot satisfy both the packet and its approved delivery map. Unread lines on main are exactly what F-104's partial deploy would expose.
- **Requested change:** Make the packet and its parent agree. Either:
  - require the reading of TASK-019's new Swahili lines before TASK-019 merges. TASK-019 has room for a seventh criterion. Keep TASK-020 AC4 for TASK-020's own lines and re-reads. Or,
  - have komy confirm explicitly that the delivery map's "before merge" may be read as "before TASK-020 merges and before any hosted deploy". If the map's text must change, that confirmation goes through the owning gate.

  In either case, say whether new Swahili lines from TASK-021 to TASK-023 (if any) are read before TASK-024, or state that none are expected.

### F-106 - low - stale delivery-baseline text, and the delivery v009 approval is missing from the approvals
- **Where:** v036 "Delivery baseline" bullet (line 93); "Approvals and residual-risk acceptance" (lines 96 to 99).
- **Problem:**
  - Line 93 says "Delivery-baseline still names v008. The lead replaces it with the version and hash of the map komy re-approves before this packet is frozen." But Delivery-baseline (line 47) already names v009, and v009 was approved before the freeze (MANIFEST Approvals row 192, 18:53:16Z).
  - The approvals list ends at delivery v008 and never records the v009 approval it relies on.
  - The preface (lines 10 to 12) calls the map only "the re-approved delivery map".
- **Why it matters:** The frozen contract contradicts itself about its own parent. A builder reading line 93 could take the packet for an unfinished draft. The approval trail the packet carries is incomplete.
- **Requested change:** Replace the bullet with a statement of the current parent. Add the delivery v009 approval (hash, komy, product-owner and delivery-rep, 2026-12-11T18:53:16Z, receipt "Plan v9: Approve, doable (Recommended)") to the approvals list.

### F-107 - low - the sponsor's allowance and the stay-on confirmation are recorded as given on thin evidence
- **Where:** v036 lines 78 and 99. MANIFEST Q-176 row 372 ("Earlier at the same approval: sponsor allows the listed test changes, planner stays on after the sitting"). Delivery v009 lines 299 to 301.
- **Problem:**
  - v035 asked for both explicitly at approval, with the allowance from komy as sponsor (v035 line 80). v036 drops the ask and treats both as given.
  - The only record is a note inside the Q-176 row. Its receipt cites only the Q-176 answers ("install the planner and dont wait for 8 days. Don't wait: Yes, planner first. Sitting: One sitting"). The note also places both answers within the approval of v035, which komy then declined as written (row 796).
  - No Approvals row records either answer in the sponsor capacity.
  - komy approved delivery v009, which repeats the statement, but only as product-owner and delivery-rep.
- **Why it matters:** Under CON-001, ADR-018 and DEC-025, the packet's whole test list depends on the sponsor's allowance. The stay-on decision sets TASK-024's end state (AC7).
- **Requested change:** Cite a receipt for each answer. Otherwise, have the lead put both to komy again, as sponsor and as risk-owner and data-owner, when he approves v036, and say so in the packet. The list of test changes is identical to v035's, so the content needs no change.

### Observations carried from readiness-031
- O-1 (drawing tests in `tests/test_planner_rules.py`) and O-2 (the kept link test's page rules apply to the new step 1) stand unchanged. v036 changes nothing they concern.
- O-3, first bullet, is superseded. The reading now gates TASK-020's merge and TASK-024, not TASK-019's merge (see F-105). The other two O-3 bullets stand.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).
> Passes 001 to 029 reviewed SLICE-001 and SLICE-002 packets, now invalidated
> or done (v036 lines 38 to 41). Closures from readiness-031 stand unless noted.
> Line numbers below are v036's.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-031 recorded; SLICE-001 matter. |
| F-002 | 001 | fixed | As readiness-031 recorded. v036 changes no compose, environment or settings file (Prohibited-paths, line 53, unchanged). |
| F-003 | 001 | fixed | As readiness-031 recorded. |
| F-004 | 001 | fixed | As readiness-031 recorded; TASK-010 done. |
| F-005 | 001 | fixed | As readiness-031 recorded. |
| F-006 | 001 | fixed | As readiness-031 recorded. |
| F-007 | 001 | fixed | As readiness-031 recorded; SLICE-001 matter. |
| F-008 | 001 | fixed | As readiness-031 recorded. TASK-024 Rollback names the switch off and 1756d3c (line 460). |
| F-009 | 001 | fixed | As readiness-031 recorded. |
| F-010 | 002 | fixed | S10 is carried unchanged (line 118). |
| F-011 | 003 | fixed | As readiness-031 recorded; SLICE-001 matter. |
| F-012 | 003 | fixed | As readiness-031 recorded; SLICE-001 matter. |
| F-013 | 004 | fixed | As readiness-031 recorded. |
| F-014 | 004 | fixed | As readiness-031 recorded. komy's Q-097 acceptance is in prose (line 92). |
| F-015 | 005 | withdrawn | As readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017. |
| F-017 | 006 | fixed | As readiness-031 recorded. |
| F-018 | 006 | fixed | As readiness-031 recorded; TASK-016 done. |
| F-019 | 007 | fixed | As readiness-031 recorded. |
| F-020 | 007 | fixed | As readiness-031 recorded. |
| F-021 | 007 | fixed | As readiness-031 recorded. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-031 recorded. |
| F-026 | 011 | fixed | As readiness-031 recorded. |
| F-027 | 012 | fixed | As readiness-031 recorded. |
| F-028 | 012 | fixed | As readiness-031 recorded. |
| F-029 | 013 | fixed | As readiness-031 recorded. |
| F-030 | 013 | fixed | As readiness-031 recorded. v036 leaves the planner on after TASK-024 under the v018 decision, recorded as confirmed with Q-176 (lines 78, 459, AC7). The evidence for that confirmation is F-107. |
| F-031 | 013 | fixed | As readiness-031 recorded. |
| F-032 | 013 | fixed | As readiness-031 recorded. TASK-024 AC7 checks one end state, now fixed as "on". |
| F-033 | 014 | fixed | As readiness-031 recorded. |
| F-034 | 014 | fixed | As readiness-031 recorded. |
| F-035 | 014 | fixed | As readiness-031 recorded. |
| F-036 | 015 | fixed | As readiness-031 recorded. |
| F-037 | 015 | fixed | As readiness-031 recorded. |
| F-038 | 015 | fixed | As readiness-031 recorded. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-031 recorded. |
| F-042 | 017 | fixed | As readiness-031 recorded. |
| F-043 | 017 | fixed | As readiness-031 recorded. |
| F-044 | 017 | fixed | As readiness-031 recorded. |
| F-045 | 017 | fixed | As readiness-031 recorded. |
| F-046 | 017 | fixed | As readiness-031 recorded. v036 allows no compose change (S5, unchanged). |
| F-047 | 017 | fixed | The I-001 window it concerned no longer needs protecting: komy stopped I-001's 2026-12-11 run and made it void (Q-176, MANIFEST rows 372 and 504). TASK-024 records this and hands its deploy end time to I-001 for a new day 0 (lines 459, 468). The different exposure the earlier merges create is F-104. |
| F-048 | 017 | fixed | As readiness-031 recorded. |
| F-049 | 018 | fixed | As readiness-031 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056. |
| F-051 | 018 | withdrawn | Superseded by F-057. |
| F-052 | 018 | withdrawn | Superseded by F-058. |
| F-053 | 018 | withdrawn | Superseded by F-059. |
| F-054 | 019 | fixed | As readiness-031 recorded; no RISK id, so not accepted-risk. |
| F-055 | 019 | fixed | As readiness-031 recorded. |
| F-056 | 019 | fixed | As readiness-031 recorded. |
| F-057 | 019 | fixed | As readiness-031 recorded. |
| F-058 | 019 | fixed | As readiness-031 recorded. |
| F-059 | 019 | fixed | As readiness-031 recorded. |
| F-060 | 020 | fixed | As readiness-031 recorded. |
| F-061 | 020 | fixed | As readiness-031 recorded. |
| F-062 | 020 | fixed | As readiness-031 recorded. |
| F-063 | 020 | fixed | As readiness-031 recorded. |
| F-064 | 020 | fixed | As readiness-031 recorded. |
| F-065 | 020 | fixed | As readiness-031 recorded. |
| F-066 | 021 | fixed | As readiness-031 recorded; no RISK id, so not accepted-risk. |
| F-067 | 021 | fixed | As readiness-031 recorded. |
| F-068 | 021 | fixed | As readiness-031 recorded. |
| F-069 | 022 | withdrawn | As readiness-029 recorded. |
| F-070 | 022 | withdrawn | As readiness-029 recorded. |
| F-071 | 023 | withdrawn | As readiness-029 recorded. |
| F-072 | 023 | fixed | As readiness-031 recorded. |
| F-073 | 023 | fixed | As readiness-031 recorded. The old bands and engine are retired by TASK-019 and TASK-023 under ADR-016 (5) and ADR-018. |
| F-074 | 023 | fixed | As readiness-031 recorded. |
| F-075 | 023 | fixed | As readiness-031 recorded. |
| F-076 | 023 | fixed | The Q-090 reading is still carried for new Swahili lines (TASK-020 AC4). Its timing against merges is now F-105. |
| F-077 | 023 | fixed | As readiness-031 recorded. |
| F-078 | 024 | fixed | As readiness-031 recorded. |
| F-079 | 024 | fixed | As readiness-031 recorded. The limits gate it concerned is retired by TASK-023. |
| F-080 | 024 | fixed | As readiness-031 recorded. |
| F-081 | 024 | fixed | As readiness-031 recorded. |
| F-082 | 025 | fixed | As readiness-031 recorded. |
| F-083 | 025 | fixed | As readiness-031 recorded. |
| F-084 | 025 | fixed | As readiness-031 recorded. |
| F-085 | 025 | fixed | As readiness-031 recorded. |
| F-086 | 026 | fixed | As readiness-031 recorded. |
| F-087 | 026 | fixed | As readiness-031 recorded. |
| F-088 | 026 | fixed | As readiness-031 recorded. |
| F-089 | 027 | fixed | As readiness-031 recorded. |
| F-090 | 027 | fixed | As readiness-031 recorded. |
| F-091 | 027 | fixed | As readiness-031 recorded. |
| F-092 | 028 | withdrawn | As readiness-029 recorded. |
| F-093 | 028 | withdrawn | As readiness-029 recorded. |
| F-094 | 029 | withdrawn | As readiness-030 recorded (moot: TASK-016 done; the limits-gate display it concerned is retired by TASK-023). |
| F-095 | 029 | withdrawn | As readiness-030 recorded (moot for the same reason). |
| F-096 | 029 | withdrawn | As readiness-030 recorded (moot: the citations were in v032's TASK-016). |
| F-097 | 030 | fixed | As readiness-031 recorded. The exception text is unchanged in v036 (lines 71 to 75, 133; TASK-019 AC5; S10). The sponsor's allowance is now recorded as given (line 99); its evidence is F-107. |
| F-098 | 030 | fixed | As readiness-031 recorded. The suite and kept-test criteria at each head are unchanged. With merges task by task, they now also gate each merge (S4). |
| F-099 | 030 | fixed | As readiness-031 recorded; TASK-022 AC1 and TASK-019 AC3 unchanged. |
| F-100 | 030 | fixed | As readiness-031 recorded. CON-006 is at lines 56 and 162, in TASK-019's Constraints, and in TASK-023's Links and Constraints. The partial citations are unchanged. |
| F-101 | 030 | fixed | The preface (lines 10 to 41) names v033, v034 and v035 and why each did not go ahead. It lists what v036 changes for Q-176 and the readiness-030 answers it carries. The stale line 93 is F-106. |
| F-102 | 030 | fixed | Line 101 lists RISK-207 apart from the residual risks, unchanged. |
| F-103 | 030 | fixed | Lines 134 to 141 are unchanged from v035, and TASK-019's Delegated-choices and AC2 are unchanged. |
| F-104 | 032 | open | New in this pass (medium). |
| F-105 | 032 | open | New in this pass (medium). |
| F-106 | 032 | open | New in this pass (low). |
| F-107 | 032 | open | New in this pass (low). |

Verdict: NOT READY
