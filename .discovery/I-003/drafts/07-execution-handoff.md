# Execution handoff packet

> Author: delivery slicer. This packet covers the Now slice only: SLICE-001,
> the Kenya check-in trial (SPIKE-003). It runs on test data only, the app is
> installed directly from a build file, and no real person, home or fee enters
> any service copy.
>
> The packet is a contract. It fixes outcomes, constraints, interfaces and
> accepted decisions. It never prescribes source files, classes, algorithms or
> estimates; the execution planner owns file scope and estimates. Each task
> has 1 to 7 acceptance criteria.
>
> Sensitive profile (MANIFEST.md "Profile"): this packet can be written,
> frozen and reviewed. Whether it can be authorized for the building team
> follows the project's sensitive-work setting, which the lead checks.
>
> Why this version exists. komy dropped camera measuring (Q-146). This
> invalidated handoff v005, whose tasks were:
> - TASK-001 (camera measuring), merged as 68c903b;
> - TASK-002 (check-in distances), merged as 82acb32;
> - TASK-003 (signed build, export, report, instructions), merged as ce75b1f,
>   plus T-028 build 0.1.1, merged as a1048ee;
> - TASK-004 (field run), not started.
>
> This packet replaces all four. TASK-005 makes a new check-in-only build from
> the merged work, as komy chose in Q-159 (option C). TASK-006 runs the
> check-in parts of the one-phone check and the check-in field day. The old
> TASK-001 to TASK-004 are closed by this packet and are not to be reopened.
> RISK-111 is withdrawn in design v011 and is linked nowhere here.

## Packet
Initiative: I-003
Requirements-baseline: v017 sha256:cf8935b3bf6b96300a27f0318e071dcc9250df93bef36fcac5de1ed8d30164c1
Design-baseline: v011 sha256:47ea5c1f26a05cd702e294f3c3645c1d436dafa7d29ed801d6124fe05b18ffbc
Delivery-baseline: v002 sha256:cb7947481dfde3ffdc213d78504083849ed61596d34b19198b68327a65d86ce8
Slice: SLICE-001
Repository: /home/user/kenya-rentals
Target-branch: main
Base-sha: a1048ee22c45f8b44c8e89f1406275e53667a2df
Clean-tree-policy: Execution starts from a clean working tree in the clone at Repository, checked out on main at Base-sha. Local main, HEAD and origin refs/heads/main must all be equal (see "Repository and base"). By komy's answer Q-125 (receipt user-turn:2026-12-24/It's new, so push to its default branch, with no pull request.), work lands directly on the default branch main with no pull request. The building team's own review and test still pass before each push. For the toolkit's drift check to pass, the clone must have HEAD at Base-sha when the packet enters readiness review and when it is exported. If main has moved by then, the slicer assesses the changed paths, and no SHA is substituted silently.
Prohibited-paths: In the planning repository (claude30): `.discovery/`, `scripts/pex/`, `.claude/`, `CLAUDE.md`, `AGENTS.md`, `HOW-TO-USE.md`, `BUILD-STEPS.md`; execution writes no planning artifact, manifest or baseline. In the Kenya repository: the released files of builds 0.1.0 and 0.1.1 and the text beside each stay unchanged (Q-142, Q-144); `README.md` may be changed but not deleted.
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8
Build-test-constraints: (1) Android only (CON-008). (2) The test app is built in the agent team's cloud Linux sessions. The Android SDK and build tools come from dl.google.com, which the session allows. (3) The session has no hardware virtualisation, so no Android emulator runs there. By komy's answer Q-133 (receipt user-turn:2026-12-25/Yes, do both), every automated criterion is computer-run, with no device and no emulator: unit and screen tests fed with made-up input at the module boundary (location fixes with accuracy and mock-location flag, the reference passed between phones, a controlled clock, the app's own storage). (4) Behaviour that only a real phone shows is verified only in the field, in TASK-006's one-phone check: installing the build file, permission prompts, the mock flag from a location-faking app, reference passing between two phones with networks off, the 24-hour deletion with the app stopped or the phone restarted, and the report opening on komy's tablet. A criterion that could only be met with an emulator, a hosted device farm or a phone in the building session is stop S8, not a reason to weaken the method. (5) The new build contains no camera measuring, no AR support check, no ARCore component or notice, and asks for no camera permission (Q-159, DEC-014, DEC-015). (6) The built app's data is excluded from Android cloud backup and device-to-device transfer (Q-129, Q-130). (7) File routes, by komy's answer Q-134 (receipt user-turn:2026-12-25/Approve and keep): each build is put in the private kenya-rentals repository. komy downloads it with her own GitHub sign-in and sends the file to the person in Kenya by WhatsApp or email. The person sends the numbers-only export files and the plain-text run records back to komy the same way, and komy passes them to a building session. The building session sends each report file to komy in the Claude app (Q-137). No new account is made, and nothing goes through the trial phones' Google account. (8) The build is never distributed through Google Play: no store listing and no closed test (Q-120 applies from SLICE-006). (9) A Google account is allowed on the trial phones only to install the location-faking test app from the Play store, and it holds no project data (Q-130, narrowed: no AR services are needed now). (10) No real names, phone numbers, email addresses, addresses, photos, screenshots or videos may appear anywhere: code, tests, fixtures, evidence or results. No coordinates are kept beyond the deletion rules of Q-129 (MANIFEST.md data handling policy, 03-options D12, Q-115, Q-129, Q-134). The Kenya person's name and any contact detail, including the WhatsApp number or email address the files travel with, never appear in evidence or model context and are written [REDACTED:personal-data]. (11) Any running cost stays within komy's building-phase limit of USD 100 a month (Q-121); this slice is expected to need no paid service.
Handoff-consumption: git-reference

## Repository and base
Read on 2026-12-28 with read-only commands.

| Ref | Commit | Relation to Base-sha |
| --- | --- | --- |
| Clone HEAD (`git rev-parse HEAD`; `git status --branch`: main tracking origin/main, working tree clean) | a1048ee22c45f8b44c8e89f1406275e53667a2df | Equal |
| Remote main (`git ls-remote origin`, refs/heads/main) | a1048ee22c45f8b44c8e89f1406275e53667a2df | Equal: no drift on the target branch |
| Remote HEAD (same call) | a1048ee22c45f8b44c8e89f1406275e53667a2df | Equal |
| Remote refs (same call) | HEAD and refs/heads/main only | No other branch on the remote |
| History (`git log` in the clone) | a1048ee T-028 build 0.1.1; ce75b1f TASK-003; 82acb32 TASK-002; 68c903b TASK-001; 3daa11d initial commit | The clone is shallow (`git rev-parse --is-shallow-repository` is true), so this is what the clone holds. Base-sha rests on the refs above |

What exists at Base-sha, as observed from Git and named only so the outcomes
below can be checked. File scope stays the execution planner's.
- One native Android trial app, version 0.1.1 (versionCode 2). Its manifest
  asks for camera, fine-location and approximate-location permissions,
  declares ARCore as optional, and includes a measuring screen next to the
  check-in screens.
- Unit and screen tests for measuring, check-in, export, storage and upgrade.
- A package-inspection check.
- The two signed builds 0.1.0 and 0.1.1, each with its version and SHA-256
  beside it.
- The report program with its fixtures (measuring M-*, check-in C-*,
  selection R-*).
- The field instructions and the note for komy.

Build 0.1.1 has been sent to Kenya. Whether any phone holds records from it
is not known here. TASK-006 AC1 deals with that.

## Blocking questions
none

## Accepted non-blocking uncertainties
- Q-160 (answered; receipt user-turn:2026-12-28/Q-160: Let Kenya choose): the person in Kenya picks the lister phone. It must be the same phone for every home. The week of the field run is not given. Building (TASK-005) does not wait for it; TASK-006's field steps do.
- Q-123 (answered): SPIKE-002 (web-page camera trial) stays out of the Now slice. Design v011 Rollout step 3 says it can share the field day, but it is not a condition of anything.
- Q-117 (open): keeping period for refused or withdrawn applicants. It does not apply here: no applicant, account or ID exists in this slice.
- Q-148 and Q-151 (open, for the lead): neither bears on this slice. RISK-017 is not linked, and the measuring condition is settled by DEC-015.
- Q-120 and Q-086 (answered): a personal Google Play account later, for SLICE-006. Not used here.
- Q-121 (answered): building-phase cost limit of USD 100 a month.
- Q-122 (answered): written questions to the payment providers (RQ-006) gate SLICE-007, not this slice.

### Owner answers that still hold for this slice
- Q-115: no real home is listed in any service; trial records are numbers only; trials use real empty homes.
- Q-125: push to main with no pull request, after the building team's review and test.
- Q-127: one trial phone, the lister phone, records each home's reference point, and the other phones check in against it. Q-160 adds that the person in Kenya chooses which phone.
- Q-128: readings flagged fake are left out and shown apart. Poor-accuracy readings are kept. Away readings under 500 m are left out and redone. Each phone passes on its own. Unrounded values are compared. "At least 95%" is the share. The measuring parts of Q-128 (5.0% within, 19 of 20) no longer apply.
- Q-129: each reading's position is deleted once its distance is worked out. A home's reference point is deleted at "finish home", or automatically 24 hours after its last reading. Exports leave out unfinished homes.
- Q-130, narrowed: the Google account on the trial phones is used only to install the location-faking test app from the Play store and holds no project data. Its AR services part no longer applies.
- Q-131: the lost-phone exposure is covered by RISK-013, with stop S7.
- Q-133: computer-run tests with made-up input, and real-phone checks in the one-phone check.
- Q-134: file routes; the plain-text run record is the evidence for screen checks, with no screenshots; before a new build is installed, each phone exports and finishes every home.
- Q-136: records of the one-phone check (K labels) never count toward the field verdict. Each record counts once, by its own id, however many exports carry it.
- Q-137: the report reaches komy as a file in the Claude app. The run record leaves out names, places, addresses and phone numbers, and the session that receives it checks for them and removes any before use.
- Q-139: approximate location is allowed as the required companion of fine location, used only while the app is open. The backup criterion is checked on the signed build.
- Q-140: expiry runs when the app is next opened, so a phone never reopened keeps one home's reference past 24 hours. This is accepted under RISK-013, and the field instructions say so.
- Q-141 (2): a new signing key per build, made in the building session and discarded. So a new build needs: export, finish every home, uninstall, reinstall. A label that was already exported is never recorded again.
- Q-142: identical copies of a record under two phone tags count once; the `--same-phone` explanation; send each export before making the next; how komy opens the report. 0.1.0 is kept unchanged.
- Q-143, the parts that still apply: evidence is kept in the private kenya-rentals repository (the planning repository is public), and K01 and K02 may be reused if a check is repeated, since check records never count.
- Q-144, the part that still applies: 0.1.0 and 0.1.1 stay unchanged in the repository. The note for komy now says to send only the new check-in-only build.
- Q-145: the person is found. Phones: Tecno Spark, Samsung Galaxy A15, Samsung Galaxy S23 Ultra, and a spare Infinix. Homes: one empty room for the one-phone check, and 12 homes for check-in.
- Q-159 (answered; receipt user-turn:2026-12-28/Q-159: New check-in-only version (Recommended)): option C, a new check-in-only build with no measuring screens, AR check, Google AR notice or component, or camera permission. The report shows only SPIKE-003. Each phone exports, then uninstalls 0.1.1 and reinstalls.

### Owner answers that no longer apply (Q-146, DEC-015)
- Q-082, Q-124 and Q-132 (measuring pass line and boundaries).
- Q-083 (replaced by Q-145).
- Q-116 (answered by DEC-015).
- Q-119 (answered by Q-145).
- Q-126 (camera test data).
- The AR-state part of Q-130.
- Q-141 (1) (the ARCore disclosure) and Q-141 (3) (areas always exported).
- The ARCore-terms check and the non-ARCore-crash stop of Q-143. Q-143's architect role for the measuring verdict also goes.
- The ARCore notice of Q-144.
- The 7 measuring homes of Q-145.

### Which records feed the verdict (Q-136)
- Every reading carries its own record id. It is made on the phone when the reading is made, never changes, and every export repeats it unchanged.
- Labels follow one fixed pattern: field homes H01 to H99, and one-phone-check homes K01 to K09. No other label is accepted.
- Only readings of finished field homes (H labels) count toward SPIKE-003. Readings of K homes never count; the report shows them apart as "one-phone check, not counted".
- A record that appears in more than one export counts once, by its record id. If two copies of the same record id differ in any field, the report gives no verdict and names the id (stop S6).
- Reading R-A, within Q-136 and Q-159, for komy to confirm at handoff approval (no new business rule): the field verdict uses only records made by the check-in-only build of TASK-005. Any record from 0.1.0 or 0.1.1 that reaches the report is shown apart as "earlier build, not counted", the same way K records are. Without this, records made under the old instructions could mix into the verdict.

### Counting rules for SPIKE-003 (DEC-016 (b), Q-127, Q-128, Q-129)
These are unchanged from handoff v005. Only the deciding record changes, from
DEC-011 (1) (b) to DEC-016 (b).
- Readings counted: finished field-home readings only, each record id once.
- The reference point of each home is recorded by the one lister phone. Genuine readings are the inside and entrance readings of the other phones against it. Readings taken by the lister phone are never counted.
- Readings flagged fake (mock-location flag "true") are left out of every count and shown apart.
- Readings with a poor reported accuracy are kept, and their accuracy is shown.
- Away readings with a distance under 500 m are left out, shown apart and redone.
- Homes that expired before being finished are never exported, so none of their readings count.
- For each checking-in phone, D(phone) is the smallest distance that accepts at least 95% of that phone's counted genuine readings. That is the k-th smallest, where k is 95% of the count rounded up. Distances are compared unrounded.
- A phone passes when its unrounded D(phone) is below 500 m and below every one of its counted away readings (F-011 reading).
- The at-the-home distance is the largest D(phone). It is shown rounded up to a whole metre; the unrounded value is the one compared.
- SPIKE-003 passes only when every checking-in phone passes and the unrounded at-the-home distance is below 500 m and below every counted away reading of every phone. Otherwise the verdict is "no distance separates" (stop S2).

Readings carried from handoff v005 (no new business rule):
- F-012, within Q-129: "24 hours after its last reading" is counted on each phone from that phone's own last reading on that home. If that phone took no reading there, it is counted from when the reference was recorded.
- F-013, within Q-127: the one-phone check uses two trial phones, because passing a reference needs two.

## Approvals and residual-risk acceptance
- requirements/v017 sha256:cf8935b3bf6b96300a27f0318e071dcc9250df93bef36fcac5de1ed8d30164c1: approved by komy (product-owner) on 2026-12-28T17:44:00Z, wording "Approve requirements (Recommended)".
- design/v011 sha256:47ea5c1f26a05cd702e294f3c3645c1d436dafa7d29ed801d6124fe05b18ffbc: approved by komy as architect (2026-12-28T18:34:33Z), risk-owner (18:34:51Z) and data-owner (18:34:52Z), wording "Approve design (Recommended)".
- delivery/v002 sha256:cb7947481dfde3ffdc213d78504083849ed61596d34b19198b68327a65d86ce8: approved by komy (product-owner, delivery-rep) on 2026-12-28T18:44:03Z, wording "Approve plan (Recommended)". SLICE-001 is the check-in trial only; a new check-in-only build comes first (Q-159); the lister phone is chosen in Kenya (Q-160).
- Decisions in force for this slice: DEC-016 (product-owner, decided 2026-12-28T17:55:54Z: the check-in method, SPIKE-003's pass rule, and a failure going to a new decision record) and DEC-015 (risk-owner, decided 2026-12-28T17:55:53Z: the measuring part of the condition is empty). DEC-014 (no measuring code) bounds TASK-005.

Residual risks linked to this slice (MANIFEST.md "Risks"), all with
acceptance owner risk-owner:
- RISK-013 and RISK-018: "Accept all 20", 2026-12-24.
- RISK-104: re-accepted 2026-12-28, "Accept all five (Recommended)".
- RISK-123: 2026-12-28, "Accept both (Recommended)".

RISK-017 is not linked, because no size is entered here. RISK-111 is withdrawn.

Remaining exposure, named against an existing risk: a trial phone holds the
reference point of an unfinished home for up to 24 hours after that home's
last reading. A phone that is never reopened holds it longer (Q-140). komy, as
risk-owner, accepted this as covered by RISK-013 with stop S7 (Q-131, Q-140).
Execution never accepts a risk.

## Change control
Material requirement or design changes found during execution return to the owning gate through the pre-execution lead (`pex.sh reject` / `pex.sh invalidate`). Execution never absorbs them silently.

### Stop-and-return conditions
Execution stops the affected task and reports to the pre-execution lead, with the evidence, without working around it, when any of these occurs. S1 and S4 belonged to camera measuring and are withdrawn (Q-146). Their numbers are not reused.

- S2 (DEC-016): no distance separates genuine check-ins from the away readings. Nothing is retuned to make it pass: no reading is removed and no counting rule is changed. The result goes to the lead for a new decision record for the product-owner.
- S3 (D12, Q-115, Q-129, Q-134, data handling policy): any step would store or send a photo, screenshot, video, address, person's name, number or email address, or a coordinate beyond the Q-129 deletion rules, or the trial would need a sign-in with a real identity.
- S5: something beyond what each task's Permissions-and-dependencies lists is needed: a new outside service, a server, an account, a paid dependency, or an Android permission other than fine and approximate location. These are allowed and are not S5:
  - a Google account on the trial phones used only to install the location-faking test app, holding no project data (Q-130);
  - the Android SDK and build tools from dl.google.com;
  - the Q-134 file routes and the Q-137 report route.
- S6: the design does not say something a criterion needs and no delegated choice covers it, or two copies of one record id differ (Q-136). Ask through the lead; do not guess.
- S7: a trial phone is lost, stolen or wiped while it holds an unfinished home's reference point. The person tells the building team the same day, and the lead tells komy as risk-owner (RISK-013, Q-131).
- S8 (Q-133): a computer-run criterion cannot be run without a device or emulator, or the Android SDK cannot be obtained in the session. Execution does not move the criterion to the field, change its fixture or drop it on its own; the lead decides.
- S9: a field-only check of the one-phone check (TASK-006 AC1 to AC5) fails. The field day does not start. The building team fixes the build, the person exports and finishes every home before installing the fix (Q-134), and the check is repeated with the new version.
- S10: a phone named in Q-145 cannot install or run the new build, so the field day would run with fewer phones than named. The lead asks komy before the field day. Execution does not swap phones or change the sample on its own.

### Task order
TASK-005 needs no phone, no emulator and no person in Kenya. Its criteria are
computer-run with made-up input (Q-133).

TASK-006 starts only when TASK-005 has passed review and test, and the
new build is in the repository. Its steps run in this order:
1. Each phone exports and finishes anything it holds from 0.1.1, and 0.1.1 is
   uninstalled.
2. The new build is installed.
3. The one-phone check runs with two phones in the empty room. This is the
   first time real-phone behaviour is verified.
4. The check-in field day runs across the 12 named homes.

The slice's result is one plain answer for komy as product-owner: SPIKE-003
pass or fail, with the at-the-home distance when it passes.

## TASK-005 - Make a check-in-only test build with its export, report, field instructions and note for komy
Owning-gate: 6
Links: SLICE-001, FR-029, CON-008, RISK-013, RISK-018, RISK-104, RISK-123, ADR-006, DEC-015, DEC-016
Verification: VER-044, VER-059
Problem: Build 0.1.1 was made for two trials. It still offers camera measuring, checks AR support, shows the Google ARCore notice, asks for the camera, and its report always prints a SPIKE-001 line. Camera measuring is dropped (Q-146, DEC-015), and the design describes the trial app as location-only (Rollout step 3). komy chose a new check-in-only build (Q-159), so the person in Kenya sees only what they will use, and komy gets one answer.
Actor: the person in Kenya, who installs the build and runs the check-in trial; komy, who downloads each build, passes files on and reads the report on her Android tablet
Outcome: A new signed test build with a version number higher than 0.1.1. It offers only the check-in trial: lister reference, readings, finish home, check homes, export. It has no measuring screen, AR support check, ARCore component or notice, and it asks for no camera permission. It is put in the private kenya-rentals repository with its version and SHA-256 beside it. The check-in behaviour merged in TASK-002 and TASK-003 still works as before, including the Q-129 deletions and the backup exclusion. The export holds numbers only. The report tells komy in plain English the SPIKE-003 verdict per phone and overall, with the at-the-home distance, and has no SPIKE-001 line. The field instructions and the note for komy cover the check-in trial only.
Business-value: gives the person in Kenya a simpler app and instructions for the one trial DEC-016 still waits for, and gives komy the single answer that, with the provider's written reply, opens Rollout step 5 (OUTCOME-001, FR-029)
Risk-class: sensitive
Risk-class-rationale: the change edits the package that briefly holds where real homes are. A regression in the reading-position deletion, the reference expiry or the backup exclusion would leave address-like data on a phone or in a backup, so those behaviours are re-proven on the new build
Smallest-viable-slice: the merged check-in trial with measuring, AR and camera taken out, a new version, and the report, instructions and note narrowed to check-in
Why-not-smaller: keeping 0.1.1 was options A and B, which komy did not choose (Q-159). Without the report and instructions narrowed, the person and komy would still meet measuring steps and an empty SPIKE-001 line
Blast-radius: the trial app, its report and its documents in kenya-rentals. No server or service copy. The released 0.1.0 and 0.1.1 files stay as they are. A fault is caught by the computer-run tests or the one-phone check before the field day (S9)
In-scope: removing or disabling camera measuring and everything it alone needed (the AR support check and states, the ARCore component and notice, the camera permission and the measuring screen), so none of it is reachable or declared in the built package; the app name and start screen describing the check-in trial; a new version number; keeping every check-in behaviour of the merged TASK-002 (lister reference passed by typed code with no network, inside, entrance and away readings, distance with accuracy and mock flag, reading-position deletion, finish home, 24-hour expiry checked on open, check homes screen, under-500 m redo, backup and transfer exclusion); the export of finished homes only, with no area records; the report narrowed to SPIKE-003 under this packet's counting rules and reading R-A; the signed build with version and SHA-256 beside it; rewriting the field instructions and the note for komy for check-in only
Out-of-scope: any change to the 0.1.0 and 0.1.1 released files; Google Play distribution; any server, account or file-hosting service; viewings, holds, in-person codes and offline check-in rules (SLICE-004, ADR-002); real-phone checks, which are TASK-006 (Q-133); SPIKE-002 (Q-123)
Fixed-decisions: Q-159 (option C: no measuring screens, AR check, Google AR notice or part, or camera permission; the report shows only SPIKE-003; reinstall on each phone); DEC-014 and DEC-015 (no camera measuring, no measuring trial); DEC-016 (check-in method and SPIKE-003 pass rule); ADR-006 (location, reported accuracy and the Android mock-location flag recorded; distance from the lister's recorded place); Q-127 and Q-160 (one lister phone, the same for every home, chosen in Kenya); Q-128 and Q-129 (counting and deletion rules, with the F-012 reading); Q-133 (computer-run tests); Q-134 and Q-137 (file and report routes); Q-136 and reading R-A (which records count); Q-139 (approximate location as the required companion); Q-140 (expiry on next open, stated in the instructions); Q-141 (2) (new signing key per build); Q-142 (report and documents fixes kept)
Delegated-choices: whether the measuring code is deleted or left unreachable, provided the built package declares and exposes none of it (TASK-005 AC2, AC3); the version number, provided it is higher than 0.1.1 and shown on the start screen; whether the export schema keeps an empty areas list or drops it, provided the schema, the export and the report agree, and an export holds no area record; how the report treats an older file that holds area records, provided no area produces any verdict line and the file's records follow reading R-A; whether the measuring tests and fixtures are removed or kept as unused history; the app's display name and wording, in plain English; test runners and tools
Constraints: data handling policy and 03-options D12 (distances and fixed labels only, no address); Q-129; Q-130; Q-115; CON-008; RISK-104 (mock flag recorded); RISK-013 (S7, Q-131, Q-140); RISK-123 (no service copy receives anything); Q-134 (the WhatsApp number or email address a file travels with never enters the repository, evidence or model context); Q-121 (no paid service)
Permissions-and-dependencies: Android permissions: fine location and approximate location while the app is open (Q-139), and nothing else, so the camera permission is removed. No background location. The private kenya-rentals repository holds the builds. The Android SDK and build tools come from dl.google.com in the building session. No other permission, service, account or paid dependency. The ARCore dependency is removed
Migration: a new signing key, so the new build cannot install over 0.1.1 (Q-141 (2)). The field instructions state the order: export and send, finish every home, export again and send, then uninstall 0.1.1 and install the new build. No record from 0.1.1 is carried over
Rollout: komy downloads the new build and sends it to the person in Kenya only. The note for komy says to send only this build, not 0.1.0 or 0.1.1. A fix after S9 gets a new version number, and records carry it
Rollback: uninstall from the phones and remove the new build from the repository. 0.1.0 and 0.1.1 stay as they were
Observability: every reading carries the phone models, reported accuracy, mock flag, app version and timestamp. The report names the app version and the SHA-256 of each export file it was made from
Documentation: plain-English field instructions for the person in Kenya, covering (1) installing from the file komy sends; (2) removing 0.1.1 first in the stated order; (3) the Google account rule (Q-130, location-faking app only); (4) the run record: fixed labels, times and screen text only, never a name, place, address, phone number or email address, and no screenshots (Q-134, Q-137); (5) choosing one lister phone and using it for every home (Q-160); (6) passing the reference by typed code, taking inside, entrance and away readings, walking to at least 500 m and redoing a short away reading; (7) finishing each home on every phone within 24 hours, what "expired: left out" means, and that an unopened phone keeps a reference until it is next opened (Q-140); (8) the one-phone check with two phones on K01 and K02, whose records never count (Q-136); (9) the check-in field day on the 12 homes; (10) exporting and sending each file before making the next (Q-142); (11) what to do if a phone is lost (S7); (12) never recording again a label already exported (Q-141 (2)). Also a one-paragraph note for komy on downloading the new build only, passing files on, receiving the report in the Claude app, and reading its SPIKE-003 answer
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The release build made in the Linux session is a signed Android package whose signature verifies with the SDK's own tool. Its version name is higher than 0.1.1 and its version code higher than 2. The start screen shows that version in a screen test. The text placed beside it in kenya-rentals gives that version and a SHA-256 equal to the file's. The 0.1.0 and 0.1.1 files and their text are byte-for-byte unchanged from Base-sha | VER-059 | building session with the Android SDK; computer-run screen test, no device or emulator | the new signed build; the 0.1.0 and 0.1.1 files at Base-sha | signature valid; version and code higher; SHA-256 equal; zero changed bytes in the old builds | automated build check, screen test and git comparison | tester (building team) |
| AC2 | Inspecting the built package's merged manifest and contents shows: requested permissions exactly fine location and approximate location; no camera permission; no ARCore library, no `com.google.ar.core` metadata and no AR feature declaration; no measuring screen declared; all app data excluded from Android cloud backup and from device-to-device transfer, for every Android version the build supports | VER-044 | computer-run inspection of the built package with the Android SDK's tools, no device or emulator | the AC1 build | exactly two permissions; zero camera, ARCore or measuring entries; zero app data included in backup or transfer | automated package inspection | tester (building team) |
| AC3 | Screen tests of every screen reachable from the start screen show no "Start area", no measuring step, no AR support line and no ARCore or Google AR notice. The start screen names the check-in trial, shows the app version, and offers check-in distances, check homes and export results | VER-044 | computer-run screen tests, no device or emulator | the app as built for AC1 | zero measuring, AR or camera items on any reachable screen; listed entries present | automated screen test and inspection | tester (building team) |
| AC4 | The check-in behaviour of merged TASK-002 holds on the new build, against the same made-up inputs as handoff v005 TASK-002 AC1 to AC6. (a) A reference passed in transfer form with network access blocked; readings at 12 m, 4 m and 520 m stored with record id, label, unrounded distance, accuracy, mock flag ("true" and "false" each stored as given), both phone models and a timestamp. (b) Each reading's position gone once its distance is stored, also after a stop between fix and save. (c) After "finish home", no coordinate on either side and the check screen shows "reference held: no" and "finished". (d) With a controlled clock: the lister side holds the reference at T+23 h 59 min but not at T+24 h 1 min; the checking-in side, last reading at T+3 h, holds it at T+26 h 59 min but not at T+27 h 1 min; the reference is gone before any screen shows on first open; the home shows "expired: left out" and "finish home" is refused. (e) An away reading at 480 m is marked "under 500 m: walk further and take it again" and left out, and one at 510 m is counted | VER-044 | computer-run unit and screen tests with a controlled clock and network access blocked, no device or emulator | made-up coordinates far from any Kenyan home, used only inside the tests; made-up phone models | distances within 1 m; exact flags, texts, presence and absence at the stated times; zero network requests; zero coordinates after finish | automated test and storage inspection | tester (building team) |
| AC5 | "Export results" over storage holding one finished, one unfinished and one expired home produces one file handed to the share action. The file passes the fixed schema, holds every reading of the finished home exactly once, holds nothing of the other two homes, and holds no area record, coordinate, free text, photo or video. The screen tells the person which homes were left out and why | VER-044 | computer-run unit and screen tests, no device or emulator | readings from AC4, three homes as stated | every included record exactly once; zero records of the other two homes; zero area records; zero schema errors; zero coordinates | automated export and schema check | tester (building team) |
| AC6 | The report applies "Counting rules for SPIKE-003" and "Which records feed the verdict", and gives the handoff v005 results on the check-in fixtures: C-PASS gives each phone PASS, D as each phone's 19th smallest, the at-the-home distance rounded up, and "SPIKE-003: PASS"; C-FAIL gives "SPIKE-003: FAIL: no distance separates"; C-EDGE-500 gives FAIL (D 505.0 m); C-EDGE-ROUND gives PASS (499.6 m); C-RULES leaves out fake-flagged, under-500 m and lister readings and keeps the 80 m-accuracy reading. A selection fixture with readings repeated across two exports counts each record id once, shows K readings apart as "one-phone check, not counted" and states how many readings were seen more than once. A conflict fixture gives no verdict and names the id (S6). A fixture with readings from version 0.1.1 shows them apart as "earlier build, not counted" (reading R-A). No output contains "SPIKE-001" or any measuring line | VER-044 | computer-run test of the report on fixture files, no device or emulator | made-up export files C-PASS, C-FAIL, C-EDGE-500, C-EDGE-ROUND, C-RULES, plus check-in selection, conflict and earlier-build fixtures | D exact to the metre as shown; comparisons unrounded; exact verdicts, exclusions and counts; zero SPIKE-001 or measuring text | automated test | tester (building team) |
| AC7 | The report is one self-contained file with no outside link, script or font fetched. It is in plain English and shows the app version, the SHA-256 of each export used, the SPIKE-003 verdict per phone and overall, the at-the-home distance, the counts behind them, readings and homes left out with the reason for each, K and earlier-build records shown apart, and the count of records seen more than once. The field instructions and the note for komy cover every item listed in Documentation, and contain no measuring, AR, ARCore, tape or camera step | VER-044 | computer-run check of the report file; inspection of the two documents | the AC6 fixtures; the field instructions and note at the task's last commit | all listed items present; zero outside references; zero measuring, AR or camera steps in the documents | automated content check and inspection | tester (building team) |

## TASK-006 - Run the one-phone check-in check and the check-in field day in Kenya, and report SPIKE-003 to komy
Owning-gate: 6
Links: SLICE-001, FR-029, CON-008, RISK-013, RISK-018, RISK-104, RISK-123, ADR-006, DEC-016
Verification: VER-044, VER-059, VER-104
Problem: The building team cannot hold a phone, and its session cannot run an emulator, so real-phone behaviour is first seen in Kenya (Q-133). Only a field run in real empty Kenyan homes gives the SPIKE-003 answer that DEC-016 waits for. Delivery v002 asks for a one-phone check before the field day, so the field day is not wasted.
Actor: the person in Kenya, guided by the field instructions, who chooses the lister phone (Q-160) and writes the plain-text run record; komy, who sends the build, passes files on (Q-134), opens the report on her tablet and receives the answer as product-owner; the building team's tester, who checks each run record for names, places, addresses and phone numbers and removes any before use (Q-137), and who makes the report and sends it to komy in the Claude app
Outcome: Every trial phone has 0.1.1 removed and the new build installed. A one-phone check with two phones passes, in which every real-phone behaviour the computer could not test is seen working and written in the run record. Then the check-in field day runs on the 12 named homes. Its SPIKE-003 verdict, and the at-the-home distance if it passes, are recorded as evidence and reported to komy as product-owner
Business-value: meets, or shows unmet, the SPIKE-003 part of the DEC-016 condition before anything real (OUTCOME-001, RISK-123); the distance is the one SLICE-004 configures in place of the test distance
Risk-class: sensitive
Risk-class-rationale: real phones in real homes and a real person in Kenya; the evidence must stay numbers only and the person unnamed
Smallest-viable-slice: two phones, one home's readings and one home left unfinished for more than 24 hours, for the check; then one check-in day on at least 10 finished homes, with every other named phone checking in against the one lister phone
Why-not-smaller: passing a reference needs two phones (Q-127, F-013); the 24-hour deletion can only be seen by waiting; the pass rule is only meaningful on the approved sample of at least 10 homes (03-options SPIKE-003)
Blast-radius: the trial phones and the evidence; no service copy or other actor; a lost phone is handled by S7 (RISK-013, Q-131)
In-scope: (1) removing 0.1.1 from every trial phone in the stated order, and installing the new build from the file komy sent; (2) the one-phone check with two phones in the empty room, on homes K01 and K02, whose records never count (Q-136), each item marked "verified only in the field" (Q-133): install, location-only permission prompt, reference passing with networks off, inside and entrance readings, the real mock flag, finish home, the 24-hour deletion on both phones, export, and the report opening on komy's tablet; (3) the check-in field day with one lister phone, chosen by the person and the same for every home (Q-160); (4) the person's plain-text run record, which is the evidence for what the screens showed (Q-134); (5) the receiving session's check of each run record (Q-137); (6) collecting the export files through komy, the report, recording the evidence, and reporting to komy through the lead
Out-of-scope: any measuring (Q-146); the tour start, upload resume and offline check-in field runs of VER-109 (SLICE-003, SLICE-004); SPIKE-002 (Q-123); deciding on a fail (S2); screenshots or photos of any screen (Q-134)
Fixed-decisions: DEC-016 (pass rule; a failure goes to a new decision record); Q-127 and Q-160 (one lister phone, the same for every home, chosen in Kenya); Q-128, Q-129, Q-136 and reading R-A (counting and deletion); Q-130 (Google account use, narrowed); Q-133 (real-phone checks here); Q-134 (file routes, run record as evidence, export and finish every home before a new build); Q-137 (report route; run record content and its check); Q-145 (the person, phones and homes)
Delegated-choices: which phone is the lister phone, provided it is the same one for every home (Q-160); which two phones run the one-phone check; the order of homes on the field day; the layout of the run record, provided it is plain text with only fixed labels, the time and the exact screen text for each step
Constraints: data handling policy and D12 (evidence holds only export files, reports and run records; no address, photo, screenshot, coordinate or name; the person in Kenya and any number or email address the files travel with are written [REDACTED:personal-data]); Q-115; Q-129; Q-130; Q-134; RISK-013 and S7 (Q-131, Q-140); RISK-123; S10 (no phone swap or sample change without komy)
Permissions-and-dependencies: a Google account on one trial phone, used only to install the location-faking test app from the Play store, holding no project data, with the app removed after the check (Q-130); builds reach the person from komy, and export files and run records reach komy from the person, by WhatsApp or email on accounts they already have, never through the trial phones' Google account; komy passes them to a building session (Q-134); the building session sends each report file to komy in the Claude app (Q-137); the trial phones allow installing apps from outside the store for the app the file is opened from; no other
Migration: before the new build is installed on each phone, anything held by 0.1.1 is exported and sent, every home is finished, it is exported again and sent, and 0.1.1 is uninstalled (Q-134, Q-141 (2))
Rollout: first remove 0.1.1 and install the new build on each phone; then the one-phone check (at least 25 hours on each phone, for the deletion check); then the field day, only after every item of the check passes (S9)
Rollback: uninstall the test app and the location-faking app from the trial phones after the field day
Observability: the report's app version and file checksums; the check screen's per-home states, as written in the run record
Documentation: the evidence record of each run, in plain English, for the lead to file in the private kenya-rentals repository (Q-143), built from the person's run record and the export files, with each one-phone check item marked passed or failed and "verified only in the field"
Open-questions: Reading R-A (the field verdict counts only records from the check-in-only build) is put to komy at handoff approval. It is non-blocking, because the instructions already have the person record field homes only with the new build

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Verified only in the field. On each phone named in Q-145 that takes part: the run record states that anything held by 0.1.1 was exported and sent, every home finished, 0.1.1 uninstalled, and the new build installed from the file komy sent. The run record gives the phone letter, model and the version the start screen shows, equal to the version beside the build in kenya-rentals. It states that the only permission asked was location, that no camera permission was asked, and that no measuring or AR screen appears. A phone that cannot install or run the build is reported (S10) | VER-059 | real Android trial phones in Kenya | the TASK-005 build, sent by komy (Q-134) | every taking-part phone's items written as stated; version equal; zero camera prompts | manual field procedure; run record inspection | tester (building team) |
| AC2 | Verified only in the field, one-phone check part 1, on two phones. Phone A, as lister, records the reference of home K01. It is passed to phone B with mobile data and wifi off on both phones. B takes an inside and an entrance reading, each showing a distance. The app is force-stopped and reopened on B, and the readings are still listed. "Finish home" is run on both phones. The run record gives both check screens' text for K01: "reference held: no" and "finished". B's export holds the distances and no coordinate | VER-044 | two real Android trial phones in Kenya, the one empty room | the TASK-005 build | exact check-screen text in the run record; readings present after reopen; zero coordinates in the export | manual field procedure; run record and export inspection | tester (building team) |
| AC3 | Verified only in the field, one-phone check part 2. On B, with the location-faking test app chosen in developer settings, one reading is stored with mock flag "true". With it off, one reading is stored with "false". B's export holds both flags as stated. The run record states that the location-faking app was removed afterwards | VER-104 | phone B of AC2 in Kenya | the TASK-005 build; the location-faking test app | exact flag values in the export; removal written in the run record | manual field procedure; run record and export inspection | tester (building team) |
| AC4 | Verified only in the field, one-phone check part 3. Home K02 is left unfinished: A records the reference at time TA, and B takes one reading at its own time TB. At about TA+23 h (A) and TB+23 h (B), each check screen shows K02 "reference held: yes". B is force-stopped and A is restarted. After more than TA+25 h (A) and TB+25 h (B), on reopening, each shows K02 "reference held: no" and "expired: left out", and "finish home" is refused. The run record gives each time and screen text. Each phone's export holds nothing of K02 | VER-044 | two real Android trial phones in Kenya | the TASK-005 build | each phone's checks at about 23 h and after 25 h from its own start; exact screen text in the run record; zero K02 records in the exports | manual field procedure; run record and export inspection | tester (building team) |
| AC5 | Verified only in the field, one-phone check part 4. The export files of A and B reach komy by WhatsApp or email, then a building session, and pass the schema. The building session sends komy the report made from them in the Claude app. komy opens it on her Android tablet and tells the lead that she sees the SPIKE-003 line, the K01 readings shown apart as "one-phone check, not counted", and no SPIKE-001 line | VER-044 | the export files of AC2 to AC4; komy's tablet | the TASK-005 report | zero schema errors; komy's confirmation recorded by the lead; zero SPIKE-001 lines | manual procedure; file inspection; komy's confirmation | tester (building team) |
| AC6 | Check-in field run, only after AC1 to AC5 pass. In at least 10 of the 12 named empty homes, each finished on every phone within 24 hours, the one lister phone chosen in Kenya records each home's reference. Each other taking-part phone takes an inside reading, an entrance reading and one counted away reading at least 500 m from the home. An away reading under 500 m is redone, and an expired home does not count. The report gives D per phone, the at-the-home distance and the SPIKE-003 verdict per phone and overall. These are recorded as evidence and reported to komy as product-owner. A FAIL goes to the lead under S2 | VER-044 | real empty homes in Kenya, the trial phones of AC1 | the export files of the field day, received through komy | at least 10 finished field homes (H), each record id once (Q-136), new-build records only (reading R-A); D exact to the metre as shown; verdict per the counting rules | manual field procedure, then the TASK-005 report | tester (building team) |
| AC7 | Before any run record is used, the building session that receives it from komy checks it for names, places (street, estate or building names, directions), addresses, phone numbers and email addresses. It replaces each one found with [REDACTED:personal-data] and notes how many it replaced, without repeating them (Q-137). Afterwards the evidence holds only the export files, their SHA-256 values, the reports and the checked run records. Inspection finds no address, coordinate, photo, screenshot, video, person's name, place, phone number or email address, and no unfinished or expired home | VER-044 | the receiving building session; the evidence record | every run record and the evidence of AC1 to AC6 | zero such items left after the check; the replacement count recorded | check of each run record before use, then inspection | data-owner |
