# Review - readiness pass 003

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 003
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v003
Candidate-hash: sha256:adcb9fa898c0d96bf1fe522095b172d7464a573fc5c533747fffc457757b1799
Inputs: .discovery/I-003/baselines/handoff/v003 (07-execution-handoff.md, decisions DEC-005, DEC-010, DEC-011, MANIFEST.md); approved parents requirements v015 (VER-039, VER-044, VER-059), design v006 (05-data-and-risk VER-104, VER-109; 03-options D12; ADR-004; search for any download-link, file-return or backup route), delivery v001 (06-delivery-map SLICE-001); .discovery/I-003/MANIFEST.md (Profile, Q-124 to Q-133, the T-024 rejection rows, Latest-handoff); charter .discovery/_toolkit/roles/independent-challenger.md; template REVIEW.md; CLAUDE.md; prior reviews reviews/readiness-001.md and reviews/readiness-002.md; read-only look at /home/user/kenya-rentals/.git (HEAD, refs/heads/main, packed-refs). Background text that the coordinator session copied into the dispatch was not used. This reviewer has no shell, so it did not recompute the aggregate hash. The hash above is the one in the dispatch, and it matches the MANIFEST.md Latest-handoff entry for handoff v003.
Verdict: NOT READY
Residual-risks: none

Checks that passed:
- Repository and base. The clone's HEAD is refs/heads/main = 3daa11d6b61ddcdbb0d0b2710a980313233c5462, and packed-refs gives refs/remotes/origin/main as the same commit. Both equal Base-sha. Target branch main is present.
- Questions. The blocking questions list is empty. Q-133 is answered in MANIFEST.md with komy's receipt (user-turn:2026-12-25/Yes, do both). Q-119 gates only TASK-004.
- Traceability. Each task has 6 or 7 criteria and traces to SLICE-001, its requirements and VER ids. DEC-010, DEC-011, ADR-004, ADR-006, CON-008, NFR-005, D12, Q-082, Q-115, Q-116 and Q-124 to Q-133 are carried. No source files or estimates are prescribed.
- Arithmetic, rechecked:
  - 9.69 m² and +4.2%.
  - TASK-002 AC5 times: T+24 h on the lister side, T+27 h on the checking-in side.
  - 29/30 = 96.7%, 27/30 = 90.0%, 28/30 = 93.3%, 19/20 = 95.0%.
  - M-EDGE-PASS and M-EDGE-FAIL classes.
  - k = 19 for 20 readings.
  - 499.6 m rounds up to 500 m.
- Runnable with no emulator (question 1 of the dispatch). Every automated criterion can now run on a Linux machine without a device or emulator:
  - TASK-001 AC1 to AC6, TASK-002 AC1 to AC6 and TASK-003 AC2 to AC7 are unit, screen or report tests fed with made-up input at a boundary.
  - TASK-003 AC1 needs only the SDK's signing tool and a screen test.
  - S8 turns any remaining device need into a stop, not a silent change of method.
  - The exceptions are F-016, about the word "JVM", and F-014. F-014 is not about emulators: the download link that TASK-003 AC1 needs depends on an outside service the packet does not allow.
- Field move (question 2 of the dispatch).
  - VER-044 and VER-104 give their environment as "on test phones", and VER-059 asks for launch tests on Android phones. The automated parts now run on the computer and the real-phone parts run in TASK-004. That is exactly what komy approved in Q-133, so no approved verification is weakened without the owner's answer.
  - Dropping Q-126's "emulator virtual room" removes test data and adds none, and Q-126's data rule still stands.
  - Every real-phone item that v002 put on an emulator appears in TASK-004 AC1 to AC4 with an observable output: support states, camera measuring, networks off, app stop, reference passing, the mock flag, finish home, the 24-hour deletion after a stop or restart, install, and the report on the tablet.
  - One side effect is raised as F-015. On a real phone, the only evidence that a home's location was deleted is the app's own check screen. That makes the computer-run storage checks the only independent check, and they cannot see Android's own backup.

## Findings

### F-014 - [medium] Getting the build to the phones and the export files back needs an outside service that no task allows, so S5 would stop TASK-003 and TASK-004
- Where: 07-execution-handoff.md, TASK-003 In-scope, Delegated-choices ("where the build is hosted for the link"), Permissions-and-dependencies, AC1 ("the link page text"); TASK-004 Delegated-choices ("how files reach the building team"), Permissions-and-dependencies, AC2 ("the export file reaches the building team"); S5; Q-130
- Problem:
  - A download link and a link page need a host. Kenya-rentals is a private GitHub repository, so its release files cannot be downloaded without a GitHub sign-in. Any other host (a file-sharing service, a cloud bucket, an app-distribution service) is "a new outside service ... or an account" that is not listed under TASK-003 Permissions-and-dependencies. S5 says that is a stop.
  - Likewise, the exports leave each phone "through the phone's own share action". The share action needs a destination app, such as email, a messaging app or a cloud drive. Each of these is an outside service with an account, and none is listed. Q-130 forbids using the trial phones' Google account for anything but the two installs, which rules out Gmail or Drive on those phones. The person's own messaging account would tie the files to their phone number, which the data policy keeps out of evidence.
  - No approved baseline names a route. Delivery v001 says only "direct-download test build".
- Why it matters: execution would build TASK-001 and TASK-002 and then stop at TASK-003 AC1 under S5. That is the same pattern as the v002 rejection: a missing environment fact found only after work has started. If instead the planner picks a host or a channel, it is choosing a service and an account, and possibly how the person's identity travels with the files. Those are lead and owner decisions (S5, Q-130, Q-121, data handling policy), not delegated choices.
- Requested change: name the allowed route for the build (where it is hosted and who can reach it) and the allowed route for the export files (from the trial phone to the building team). Add them to the Permissions-and-dependencies of TASK-003 and TASK-004 so S5 does not fire. Where a route needs a new account or carries anything linked to the person in Kenya, get komy's answer as data-owner, recorded like Q-130.

### F-015 - [medium] Android's own backup could copy home locations into the Google account Q-130 allows, and no criterion checks it
- Where: TASK-002 Constraints ("coordinates exist only on the trial phones"), AC3 to AC5; TASK-004 AC3, AC4, AC7; Q-129; Q-130; S3
- Problem:
  - Android backs up app data to the signed-in Google account by default, and can copy it during a phone-to-phone transfer, unless the app opts out.
  - Q-130 puts a Google account on every trial phone, and says that account "holds no project data". An unfinished home's reference coordinate sits in app storage for up to 24 hours. A backup taken in that window would put it in Google's cloud, beyond Q-129's deletion and outside RISK-013 as scoped by Q-131, which covers only a lost phone.
  - The computer-run storage tests (TASK-002 AC3 to AC5) look only at the app's storage layer, so they would not see this. On a real phone, TASK-004 sees only the app's own check screen.
- Why it matters: this is a sensitive slice. If the app takes Android's default behaviour, it breaks a data-owner answer (Q-130) and stop S3, and nothing in the packet would detect it.
- Requested change: add a computer-run criterion that the built test app's data is excluded from Android cloud backup and device-to-device transfer. Checking the built package is enough. No owner decision is needed: Q-129 and Q-130 already set the rule.

### F-016 - [low] "On the JVM" conflicts with the delegated choice of a React Native and Expo shell
- Where: Build-test-constraints ("every automated criterion is a computer-run test on the JVM"); TASK-001 Delegated-choices; S8; the Environment column of the computer-run criteria; Q-133
- Problem: screens written in React Native are tested in a JavaScript test runner, not on the JVM. The delegated choice therefore only works for a plain native app. Otherwise S8 fires as written, because the criterion cannot run "on the JVM". komy's Q-133 answer says "computer-run tests", not "JVM".
- Why it matters: a planner who takes the React Native route meets a stop that no one intended. A planner who reads "JVM" loosely has to guess what it means.
- Requested change: either say "computer-run, no device or emulator" in place of "on the JVM", or remove the React Native option from the delegated choice.

### F-017 - [low] The 23-hour check in TASK-004 AC4 is timed from phone B's reading, but phone A's 24 hours run from when it recorded the reference
- Where: TASK-004 AC4; F-012 reading; TASK-002 AC5
- Problem: under the F-012 reading, A (the lister, with no reading) deletes the reference 24 hours after recording it. AC4 expects A to still show "reference held: yes" at "about 23 hours after B's reading". If B's reading comes more than about an hour after A recorded the reference, A has correctly deleted it by then, and the step reads as a failure (S9).
- Why it matters: a correct build could fail the check that gates the field days, which costs a rebuild and another day of waiting.
- Requested change: time each phone's checks from that phone's own start, or limit how long after the reference B's reading may be taken.

### F-018 - [low] The packet does not say how the evidence owner observes the field-only screen checks
- Where: TASK-004 AC1 to AC4 (Evidence owner "tester (building team)", Method "manual field procedure"); AC7; data handling policy ("no photos")
- Problem: the tester cannot see the phones. The packet does not say whether the evidence for check-screen text, the gallery check and the version on the start screen is the person's plain-English run record or a screenshot. A screenshot is an image, and screenshots of the measuring screen would show a real room.
- Why it matters: the tester could ask for screenshots and trigger S3, or accept the run record without knowing that it is meant to be the evidence.
- Requested change: state that the person's run record is the evidence for these items. Or, if screenshots of the app's screens without the camera view are wanted, get komy's answer as data-owner.

### F-019 - [low] A fixed build may not install over the old one, and the packet does not say what happens to records on the phones
- Where: TASK-003 Rollout ("the version number changes"), Rollback; S9; CLAUDE.md (cloud sessions are temporary)
- Problem: S9 expects a fixed build after a failed one-phone check. Android only updates an app in place when the new build is signed with the same key. Cloud sessions are temporary, and the packet does not say that the signing key must stay the same across sessions. Without the same key, the old app must be uninstalled, which deletes its records and any unfinished homes.
- Why it matters: field records could be lost without warning.
- Requested change: state that every build of the slice must install as an update over the previous one. Otherwise, state that the person exports and finishes every home before a new build is installed.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | TASK-001 uses made-up plane and position input of known size, with no camera video of a real place (Q-126). The emulator virtual room is replaced by computer-run tests under Q-133. Build-test-constraints and Task order match, and TASK-001 needs no phone, emulator or person. |
| F-002 | 001 | fixed | TASK-001 AC2 has a tolerance of plus or minus 0.01 m² against the known 12.00 m² and checks display and recording only. "Cannot measure" is AC3. Accuracy is judged in the field (Q-126). |
| F-003 | 001 | fixed | One lister phone records each reference and the others check in against it (Q-127). TASK-004 requires the same lister phone for every home. |
| F-004 | 001 | fixed | The Counting rules state the inclusion rules under Q-128. The C-PASS away readings are 520 to 620 m. C-RULES tests the exclusions and confirms that lister readings are not counted. |
| F-005 | 001 | fixed | The Q-129 deletions have criteria (TASK-002 AC3 to AC5, TASK-003 AC2, TASK-004 AC4). The lost-phone exposure is scoped under RISK-013 by Q-131, with S7. The backup route is a new and separate gap, raised as F-015. |
| F-006 | 001 | fixed | Five AR support states are shown and recorded, each with its step (TASK-001 AC1), and checked on real phones in TASK-004 AC1. The Google account is limited by Q-130, and S5 names it. |
| F-007 | 001 | fixed | The boundaries and rounding follow Q-128 and Q-132. M-EDGE-95, M-EDGE-PASS and M-EDGE-FAIL are in TASK-003 AC5. |
| F-008 | 001 | fixed | Clean-tree-policy cites Q-125 with its receipt, and MANIFEST.md records Q-125 as answered. |
| F-009 | 001 | fixed | The History row still says the clone is shallow, with Base-sha as its boundary, and that the full history was not confirmed. |
| F-010 | 002 | fixed | No criterion needs an emulator. The method is computer-run with made-up input (Q-133). S8 makes an unrunnable computer criterion a stop, not a change of method. F-016 raises the narrower "JVM" wording. |
| F-011 | 002 | fixed | The pass rule reads "below 500 m and below every counted away reading" and compares unrounded values. C-EDGE-500 (505.0 m fails) and C-EDGE-ROUND (499.6 m passes) are in TASK-003 AC6. This is a literal reading of DEC-011 (1) (b), not a new rule. |
| F-012 | 002 | fixed | Each phone's 24 hours run from its own last reading, or from the reference time if it took none. An expired home cannot be finished, is shown "expired: left out", is never exported and does not count (TASK-002 AC5, TASK-003 AC2, TASK-004 AC4 and AC6). The timing of the field check is raised as F-017. |
| F-013 | 002 | fixed | The one-phone check requires two trial phones, and the single-phone branch is removed (TASK-004 AC2 to AC4). |
