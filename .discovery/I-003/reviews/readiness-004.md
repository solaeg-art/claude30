# Review - readiness pass 004

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 004
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v004
Candidate-hash: sha256:a18bfbf99c54016a293186f6598c600a3a68b459258140033b2e043987614d30
Inputs: .discovery/I-003/baselines/handoff/v004 (07-execution-handoff.md, decisions DEC-005, DEC-010, DEC-011, MANIFEST.md); approved parent delivery v001 (06-delivery-map SLICE-001), with requirements v015 and design v006 as cited by the packet; .discovery/I-003/MANIFEST.md (Profile, Q-124 to Q-135, Risks, Latest-handoff, execution handoff receipts); charter .discovery/_toolkit/roles/independent-challenger.md; template REVIEW.md; CLAUDE.md; prior reviews reviews/readiness-001.md, readiness-002.md and readiness-003.md; a read-only look at /home/user/kenya-rentals/.git (HEAD, refs/heads/main, packed-refs, shallow). The dispatch carried background text copied from the coordinator session. This reviewer did not use it. This reviewer has no shell, so it did not recompute the aggregate hash. The hash above is the one in the dispatch, and it matches the MANIFEST.md Latest-handoff entry for handoff v004.
Verdict: NOT READY
Residual-risks: none

Checks that passed:
- Repository and base. The clone's HEAD is refs/heads/main, and both it and refs/remotes/origin/main are 3daa11d6b61ddcdbb0d0b2710a980313233c5462. That equals Base-sha. `.git/shallow` lists the same commit as the boundary, as the packet says. Target branch main is present.
- Questions. The blocking questions list is empty. MANIFEST.md records Q-134 and Q-135 as answered with komy's receipts (user-turn:2026-12-25/Approve and keep), and the packet quotes them correctly. Q-119 gates only TASK-004.
- Traceability. Each task has 6 or 7 criteria and traces to SLICE-001, its requirements and VER ids. DEC-010, DEC-011, ADR-004, ADR-006, CON-008, NFR-005, D12 and Q-082 to Q-135 are carried where they apply. No source files or estimates are prescribed.
- The fixes for readiness-003 are in the packet, and each matches its owner answer. See the closure table.
- The arithmetic from earlier passes is unchanged, and the new criteria add no new numbers.

## Findings

### F-020 - [medium] The packet does not say which records the field verdicts count. Check-phase records and repeated exports would both reach the report
- Where: 07-execution-handoff.md: TASK-003 Outcome and AC2 (each export "holds every record of TASK-001 and of the finished home"); Counting rules; TASK-004 AC2 to AC6, Rollout; S1; S9; Q-134 ("exports and finishes every home before installing a new build"); TASK-001 AC5 (fixed label pattern)
- Problem:
  - An export holds every record stored on the phone, and records stay after export. The packet includes no step that clears them.
  - The one-phone check leaves records on the trial phones: the AC2 measured area, and home H00 with its inside, entrance and mock-flag readings. Unless the app was reinstalled, those records are still on the phones on the field days. Each field-day export would then include them, plus the records of any earlier field day.
  - At least two exports per phone are expected: the check and the two field days, plus the export Q-134 asks for before any new build. Q-134 makes reinstalling the path when a new build cannot update in place. When a build does update in place, the old records stay and are exported again.
  - The Counting rules do not say whether one-phone-check records count toward SPIKE-001 or SPIKE-003. They also do not say whether a record that appears in more than one export file counts once. TASK-004 AC5 and AC6 say only "the export files of the field days".
  - Smaller point: AC4 uses the home label "H00b". TASK-001 AC5 refuses any label outside the fixed pattern, and the packet's only examples are H01 and H01-A03. Whether H00 and H00b fit that pattern is left open.
- Why it matters: The tester's choice decides which areas and readings count. One option counts the check records and double-counts records from repeated exports. The other drops them. A mixed set changes the SPIKE-001 share within 5% and the k-th smallest distance in SPIKE-003, so it can flip a verdict. The pass lines belong to the risk-owner and the product-owner, and S1 forbids any later change to which areas count. Neither the planner nor the tester should decide this.
- Requested change: State which records feed the SPIKE-001 and SPIKE-003 verdicts. For example: only field-day homes and areas, with the one-phone-check labels left out by name. Also state that a record appearing in more than one export file counts once, and say what identifies a record. Make the check labels fit the fixed label pattern. Add a TASK-003 report fixture with overlapping exports and a check-phase home, and give its expected counts. If the check records should count, that is an owner question for the risk-owner and the product-owner, recorded like Q-128.

### F-021 - [low] The packet names no route for the report to reach komy's tablet, and S5 treats any route not named as a stop
- Where: TASK-003 Delegated-choices ("whether the report is made by the building team from the files or on a phone"), Permissions-and-dependencies; TASK-004 AC2 ("komy opens the report made from it on her Android tablet"), AC5, AC6; S5 ("Any other use of these accounts or routes is S5")
- Problem: Q-134 names two routes. Builds go to komy through the private kenya-rentals repository. Exports go from the person to komy by WhatsApp or email, and then to a building session. Neither route covers the report. If the building team makes the report, it must travel from a building session to komy's tablet. If a phone makes it, it must travel from the phone to komy. S5 allows only the named routes, and its last sentence makes any other use a stop.
- Why it matters: The report on komy's tablet is part of TASK-004 AC2, which gates the field days. With no named route, the tester either stops under S5 or picks a route. One possible pick is putting the report in kenya-rentals, which is the same repository as the builds but a use that S5 does not allow.
- Requested change: Name the route for the report. If komy downloads it from the private kenya-rentals repository like the builds, add it to the allowed routes in S5 and in TASK-003 Permissions-and-dependencies. The report holds numbers only, so this needs no new data-owner answer unless a new service or account is involved.

### F-022 - [low] The run record is free text, but the field instructions do not say what must stay out of it, and nothing checks it before it reaches a building session
- Where: TASK-003 Documentation ("what to write in the run record at each step (plain text, no screenshots, Q-134)"); TASK-004 Delegated-choices (run record layout), Constraints, AC7; Build-test-constraints (the Kenya person's name and contact details "never appear in evidence or model context")
- Problem:
  - The person writes the run record by hand and sends it to komy, and komy passes it to a building session. The instructions cover the format: plain text, time and exact screen text. They do not tell the person to leave out names, street or estate names, directions or other place descriptions, phone numbers, and the WhatsApp or email details the file travels with.
  - The only check is TASK-004 AC7. It inspects the evidence after it has been filed, so by then the run record has already entered model context.
- Why it matters: This is a sensitive slice. A run record of the kind "measured the flat on X road" would put a home location into model context. The packet says that must never happen (D12, Q-115, Q-129). AC7 would find it, but only after the exposure.
- Requested change: Add to the field instructions what the run record must not contain: only fixed labels, times and screen text. Add a check that the run record holds none of those items before it is passed to a building session, and name who does that check. That is komy, or the tester as the first reader with the item written [REDACTED:personal-data]. No new owner decision is needed, because the data handling policy already sets the rule.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | TASK-001 still uses made-up plane and position input of known size, with no camera video of a real place (Q-126). Tests are computer-run under Q-133. |
| F-002 | 001 | fixed | TASK-001 AC2 keeps plus or minus 0.01 m² against 12.00 m² and checks display and recording only. "Cannot measure" stays in AC3. |
| F-003 | 001 | fixed | One lister phone records each reference and the others check in against it (Q-127). TASK-004 requires the same lister phone for every home. |
| F-004 | 001 | fixed | The inclusion rules of Q-128 are unchanged in the Counting rules and in C-RULES. F-020 raises a separate question: which export records feed the verdicts. |
| F-005 | 001 | fixed | The Q-129 deletions keep their criteria. The lost-phone exposure stays under RISK-013 with S7 (Q-131), and the backup route is now closed by TASK-002 AC7. |
| F-006 | 001 | fixed | The five AR support states and the Q-130 Google account limit are unchanged in TASK-001 AC1, TASK-004 AC1 and S5. |
| F-007 | 001 | fixed | The boundaries and rounding (Q-128, Q-132) and the M-EDGE fixtures are unchanged in TASK-003 AC5. |
| F-008 | 001 | fixed | Clean-tree-policy cites Q-125 with its receipt, which matches MANIFEST.md. |
| F-009 | 001 | fixed | The History row still states that the clone is shallow, with Base-sha as its boundary, and this pass confirmed `.git/shallow`. |
| F-010 | 002 | fixed | No criterion needs an emulator. S8 makes an unrunnable computer-run criterion a stop. |
| F-011 | 002 | fixed | The pass rule "below 500 m and below every counted away reading" on unrounded values, with C-EDGE-500 and C-EDGE-ROUND, is unchanged. |
| F-012 | 002 | fixed | Each phone's 24 hours run from its own start. An expired home is shown "expired: left out" and is never exported (TASK-002 AC5, TASK-003 AC2, TASK-004 AC4 and AC6). |
| F-013 | 002 | fixed | The one-phone check uses two trial phones (TASK-004 AC2 to AC4). |
| F-014 | 003 | fixed | The build and export routes follow Q-134 exactly. They are named in TASK-003 and TASK-004 Permissions-and-dependencies and allowed in S5, and the hosting choice is no longer delegated. The report's own route is a narrower gap, raised as F-021. |
| F-015 | 003 | fixed | TASK-002 AC7 inspects the built package's merged manifest and its backup and data-extraction rules. It covers cloud backup and device-to-device transfer for every supported Android version, runs on the computer, and cites Q-129 and Q-130. |
| F-016 | 003 | fixed | "On the JVM" is gone. Every automated criterion says "computer-run, no device or emulator", and test runners are a delegated choice. That keeps the React Native and Expo option open. |
| F-017 | 003 | fixed | TASK-004 AC4 times A's checks from TA and B's from TB, and Rollout requires at least 25 hours on each phone. |
| F-018 | 003 | fixed | The plain-text run record, with times and exact screen text, is the evidence for the screen checks, with no screenshots (Q-134), in TASK-004 AC1 to AC4 and AC7. What the run record must not contain is raised as F-022. |
| F-019 | 003 | fixed | Before a new build is installed, the person exports every phone's results and finishes every home (Q-134), as stated in S9, TASK-003 Rollout and Documentation, and TASK-004 Rollout. The repeat exports this causes are part of F-020. |
