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

## Packet
Initiative: I-003
Requirements-baseline: v015 sha256:e72e646e204bcc05a6f2181d30dfdcdb6b88a89d340563cdab1b42ab8d937535
Design-baseline: v006 sha256:ab07e895f168136c0dd7249d26422855a92ec7a25b36f2b95878acd657d0851f
Delivery-baseline: v001 sha256:9efb59830faa45ff1c7047e466c0e5b4196f6118d4d3a3c4d7ed9b878ead2465
Slice: SLICE-001
Repository: none (new repository: the Kenya rental-app repository required by CON-001 and DEC-005 does not exist yet; see "Repository and base")
Target-branch: main
Base-sha: none
Clean-tree-policy: Execution starts in the new, empty Kenya repository; its first commit is the building team's. Work happens on branches merged to main only after the building team's review and test and komy's OK, as for earlier initiatives. When the repository is created and a base commit exists before execution planning, the lead records it with `pex.sh repo` and this packet is refreshed packet-only with that path and SHA (drift rules in the execution-handoff skill); no SHA is ever substituted silently.
Prohibited-paths: in the planning repository (claude30): `.discovery/`, `scripts/pex/`, `.claude/`, `CLAUDE.md`, `AGENTS.md`, `HOW-TO-USE.md`, `BUILD-STEPS.md`; execution writes no planning artifact, manifest or baseline. In the new Kenya repository: none known.
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8
Build-test-constraints: Android only (CON-008, ADR-004); the test app is built in the agent team's cloud Linux sessions, with no Mac, Apple account or hosted iPhone build service; room measuring uses Google's ARCore and returns a floor area with a confidence or "cannot measure", never a guess (ADR-004, DEC-010); installed by sideloading a signed test build from a download link, with no Google Play account, store listing or closed test (Q-086 and Q-120 apply from SLICE-006); the building team cannot hold a phone, so automated checks run on an Android emulator (with an AR-capable image or recorded AR sessions) and real-phone checks are done by the person komy names in Kenya (TASK-004); no real names, phone numbers, addresses, coordinates kept past the trial, photos or videos anywhere: code, tests, fixtures, evidence, results (MANIFEST.md data handling policy, 03-options D12, Q-115); the Kenya person's name and any contact detail never appear in evidence or model context and are written [REDACTED:personal-data]; any running cost during the building phase stays within komy's limit of USD 100 a month (Q-121), and this slice is expected to need no paid service
Handoff-consumption: git-reference

## Repository and base
Read on 2026-12-24 with read-only commands.

| Item | Value | Note |
| --- | --- | --- |
| MANIFEST.md `Execution-repository` / `Base-sha` | none / none | No execution repository has been recorded for I-003 |
| Kenya rental-app repository | does not exist (only `/home/user/claude30` is present in this session) | CON-001 and DEC-005: Kenya and Qatar are two separate product repositories; 03-options "Reuse existing" rules out the I-001/I-002 repository |
| Planning repository `/home/user/claude30` HEAD (`git rev-parse HEAD`) | cd363f31b253f75040135c398a70d67f18a99360 (branch claude/pensive-albattani-a23nce) | Recorded for reference only: this is where the packet is consumed from (git-reference). It moved from 28d78421c485767541ff344b1460f8457c53fa7d to this commit while the packet was being written, because planning commits land here after every step. Used as the execution base, every later planning commit would show as drift, so it is not the Base-sha |

If komy and the lead decide instead that the test app is built inside the
planning repository, that is a change to this packet (Repository
`/home/user/claude30`, Base-sha its HEAD at freeze), and every later planning
commit then needs a drift assessment before export.

## Blocking questions
none

## Accepted non-blocking uncertainties
- Q-119 (answered, deferred by komy): komy names the person on the ground in Kenya, at least 3 Android phones and the empty homes before the SLICE-001 field days. Building (TASK-001 to TASK-003) does not wait for it; only TASK-004 does.
- Q-083 (answered): the field trials run once the test app is ready, carried out by the person komy has in Kenya.
- Q-120 and Q-086 (answered): a personal Google Play account later, for the closed test in SLICE-006. The Now test app needs no Google Play account; it installs from a download link.
- Q-121 and Q-094 (answered in part): building-phase cost limit USD 100 a month now; support names and night contact before SLICE-007, not needed here.
- Q-122 (answered): the lead drafts the written questions to two CBK-authorised payment providers and komy sends them (RQ-006). Not part of this slice; it gates SLICE-007 and SLICE-008.
- Q-123 (answered): SPIKE-002 (web-page camera trial) is left out of the Now slice.
- Q-117 (open): keeping period for refused or withdrawn applicants. Does not apply to SLICE-001: no applicant, account or ID exists in this slice.
- Q-115 (answered): no real home is listed in the service while rooms are measured in a trial; trial records are numbers only.
- Q-116 (answered): if SPIKE-001 fails, the hand-measurement fallback is decided in a new decision record; the pass mark is never quietly relaxed. DEC-011 (3) does the same for SPIKE-003.
- Q-082 (answered): SPIKE-001 pass line, at least 19 of 20 test areas within 5% of the tape floor area, none worse than 10%, and "cannot measure" shown instead of a wrong number.
- PQ-125 (proposed, non-blocking, below): how "cannot measure" areas and several phones count toward the Q-082 pass line. The report shows every count, so building does not wait; the answer is needed before komy reads the SPIKE-001 verdict (TASK-004).

## Proposed questions
| Id | Question | Options | Recommendation | Class | Answer owner | Due |
| --- | --- | --- | --- | --- | --- | --- |
| PQ-125 | Q-082 says "at least 19 of 20 test areas within 5%". (1) Does an area where the phone said "cannot measure" count as not within 5% (it gave no number), or is it left out of the count? (2) Must each test phone pass on its own, or is it enough that all phones together pass, with a failing phone model switched to hand measurement? | (1a) counts as not within 5% (1b) left out; (2a) each phone on its own (2b) all phones together | (1a) and (2a), the strict reading, so the pass mark is never relaxed by reading (Q-116). A phone model that fails can still be used with hand measurement later, which is a new decision record | non-blocking, risk-owner | komy | before the SPIKE-001 verdict is reported (TASK-004) |

## Approvals and residual-risk acceptance
- requirements/v015 sha256:e72e646e204bcc05a6f2181d30dfdcdb6b88a89d340563cdab1b42ab8d937535: approved by komy (product-owner) on 2026-12-24T18:23:09Z, wording "Approve version 15"
- design/v006 sha256:ab07e895f168136c0dd7249d26422855a92ec7a25b36f2b95878acd657d0851f: approved by komy (architect, data-owner, risk-owner) on 2026-12-24T19:14:04Z, wording "Accept and approve"
- delivery/v001 sha256:9efb59830faa45ff1c7047e466c0e5b4196f6118d4d3a3c4d7ed9b878ead2465: approved by komy (product-owner, delivery-rep) on 2026-12-24T19:26:32Z, wording "Approve all"; SLICE-001 is the only Now slice, and a one-phone check in Kenya comes before the two field days
- Decisions in force for this slice: DEC-010 (risk-owner, decided 2026-12-24T18:27:51Z) and DEC-011 (product-owner, decided 2026-12-24T18:27:51Z)

Residual risks accepted by komy (MANIFEST.md "Risks") and linked to this
slice: RISK-017 and RISK-018 (risk-owner, "Accept all 20"); RISK-104,
RISK-111 and RISK-123 (risk-owner, "Accept and approve"). This packet adds no
new residual risk. The trial phones briefly hold the location of real empty
homes while a home's readings are taken (TASK-002); keeping that on the
phone only and deleting it when the home is finished is how D12 and Q-115
are met, not a new risk. Execution never accepts a risk.

## Change control
Material requirement or design changes found during execution return to the owning gate through the pre-execution lead (`pex.sh reject` / `pex.sh invalidate`). Execution never absorbs them silently.

### Stop-and-return conditions
Execution stops the affected task and reports to the pre-execution lead, with the evidence, without working around it, when any of these occurs:

- S1 (DEC-010 (3), Q-116): the SPIKE-001 verdict is "fail". Nothing is retuned to make it pass: no area is removed, no tape value is changed, no tolerance is widened. The result goes to the lead for a new decision record for the risk-owner.
- S2 (DEC-011 (3)): no distance separates genuine check-ins from the phone 500 metres away. The result goes to the lead for a new decision record for the product-owner.
- S3 (D12, Q-115, data handling policy): any step would store or send a photo, a video, an address, a person's name or number, or a coordinate beyond the finishing of a home, or the trial would need a sign-in with a real identity.
- S4 (ADR-004): measuring cannot be done with ARCore on Android, or a criterion would need an iPhone, a Mac or a hosted iPhone build service.
- S5: a new outside service, a server, an account, a paid dependency or an Android permission beyond those under each task's Permissions-and-dependencies is needed.
- S6: the design does not say something a criterion needs and no delegated choice covers it. Ask through the lead; do not guess.

### Task order
TASK-001 and TASK-002 can be built in either order. TASK-003 needs the records of both. TASK-004 starts only when TASK-001 to TASK-003 pass and komy has named the person, phones and homes (Q-119); its first step is the one-phone check, before the two field days. The slice's result is two plain answers for komy: SPIKE-001 pass or fail (to the risk-owner) and SPIKE-003 pass or fail with the at-the-home distance (to the product-owner).

## TASK-001 - Measure each test area with the phone camera, or say "cannot measure", next to its tape size
Owning-gate: 6
Links: SLICE-001, BR-010, FR-008, FR-013, NFR-005, CON-008, RISK-017, RISK-111, RISK-123, ADR-004, DEC-010
Verification: VER-039, VER-059
Problem: Whether a phone camera can measure Kenyan rooms within 5% (NFR-005) is unknown, especially for dim or small rooms and low-cost phones (RISK-017, RISK-111). DEC-010 keeps camera measuring but allows no real person, home or fee until SPIKE-001 passes in Kenya, and SPIKE-001 cannot run without a test app (Q-083).
Actor: the person komy names in Kenya (Q-119), measuring empty test rooms on each test phone with a tape measure at hand
Outcome: on each Android test phone, the app tells whether the phone supports augmented reality, measures a test area's floor area by tapping its corners or shows "cannot measure", takes the tape length and width, and keeps one numbers-only record per area and phone
Business-value: produces the measurements SPIKE-001 (VER-039) needs, which decide whether camera measuring becomes the normal method for listings (OUTCOME-001, BR-010, DEC-010)
Risk-class: standard
Risk-class-rationale: the camera runs inside real empty homes but nothing it sees is stored; no service copy, account or personal data is touched
Smallest-viable-slice: one screen flow per area (supported check, corner taps, area or "cannot measure", tape length and width) and a numbers-only record of it
Why-not-smaller: without the tape entry next to the camera result there is nothing to compare, and without the supported check a phone that cannot measure would look like a phone that measures badly
Blast-radius: the trial phones only; no server, no service copy, no other actor; a fault loses trial records on one phone, which are re-measured
In-scope: the phone's own augmented-reality support check and its result per phone; corner-tap floor-area measuring of the main rectangle (Q-048) with ARCore, giving square metres with the module's confidence or "cannot measure"; tape length and width entry in metres and the tape area as their product; the area type (room, hall, kitchen, living room, bathroom, balcony) and the flags "under 6 square metres" and "dim"; fixed labels for homes and areas (for example H01, H01-A03); working with no data signal
Out-of-scope: hand measurement as a listing feature, the "measured by hand" label and the server switch per phone model (SLICE-002, VER-108); filming tours or street clips; any listing, account or service copy; Swahili screens (FR-027 is not linked to this slice, the trial app is not a service screen); iPhone and ARKit (SLICE-011); the web-page camera trial SPIKE-002 (Q-123)
Fixed-decisions: DEC-010 (phone augmented reality with the lister tapping room corners; "cannot measure" instead of a guess; no real home listed, trials in real empty rooms record numbers only; pass line Q-082); ADR-004 (Android only, ARCore native measuring that returns an area with a confidence or "cannot measure", never a guess; built in the agent's Linux session; React Native with Expo for the product app)
Delegated-choices: whether the throwaway test app is a plain native Android app or is built inside the React Native and Expo shell ADR-004 sets for the product app (03-options SPIKE-001 notes the native toolkit as the official route); how corner taps, confidence and "cannot measure" thresholds are implemented, provided the module never shows a number it reports as unsure; screen layout and wording in plain English; how records are stored on the phone
Constraints: data handling policy and 03-options D12 (numbers only; no photo, video, address, person or belonging stored; camera frames are never saved); Q-115 (no real home listed in any service); CON-008 (Android); NFR-005 (5% of the tape floor area); RISK-123 (no service copy receives anything)
Permissions-and-dependencies: Android camera permission; ARCore (Google Play Services for AR) on the test phones; no other permission, service or paid dependency
Migration: none
Rollout: inside the test build of TASK-003 only, to the trial phones; no store
Rollback: uninstall the test app from the trial phones; nothing else holds its data
Observability: every record carries the phone model, the phone's augmented-reality support result, the app version and a timestamp
Documentation: the measuring steps in the field instructions of TASK-003
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | On start, the app runs the phone's own augmented-reality support check and shows the phone model and "AR supported: yes" or "AR supported: no"; on a phone or image answering "no", every area the person starts is recorded as "cannot measure" with reason "AR not supported", and the app does not crash | VER-059 | Android emulator, one AR-capable image and one image without AR support | none | exact text and record; zero crashes | automated UI test on both images | tester (building team) |
| AC2 | Tapping the four floor corners of a rectangular area in a recorded AR session of known size gives one floor area in square metres to 2 decimals with a confidence value; in a recorded session where tracking is lost or the module reports low confidence, the app shows "cannot measure" and records no number | VER-039 | Android emulator with recorded AR sessions | recorded AR session of a 3.00 m by 4.00 m rectangle (12.00 m²); a recorded session with tracking lost | the shown area equals the module's output; zero numbers shown in the tracking-lost case | automated test replaying both sessions | tester (building team) |
| AC3 | Entering tape length 3.40 and width 2.85 records tape area 9.69 m²; with a camera area of 10.10 m² the record shows a difference of +4.2% ((camera minus tape) divided by tape); each record holds exactly: home label, area label, area type, under-6 flag, dim flag, camera area or "cannot measure" with reason, confidence, tape length, tape width, tape area, difference, phone model, AR support result, app version, timestamp | VER-039 | Android emulator | entered values above | areas exact to 2 decimals, difference to 1 decimal | automated test plus inspection of the stored record | tester (building team) |
| AC4 | After measuring three areas, the phone's gallery and the app's private storage hold no image or video file, and no record field accepts free text (labels follow the fixed pattern only) | VER-039 | Android emulator | three areas from AC2 and AC3 | zero image or video files; zero free-text fields | automated storage listing and record schema check | tester (building team) |
| AC5 | With all networks off, two areas are measured and recorded, the app is closed and reopened, and both records are still there unchanged | VER-059 | Android emulator, airplane mode | two areas from AC2 | both records present and identical | automated test | tester (building team) |

## TASK-002 - Record check-in distances at each test home without keeping where the home is
Owning-gate: 6
Links: SLICE-001, FR-029, CON-008, RISK-018, RISK-104, RISK-123, ADR-006, DEC-011
Verification: VER-044, VER-104, VER-059
Problem: A viewing check-in counts when the phone's location is within the at-the-home distance of the place the tour was filmed (ADR-006), but that distance is not known (RISK-018, RISK-104). DEC-011 sets it from SPIKE-003 in Kenya: the smallest distance accepting at least 95% of genuine check-ins that still rejects a phone 500 metres away. The trial needs a way to record those distances.
Actor: the person komy names in Kenya (Q-119), standing with each test phone inside, at the entrance of and about 500 metres away from each empty test home
Outcome: at each test home the app records one reference point, then readings labelled inside, entrance or away, each kept only as its distance from the reference with the phone's reported accuracy and mock-location flag; when the home is finished, every coordinate is deleted from the phone
Business-value: produces the distances SPIKE-003 needs to set the at-the-home distance (DEC-011 (1) (b)) that check-ins in SLICE-004 use (OUTCOME-001, FR-029)
Risk-class: sensitive
Risk-class-rationale: the phone briefly holds the location of real homes; the data policy and D12 allow distances only, so a slip here would put an address-like value in a record
Smallest-viable-slice: one reference point per home, labelled readings, distance with accuracy and mock flag, deletion of coordinates on "finish home"
Why-not-smaller: without the reference there is no distance, without accuracy and the mock flag the result cannot be judged (RISK-104), and without deletion the records would hold where the home is
Blast-radius: the trial phones only; no server or service copy; a fault loses one home's readings, which are retaken
In-scope: recording the reference point inside the home the way a lister's phone records the place when a tour is filmed (ADR-006); readings labelled inside, entrance or away, each storing distance in whole metres from that home's reference, the phone's reported accuracy, the Android mock-location flag, the phone model of the reading and of the reference, and a timestamp; a live distance shown while walking to the away point; "finish home", which deletes the reference and every coordinate; working with no data signal
Out-of-scope: viewings, holds, in-person codes, offline check-in rules and any money or strike row (SLICE-004, ADR-002); any map, address or place name; sending locations anywhere
Fixed-decisions: DEC-011 (phone location plus in-person code; the distance is the smallest that accepts at least 95% of genuine check-ins at the test homes while rejecting a phone 500 metres away; test copies use a test distance; trials in real empty homes record distances only); ADR-006 (location, reported accuracy and the Android mock-location flag are recorded for every check-in; distance is measured from the place the tour was filmed)
Delegated-choices: how location is requested (provider, how long to wait for a fix), provided accuracy is recorded as reported; how distance is worked out; whether each phone records its own reference or one phone records it for all, provided each reading names both phone models; screen layout and wording in plain English
Constraints: data handling policy and 03-options D12 (distances only, no address; coordinates exist only on the phone and only until "finish home"); Q-115 (no real home listed in any service); CON-008 (Android); RISK-104 (mock flag recorded); RISK-123 (no service copy receives anything)
Permissions-and-dependencies: Android fine-location permission while the app is open; no background location, no other permission, service or paid dependency
Migration: none
Rollout: inside the test build of TASK-003 only, to the trial phones; no store
Rollback: uninstall the test app; the phones hold no coordinate after each home is finished
Observability: every reading carries phone models, reported accuracy, mock flag, app version and timestamp
Documentation: the check-in steps in the field instructions of TASK-003, including how the person reaches a point at least 500 metres from the home
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | With a simulated reference location and simulated readings at 12 m (entrance), 4 m (inside) and 520 m (away) from it, each reading is stored with its label, its distance, the reported accuracy, the mock-location flag, both phone models and a timestamp | VER-044 | Android emulator with simulated locations | made-up coordinates far from any Kenyan home, used only inside the test | distances within 1 m of 12, 4 and 520 | automated test | tester (building team) |
| AC2 | With a mock-location provider active, a reading is stored with mock flag "true"; with it off, "false" | VER-104 | Android emulator with a mock-location test provider | the AC1 coordinates | exact flag values | automated test | tester (building team) |
| AC3 | After "finish home", neither the app's private storage nor any record holds a latitude, longitude or other coordinate for that home; only labels, distances, accuracy, flags, phone models and timestamps remain | VER-044 | Android emulator | one home from AC1 | zero coordinates found | automated storage and record inspection | tester (building team) |
| AC4 | With mobile data and wifi off and location on, a reference and two readings are recorded, the app is closed and reopened, and the readings are still there | VER-059 | Android emulator, data off, simulated location on | the AC1 coordinates | both readings present and identical | automated test | tester (building team) |

## TASK-003 - Install the test app from a link, export the results and give komy a plain pass-or-fail report
Owning-gate: 6
Links: SLICE-001, BR-010, FR-013, FR-029, NFR-005, CON-008, RISK-017, RISK-018, RISK-123, ADR-004, DEC-010, DEC-011
Verification: VER-059, VER-039, VER-044
Problem: The person in Kenya must install the app without Google Play, and komy, on her tablet, needs a plain answer for each trial against the approved pass lines, not raw records.
Actor: the person komy names in Kenya, installing the app and sending results; komy, reading the report on her Android tablet
Outcome: a signed test build installs on any Android test phone from a download link; each phone exports its records as one numbers-only file through the phone's own share action; a report made from those files tells komy, in plain English, SPIKE-001 pass or fail and SPIKE-003 pass or fail with the at-the-home distance
Business-value: turns the trial into the two answers DEC-010 and DEC-011 wait for (OUTCOME-001)
Risk-class: standard
Risk-class-rationale: it moves numbers-only files from the phones to the building team and komy; no service copy, account or personal data
Smallest-viable-slice: one installable build with its checksum, one export file per phone, one report computed from the files
Why-not-smaller: without the link the person cannot install, without export the results stay on the phones, and without the report komy gets numbers instead of the answer
Blast-radius: the trial phones, the export files and the report; a wrong verdict would mislead komy, so the verdict rules are tested on fixed fixtures
In-scope: a signed test build and a download link; the version shown on the start screen; one export per phone holding every record of TASK-001 and TASK-002 and nothing else; a report per phone model and for all phones together; the field instructions
Out-of-scope: Google Play, closed test or store listing (SLICE-006, Q-120); any server or account; deciding what happens after a fail (the lead and komy, S1, S2)
Fixed-decisions: DEC-010 and Q-082 (pass line: at least 19 of 20 areas within 5% of the tape floor area, none worse than 10%, "cannot measure" instead of a wrong number); DEC-011 (1) (b) (smallest distance accepting at least 95% of genuine check-ins while rejecting a phone 500 metres away); ADR-004 (Android test build made in the agent's Linux session)
Delegated-choices: where the build is hosted for the link, provided only people komy gives the link to can reach it and it is not a store listing; export format, provided it is checked against a fixed schema; whether the report is made on a phone or by the building team from the files; the report's format, provided it opens on an Android tablet without installing anything
Constraints: data handling policy and D12 (exports and report hold numbers and fixed labels only); Q-121 (any hosting within USD 100 a month, expected free); CON-008; RISK-123 (nothing reaches a service copy)
Permissions-and-dependencies: the trial phones allow installing apps from outside the store for the browser or file app used ("install unknown apps"); no other permission, service or paid dependency
Migration: none
Rollout: the link is given by komy to the person in Kenya only; one build version for the one-phone check and the field days unless a fix is needed, in which case the version number changes and records carry it
Rollback: uninstall from the phones and remove the file behind the link
Observability: the report names the app version and the SHA-256 of each export file it was made from
Documentation: plain-English field instructions for the person in Kenya: installing from the link, the one-phone check, measuring with the tape, the check-in readings and the walk to at least 500 metres, finishing each home, exporting and sending the files; and a one-paragraph note for komy on how to read the report
Open-questions: PQ-125 (how "cannot measure" and several phones count); until answered, the report states the strict reading and shows every count

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Opening the download link on an Android phone with "install unknown apps" allowed installs the signed test build without a Google account or the Play store; the link page shows the build's version and SHA-256, and the app's start screen shows the same version | VER-059 | Android emulator with a browser, then the one-phone check in TASK-004 | the signed test build | version equal; SHA-256 equal to the file's | automated install test, inspection | tester (building team) |
| AC2 | "Export results" on a phone holding the AC3 records of TASK-001 and the AC1 readings of TASK-002 produces one file offered through the phone's share action; the file passes the fixed schema, holds every record once, and holds no coordinate, free text, photo or video | VER-039 | Android emulator | records from TASK-001 and TASK-002 | every record exactly once; zero schema errors; zero coordinates | automated export and schema check | tester (building team) |
| AC3 | The measuring report, given fixture M-PASS (one phone, 30 areas: 29 within 5%, 1 at 7.0%, none "cannot measure"), shows that phone "SPIKE-001: PASS"; given M-FAIL-10 (29 within 5%, 1 at 11.0%) shows "FAIL: an area is worse than 10%"; given M-FAIL-SHARE (27 within 5%, 3 between 5% and 10%) shows "FAIL: 90.0% within 5%, at least 95% needed" | VER-039 | test run of the report on fixture files | made-up export files M-PASS, M-FAIL-10, M-FAIL-SHARE | exact verdicts and percentages to 1 decimal | automated test | tester (building team) |
| AC4 | The measuring report, given M-CM (28 within 5%, 2 "cannot measure", none worse than 10%), shows the counts within 5%, between 5% and 10%, worse than 10% and "cannot measure" for each phone and for all phones together, and a verdict under the strict reading of PQ-125 ("cannot measure" counts as not within 5%, each phone on its own): "FAIL: 93.3% within 5%, at least 95% needed (strict reading, PQ-125)" | VER-039 | test run of the report | made-up export file M-CM, and M-PASS with M-CM together as two phones | exact counts and verdict | automated test | tester (building team) |
| AC5 | The check-in report, given fixture C-PASS (40 genuine inside and entrance readings with known distances, and away readings between 480 m and 620 m), shows the at-the-home distance D as the 38th smallest genuine distance (the smallest distance accepting at least 95% of 40), rounded up to a whole metre, the share accepted, the away readings rejected and "SPIKE-003: PASS"; given C-FAIL (the same with one away reading at 30 m, which is under D) shows "FAIL: no distance separates" | VER-044 | test run of the report | made-up export files C-PASS and C-FAIL | D exact to the metre; exact verdicts | automated test | tester (building team) |
| AC6 | The report opens on an Android tablet without installing anything, is in plain English, and shows the app version, the SHA-256 of each export file used, the SPIKE-001 and SPIKE-003 verdicts and the counts behind them | VER-039 | Android emulator with a tablet screen size | the AC3 to AC5 fixtures | all listed items present | inspection | tester (building team) |

## TASK-004 - Run the one-phone check and the two field days in Kenya, and report both answers to komy
Owning-gate: 6
Links: SLICE-001, BR-010, FR-013, FR-029, NFR-005, RISK-017, RISK-018, RISK-104, RISK-111, RISK-123, DEC-010, DEC-011
Verification: VER-039, VER-044, VER-104
Problem: The building team cannot hold a phone; only the field run in real empty Kenyan rooms gives the SPIKE-001 and SPIKE-003 answers, and delivery v001 asks for a one-phone check before the two field days so they are not wasted.
Actor: the person komy names in Kenya (Q-119), guided by the field instructions; the building team's tester, who collects the files and makes the report; komy, who receives the answers as risk-owner and product-owner
Outcome: a passed one-phone check in Kenya, then the two field days on the approved samples, and the two verdicts recorded as evidence and reported: measuring to the risk-owner, the at-the-home distance to the product-owner
Business-value: meets, or shows unmet, the DEC-010 (1) (a) and DEC-011 (1) (b) conditions before anything real (OUTCOME-001, RISK-123)
Risk-class: sensitive
Risk-class-rationale: real phones in real homes and a real person in Kenya; the evidence must stay numbers only and the person unnamed
Smallest-viable-slice: one phone, one area and one home's readings for the check; then the minimum samples 03-options sets for SPIKE-001 and SPIKE-003
Why-not-smaller: the pass lines are only meaningful on the approved samples (03-options SPIKE-001, SPIKE-003)
Blast-radius: the trial phones and the evidence; no service copy or other actor
In-scope: the one-phone check, including the real-phone mock-location part of VER-104; the measuring field run; the check-in field run; collecting the export files; the report; recording the evidence; reporting to komy through the lead
Out-of-scope: the tour start, upload resume and offline check-in field runs of VER-109 (SLICE-003 and SLICE-004); SPIKE-002 (Q-123); deciding on a fail (S1, S2)
Fixed-decisions: DEC-010 (1) (a) and (3); DEC-011 (1) (b) and (3); Q-082 pass line; Q-116 (a fail goes to a new decision record)
Delegated-choices: the order of homes and phones over the two field days; how files reach the building team, provided they are the unchanged exports and their SHA-256 values are recorded
Constraints: data handling policy and D12 (evidence holds export files and the report only; no address, photo, coordinate or name; the person in Kenya is written [REDACTED:personal-data]); Q-115; RISK-123; Q-119 (starts only when komy has named the person, phones and homes)
Permissions-and-dependencies: on one trial phone, a location-faking app installed for the mock-location check and removed afterwards; no other
Migration: none
Rollout: the one-phone check first; the field days only after it passes
Rollback: uninstall the test app and the location-faking app from the trial phones after the field days
Observability: the report's app version and file checksums
Documentation: the evidence record of each run, in plain English, for the lead to file
Open-questions: PQ-125 must be answered by komy before the SPIKE-001 verdict is reported as final

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | One-phone check: on one trial phone in Kenya the person installs from the link, sees the AR support result, measures one area with its tape size, records one home's reference and one inside reading, takes one reading with a location-faking app on (stored with mock flag "true"), finishes the home and exports; the building team receives the file and it passes the schema | VER-104 | one real Android trial phone in Kenya, one empty room | the test build of TASK-003 | every step done; mock flag "true" for the faked reading; zero schema errors | manual field procedure, file inspection | tester (building team) |
| AC2 | Measuring field run: at least 3 Android phones from different price bands, including at least one low-cost Tecno, itel or Samsung Galaxy A model, each measure at least 30 areas in at least 5 empty homes, including at least 5 bathrooms, 5 balconies, 5 areas under 6 square metres and 5 dim areas; the report gives the SPIKE-001 verdict per phone and for all phones together, which is recorded as evidence and reported to komy as risk-owner | VER-039 | real empty homes in Kenya, real trial phones | the export files of the field days | sample sizes as listed or more; verdict per Q-082 as read in PQ-125 | manual field procedure, then the report of TASK-003 | architect |
| AC3 | Check-in field run: in at least 10 empty homes, each trial phone takes inside and entrance readings and one away reading at least 500 metres from the home; the report gives the at-the-home distance and the SPIKE-003 verdict, which are recorded as evidence and reported to komy as product-owner | VER-044 | real empty homes in Kenya, real trial phones | the export files of the field days | sample sizes as listed or more; D exact to the metre | manual field procedure, then the report of TASK-003 | tester (building team) |
| AC4 | The evidence holds only the export files, their SHA-256 values, the report and the plain-English run records; inspection finds no address, coordinate, photo, video, person's name or phone number | VER-039 | the evidence record | the evidence of AC1 to AC3 | zero such items | inspection | data-owner |
