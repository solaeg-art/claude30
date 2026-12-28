# Review - readiness pass 006

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 006
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v006
Candidate-hash: sha256:bec5fc7eaf31a76d63de07d32d771b0bf4d5d4edba691c396761ca9c9e7ae77f
Inputs: .discovery/I-003/baselines/handoff/v006 (artifacts/07-execution-handoff.md, decisions DEC-011, DEC-014, DEC-015, DEC-016, MANIFEST.md); approved parent delivery v002 (06-delivery-map, SLICE-001 and the PQ-159 to PQ-161 rows), as cited by the packet; .discovery/I-003/MANIFEST.md (Repository, Approvals, Questions Q-115 to Q-160, Risks, Decisions, Transition log); charter .discovery/_toolkit/roles/independent-challenger.md; template REVIEW.md; CLAUDE.md; .discovery/_toolkit/SYSTEM.md (drift check line); scripts/pex/pex.sh and verify-handoff.sh (searched only for how Base-sha is checked); prior reviews reviews/readiness-001.md to readiness-005.md; a read-only look at /home/user/kenya-rentals/.git (HEAD, refs/heads/main, refs/remotes/origin/main, shallow). The dispatch carried background text copied from the coordinator session (earlier owner questions and answers). This reviewer did not use it, and relied on the same answers only as MANIFEST.md records them. This reviewer has no shell, so it did not recompute the aggregate hash. The hash above is the one in the dispatch. It matches the MANIFEST.md Latest-handoff entry and the Baselines row for handoff v006.
Verdict: READY
Residual-risks: none

Checks that passed:
- Repository and base. The clone's HEAD is refs/heads/main. Both refs/heads/main and refs/remotes/origin/main are a1048ee22c45f8b44c8e89f1406275e53667a2df, which equals the packet's Base-sha. The clone is shallow, as the packet says. Target branch main and Q-125 are cited with the receipt. pex.sh compares the drift check against the packet's Base-sha. Note for the lead, not a finding on the candidate: the MANIFEST.md "Repository" section still shows Base-sha 3daa11d. If that field is meant to follow the current packet, pex.sh should update it.
- Questions. The blocking list is empty. Q-159 (option C) and Q-160 (Kenya chooses the lister phone, week not given) are answered in MANIFEST.md and quoted faithfully. Q-160's open week gates only TASK-006's field steps, which is non-blocking. Q-117, Q-148 and Q-151 are still open, and none of them bears on a check-in-only trial with no applicant, size or measuring condition.
- Owner answers. The packet sorts the old answers into "still hold" and "no longer apply" correctly against Q-146, DEC-014, DEC-015 and DEC-016. The narrowing of Q-130 (no AR services) and the dropping of Q-143's architect role remove permissions and add none, so they need no new owner answer.
- Traceability and size. TASK-005 and TASK-006 have 7 criteria each. Both trace to SLICE-001, FR-029 and VER-044/VER-059, and TASK-006 also traces to VER-104. Every SLICE-001 link in delivery v002 (OUTCOME-001, FR-029, CON-008, RISK-013, RISK-018, RISK-104, RISK-123, ADR-006, DEC-015, DEC-016) is carried. The delivery map's Not-applicable list (ADR-002, ADR-004, RISK-017 and others) is respected: no hold, size or product screen enters. No source files or estimates are prescribed. Removing the measuring code, or leaving it unreachable, is correctly left to the planner, with AC2 and AC3 as the checks.
- Counting rules. They are unchanged from v005 except for the deciding record (DEC-016 (b)). C-PASS's "19th smallest" matches 10 homes x 2 genuine readings = 20, k = 95% of 20 rounded up = 19. C-EDGE-500 (505.0 m, FAIL) and C-EDGE-ROUND (499.6 m, PASS) follow the unrounded below-500 m rule. The AC4 (d) expiry times follow the F-012 reading (lister from T, checking side from T+3 h).
- Data handling. Build-test constraint (10), S3, TASK-006 Constraints and AC7 keep the evidence numbers-only and the person unnamed. The Q-137 receiving-session check is the owner-approved route.
- Risks. RISK-013, RISK-018, RISK-104 and RISK-123 are named with risk-owner as acceptance owner. MANIFEST.md records komy's acceptance of each. The lost-phone and never-reopened exposures are tied to RISK-013 with S7 (Q-131, Q-140). Execution accepts nothing.

## Findings

### F-025 - [low] Reading R-A changes which records count, but has no register id and no stated fallback
- Where: 07-execution-handoff.md "Which records feed the verdict" (reading R-A); TASK-005 Fixed-decisions and AC6 (earlier-build fixture); TASK-006 AC6 Tolerance ("new-build records only") and Open-questions
- Problem: R-A says that the field verdict counts only records made by the TASK-005 build, and that 0.1.0 or 0.1.1 records are shown apart. It is described as "no new business rule", to be confirmed by komy at handoff approval. It is not in the MANIFEST.md question register. Both tasks already build it into a criterion. Which records count was a risk-owner and product-owner question last time (Q-136). This reading is narrow and well argued, but it is still a counting choice.
- Why it matters: If komy approves the handoff with a short wording, nothing records that R-A itself was confirmed. If komy declines it, two criteria have to change, and the packet does not say what applies instead. This does not block, because the field instructions already have field homes recorded on the new build only.
- Requested change: Register R-A as a non-blocking question (product-owner, and risk-owner as for Q-136) so the answer carries a receipt. Say in the packet that declining it means a new handoff version, not a choice for the planner.

### F-026 - [low] Expected results point to the invalidated handoff v005
- Where: TASK-005 AC4 ("against the same made-up inputs as handoff v005 TASK-002 AC1 to AC6") and AC6 ("gives the handoff v005 results on the check-in fixtures", and C-PASS "D as each phone's 19th smallest, the at-the-home distance rounded up" with no values)
- Problem: AC4 restates its inputs, so it stands on its own. For C-PASS and C-FAIL, AC6 gives no numbers, and points only to a baseline MANIFEST.md marks invalidated. In practice the values sit in the fixture files and tests committed at Base-sha a1048ee. The packet does not say that this is where the oracle lives.
- Why it matters: The tester has to find the expected per-phone D values in an invalidated packet, or trust the tests being changed in the same task. A builder who edits a fixture while narrowing the report could then also move its expected value without anyone noticing.
- Requested change: Pin the check-in fixtures C-PASS, C-FAIL, C-EDGE-500, C-EDGE-ROUND and C-RULES, with their expected outputs, to their content at Base-sha. Say that their inputs and expected verdicts stay unchanged, apart from removing any SPIKE-001 line. Or restate the C-PASS values.

### F-027 - [low] "Taking-part phone" leaves open whether all four named phones must take part
- Where: TASK-006 AC1 ("each phone named in Q-145 that takes part"), AC6 ("each other taking-part phone"), Smallest-viable-slice ("every other named phone"), S10; MANIFEST.md Q-145 ("plus a spare Infinix"); delivery v002 SLICE-001 (field day "with the Tecno Spark, Samsung Galaxy A15, Samsung Galaxy S23 Ultra and the spare Infinix")
- Problem: Q-145 calls the Infinix a spare. Q-160 lets the person in Kenya choose the lister phone. The delivery map and S10 imply that all four phones take part, but AC1 and AC6 use the looser "taking-part". The packet also does not say whether a phone that stops part-way through the field day (battery, crash) is an S10 case or simply has fewer counted readings.
- Why it matters: SPIKE-003 passes only when every checking-in phone passes on its own, so the number of checking-in phones changes the verdict. The person could leave the spare out, or drop a phone mid-day, and the verdict would rest on a sample the owner did not choose.
- Requested change: State that all four phones named in Q-145 take part, one as the lister and three checking in. State that a phone that cannot finish the field day is an S10 case for komy, not a quiet change to the sample.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Camera test data no longer arises. Measuring is removed by Q-146 and DEC-015, and Q-126 is listed as no longer applying. Check-in tests still use made-up coordinates far from any Kenyan home (TASK-005 AC4). |
| F-002 | 001 | fixed | No area display or "cannot measure" criterion remains. TASK-005 AC2, AC3 and AC7 require zero measuring items. |
| F-003 | 001 | fixed | One lister phone records each reference, and the others check in against it (Q-127). The person chooses which phone, and it is the same for every home (Q-160, TASK-006 AC6). |
| F-004 | 001 | fixed | The Q-128 inclusion rules are carried unchanged in "Counting rules for SPIKE-003" and tested by C-RULES (TASK-005 AC6). |
| F-005 | 001 | fixed | The Q-129 deletions are re-proven on the new build (TASK-005 AC4 (b) to (d)) and in the field (TASK-006 AC2, AC4). The lost-phone exposure stays under RISK-013 with S7. |
| F-006 | 001 | fixed | The AR support states are gone with AR. TASK-005 AC2 and AC3 require no ARCore entry and no AR line, and Q-130 is narrowed to the location-faking app only. |
| F-007 | 001 | fixed | The measuring boundaries no longer apply. The check-in boundaries (unrounded compare, below 500 m) keep C-EDGE-500 and C-EDGE-ROUND. |
| F-008 | 001 | fixed | Clean-tree-policy cites Q-125 with its receipt, which matches MANIFEST.md. |
| F-009 | 001 | fixed | The history row states that the clone is shallow, with Base-sha resting on the refs. This was confirmed in the clone. |
| F-010 | 002 | fixed | Every automated criterion is computer-run with no device or emulator, and S8 covers one that cannot be run. |
| F-011 | 002 | fixed | The pass rule "below 500 m and below every counted away reading" on unrounded values is unchanged. |
| F-012 | 002 | fixed | Each phone's 24 hours run from its own last reading (AC4 (d), TASK-006 AC4), and expired homes are never exported. |
| F-013 | 002 | fixed | The one-phone check uses two phones (TASK-006 AC2 to AC4). |
| F-014 | 003 | fixed | The Q-134 file routes are in Build-test constraint (7), S5 and TASK-006 Permissions-and-dependencies. |
| F-015 | 003 | fixed | TASK-005 AC2 inspects the built package for exclusion from backup and transfer, for every supported Android version. |
| F-016 | 003 | fixed | Every automated criterion says "computer-run, no device or emulator", and test runners are delegated. |
| F-017 | 003 | fixed | TASK-006 AC4 times A from TA and B from TB, and Rollout requires at least 25 hours on each phone. |
| F-018 | 003 | fixed | The plain-text run record is the evidence for screen checks, with no screenshots (Q-134, TASK-006 In-scope (4)). |
| F-019 | 003 | fixed | Each phone exports and finishes every home before a new build, now including the step from 0.1.1 to the new build (TASK-005 Migration, TASK-006 AC1 and Migration). |
| F-020 | 004 | fixed | Q-136 is applied in "Which records feed the verdict", S6 and TASK-005 AC6 (selection and conflict fixtures), with K01 and K02 for the check. The earlier-build reading is raised separately as F-025. |
| F-021 | 004 | fixed | The Q-137 report route is in S5, Build-test constraint (7) and TASK-006 AC5. |
| F-022 | 004 | fixed | TASK-005 Documentation (4) lists what the run record must never hold, and TASK-006 AC7 has the receiving session check and redact it before use. |
| F-023 | 005 | fixed | The editable value at issue was the typed tape size, which Q-146 removed. Check-in readings hold only app-made values, and the record id never changes. Repeating an exported label is forbidden in the instructions (Documentation (12), Q-141 (2)), and two differing copies stay stop S6. |
| F-024 | 005 | fixed | The R-SELECT P2 fixture belonged to the measuring and check-in mix and is gone. TASK-005 AC6 now asks for a check-in selection fixture with exact counts that can be worked out from the fixture itself. The pinning of the remaining expected results is raised as F-026. |
