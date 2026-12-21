# Review - readiness pass 033

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 033
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v037
Candidate-hash: sha256:6fb109c294024b12ed940c31452cd50e706412f83deb6de342e6c80427697c4f
Inputs: .discovery/I-002/baselines/handoff/v037/MANIFEST.md and artifacts/07-execution-handoff.md in full (488 lines), compared line by line with handoff/v036's MANIFEST and 07-execution-handoff.md (475 lines). The decision files by hash only: all eleven are byte-identical to v036's (bundle MANIFESTs). Parent hashes for requirements v026, design v015 and delivery v009 are the same in both bundle MANIFESTs. Delivery v009 06-delivery-map.md: a search for "before merge" and "hosted test copy" only, to check F-105 against the unchanged parent. From .discovery/I-002/MANIFEST.md: row 18, rows 140 to 149, the Q-176 and Q-177 rows (373, 374), a search for "sponsor", and the state rows 802 and 803. Charter .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; earlier pass reviews/readiness-032.md in full, for the closure table and the format. Not checked, because I have no shell: the aggregate hash, any `git` command, any CI run. I did not reread the build clone. No rule that depends on it changed between v036 and v037. I did not read I-001's records. The dispatch's description of what changed (Q-177) is the lead's summary. I used it only to know where to look, and checked every point against the frozen files and the MANIFEST row.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-004, RISK-005, RISK-007, RISK-010, RISK-011, RISK-012, RISK-013, RISK-014, RISK-016, RISK-019, RISK-201, RISK-203, RISK-208, RISK-219, RISK-220, RISK-223, RISK-224

(as the packet lists them at line 110; unchanged from v036). komy accepted each of these as risk-owner. This review accepts none of them. The F-104 exposure is now removed by a condition (the hosted-copy hold), so it is not a residual risk.

READY WITH ACCEPTED RISKS. v037 answers all four readiness-032 findings with komy's Q-177. The first answer is a lead-owned hold: nobody updates the hosted test copy from main until TASK-024. It has its own stop (S11) and a check before the sitting (TASK-024 AC1). The second answer is a Swahili reading before each task merges, with a criterion in every task expected to add lines. The third is a corrected delivery-baseline statement with the v009 approval. The fourth is the sponsor's allowance and the stay-on decision, cited to the Q-177 receipt. Nothing outside those answers changed. I found no new defect. Four observations below are for the builder or the lead to settle. This review approves nothing and accepts no risk. The human decision on v037 is komy's.

## What was checked and holds

- **Candidate and parents.** MANIFEST row 149 lists handoff/v037 as the candidate with this hash. Row 148 shows v036 withdrawn. Row 18 and state rows 802 and 803 show the order:
  1. readiness-032 NOT READY on v036 (22:03:40Z);
  2. Q-177 answered (row 374);
  3. v037 frozen (22:05:37Z; state row 22:05:40Z).

  The bundle MANIFEST's parent hashes match packet lines 53 to 55 and are unchanged from v036. I could not recompute the hash.
- **What changed from v036, and nothing else.** Only `07-execution-handoff.md` changed in the bundle. Within it, the changes are:
  - the preface (lines 10 to 32);
  - Clean-tree-policy (line 60): the reading before each merge, and the hosted-copy hold;
  - the closing paragraph of the Q-176 bullet (line 78);
  - the stay-on bullet (line 86), the Wording bullet (line 87) and the Delivery-baseline bullet (line 101);
  - the approvals: v008 marked as invalidated, the new delivery v009 row (line 107), and the sponsor's allowance (line 108);
  - S4 (line 121) and the new S11 (line 128);
  - Task order (line 193);
  - TASK-019: VER-017 added to Verification (line 272), and the new AC7 (line 304);
  - TASK-020 AC4 (line 338);
  - TASK-021: VER-017 added to Verification (line 344), and the new AC7 (line 376);
  - TASK-022: VER-017 added to Verification (line 381), and the new AC7 (line 413);
  - TASK-023 Constraints (line 432);
  - TASK-024 Constraints (line 469) and AC1 (line 481).

  Everything else matches v036 word for word. That includes Prohibited-paths, Build-test-constraints, S1 to S3, S5 to S10, "Planner tests at the base", the standing rules and the fixed decisions. It also includes the residual-risk list and every other field and criterion of TASK-017 to TASK-024. Each task still has 5 to 7 criteria: TASK-019, TASK-021 and TASK-022 now have 7, and TASK-020 still has 5.
- **Q-177 is carried as komy answered it.** Row 374 has three answers. The packet carries each one:
  - "No test-copy updates": the hold in Clean-tree-policy, S11, Task order, and TASK-024's Constraints and AC1;
  - "Before each piece joins": Clean-tree-policy, S4, Wording, and the reading criteria in TASK-019 to TASK-022;
  - "Yes to both": line 86 for stay-on, and line 108 for the sponsor's allowance including the svg line.

  The hold starts at TASK-017 rather than TASK-019. That is wider than F-104 asked, and it is not in conflict with anything.
- **Delivery v009 still agrees.** Its SLICE-009 Includes still says komy reads the new Swahili lines "before merge". Reading each task's lines before that task merges satisfies this for every merge.
- **Q-176 is still carried.** Merges still go in task order as each task passes. There is still one sitting with no I-001 precondition, and the void-run record and the new I-001 day 0 are still there. The new wording does not weaken any of this.

## Findings

None new.

### Observations (builder or lead settles; not findings)
- O-4. TASK-019 AC7 says "every new Swahili wording line". Its list includes the notice, which is an existing entry being changed. TASK-021 AC7 and TASK-022 AC7 say "new or changed". The safe reading, consistent with Q-090, is that a changed Swahili entry counts as new and is read too.
- O-5. Line 87 expects TASK-018 to add no Swahili line. But TASK-018 produces the count's payback, dip, restock and first-year lines word for word (AC1). If the builder puts their Swahili templates into the wording list in TASK-018, rather than in TASK-019, the reading then gates TASK-018's merge (Clean-tree-policy, S4). TASK-018 has no criterion for that reading, and it already has 7. The packet already handles this case through S4, S11 and the Wording bullet, so nothing needs changing. The lead should simply expect that a reading may be needed at TASK-018.
- O-6. The lead checks the hold "before each merge" (line 60). Only komy has console access to the copy (Q-082), so the lead checks through komy or through what the copy shows publicly. The execution-side proof is TASK-024 AC1: the copy still runs 1756d3c before the deploy.
- O-7. Cosmetic: S4's label still reads "(Q-176)" although S4 now also carries Q-177's reading rule. TASK-024's Outcome, Fixed-decisions and AC7 still cite only Q-176 for stay-on, while line 86 cites the Q-177 receipt. Both citations are true. Nothing here is a contradiction.
- O-1 and O-2 (from readiness-031) and the last two bullets of O-3 stand unchanged.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).
> Passes 001 to 029 reviewed SLICE-001 and SLICE-002 packets, now invalidated
> or done (v037 lines 46 to 49). Closures from readiness-032 stand unless noted.
> Line numbers below are v037's.

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | As readiness-032 recorded; SLICE-001 matter. |
| F-002 | 001 | fixed | As readiness-032 recorded. Prohibited-paths unchanged (line 61). |
| F-003 | 001 | fixed | As readiness-032 recorded. |
| F-004 | 001 | fixed | As readiness-032 recorded; TASK-010 done. |
| F-005 | 001 | fixed | As readiness-032 recorded. |
| F-006 | 001 | fixed | As readiness-032 recorded. |
| F-007 | 001 | fixed | As readiness-032 recorded; SLICE-001 matter. |
| F-008 | 001 | fixed | As readiness-032 recorded. TASK-024 Rollback unchanged (line 473). |
| F-009 | 001 | fixed | As readiness-032 recorded. |
| F-010 | 002 | fixed | S10 unchanged (line 127). |
| F-011 | 003 | fixed | As readiness-032 recorded; SLICE-001 matter. |
| F-012 | 003 | fixed | As readiness-032 recorded; SLICE-001 matter. |
| F-013 | 004 | fixed | As readiness-032 recorded. |
| F-014 | 004 | fixed | As readiness-032 recorded. Q-097 in prose (line 100). |
| F-015 | 005 | withdrawn | As readiness-006 recorded. |
| F-016 | 005 | withdrawn | Superseded by F-017. |
| F-017 | 006 | fixed | As readiness-032 recorded. |
| F-018 | 006 | fixed | As readiness-032 recorded; TASK-016 done. |
| F-019 | 007 | fixed | As readiness-032 recorded. |
| F-020 | 007 | fixed | As readiness-032 recorded. |
| F-021 | 007 | fixed | As readiness-032 recorded. |
| F-022 | 008 | withdrawn | As readiness-009 recorded. |
| F-023 | 009 | withdrawn | As readiness-010 recorded. |
| F-024 | 010 | withdrawn | As readiness-011 recorded. |
| F-025 | 010 | fixed | As readiness-032 recorded. |
| F-026 | 011 | fixed | As readiness-032 recorded. |
| F-027 | 012 | fixed | As readiness-032 recorded. |
| F-028 | 012 | fixed | As readiness-032 recorded. |
| F-029 | 013 | fixed | As readiness-032 recorded. |
| F-030 | 013 | fixed | The planner stays on after TASK-024 under the v018 decision, now cited to the Q-177 receipt (line 86; MANIFEST row 374). TASK-024 AC7 is unchanged. |
| F-031 | 013 | fixed | As readiness-032 recorded. |
| F-032 | 013 | fixed | As readiness-032 recorded. TASK-024 AC7 checks one end state, "on". |
| F-033 | 014 | fixed | As readiness-032 recorded. |
| F-034 | 014 | fixed | As readiness-032 recorded. |
| F-035 | 014 | fixed | As readiness-032 recorded. |
| F-036 | 015 | fixed | As readiness-032 recorded. |
| F-037 | 015 | fixed | As readiness-032 recorded. |
| F-038 | 015 | fixed | As readiness-032 recorded. |
| F-039 | 016 | withdrawn | As readiness-017 recorded. |
| F-040 | 016 | withdrawn | Superseded by F-047. |
| F-041 | 017 | fixed | As readiness-032 recorded. |
| F-042 | 017 | fixed | As readiness-032 recorded. |
| F-043 | 017 | fixed | As readiness-032 recorded. |
| F-044 | 017 | fixed | As readiness-032 recorded. |
| F-045 | 017 | fixed | As readiness-032 recorded. |
| F-046 | 017 | fixed | As readiness-032 recorded. S5 unchanged. |
| F-047 | 017 | fixed | As readiness-032 recorded (I-001 run void under Q-176; lines 73, 472, 481). The related exposure from early merges, F-104, is now fixed by the hold. |
| F-048 | 017 | fixed | As readiness-032 recorded. |
| F-049 | 018 | fixed | As readiness-032 recorded. |
| F-050 | 018 | withdrawn | Superseded by F-056. |
| F-051 | 018 | withdrawn | Superseded by F-057. |
| F-052 | 018 | withdrawn | Superseded by F-058. |
| F-053 | 018 | withdrawn | Superseded by F-059. |
| F-054 | 019 | fixed | As readiness-032 recorded; no RISK id, so not accepted-risk. |
| F-055 | 019 | fixed | As readiness-032 recorded. |
| F-056 | 019 | fixed | As readiness-032 recorded. |
| F-057 | 019 | fixed | As readiness-032 recorded. |
| F-058 | 019 | fixed | As readiness-032 recorded. |
| F-059 | 019 | fixed | As readiness-032 recorded. |
| F-060 | 020 | fixed | As readiness-032 recorded. |
| F-061 | 020 | fixed | As readiness-032 recorded. |
| F-062 | 020 | fixed | As readiness-032 recorded. |
| F-063 | 020 | fixed | As readiness-032 recorded. |
| F-064 | 020 | fixed | As readiness-032 recorded. |
| F-065 | 020 | fixed | As readiness-032 recorded. |
| F-066 | 021 | fixed | As readiness-032 recorded; no RISK id, so not accepted-risk. |
| F-067 | 021 | fixed | As readiness-032 recorded. |
| F-068 | 021 | fixed | As readiness-032 recorded. |
| F-069 | 022 | withdrawn | As readiness-029 recorded. |
| F-070 | 022 | withdrawn | As readiness-029 recorded. |
| F-071 | 023 | withdrawn | As readiness-029 recorded. |
| F-072 | 023 | fixed | As readiness-032 recorded. |
| F-073 | 023 | fixed | As readiness-032 recorded. |
| F-074 | 023 | fixed | As readiness-032 recorded. |
| F-075 | 023 | fixed | As readiness-032 recorded. |
| F-076 | 023 | fixed | The Q-090 reading is carried per task before each merge (TASK-019 AC7, TASK-020 AC4, TASK-021 AC7, TASK-022 AC7; S4). |
| F-077 | 023 | fixed | As readiness-032 recorded. |
| F-078 | 024 | fixed | As readiness-032 recorded. |
| F-079 | 024 | fixed | As readiness-032 recorded. |
| F-080 | 024 | fixed | As readiness-032 recorded. |
| F-081 | 024 | fixed | As readiness-032 recorded. |
| F-082 | 025 | fixed | As readiness-032 recorded. |
| F-083 | 025 | fixed | As readiness-032 recorded. |
| F-084 | 025 | fixed | As readiness-032 recorded. |
| F-085 | 025 | fixed | As readiness-032 recorded. |
| F-086 | 026 | fixed | As readiness-032 recorded. |
| F-087 | 026 | fixed | As readiness-032 recorded. |
| F-088 | 026 | fixed | As readiness-032 recorded. |
| F-089 | 027 | fixed | As readiness-032 recorded. |
| F-090 | 027 | fixed | As readiness-032 recorded. |
| F-091 | 027 | fixed | As readiness-032 recorded. |
| F-092 | 028 | withdrawn | As readiness-029 recorded. |
| F-093 | 028 | withdrawn | As readiness-029 recorded. |
| F-094 | 029 | withdrawn | As readiness-030 recorded. |
| F-095 | 029 | withdrawn | As readiness-030 recorded. |
| F-096 | 029 | withdrawn | As readiness-030 recorded. |
| F-097 | 030 | fixed | As readiness-032 recorded. The exception text is unchanged (lines 79 to 83, 143; TASK-019 AC5; S10). The sponsor's allowance now cites the Q-177 receipt (line 108). |
| F-098 | 030 | fixed | As readiness-032 recorded. The suite criteria are unchanged. |
| F-099 | 030 | fixed | As readiness-032 recorded. |
| F-100 | 030 | fixed | As readiness-032 recorded. |
| F-101 | 030 | fixed | The preface (lines 10 to 49) now names v036, readiness-032 and the Q-177 answers. The stale delivery-baseline text is gone (F-106). |
| F-102 | 030 | fixed | Line 110 lists RISK-207 apart from the residual risks, unchanged. |
| F-103 | 030 | fixed | Lines 144 to 151 are unchanged. |
| F-104 | 032 | fixed | Q-177 "No test-copy updates" (row 374). The hold is a lead-owned condition. It runs from the start of TASK-017 until TASK-024 and names I-001, platform fixes, repeat sittings and anyone else (line 60). Stop S11 says execution stops, reports, and komy decides (line 128). TASK-024 AC1 checks that the copy still runs 1756d3c (line 481), and its Constraints name S11 (line 469). The claim that no line reaches a farmer before TASK-024 is now tied to the hold (lines 78, 87). This was option 1 of the requested change. |
| F-105 | 032 | fixed | Q-177 "Before each piece joins". Each task's new Swahili lines are read before that task merges (Clean-tree-policy, S4, Wording). The readings are TASK-019 AC7, TASK-020 AC4 (its own lines plus any TASK-019 line it changes), TASK-021 AC7 and TASK-022 AC7, the last two recording "none" from the wording-list diff when there are none. TASK-017, TASK-018 and TASK-023 are expected to add none, and any line they do add is gated (lines 87, 432; S4, S11). This matches delivery v009's "before merge". See O-4 and O-5. |
| F-106 | 032 | fixed | The Delivery-baseline bullet states the v009 parent, its hash and its approval (line 101). The approvals list adds delivery v009: komy, product-owner and delivery-rep, 18:53:16Z, receipt "Plan v9: Approve, doable (Recommended)" (line 107). v008 is marked invalidated. |
| F-107 | 032 | fixed | Both answers now cite the Q-177 receipt, "Confirm: Yes to both (Recommended)" (MANIFEST row 374): the sponsor's allowance including the svg line (line 108), and stay-on (line 86). komy holds every capacity for I-002 (MANIFEST row 44). |

Verdict: READY WITH ACCEPTED RISKS
