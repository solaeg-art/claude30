# Review - readiness pass 005

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 005
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v005
Candidate-hash: sha256:6e64d84718bb4456e483cdc7bb6cc878f482af97291df2be33920fd4a71395da
Inputs: .discovery/I-003/baselines/handoff/v005 (07-execution-handoff.md, decisions DEC-005, DEC-010, DEC-011, MANIFEST.md); approved parent delivery v001 (06-delivery-map SLICE-001), with requirements v015 and design v006 as cited by the packet; .discovery/I-003/MANIFEST.md (Q-124 to Q-138, Risks, Latest-handoff); charter .discovery/_toolkit/roles/independent-challenger.md; template REVIEW.md; CLAUDE.md; prior reviews reviews/readiness-001.md to readiness-004.md; a read-only look at /home/user/kenya-rentals/.git (HEAD, refs/heads/main, packed-refs). The dispatch carried background text copied from the coordinator session (earlier owner turns and a repository note). This reviewer did not use it. This reviewer has no shell, so it did not recompute the aggregate hash. The hash above is the one in the dispatch, and it matches the MANIFEST.md Latest-handoff entry for handoff v005.
Verdict: READY
Residual-risks: none

Checks that passed:
- Repository and base. The clone's HEAD is refs/heads/main. Both refs/heads/main and refs/remotes/origin/main are 3daa11d6b61ddcdbb0d0b2710a980313233c5462, which equals Base-sha. Target branch main is present. Q-125 is cited with its receipt.
- Questions. The blocking questions list is empty. MANIFEST.md records Q-136, Q-137 and Q-138 as answered by komy (user-turn:2026-12-25/Approve and keep). The packet quotes each one faithfully. Q-119 gates only TASK-004.
- Traceability and size. TASK-001 has 6 criteria and TASK-002 to TASK-004 have 7 each. Every task traces to SLICE-001, its requirements and VER ids. DEC-010, DEC-011, ADR-004, ADR-006, CON-008, NFR-005, D12 and Q-082 to Q-137 are carried where they apply. No source files or estimates are prescribed.
- Arithmetic. M-PASS is 29 of 30 (96.7%). M-FAIL-SHARE is 27 of 30 (90.0%). M-CM is 28 of 30 (93.3%). M-EDGE-95 is 19 of 20 (95.0%). M-EDGE-FAIL is 28 of 30 (93.3%). R-SELECT P1 has 10 + 20 = 30 unique field areas with 29 within 5% (96.7%, PASS). R-SELECT P2 has 12 + 8 = 20 unique genuine readings, so k is 95% of 20 rounded up, which is 19. The duplicate count "10 field areas and 5 field readings" is correct, since the repeated K01-A01 is not a field area.
- Q-137 is applied in the field instructions (TASK-003 Documentation), in S5 and in both tasks' Permissions-and-dependencies, and as a check before use in TASK-004 AC7. The packet also adds email addresses to the list of details to remove. That is stricter than Q-137 and in line with the data handling policy.

The two choices the author asked this pass to confirm:
- K01 and K02 as the one-phone-check homes. Confirmed. This is a way of carrying out Q-136, not a new rule. "Records from the one-phone check" needs some mark on the record, and a fixed label prefix is a plain mark that the person can see. It fits the TASK-001 AC5 label pattern, and the report shows these records apart, by label, so a wrong label can be seen. The one remaining exposure is that the person could type an H label during the check. The field instructions (TASK-003 Documentation) name K01 and K02 for the check, and TASK-004 AC2 requires komy to see the K01 records shown apart. That is enough guard for a trial.
- Stopping when two copies of one record id differ (S6). Confirmed. Q-136 says each record counts once, but it does not say which copy wins when the copies differ. Picking one copy would be a counting choice that belongs to the risk-owner or the product-owner, and S1 forbids quietly changing which records count. A stop with the record id named, and no verdict, decides nothing and returns the case to the lead. One way this stop could be triggered by ordinary field use is raised as F-023.

## Findings

### F-023 - [low] The packet does not say whether a recorded area can be corrected or measured again
- Where: 07-execution-handoff.md "Which records feed the verdicts" (record id never changed; S6 on differing copies); TASK-001 In-scope, AC4, AC5, Blast-radius ("re-measured"); TASK-003 Delegated-choices (record id); TASK-004 AC5 (at least 30 areas)
- Problem:
  - The packet fixes the record id and says that it never changes. It does not say whether the record's content can change. If the app lets the person fix a mistyped tape width after an export, the next export carries a different copy of the same record id. Under S6 the report then gives no verdict, after an ordinary correction.
  - The packet does not say whether one phone can record the same area label (for example H01-A03) twice. If it can, Q-136 counts each record id once, so both records count. A repeat of the same physical area would then count twice toward the SPIKE-001 share and toward the "at least 30 areas" sample in TASK-004 AC5.
- Why it matters: This does not open a counting rule. Q-136 and S1 already settle that every record counts once and that nothing is removed. But the planner has to pick an app behaviour (allow edits or not, refuse a repeated label or not) that decides whether a field day ends in an S6 stop or in a sample padded with repeats.
- Requested change: State that a saved record cannot be edited, so a mistake is handled by a new record or by the stop. State whether a second record with the same home and area label on one phone is refused, or is kept and counted as its own area. If it is kept, also state whether TASK-004 AC5's sample counts distinct area labels. Add a matching case to TASK-001 AC5. If the intended behaviour would change which records count, ask the risk-owner, as was done for Q-136.

### F-024 - [low] Phone P2 in the R-SELECT fixture has no expected verdict, and its second export could not come from the app
- Where: TASK-003 AC4 (R-SELECT, P2-E1 and P2-E2); compare TASK-003 AC2 and "Which records feed the verdicts"
- Problem:
  - The criterion's tolerance asks for exact verdicts. For P2 it gives only "D as the 19th smallest", with no distances and no expected verdict.
  - P2-E1 already exports home H01, so H01 was finished. P2-E2 then holds only 5 of H01's 12 readings, plus a new H01 away reading. An export holds every record on the phone, and records stay after export, so E2 should hold all 12 readings. A finished home's reference is deleted, so no new reading of H01 can be taken after E1.
- Why it matters: The tester has to make up P2's distances and work out the expected result alone, and the fixture tests a pattern the app cannot produce. The report logic under test is still right, so this does not block.
- Requested change: Give P2's expected verdict, or say that it equals a hand computation from the counted readings, as C-RULES does. Either make P2-E2 a shape the app can produce, or say that the fixture is made up on purpose to test removing duplicates.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | TASK-001 still uses made-up plane and position input of known size, with no camera video of a real place (Q-126). Tests are computer-run under Q-133. |
| F-002 | 001 | fixed | TASK-001 AC2 keeps plus or minus 0.01 m² against 12.00 m² and checks display and recording only. "Cannot measure" stays in AC3. |
| F-003 | 001 | fixed | One lister phone records each reference and the others check in against it (Q-127). TASK-004 requires the same lister phone for every home. |
| F-004 | 001 | fixed | The Q-128 inclusion rules are unchanged in the Counting rules and in C-RULES. The counting rules now also list only field-home records, each record id once. |
| F-005 | 001 | fixed | The Q-129 deletions keep their criteria. The lost-phone exposure stays under RISK-013 with S7 (Q-131), and TASK-002 AC7 closes the backup route. |
| F-006 | 001 | fixed | The five AR support states and the Q-130 Google account limit are unchanged in TASK-001 AC1, TASK-004 AC1 and S5. |
| F-007 | 001 | fixed | The boundaries and rounding (Q-128, Q-132) and the M-EDGE fixtures are unchanged in TASK-003 AC5, and the arithmetic was checked again. |
| F-008 | 001 | fixed | Clean-tree-policy cites Q-125 with its receipt, which matches MANIFEST.md. |
| F-009 | 001 | fixed | The history row still states that the clone is shallow, with Base-sha as its boundary. |
| F-010 | 002 | fixed | No criterion needs an emulator. S8 makes an unrunnable computer-run criterion a stop. |
| F-011 | 002 | fixed | The pass rule "below 500 m and below every counted away reading" on unrounded values is unchanged, with C-EDGE-500 and C-EDGE-ROUND. |
| F-012 | 002 | fixed | Each phone's 24 hours run from its own start. An expired home is shown "expired: left out" and is never exported (TASK-002 AC5, TASK-003 AC2, TASK-004 AC4 and AC6). |
| F-013 | 002 | fixed | The one-phone check uses two trial phones (TASK-004 AC2 to AC4). |
| F-014 | 003 | fixed | The build and export routes follow Q-134. They are named in TASK-003 and TASK-004 Permissions-and-dependencies and allowed in S5. |
| F-015 | 003 | fixed | TASK-002 AC7 inspects the built package for exclusion from cloud backup and from device-to-device transfer, for every supported Android version. |
| F-016 | 003 | fixed | Every automated criterion says "computer-run, no device or emulator", and test runners are a delegated choice. |
| F-017 | 003 | fixed | TASK-004 AC4 times A's checks from TA and B's from TB, and Rollout requires at least 25 hours on each phone. |
| F-018 | 003 | fixed | The plain-text run record, with times and exact screen text, is the evidence for screen checks, with no screenshots (Q-134). |
| F-019 | 003 | fixed | Before a new build is installed, the person exports every phone's results and finishes every home (S9, TASK-003 Rollout and Documentation, TASK-004 Rollout). |
| F-020 | 004 | fixed | Q-136 is applied in "Which records feed the verdicts", the Counting rules, S6, TASK-001 AC5, TASK-003 AC4 (R-SELECT, R-CONFLICT) and TASK-004 AC2 to AC6. The check labels K01 and K02 fit the fixed pattern, and H00 and H00b are gone. The related points on corrections and repeats are raised as F-023, and the fixture points as F-024. |
| F-021 | 004 | fixed | The report route of Q-137 (the building session sends the file to komy in the Claude app) is named in S5, in TASK-003 and TASK-004 Permissions-and-dependencies and in TASK-004 AC2, and the option of making the report on a phone is removed. |
| F-022 | 004 | fixed | TASK-003 Documentation lists what the run record must never hold. TASK-004 AC7 has the receiving building session check each run record before use and replace any detail with [REDACTED:personal-data], recording only the count (Q-137). |
