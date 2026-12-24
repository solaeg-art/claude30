# Execution handoff packet

> Author: delivery slicer. Covers the Now slice only: SLICE-001, the Android
> field-trial test app for the Kenya measuring trial (SPIKE-001) and the
> check-in trial (SPIKE-003), on test data only, installed from a download
> link, with no real person, home or fee in any service copy. This is a
> contract, not implementation micromanagement: it fixes outcomes,
> constraints, interfaces and accepted decisions, and never prescribes source
> files, classes, algorithms or estimates unless an approved ADR makes them
> contractual. The execution planner owns file scope and estimates. Each task
> has 1 to 7 acceptance criteria.
>
> Sensitive profile (MANIFEST.md "Profile"): this packet can be written,
> frozen and reviewed; whether it can be authorized for the building team
> follows the project's sensitive-work setting, which the lead checks.
>
> Rework of readiness pass 001 (reviews/readiness-001.md, F-001 to F-009)
> with komy's answers Q-125 to Q-130; see "Readiness rework" at the end.

## Packet
Initiative: I-003
Requirements-baseline: v015 sha256:e72e646e204bcc05a6f2181d30dfdcdb6b88a89d340563cdab1b42ab8d937535
Design-baseline: v006 sha256:ab07e895f168136c0dd7249d26422855a92ec7a25b36f2b95878acd657d0851f
Delivery-baseline: v001 sha256:9efb59830faa45ff1c7047e466c0e5b4196f6118d4d3a3c4d7ed9b878ead2465
Slice: SLICE-001
Repository: /home/user/kenya-rentals
Target-branch: main
Base-sha: 3daa11d6b61ddcdbb0d0b2710a980313233c5462
Clean-tree-policy: Execution starts from a clean working tree in the clone at Repository, checked out on main at Base-sha (local main, HEAD and origin refs/heads/main all equal, see "Repository and base"). By komy's answer Q-125 (receipt user-turn:2026-12-24/It's new, so push to its default branch, with no pull request.), work lands directly on the default branch main with no pull request, because the repository is new; the building team's own review and test still pass before each push. For the toolkit's drift check to pass, the clone must have HEAD at Base-sha when the packet enters readiness review and when it is exported; if main has moved by then, the slicer assesses the changed paths and no SHA is substituted silently.
Prohibited-paths: in the planning repository (claude30): `.discovery/`, `scripts/pex/`, `.claude/`, `CLAUDE.md`, `AGENTS.md`, `HOW-TO-USE.md`, `BUILD-STEPS.md`; execution writes no planning artifact, manifest or baseline. In the Kenya repository: the existing `README.md` may be extended but not deleted; nothing else exists at Base-sha.
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8
Build-test-constraints: Android only (CON-008, ADR-004); the test app is built in the agent team's cloud Linux sessions, with no Mac, Apple account or hosted iPhone build service; room measuring uses Google's ARCore and returns a floor area with a confidence or "cannot measure", never a guess (ADR-004, DEC-010); the test build is sideloaded from a download link and is never distributed through Google Play, with no store listing or closed test (Q-086 and Q-120 apply from SLICE-006); a Google account is allowed on the trial phones only to install or update Google Play Services for AR and the location-faking test app from the Play store, and it holds no project data (Q-130); automated checks run on an Android emulator using the emulator's virtual room and made-up plane and position input of known size, with no camera video, photo or recording of any real place (Q-126), and measuring accuracy is judged only in the field (TASK-004); real-phone checks are done by the person komy names in Kenya (TASK-004); no real names, phone numbers, addresses, photos or videos anywhere, and no coordinates kept beyond the deletion rules of Q-129: code, tests, fixtures, evidence, results (MANIFEST.md data handling policy, 03-options D12, Q-115, Q-129); the Kenya person's name and any contact detail never appear in evidence or model context and are written [REDACTED:personal-data]; any running cost during the building phase stays within komy's limit of USD 100 a month (Q-121), and this slice is expected to need no paid service
Handoff-consumption: git-reference

## Repository and base
Read on 2026-12-24 with read-only commands.

| Ref | Commit | Relation to Base-sha |
| --- | --- | --- |
| Clone HEAD (`git rev-parse HEAD`; branch main tracking origin/main; working tree clean) | 3daa11d6b61ddcdbb0d0b2710a980313233c5462 | Equal |
| Remote main (`git ls-remote origin`, refs/heads/main) | 3daa11d6b61ddcdbb0d0b2710a980313233c5462 | Equal: no drift on the target branch |
| Remote HEAD (same call) | 3daa11d6b61ddcdbb0d0b2710a980313233c5462 | Equal |
| Remote refs (same call) | HEAD and refs/heads/main only | No other branch on the remote |
| History (`git log --all` in the clone) | one commit, "Initial commit" | The clone is shallow (`git rev-parse --is-shallow-repository` is true; `.git/shallow` lists Base-sha as the boundary), so this shows only what the clone holds, not the full remote history. The remote history was not deepened from here. Base-sha is confirmed by the refs above; the history is not |
| Tracked files (`git ls-files`) | `README.md` only | — |

The clone's `origin` is `https://github.com/solaeg-art/kenya-rentals`, a
private repository komy created for the Kenya build (CON-001, DEC-005); the
lead recorded it with `pex.sh repo` as the Execution-repository with this
Base-sha. The packet's `Repository` is the local clone path because the
drift check reads it and needs a local Git directory. The packet itself is
consumed from the planning repository `/home/user/claude30`
(git-reference), whose own commits are not drift for this packet.

## Blocking questions
none

## Accepted non-blocking uncertainties
- Q-119 (answered, deferred by komy): komy names the person on the ground in Kenya, at least 3 Android phones and the empty homes before the SLICE-001 field days. Building (TASK-001 to TASK-003) does not wait for it; only TASK-004 does.
- Q-083 (answered): the field trials run once the test app is ready, carried out by the person komy has in Kenya.
- Q-120 and Q-086 (answered): a personal Google Play account later, for the closed test in SLICE-006. The Now test app is not distributed through Google Play; it installs from a download link.
- Q-121 and Q-094 (answered in part): building-phase cost limit USD 100 a month now; support names and night contact before SLICE-007, not needed here.
- Q-122 (answered): the lead drafts the written questions to two CBK-authorised payment providers and komy sends them (RQ-006). Not part of this slice; it gates SLICE-007 and SLICE-008.
- Q-123 (answered): SPIKE-002 (web-page camera trial) is left out of the Now slice.
- Q-117 (open): keeping period for refused or withdrawn applicants. Does not apply to SLICE-001: no applicant, account or ID exists in this slice.
- Q-115 (answered): no real home is listed in the service while rooms are measured in a trial; trial records are numbers only.
- Q-116 (answered): if SPIKE-001 fails, the hand-measurement fallback is decided in a new decision record; the pass mark is never quietly relaxed. DEC-011 (3) does the same for SPIKE-003.
- Q-082 (answered): SPIKE-001 pass line, at least 19 of 20 test areas within 5% of the tape floor area, none worse than 10%, and "cannot measure" shown instead of a wrong number.
- Q-124 (answered, risk-owner; komy: "Yes to both", user-turn:2026-12-24/Yes to both): an area where the phone said "cannot measure" counts as a miss (not within 5%), and each test phone must pass on its own. A phone model that fails is not a pass; using it with hand measurement later is a new decision record (Q-116).

Owner answers recorded for the readiness rework (MANIFEST.md "Questions"):
- Q-125 (answered; receipt user-turn:2026-12-24/It's new, so push to its default branch, with no pull request.): work is pushed to the default branch main with no pull request, after the building team's own review and test.
- Q-126 (answered, data-owner; receipt user-turn:2026-12-24/Approve all): TASK-001's automated checks use the Android emulator's virtual room and made-up plane and position input of known size, with no camera video of any real place; accuracy is judged only in the field.
- Q-127 (answered, product-owner; receipt user-turn:2026-12-24/Approve all): one trial phone acts as the lister and records each home's reference point; the other phones check in against it, as in the real service (ADR-006).
- Q-128 (answered, product-owner; receipt user-turn:2026-12-24/Approve all): readings flagged fake are left out and shown apart; poor-accuracy readings are kept; away readings under 500 m are left out and redone; each phone passes on its own; exactly 5.0% counts as within; unrounded values are compared; 19 of 20 means at least 95%.
- Q-129 (answered, data-owner; receipt user-turn:2026-12-24/Approve all): each reading's position is deleted once its distance is worked out; a home's reference point is deleted at "finish home", or automatically 24 hours after its last reading; exports leave out unfinished homes.
- Q-130 (answered, data-owner; receipt user-turn:2026-12-24/Approve all): a Google account is allowed on the trial phones only to install Google AR services and the location-faking test app from the Play store, holding no project data; the app shows and records each AR support state.

### Counting rules for the two reports (Q-082, Q-124, Q-128, DEC-011 (1) (b))
SPIKE-001, per phone:
- difference = (camera area minus tape area) divided by tape area, compared unrounded; the value shown is rounded to 1 decimal, but the class always follows the unrounded value (for example +5.04% is shown as 5.0% and is not within 5%);
- within 5%: unrounded difference of at most 5% either way, so exactly 5.0% is within (Q-128);
- between 5% and 10%: more than 5% and at most 10% either way; exactly 10.0% is not worse than 10% (Q-132, receipt user-turn:2026-12-24/Approve both);
- worse than 10%: more than 10% either way;
- "cannot measure" counts as a miss (Q-124), that is, as not within 5%;
- a phone passes when (within 5%) divided by (all its areas, including "cannot measure") is at least 95% (Q-128: 19 of 20 means at least 95%) and no area is worse than 10%;
- SPIKE-001 passes only when every phone passes on its own (Q-124).

SPIKE-003:
- the reference point of each home is recorded by the one lister phone (Q-127); genuine readings are the inside and entrance readings of the other phones against it;
- readings flagged fake (mock-location flag "true") are left out of every count and shown apart (Q-128);
- readings with a poor reported accuracy are kept (Q-128); their accuracy is shown;
- away readings with a distance under 500 m are left out, shown apart and redone in the field (Q-128);
- for each checking-in phone, D(phone) is the smallest distance that accepts at least 95% of that phone's counted genuine readings: the k-th smallest, where k is 95% of the count rounded up; distances are compared unrounded;
- a phone passes when D(phone) is below every one of its counted away readings (each phone passes on its own, Q-128);
- the at-the-home distance is the largest D(phone), shown rounded up to a whole metre: the smallest single distance that accepts at least 95% of every phone's genuine readings;
- SPIKE-003 passes only when every checking-in phone passes and that distance is below every counted away reading of every phone (DEC-011 (1) (b)); otherwise "no distance separates" (S2).

## Approvals and residual-risk acceptance
- requirements/v015 sha256:e72e646e204bcc05a6f2181d30dfdcdb6b88a89d340563cdab1b42ab8d937535: approved by komy (product-owner) on 2026-12-24T18:23:09Z, wording "Approve version 15"
- design/v006 sha256:ab07e895f168136c0dd7249d26422855a92ec7a25b36f2b95878acd657d0851f: approved by komy (architect, data-owner, risk-owner) on 2026-12-24T19:14:04Z, wording "Accept and approve"
- delivery/v001 sha256:9efb59830faa45ff1c7047e466c0e5b4196f6118d4d3a3c4d7ed9b878ead2465: approved by komy (product-owner, delivery-rep) on 2026-12-24T19:26:32Z, wording "Approve all"; SLICE-001 is the only Now slice, and a one-phone check in Kenya comes before the two field days
- Decisions in force for this slice: DEC-010 (risk-owner, decided 2026-12-24T18:27:51Z) and DEC-011 (product-owner, decided 2026-12-24T18:27:51Z)

Residual risks accepted by komy (MANIFEST.md "Risks") and linked to this
slice: RISK-017 and RISK-018 (risk-owner, "Accept all 20"); RISK-104,
RISK-111 and RISK-123 (risk-owner, "Accept and approve").

Remaining exposure, named against an existing risk: under Q-129 a trial
phone holds the reference point of an unfinished home for up to 24 hours
after that home's last reading. If the phone is lost, stolen or handed on in
that time, it holds where a real empty home is. The existing risk this falls
under is RISK-013 (exact home locations exposed; acceptance owner
risk-owner, accepted in MANIFEST.md under "Accept all 20"). komy, as
risk-owner, accepted this trial exposure as covered by RISK-013, with stop
condition S7 (Q-131, receipt user-turn:2026-12-24/Approve both). Execution
never accepts a risk.

## Change control
Material requirement or design changes found during execution return to the owning gate through the pre-execution lead (`pex.sh reject` / `pex.sh invalidate`). Execution never absorbs them silently.

### Stop-and-return conditions
Execution stops the affected task and reports to the pre-execution lead, with the evidence, without working around it, when any of these occurs:

- S1 (DEC-010 (3), Q-116): the SPIKE-001 verdict is "fail". Nothing is retuned to make it pass: no area is removed, no tape value is changed, no counting rule is changed. The result goes to the lead for a new decision record for the risk-owner.
- S2 (DEC-011 (3)): no distance separates genuine check-ins from the away readings. The result goes to the lead for a new decision record for the product-owner.
- S3 (D12, Q-115, Q-129, data handling policy): any step would store or send a photo, a video, a camera recording of a real place, an address, a person's name or number, or a coordinate beyond the Q-129 deletion rules, or the trial would need a sign-in with a real identity.
- S4 (ADR-004): measuring cannot be done with ARCore on Android, or a criterion would need an iPhone, a Mac or a hosted iPhone build service.
- S5: a new outside service, a server, an account, a paid dependency or an Android permission beyond those under each task's Permissions-and-dependencies is needed. The one account allowed is a Google account on the trial phones, used only to install or update Google Play Services for AR and the location-faking test app from the Play store, holding no project data (Q-130); any other use of it is S5.
- S6: the design does not say something a criterion needs and no delegated choice covers it. Ask through the lead; do not guess.
- S7: a trial phone is lost, stolen or wiped while it holds an unfinished home's reference point. The person tells the building team the same day, and the lead tells komy as risk-owner (RISK-013, accepted for this exposure in Q-131).

### Task order
TASK-001 and TASK-002 can be built in either order and need no phone and no person in Kenya: their automated checks use the emulator's virtual room, made-up plane and position input and simulated locations (Q-126). TASK-003 needs the records of both. TASK-004 starts only when TASK-001 to TASK-003 pass and komy has named the person, phones and homes (Q-119); it first checks each candidate phone's AR support state, then runs the one-phone check, then the two field days. Measuring accuracy is judged only in the field (Q-126). The slice's result is two plain answers for komy: SPIKE-001 pass or fail (to the risk-owner) and SPIKE-003 pass or fail with the at-the-home distance (to the product-owner).

## TASK-001 - Measure each test area with the phone camera, or say "cannot measure", next to its tape size
Owning-gate: 6
Links: SLICE-001, BR-010, FR-008, FR-013, NFR-005, CON-008, RISK-017, RISK-111, RISK-123, ADR-004, DEC-010
Verification: VER-039, VER-059
Problem: Whether a phone camera can measure Kenyan rooms within 5% (NFR-005) is unknown, especially for dim or small rooms and low-cost phones (RISK-017, RISK-111). DEC-010 keeps camera measuring but allows no real person, home or fee until SPIKE-001 passes in Kenya, and SPIKE-001 cannot run without a test app (Q-083).
Actor: the person komy names in Kenya (Q-119), measuring empty test rooms on each test phone with a tape measure at hand
Outcome: on each Android test phone, the app shows and records the phone's AR support state and what to do about it, measures a test area's floor area by tapping its corners or shows "cannot measure", takes the tape length and width, and keeps one numbers-only record per area and phone
Business-value: produces the measurements SPIKE-001 (VER-039) needs, which decide whether camera measuring becomes the normal method for listings (OUTCOME-001, BR-010, DEC-010)
Risk-class: standard
Risk-class-rationale: the camera runs inside real empty homes but nothing it sees is stored; no service copy, account or personal data is touched
Smallest-viable-slice: one screen flow per area (AR support state, corner taps, area or "cannot measure", tape length and width) and a numbers-only record of it
Why-not-smaller: without the tape entry next to the camera result there is nothing to compare, and without the support state a phone that cannot measure would look like a phone that measures badly
Blast-radius: the trial phones only; no server, no service copy, no other actor; a fault loses trial records on one phone, which are re-measured
In-scope: the phone's own AR support check, shown and recorded as one of five states with the step the person takes (Q-130): "supported" (measure), "not installed" (install Google Play Services for AR from the Play store, then reopen the app), "too old" (update Google Play Services for AR from the Play store, then reopen), "unsupported" (this phone cannot take part in measuring; the person tells the building team, and before the field days the phone is replaced, 03-options SPIKE-001), "unknown" (wait and retry; measuring does not start and nothing is recorded as unsupported while the state is unknown); corner-tap floor-area measuring of the main rectangle (Q-048) with ARCore, giving square metres with the module's confidence or "cannot measure"; tape length and width entry in metres and the tape area as their product; the area type (room, hall, kitchen, living room, bathroom, balcony) and the flags "under 6 square metres" and "dim"; fixed labels for homes and areas (for example H01, H01-A03); working with no data signal
Out-of-scope: hand measurement as a listing feature, the "measured by hand" label and the server switch per phone model (SLICE-002, VER-108); filming tours or street clips; any listing, account or service copy; Swahili screens (FR-027 is not linked to this slice, the trial app is not a service screen); iPhone and ARKit (SLICE-011); the web-page camera trial SPIKE-002 (Q-123); judging measuring accuracy before the field days (Q-126)
Fixed-decisions: DEC-010 (phone augmented reality with the lister tapping room corners; "cannot measure" instead of a guess; no real home listed, trials in real empty rooms record numbers only; pass line Q-082); ADR-004 (Android only, ARCore native measuring that returns an area with a confidence or "cannot measure", never a guess; built in the agent's Linux session; React Native with Expo for the product app); Q-126 (test input: emulator virtual room and made-up plane and position input of known size, no camera video of a real place); Q-130 (the five AR support states shown and recorded)
Delegated-choices: whether the throwaway test app is a plain native Android app or is built inside the React Native and Expo shell ADR-004 sets for the product app (03-options SPIKE-001 notes the native toolkit as the official route); how corner taps, confidence and "cannot measure" thresholds are implemented, provided the module never shows a number it reports as unsure; where in the measuring path the made-up plane and position input is fed in for tests; screen layout and wording in plain English; how records are stored on the phone
Constraints: data handling policy and 03-options D12 (numbers only; no photo, video, address, person or belonging stored; camera frames are never saved); Q-126 (no camera video of any real place in tests or fixtures); Q-115 (no real home listed in any service); CON-008 (Android); NFR-005 (5% of the tape floor area); RISK-123 (no service copy receives anything)
Permissions-and-dependencies: Android camera permission; Google Play Services for AR on the test phones, installed or updated from the Play store with a Google account that holds no project data (Q-130); no other permission, service or paid dependency
Migration: none
Rollout: inside the test build of TASK-003 only, to the trial phones; no store
Rollback: uninstall the test app from the trial phones; nothing else holds its data
Observability: every record carries the phone model, the AR support state, the app version and a timestamp
Documentation: the measuring steps and the five AR support states with what to do in each, in the field instructions of TASK-003
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | For each AR support state the phone's check can return, the app shows the phone model, the state ("supported", "not installed", "too old", "unsupported", "unknown") and the step the person takes, and records the state; only "supported" lets measuring start; under "unsupported" every area the person starts is recorded as "cannot measure" with reason "AR not supported"; under "unknown" nothing is recorded as unsupported and the app retries the check; the app does not crash in any state | VER-059 | Android emulator, one AR-capable image and one without AR support, with the other states simulated at the check | none | exact state text, step text and record per state; zero crashes | automated UI test per state | tester (building team) |
| AC2 | Display check with made-up input: given made-up plane and corner positions of a 3.00 m by 4.00 m rectangle, the app shows one floor area in square metres to 2 decimals with a confidence value and records the same unrounded value. This checks display and recording only; measuring accuracy on real phones is judged in the field (Q-126) | VER-039 | Android emulator (virtual room) with made-up plane and position input | made-up plane and positions of known size, 12.00 m² | shown area 12.00 m², within plus or minus 0.01 m² of 12.00 | automated test | tester (building team) |
| AC3 | "Cannot measure" behaviour: with made-up input in which tracking is lost, or the module reports low confidence, the app shows "cannot measure" with its reason and records no number | VER-039 | Android emulator (virtual room) with made-up input | made-up input with tracking lost; made-up input with low confidence | zero numbers shown or recorded in both cases | automated test | tester (building team) |
| AC4 | Entering tape length 3.40 and width 2.85 records tape area 9.69 m²; with a camera area of 10.10 m² the record shows a difference of +4.2% ((camera minus tape) divided by tape) and keeps the unrounded difference; each record holds exactly: home label, area label, area type, under-6 flag, dim flag, camera area or "cannot measure" with reason, confidence, tape length, tape width, tape area, difference, phone model, AR support state, app version, timestamp | VER-039 | Android emulator | entered values above | areas exact to 2 decimals, shown difference to 1 decimal, stored difference unrounded | automated test plus inspection of the stored record | tester (building team) |
| AC5 | After measuring three areas, the phone's gallery and the app's private storage hold no image or video file, and no record field accepts free text (labels follow the fixed pattern only) | VER-039 | Android emulator | three areas from AC2 to AC4 | zero image or video files; zero free-text fields | automated storage listing and record schema check | tester (building team) |
| AC6 | With all networks off, two areas are measured and recorded, the app is closed and reopened, and both records are still there unchanged | VER-059 | Android emulator, airplane mode | two areas from AC2 | both records present and identical | automated test | tester (building team) |

## TASK-002 - Record check-in distances at each test home against the lister phone's reference point, without keeping where the home is
Owning-gate: 6
Links: SLICE-001, FR-029, CON-008, RISK-013, RISK-018, RISK-104, RISK-123, ADR-006, DEC-011
Verification: VER-044, VER-104, VER-059
Problem: A viewing check-in counts when the phone's location is within the at-the-home distance of the place the tour was filmed (ADR-006), but that distance is not known (RISK-018, RISK-104). DEC-011 sets it from SPIKE-003 in Kenya: the smallest distance accepting at least 95% of genuine check-ins that still rejects a phone 500 metres away. The trial needs a way to record those distances the way the service will measure them, between the lister's phone and another phone.
Actor: the person komy names in Kenya (Q-119), with one trial phone acting as the lister and the other trial phones checking in, inside, at the entrance of and at least 500 metres away from each empty test home
Outcome: at each test home the lister phone records the reference point; each other phone receives it at the home and records readings labelled inside, entrance or away, each kept only as its distance from the reference with the phone's reported accuracy and mock-location flag; each reading's own position is deleted as soon as its distance is worked out; the reference is deleted from every phone at "finish home", or automatically 24 hours after the home's last reading
Business-value: produces the distances SPIKE-003 needs to set the at-the-home distance (DEC-011 (1) (b)) that check-ins in SLICE-004 use (OUTCOME-001, FR-029)
Risk-class: sensitive
Risk-class-rationale: the phones briefly hold the location of real homes; the data policy, D12 and Q-129 allow distances only beyond the deletion rules, so a slip here would put an address-like value in a record
Smallest-viable-slice: one lister reference per home, passed to the checking-in phones, labelled readings, distance with accuracy and mock flag, the Q-129 deletions
Why-not-smaller: without the lister's reference the trial measures one phone's repeat error, not the error between two phones that the service has (Q-127); without accuracy and the mock flag the result cannot be judged (RISK-104); without the deletions the phones would keep where the home is
Blast-radius: the trial phones only; no server or service copy; a fault loses one home's readings, which are retaken; a lost phone may hold one unfinished home's reference for up to 24 hours (RISK-013, S7, Q-131)
In-scope: one trial phone acting as the lister for every home, recording the reference point inside the home the way a lister's phone records the place when a tour is filmed (Q-127, ADR-006); passing that reference to each checking-in phone at the home, phone to phone, with no network service; readings labelled inside, entrance or away on the checking-in phones, each storing the unrounded distance from the reference, the phone's reported accuracy, the Android mock-location flag, the phone model of the reading and of the lister phone, and a timestamp; deleting each reading's own position as soon as its distance is worked out, also when the app stops in the middle of a reading (Q-129); a live distance shown while walking to the away point, and an away reading under 500 m marked "under 500 m: walk further and take it again", kept apart and left out of the counts (Q-128); "finish home" on each phone, which deletes that home's reference; automatic deletion of a home's reference 24 hours after its last reading, also after a crash or restart (Q-129); working with no data signal
Out-of-scope: viewings, holds, in-person codes, offline check-in rules and any money or strike row (SLICE-004, ADR-002); any map, address or place name; sending locations to any server or outside service
Fixed-decisions: DEC-011 (phone location plus in-person code; the distance is the smallest that accepts at least 95% of genuine check-ins at the test homes while rejecting a phone 500 metres away; test copies use a test distance; trials in real empty homes record distances only); ADR-006 (location, reported accuracy and the Android mock-location flag are recorded for every check-in; distance is measured from the place the tour was filmed); Q-127 (one lister phone records each home's reference, the other phones check in against it); Q-128 (away readings under 500 m left out and redone); Q-129 (deletion rules)
Delegated-choices: how location is requested (provider, how long to wait for a fix), provided accuracy is recorded as reported; how distance is worked out; how the reference passes from the lister phone to the checking-in phones at the home, provided it uses no network service, needs no permission beyond those listed below, and the copy on each checking-in phone follows the same deletion rules; how the 24-hour deletion is triggered, provided it also happens when the app has crashed or not been opened; screen layout and wording in plain English
Constraints: data handling policy and 03-options D12 (distances only, no address); Q-129 (a reading's position deleted once its distance is worked out; a reference deleted at "finish home" or 24 hours after the home's last reading; coordinates exist only on the trial phones); Q-115 (no real home listed in any service); CON-008 (Android); RISK-104 (mock flag recorded); RISK-013 (remaining exposure of an unfinished home on a lost phone, S7, accepted in Q-131); RISK-123 (no service copy receives anything)
Permissions-and-dependencies: Android fine-location permission while the app is open; the camera permission of TASK-001 if the reference is passed by a code shown on the lister phone and scanned by the others; no background location, no other permission, service or paid dependency
Migration: none
Rollout: inside the test build of TASK-003 only, to the trial phones; no store
Rollback: uninstall the test app; the phones hold no coordinate once each home is finished or 24 hours after its last reading
Observability: every reading carries phone models, reported accuracy, mock flag, app version and timestamp
Documentation: the check-in steps in the field instructions of TASK-003: which phone is the lister, passing the reference, taking readings, reaching a point at least 500 metres from the home and redoing an away reading under 500 m, finishing the home on every phone, and what to do if a phone is lost (S7)
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | A simulated lister phone records a reference location and passes it to a second simulated phone with all networks off; the second phone's readings at 12 m (entrance), 4 m (inside) and 520 m (away) from it are each stored with label, unrounded distance, reported accuracy, mock-location flag, the models of both phones and a timestamp | VER-044 | two Android emulator instances with simulated locations, networks off | made-up coordinates far from any Kenyan home, used only inside the test | distances within 1 m of 12, 4 and 520 | automated test | tester (building team) |
| AC2 | With a mock-location provider active, a reading is stored with mock flag "true"; with it off, "false" | VER-104 | Android emulator with a mock-location test provider | the AC1 coordinates | exact flag values | automated test | tester (building team) |
| AC3 | Each reading's own position is gone from the app's storage as soon as its distance is stored; when the app is killed after a position fix and before the distance is stored, no position of that reading is found after restart | VER-044 | Android emulator | the AC1 coordinates; a forced stop between fix and save | zero reading positions found in both cases | automated storage inspection | tester (building team) |
| AC4 | After "finish home" on a phone, that phone's storage holds no latitude, longitude or other coordinate for that home, on the lister phone and on each checking-in phone; only labels, distances, accuracy, flags, phone models and timestamps remain | VER-044 | two Android emulator instances | one home from AC1 | zero coordinates found | automated storage and record inspection | tester (building team) |
| AC5 | A home left unfinished has its reference deleted from every phone 24 hours after its last reading, including when the app crashed after the last reading and was not reopened, and when the phone was restarted | VER-044 | Android emulator with a controlled clock | one unfinished home from AC1; a forced crash; a restart | reference present at 23 h 59 min, absent at 24 h 1 min, in all three cases | automated test with controlled clock | tester (building team) |
| AC6 | An away reading at 480 m is shown "under 500 m: walk further and take it again", marked as left out, and a new away reading at 510 m is stored as the counted one | VER-044 | Android emulator with simulated locations | readings at 480 m and 510 m from the AC1 reference | exact marking; one counted away reading | automated test | tester (building team) |
| AC7 | With mobile data and wifi off and location on, a reference and two readings are recorded, the app is closed and reopened, and the readings are still there | VER-059 | Android emulator, data off, simulated location on | the AC1 coordinates | both readings present and identical | automated test | tester (building team) |

## TASK-003 - Install the test app from a link, export the results and give komy a plain pass-or-fail report
Owning-gate: 6
Links: SLICE-001, BR-010, FR-013, FR-029, NFR-005, CON-008, RISK-017, RISK-018, RISK-123, ADR-004, DEC-010, DEC-011
Verification: VER-059, VER-039, VER-044
Problem: The person in Kenya must install the app without Google Play, and komy, on her tablet, needs a plain answer for each trial against the approved pass lines and counting rules, not raw records.
Actor: the person komy names in Kenya, installing the app and sending results; komy, reading the report on her Android tablet
Outcome: a signed test build installs on any Android test phone from a download link; each phone exports the records of its finished homes as one numbers-only file through the phone's own share action; a report made from those files tells komy, in plain English, SPIKE-001 pass or fail and SPIKE-003 pass or fail with the at-the-home distance, using the counting rules of this packet
Business-value: turns the trial into the two answers DEC-010 and DEC-011 wait for (OUTCOME-001)
Risk-class: standard
Risk-class-rationale: it moves numbers-only files from the phones to the building team and komy; no service copy, account or personal data
Smallest-viable-slice: one installable build with its checksum, one export file per phone, one report computed from the files
Why-not-smaller: without the link the person cannot install, without export the results stay on the phones, and without the report komy gets numbers instead of the answer
Blast-radius: the trial phones, the export files and the report; a wrong verdict would mislead komy, so the counting rules are tested on fixed fixtures, including their boundaries
In-scope: a signed test build and a download link; the version shown on the start screen; one export per phone holding every record of TASK-001 and of the finished homes of TASK-002 and nothing else; a report per phone and for all phones, applying "Counting rules for the two reports"; the field instructions
Out-of-scope: Google Play distribution, closed test or store listing (SLICE-006, Q-120); any server or account; deciding what happens after a fail (the lead and komy, S1, S2)
Fixed-decisions: DEC-010 and Q-082 (pass line); Q-124 and Q-128 (counting rules); DEC-011 (1) (b) (smallest distance accepting at least 95% of genuine check-ins while rejecting a phone 500 metres away); Q-129 (exports leave out unfinished homes); ADR-004 (Android test build made in the agent's Linux session)
Delegated-choices: where the build is hosted for the link, provided only people komy gives the link to can reach it and it is not a store listing; export format, provided it is checked against a fixed schema; whether the report is made on a phone or by the building team from the files; the report's format, provided it opens on an Android tablet without installing anything
Constraints: data handling policy and D12 (exports and report hold numbers and fixed labels only); Q-129; Q-121 (any hosting within USD 100 a month, expected free); CON-008; RISK-123 (nothing reaches a service copy)
Permissions-and-dependencies: the trial phones allow installing apps from outside the store for the browser or file app used ("install unknown apps"); no other permission, service or paid dependency
Migration: none
Rollout: the link is given by komy to the person in Kenya only; one build version for the one-phone check and the field days unless a fix is needed, in which case the version number changes and records carry it
Rollback: uninstall from the phones and remove the file behind the link
Observability: the report names the app version and the SHA-256 of each export file it was made from
Documentation: plain-English field instructions for the person in Kenya: installing from the link, the Google account rule (Q-130), the five AR support states and what to do in each, the one-phone check, measuring with the tape, the lister phone and the check-in readings, the walk to at least 500 metres and redoing a short away reading, finishing each home on every phone, what to do if a phone is lost (S7), exporting and sending the files; and a one-paragraph note for komy on how to read the report
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Opening the download link on an Android phone with "install unknown apps" allowed installs the signed test build without the Play store; the link page shows the build's version and SHA-256, and the app's start screen shows the same version | VER-059 | Android emulator with a browser, then the one-phone check in TASK-004 | the signed test build | version equal; SHA-256 equal to the file's | automated install test, inspection | tester (building team) |
| AC2 | "Export results" on a phone holding the TASK-001 records, one finished home and one unfinished home produces one file offered through the phone's share action; the file passes the fixed schema, holds every record of TASK-001 and of the finished home once, holds nothing of the unfinished home, and holds no coordinate, free text, photo or video; the app tells the person which homes were left out as unfinished | VER-039 | Android emulator | records from TASK-001 and TASK-002, one home finished and one not | every included record exactly once; zero records of the unfinished home; zero schema errors; zero coordinates | automated export and schema check | tester (building team) |
| AC3 | The measuring report, given fixture M-PASS (one phone, 30 areas: 29 within 5%, 1 at 7.0%, none "cannot measure"), shows that phone "SPIKE-001: PASS"; given M-FAIL-10 (29 within 5%, 1 at 11.0%) shows "FAIL: an area is worse than 10%"; given M-FAIL-SHARE (27 within 5%, 3 between 5% and 10%) shows "FAIL: 90.0% within 5%, at least 95% needed" | VER-039 | test run of the report on fixture files | made-up export files M-PASS, M-FAIL-10, M-FAIL-SHARE | exact verdicts and percentages to 1 decimal | automated test | tester (building team) |
| AC4 | The measuring report, given M-CM (28 within 5%, 2 "cannot measure", none worse than 10%), shows the counts within 5%, between 5% and 10%, worse than 10% and "cannot measure" and the verdict "FAIL: 93.3% within 5%, at least 95% needed" (Q-124); given M-PASS and M-CM together as two phones, the all-phones verdict is "FAIL" because one phone fails | VER-039 | test run of the report | made-up export files M-CM, and M-PASS with M-CM as two phones | exact counts and verdicts | automated test | tester (building team) |
| AC5 | Boundaries (Q-128, Q-132): M-EDGE-95 (20 areas: 19 within 5%, 1 at 6.0%) gives PASS at 95.0%; M-EDGE-PASS (30 areas: 29 within 5%, one of them at exactly +5.00% (tape 10.00 m², camera 10.50 m²), and 1 at exactly 10.00%) gives PASS, counting +5.00% as within and 10.00% as between, not worse (Q-132); M-EDGE-FAIL (30 areas: 28 within 5%, 1 at +5.04% shown as "5.0%", 1 at exactly 10.00%) gives "FAIL: 93.3% within 5%, at least 95% needed", counting +5.04% as between and 10.00% as between, not worse (Q-132) | VER-039 | test run of the report | made-up export files M-EDGE-95, M-EDGE-PASS, M-EDGE-FAIL | exact classes and verdicts; classes follow unrounded values | automated test | tester (building team) |
| AC6 | The check-in report applies the SPIKE-003 counting rules: given C-PASS (lister phone L and checking-in phones P1 and P2, each with 20 counted genuine readings of known distances and counted away readings between 520 m and 620 m), it shows D(P1) and D(P2) as each phone's 19th smallest genuine distance, the at-the-home distance as the larger, rounded up to a whole metre, each phone PASS and "SPIKE-003: PASS"; given C-FAIL (the same with P2's genuine readings spread so that D(P2) is 540 m, above its 520 m away reading) shows P2 "FAIL" and "SPIKE-003: FAIL: no distance separates"; given C-RULES (C-PASS plus one genuine reading flagged fake at 900 m, one genuine reading at 15 m with reported accuracy 80 m, one away reading at 480 m and readings taken by L) the fake-flagged and the 480 m readings are shown apart and left out, the 80 m-accuracy reading is counted, L's readings are not counted, and the verdict equals the one computed by hand from the counted readings | VER-044 | test run of the report | made-up export files C-PASS, C-FAIL, C-RULES | D exact to the metre as shown, comparisons on unrounded distances; exact verdicts and exclusions | automated test | tester (building team) |
| AC7 | The report opens on an Android tablet without installing anything, is in plain English, and shows the app version, the SHA-256 of each export file used, the SPIKE-001 and SPIKE-003 verdicts per phone and overall, the counts behind them and the readings left out with the reason for each | VER-039 | Android emulator with a tablet screen size | the AC3 to AC6 fixtures | all listed items present | inspection | tester (building team) |

## TASK-004 - Run the one-phone check and the two field days in Kenya, and report both answers to komy
Owning-gate: 6
Links: SLICE-001, BR-010, FR-013, FR-029, NFR-005, RISK-013, RISK-017, RISK-018, RISK-104, RISK-111, RISK-123, DEC-010, DEC-011
Verification: VER-039, VER-044, VER-104
Problem: The building team cannot hold a phone; only the field run in real empty Kenyan rooms gives the SPIKE-001 and SPIKE-003 answers, and measuring accuracy is judged only there (Q-126). Delivery v001 asks for a one-phone check before the two field days so they are not wasted.
Actor: the person komy names in Kenya (Q-119), guided by the field instructions; the building team's tester, who collects the files and makes the report; komy, who receives the answers as risk-owner and product-owner
Outcome: every trial phone with a known AR support state, a passed one-phone check in Kenya, then the two field days on the approved samples, and the two verdicts recorded as evidence and reported: measuring to the risk-owner, the at-the-home distance to the product-owner
Business-value: meets, or shows unmet, the DEC-010 (1) (a) and DEC-011 (1) (b) conditions before anything real (OUTCOME-001, RISK-123)
Risk-class: sensitive
Risk-class-rationale: real phones in real homes and a real person in Kenya; the evidence must stay numbers only and the person unnamed
Smallest-viable-slice: the AR support state of each candidate phone; one phone, one area and one home's readings for the check; then the minimum samples 03-options sets for SPIKE-001 and SPIKE-003
Why-not-smaller: the pass lines are only meaningful on the approved samples (03-options SPIKE-001, SPIKE-003)
Blast-radius: the trial phones and the evidence; no service copy or other actor; a lost phone is handled by S7 (RISK-013, Q-131)
In-scope: checking each candidate phone's AR support state and replacing an "unsupported" phone before the field days (03-options SPIKE-001); the one-phone check, including the real-phone mock-location part of VER-104; the measuring field run; the check-in field run with one lister phone; collecting the export files; the report; recording the evidence; reporting to komy through the lead
Out-of-scope: the tour start, upload resume and offline check-in field runs of VER-109 (SLICE-003 and SLICE-004); SPIKE-002 (Q-123); deciding on a fail (S1, S2)
Fixed-decisions: DEC-010 (1) (a) and (3); DEC-011 (1) (b) and (3); Q-082 pass line; Q-124 and Q-128 counting rules; Q-127 (one lister phone); Q-129 (deletion rules); Q-130 (Google account use); Q-116 (a fail goes to a new decision record)
Delegated-choices: the order of homes and phones over the two field days; which trial phone is the lister phone, provided it is the same one for every home; how files reach the building team, provided they are the unchanged exports and their SHA-256 values are recorded
Constraints: data handling policy and D12 (evidence holds export files and the report only; no address, photo, coordinate or name; the person in Kenya is written [REDACTED:personal-data]); Q-115; Q-129; Q-130 (the Google account on the trial phones is used only for the two installs and holds no project data); RISK-013 and S7 (Q-131); RISK-123; Q-119 (starts only when komy has named the person, phones and homes)
Permissions-and-dependencies: a Google account on the trial phones used only to install or update Google Play Services for AR and, on one phone, the location-faking test app from the Play store, holding no project data (Q-130); the location-faking app removed after the check; no other
Migration: none
Rollout: AR support states of candidate phones first; the one-phone check next; the field days only after it passes
Rollback: uninstall the test app and the location-faking app from the trial phones after the field days
Observability: the report's app version and file checksums; each phone's recorded AR support state
Documentation: the evidence record of each run, in plain English, for the lead to file
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Before the field days, each candidate trial phone shows and records its AR support state; any "not installed" or "too old" phone is brought to "supported" by installing or updating Google Play Services for AR from the Play store (Q-130), and any "unsupported" phone is replaced, so that at least 3 phones from different price bands, including at least one low-cost Tecno, itel or Samsung Galaxy A model, are "supported" | VER-039 | real Android trial phones in Kenya | the test build of TASK-003 | every phone's state recorded; at least 3 "supported" phones as listed | manual field procedure, export inspection | tester (building team) |
| AC2 | One-phone check: on one trial phone in Kenya the person installs from the link, measures one area with its tape size, acts as lister for one home's reference, takes one inside reading on a second phone (or, with one phone only, records the reading flow as far as it goes), takes one reading with a location-faking app on (stored with mock flag "true"), finishes the home and exports; the building team receives the file and it passes the schema | VER-104 | one or two real Android trial phones in Kenya, one empty room | the test build of TASK-003 | every step done; mock flag "true" for the faked reading; zero schema errors | manual field procedure, file inspection | tester (building team) |
| AC3 | Measuring field run: the phones of AC1 each measure at least 30 areas in at least 5 empty homes, including at least 5 bathrooms, 5 balconies, 5 areas under 6 square metres and 5 dim areas; the report gives the SPIKE-001 verdict per phone and overall under the counting rules, which is recorded as evidence and reported to komy as risk-owner | VER-039 | real empty homes in Kenya, real trial phones | the export files of the field days | sample sizes as listed or more; verdict per the counting rules (Q-082, Q-124, Q-128) | manual field procedure, then the report of TASK-003 | architect |
| AC4 | Check-in field run: in at least 10 empty homes, the lister phone records each home's reference, and each other trial phone takes inside and entrance readings and one counted away reading at least 500 metres from the home (an away reading under 500 m is redone); every home is finished on every phone; the report gives the at-the-home distance and the SPIKE-003 verdict per phone and overall, which are recorded as evidence and reported to komy as product-owner | VER-044 | real empty homes in Kenya, real trial phones | the export files of the field days | sample sizes as listed or more; D exact to the metre as shown | manual field procedure, then the report of TASK-003 | tester (building team) |
| AC5 | The evidence holds only the export files, their SHA-256 values, the report and the plain-English run records; inspection finds no address, coordinate, photo, video, person's name or phone number, and no unfinished home | VER-039 | the evidence record | the evidence of AC1 to AC4 | zero such items | inspection | data-owner |

## Readiness rework
Closes reviews/readiness-001.md.

| Finding | Change made | Where | Owner answer |
| --- | --- | --- | --- |
| F-001 | Recorded AR sessions removed. Automated checks use the emulator's virtual room and made-up plane and position input of known size, with no camera video of any real place; accuracy is judged only in the field. Build-test-constraints and Task order say so; TASK-001 needs no phone or person | Packet Build-test-constraints; Task order; TASK-001 In-scope, Out-of-scope, Fixed-decisions, Delegated-choices, Constraints, AC2, AC3 | Q-126 |
| F-002 | AC2 now states it checks display and recording only, with a tolerance of plus or minus 0.01 m² against the known 12.00 m² of the made-up input; "cannot measure" behaviour is its own criterion (AC3) | TASK-001 AC2, AC3 | Q-126 |
| F-003 | The delegated choice is removed. One trial phone acts as the lister and records each home's reference; the other phones receive it at the home and check in against it | TASK-002 Actor, Outcome, In-scope, Fixed-decisions, Delegated-choices, AC1; TASK-004 Delegated-choices, AC4; Counting rules | Q-127 |
| F-004 | Inclusion rules stated: fake-flagged readings left out and shown apart, poor-accuracy readings kept, away readings under 500 m left out and redone, each phone passes on its own, lister readings not counted; C-PASS away readings moved to 520 to 620 m; C-RULES fixture added | Counting rules; TASK-002 In-scope, AC6; TASK-003 AC6, AC7; TASK-004 AC4 | Q-128 |
| F-005 | Each reading's position deleted once its distance is worked out (including a stop mid-reading); reference deleted at "finish home" on each phone or 24 hours after the home's last reading (including after a crash or restart); exports leave out unfinished homes. The "not a new risk" conclusion is removed; the remaining exposure on a lost phone is named against RISK-013 for komy as risk-owner, with stop condition S7 | Approvals and residual-risk acceptance; S3, S7; TASK-002 Outcome, In-scope, Constraints, AC3, AC4, AC5; TASK-003 AC2; TASK-004 AC5 | Q-129 |
| F-006 | A Google account is allowed on the trial phones only to install or update Google Play Services for AR and the location-faking test app, holding no project data. The app shows and records five AR support states with the step for each; an unsupported phone is replaced before the field days. S5 names the one allowed account | Packet Build-test-constraints; S5; TASK-001 In-scope, Permissions-and-dependencies, AC1; TASK-003 AC1, Documentation; TASK-004 Permissions-and-dependencies, AC1 | Q-130 |
| F-007 | Boundaries and rounding stated: exactly 5.0% is within, exactly 10.0% is not worse than 10% (Q-082 wording), classes follow unrounded values, 19 of 20 means at least 95%; boundary fixtures M-EDGE-95, M-EDGE-PASS, M-EDGE-FAIL added | Counting rules; TASK-001 AC4; TASK-003 AC5 | Q-128 |
| F-008 | The no-pull-request rule cites komy's answer and receipt | Packet Clean-tree-policy; Accepted non-blocking uncertainties | Q-125 |
| F-009 | The history row now says the clone is shallow, with Base-sha as its boundary, so the full remote history was not confirmed; Base-sha rests on the refs | Repository and base | none needed |
