# Execution handoff packet

> Author: delivery slicer. This packet covers the Now slice only: SLICE-014.
> The made-up lister approved in SLICE-013 builds and publishes a listing on
> the local copy. It is part 2 of the three parts SLICE-002 was split into
> (Q-165).
>
> Everything runs in the design's "local" environment (04-system-design
> "Deployment"), as SLICE-013 did. The server and PostgreSQL run in the
> building session, every bought part runs on its stand-in (payment, text
> messages, video service, local object stores for media and the vault), and
> tests use a controlled clock. People, homes, documents and videos are made
> up. komy does not need to supply an account, a payment, a phone or a person.
>
> The packet is a contract. It fixes outcomes, constraints, interfaces and
> accepted decisions. It never prescribes source files, classes, algorithms or
> estimates; the execution planner owns file scope and estimates. Each task
> has 1 to 7 acceptance criteria. Tasks are numbered after TASK-009, the last
> task of SLICE-013. TASK-006 stays parked with SLICE-001.
>
> Size check (the lead asked): SLICE-014 fits one packet as four
> trace-linked tasks with 28 criteria (7 each). That is about the size of the
> SLICE-001 packet v005 (4 tasks, 27 criteria). No split of the slice is
> proposed. The per-listing landlord ID check is its own task (TASK-012), so
> it can be reviewed on its own.
>
> Sensitive profile (MANIFEST.md "Profile"): this packet can be written,
> frozen and reviewed. Whether the building team may be authorized to use it
> depends on the project's sensitive-work setting, which the lead checks.

## Packet
Initiative: I-003
Requirements-baseline: v017 sha256:cf8935b3bf6b96300a27f0318e071dcc9250df93bef36fcac5de1ed8d30164c1
Design-baseline: v011 sha256:47ea5c1f26a05cd702e294f3c3645c1d436dafa7d29ed801d6124fe05b18ffbc
Delivery-baseline: v005 sha256:c11fcdeb8ffafc36b6de39831e23c1b860b501886f4a6956242cf204addc35e5
Slice: SLICE-014
Repository: /home/user/kenya-rentals
Target-branch: main
Base-sha: 691d7e8afd3b2992402e4d9589a1808015a65d92
Clean-tree-policy: Execution starts from a clean working tree in the clone at Repository, checked out on main at Base-sha. Local main, HEAD and origin refs/heads/main must all be equal (see "Repository and base"). By komy's answer Q-125 (receipt user-turn:2026-12-24/It's new, so push to its default branch, with no pull request.), work lands directly on main with no pull request, after the building team's own review and test. The leftover remote branch `t-032-staff-site` is not used and not built on. If main has moved when the packet enters readiness review or is exported, the slicer assesses the changed paths, and no SHA is substituted silently.
Prohibited-paths: In the planning repository (claude30): `.discovery/`, `scripts/pex/`, `.claude/`, `CLAUDE.md`, `AGENTS.md`, `HOW-TO-USE.md`, `BUILD-STEPS.md`. Execution writes no planning artifact, manifest or baseline. In the Kenya repository, every file of the check-in trial at Base-sha must stay byte-for-byte unchanged: `app/`, `build.gradle.kts`, `settings.gradle.kts`, `gradle.properties`, `gradle/`, `gradlew`, `gradlew.bat`, `release/`, `report/`, `docs/field-instructions.md` and `docs/note-for-komy.md`. This is the delivery v005 decoupling: TASK-006 still uses build 0.2.0 exactly as reviewed, and the released builds 0.1.0, 0.1.1 and 0.2.0, with the text beside each, stay unchanged. `README.md` and `.gitignore` may be extended, but no trial content may be removed from them. The SLICE-013 product code may be extended. Its applied database migrations are not edited, so changes are additive (see each task's Migration).
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8
Build-test-constraints: (1) Local environment only (04-system-design "Deployment"). The server program and PostgreSQL run in the agent team's cloud Linux session. Every bought part is reached through its adapter and runs on its stand-in: the payment stand-in, which can succeed, fail, delay, duplicate, reverse and go down; the text-message stand-in, which records messages; the video-service stand-in; and local object stores for the file store and the vault. Tests take time from a controlled clock. No cloud account, hosted service, provider sandbox or paid dependency is used. (2) The session has no hardware virtualisation, so no Android emulator runs. By komy's answer Q-133 (receipt user-turn:2026-12-25/Yes, do both), every automated criterion runs on the computer, with no device and no emulator: unit, interface and screen tests fed with made-up input. Camera, location and network behaviour are reached through test doubles, and a cut connection is simulated on the computer. The real-phone checks belong to SLICE-015. A criterion that can only be met with an emulator, device farm or phone triggers stop S5. (3) The phone app stays React Native with Expo, in TypeScript, Android only (ADR-004, CON-008, DEC-014), and has no measuring code. The server stays one TypeScript modular monolith on PostgreSQL (ADR-001). Both are the SLICE-013 code at Base-sha. Packages and the Android SDK come from their public registries and dl.google.com, which the session allows. (4) Made-up data only (Q-115, DEC-016, RISK-123). Names and phone numbers are made up, in a range that cannot reach a real phone. ID, ownership-proof and tape images are generated and show no real person, document, face or address. Test videos are generated, synthetic and filmed nowhere real. Addresses are made up within real Kenyan county names. No real document, photo, video, address or personal detail appears in code, tests, fixtures, logs or evidence (MANIFEST.md data handling policy). (5) The secrets of the local copy (the marker secret, the vault key, session and second-factor keys, upload-ticket signing) are made in the session, kept out of the repository and never printed in logs or evidence. (6) Any running cost stays within komy's building-phase limit of USD 100 a month (Q-121). This slice is expected to cost nothing. (7) Test states are reached only through the product's own flows (SLICE-013 sign-up, upload and decision, then this slice's steps), never by hand-setting database rows (delivery v005 SLICE-014 Dependencies).
Handoff-consumption: git-reference

## Repository and base
Read on 2026-12-31 with read-only commands.

| Ref | Commit | Relation to Base-sha |
| --- | --- | --- |
| Clone HEAD (`git rev-parse HEAD`; `git status --branch`: main tracking origin/main, working tree clean) | 691d7e8afd3b2992402e4d9589a1808015a65d92 | Equal |
| Remote main (`git ls-remote origin`, refs/heads/main) | 691d7e8afd3b2992402e4d9589a1808015a65d92 | Equal: no drift on the target branch |
| Remote HEAD (same call) | 691d7e8afd3b2992402e4d9589a1808015a65d92 | Equal |
| Remote refs/heads/t-032-staff-site (same call) | 838194cde74123b6a35a72bee61878cad5048fe1 | Not on main: a T-032 work-in-progress backup ("not yet reviewed"). It is not the target and is not used |
| History (`git log` in the clone) | 691d7e8 TASK-009 (T-032); 4a59bf6 TASK-008 (T-031); 103a56d TASK-007 (T-030); 0365907 T-029 build 0.2.0; a1048ee T-028; ce75b1f; 82acb32; 68c903b; 3daa11d initial commit | The clone is shallow, so Base-sha rests on the refs above |

Changed paths from 0365907 to 691d7e8 (`git diff --name-only`): only
`.gitignore`, `README.md` and the new `product/` tree. So every prohibited
trial path is still as it was at 0365907. The top-level entries at Base-sha
are `.gitignore`, `README.md`, `app`, `build.gradle.kts`, `docs`, `gradle`,
`gradle.properties`, `gradlew`, `gradlew.bat`, `product`, `release`, `report`
and `settings.gradle.kts`. They are listed only so the prohibited paths can be
checked. File scope stays with the execution planner.

Note for the lead: MANIFEST.md "Repository" still reads Base-sha 0365907, the
SLICE-001 base. This packet's Base-sha is the current HEAD, 691d7e8, the
commit delivery v005 names as SLICE-013's result. Only `pex.sh` changes the
manifest.

## Blocking questions
none

## Accepted non-blocking uncertainties
Readings komy is asked to confirm at handoff approval as product-owner
(PQ-182, below). None adds a business rule. If komy declines one, the packet
is redone as a new handoff version, or the delivery map as a new delivery
version, as stated in each reading. Neither the execution planner nor the
builder settles them.

- Reading R-D: the contract step. FR-004 lists the contract (FR-032) among
  the guided steps. Delivery v005 puts the contract options in SLICE-004
  (VER-022), and SLICE-014 does not link FR-032. The packet reads it like
  this. In this slice the guided steps are every FR-004 step except the
  contract, publishing does not wait for a contract, and the contract-step
  case of VER-004 runs in SLICE-004. R-06 (Q-051) still holds: a listing
  takes no reservation until its contract is attached, and no reservation
  exists in this slice. If komy declines, a new delivery version moves the
  contract step into this slice.
- Reading R-E: the landlord ID check, applying Q-181 ("checked once per
  landlord"). (i) While a landlord's ID check awaits a decision, a second
  listing that names the same landlord relies on that same check. No
  second check is opened, and the check's age is not restarted. (ii) A home
  relisted after it was rented goes live again only after the landlord
  approves the relisted listing (FR-028 (2)). The landlord's approved ID
  check is reused for it (Q-181 (a)). (iii) In this slice a go-between can
  name only a landlord-only account, the kind of account SLICE-013 built
  for this purpose (Q-175; delivery v005 SLICE-014 Actor-outcome). PQ-183
  asks whether an approved landlord lister may also be named. If komy
  declines (i) or (ii), the packet is redone as a new handoff version.
- Q-055 (open): how a tenant withdraws filming permission. FR-035 and
  VER-050 need the effect of a withdrawal (the tour is gone within 24 hours
  and does not come back until the home is re-filmed), not its channel. On
  the local copy a withdrawal enters through a test-only stand-in entry
  that the live copy will not offer. komy chooses the real channel before
  real homes are listed (SLICE-007).
- Q-027 (open): the contents of the show-me checklist. The local copy uses
  a draft list of made-up items, held in the country settings (ADR-007) and
  marked as draft.
- Q-030 (open): the subscription amount. The local copy uses one made-up
  amount in Kenyan shillings, held in the country settings. Tiers are not
  built.
- Q-169 (open): the ID kinds a Kenyan lister may upload. The local copy
  keeps the one made-up kind from SLICE-013. komy names the real kinds
  before SLICE-007.
- Q-117 (open): the keeping period for refused or withdrawn applicants. It
  does not bind here, because no real data exists and no deletion schedule
  is built in this slice (SLICE-006). The same goes for the 6-month listing
  deletion clock after the grace (Q-098), which is SLICE-006.
- Q-166 and Q-167 (answered "Before part 3" and "Decide later"): the cloud
  account and the real phone are needed only before SLICE-015.
- Real-phone parts, a note for the lead (not a question for komy). The
  phone-test parts of VER-005 (adding a stored video), VER-012 (no camera
  measuring step), VER-024 (tour length on a phone) and VER-108 (release
  fallbacks on test phones) cannot run here (Q-133). This slice runs their
  computer-run parts. SLICE-015's outcome covers filming and publishing on
  one real phone, but its verification list names only VER-058, VER-059,
  VER-111 and VER-112. The next delivery version should list those four
  real-phone parts under SLICE-015, so none is dropped. This packet does
  not depend on that.
- "Delegated to implementation" (04-system-design): komy, as architect,
  approved the design with that section in it. It leaves to the execution
  planner the framework, test tools, database access library, migration
  tool, screen design, language files, general-area method, resumable
  upload protocol and chunk size, and the interface version marker, each
  within the limits that section states.

### Owner answers that hold for this slice
- Q-006, Q-031, Q-032: landlords, agents and caretakers list. Every lister
  shows a licence or ownership proof, so nobody lists with an ID alone. The
  verified badge needs an approved registration (FR-002, done in SLICE-013).
- Q-014, Q-049: an occupied home is filmed only after the tenant confirms
  permission in the app with a code sent to their phone, and only while the
  tenant is not there. If the tenant withdraws permission, the tour is
  removed within 24 hours and the home is re-filmed when empty.
- Q-016, Q-020: a tour stays valid until the home is rented, and relisting
  needs a new tour.
- Q-018 (items 1, 4, 6, 8, 15), Q-023, Q-048, Q-050, Q-146, Q-147, Q-149:
  listers film in the app, with a date and location stamp. The guided steps
  include a show-me checklist, a street clip and living facts. Every room
  (hall, kitchen and living room included), every bathroom and every
  balcony the home has gets a floor area in square metres, measured with a
  tape and typed in, labelled "measured by hand", with a note for an
  odd-shaped room measured on its main rectangle. Areas the home does not
  have are not listed. A tour lasts 3 to 8 minutes, or up to 12 for homes
  with more than 4 bedrooms. There is no camera measuring. The 5% rule
  applies to typed-in sizes.
- Q-060: the 5% is taken of the real floor area worked out from the tape,
  and exactly 5% counts as within.
- Q-021, Q-034, Q-093: each lister account pays one monthly subscription,
  and an agent with many homes pays one. An unpaid subscription has 7 days'
  grace before the account's listings stop being shown.
- Q-051, reading R-07: the landlord's own account, used only to approve,
  pays no subscription (FR-028, BR-007). This is carried by MANIFEST A-001
  and A-002 and checked in TASK-013.
- Q-040, Q-049, Q-059: when an agent or caretaker lists, the landlord has
  their own account with phone and ID. The approver checks that ID, and the
  landlord approves each listing in the app before it goes live. That
  approval counts as the landlord's agreement to the ownership proof
  uploaded for the listing. The fee will go only to the landlord's account.
- Q-170 (answered "Per listing (Recommended)"): the landlord's ID is checked
  when a listing names the landlord, not at the go-between's registration.
- Q-171 (answered "Whole registration"), applied by analogy as delivery v005
  says: the approver or backup decides the landlord ID check in one
  decision, and gives a reason when refusing.
- Q-181 (answered 2026-12-31, all three as recommended, receipt
  user-turn:2026-12-31/Reuse it, Upload again listing waits, Once the ID is
  uploaded):
  - (a) "Reuse it": an approved landlord ID check is reused for that
    landlord's later listings, and each listing records which check it
    relies on.
  - (b) "Upload again, listing waits": after a refusal the landlord uploads
    a new ID, which starts a new check, and the listing stays unpublished
    until a check is approved.
  - (c) "Once the ID is uploaded": the 2-working-day clock starts once the
    listing names the landlord account and that account's ID is uploaded.
- Q-045, NFR-008: decided within 2 working days by the approver or the one
  named backup.
- Q-168 (reading R-B, "Agree") and Q-172 (reading R-C, "Agree"): a working
  day is Monday to Friday in Kenya time, minus a holiday list that is empty
  on the local copy. Ages count only working time, in whole days rounded
  down. A submission made outside working time starts counting at 00:00 on
  the next working day. Delivery v005 applies the same counting and the
  same 1-working-day alert to the landlord ID check.
- Q-175: the landlord-only account shows "awaiting approval", with a line
  saying its ID is checked when a home is listed, and it is kept out of
  the registration queue.
- Q-178 ("Don't show it"): the typed ID number is not shown to the
  approver.
- Q-179 ("Allow pdf.js, fix the rest"): the logged view-only viewer with
  pdf.js is reused.
- Q-066: the app learns that a home is rented when it is marked rented. A
  lapsed subscription lets running holds carry on, which is tested in
  SLICE-004.
- Q-095: uploads resume after a lost signal.
- Q-139 (precedent from the trial): on Android 12 and later, approximate
  location is the required companion of fine location, used only while the
  app is open.
- Q-024, Q-028, Q-087: only the approver and backup open IDs. English and
  Swahili. Data is hosted abroad with consent and notice, a screen SLICE-013
  already shows before any ID upload.
- Q-115, Q-121, Q-125, Q-133: made-up data only; USD 100 a month; push to
  main with no pull request; computer-run tests with no emulator.
- Q-164, Q-165: one Now slice, and SLICE-002 was split into three, of which
  this is part 2.
- MANIFEST assumptions A-001 and A-002: this packet carries the landlord-ID
  part of VER-040 and VER-025, NFR-008 for that check, RISK-106 as
  applicable, and the landlord no-subscription check. The renter-role run
  of VER-025 stays with SLICE-004.

## Approvals and residual-risk acceptance
- requirements/v017 sha256:cf8935b3bf6b96300a27f0318e071dcc9250df93bef36fcac5de1ed8d30164c1: approved by komy (product-owner) on 2026-12-28T17:44:00Z, wording "Approve requirements (Recommended)".
- design/v011 sha256:47ea5c1f26a05cd702e294f3c3645c1d436dafa7d29ed801d6124fe05b18ffbc: approved by komy as architect (2026-12-28T18:34:33Z), risk-owner (18:34:51Z) and data-owner (18:34:52Z), wording "Approve design (Recommended)".
- delivery/v005 sha256:c11fcdeb8ffafc36b6de39831e23c1b860b501886f4a6956242cf204addc35e5: approved by komy as product-owner (2026-12-31T08:30:48Z) and delivery-rep (2026-12-31T08:30:49Z), wording "Approve plan (Recommended)". SLICE-013 is done, SLICE-014 is Now with the per-listing landlord ID check (Q-181) and no subscription for the landlord account, and SLICE-014 runs on the local copy with stand-ins and needs no account, cost, phone or person.
- Decisions in force for this slice: DEC-007 (bought parts behind adapters), DEC-008 (hosting abroad with consent, safeguards and notice), DEC-014 (Android-first phone app plus web, no measuring code), DEC-015 (no camera measuring; the measuring condition is empty), DEC-016 (no real person, home or fee until its conditions hold).

Residual risks linked to this slice (MANIFEST.md "Risks"):
- RISK-002, RISK-003, RISK-007 and RISK-013 (risk-owner): "Accept all 20", 2026-12-24.
- RISK-103, RISK-106 and RISK-121 (risk-owner) and RISK-117 (sponsor): "Accept and approve", 2026-12-24.
- RISK-017 (risk-owner): "Accept both (Recommended)", 2026-12-28: typed-in sizes may be wrong or inflated, and are caught only by a renter's tape at a viewing or by the monthly check.
- RISK-108 (risk-owner): "Accept both (Recommended)", 2026-12-28.
- RISK-123 (risk-owner): "Accept both (Recommended)", 2026-12-28.

Execution never accepts a risk.

## Change control
Material requirement or design changes found during execution return to the owning gate through the pre-execution lead (`pex.sh reject` / `pex.sh invalidate`). Execution never absorbs them silently.

### Stop-and-return conditions
When any of these occurs, execution stops the affected task and reports to
the pre-execution lead with the evidence. It does not work around the
problem.

- S1: a step would store, log or send a real person's name, phone number,
  ID, photo, video or document, or a real address, or would need a real
  identity to sign in (data handling policy, Q-115).
- S2: something beyond the local environment is needed: a cloud account,
  hosted service, provider sandbox, new outside account or paid dependency.
  Public package registries and dl.google.com are allowed.
- S3: a change would touch a prohibited trial path, or would change the
  result of the trial's own tests or build.
- S4: the design does not cover something a criterion needs, and no
  delegated choice covers it either. Ask through the lead; do not guess.
- S5 (Q-133): a computer-run criterion cannot run without a device or
  emulator. Execution does not move the criterion, change its fixture or
  drop it on its own; the lead decides.
- S6: in any test, someone other than an approver or backup session can
  reach an ID, ownership proof or landlord letter; or a document of another
  kind reaches an account other than the ones its class allows (the exact
  address and filming stamp go only to the lister and the landlord of that
  listing, 05-data-and-risk "Classification"); or the vault is readable by
  an identity other than the server's. This is a stop even if the criterion
  would otherwise pass (NFR-003, ADR-005).
- S7: a listing made by an agent or caretaker reaches "live" in any test
  without both an approved landlord ID check and the landlord's approval
  (FR-028 (2), (5)). This is also a stop even if the criterion would
  otherwise pass.

### Task order
TASK-010 comes first. It lets an approved lister start a listing and film it.
TASK-011 needs TASK-010's draft listing and its uploaded tour. TASK-012 needs
a submitted go-between listing from TASK-011. TASK-013 needs listings that are
complete, and for a go-between's listing also cleared by TASK-012. Every
state comes from SLICE-013's flows and the tasks before it. No task needs a
phone, emulator, account or person.

What komy can be shown at the end: on the local copy, a made-up agent films
and completes a listing. The approver checks the made-up landlord's ID, the
landlord approves the listing, and the agent pays the subscription on the
stand-in and publishes it with the verified badge. A made-up landlord also
lists their own home. She sees this through the test reports and a
plain-English walk-through written by the tester.

## TASK-010 - An approved lister starts a listing and films its tour and street clip in the app, and both upload even after a lost connection
Owning-gate: 6
Links: SLICE-014, BR-001, BR-003, BR-011, FR-004, FR-005, FR-007, FR-035, NFR-002, NFR-013, CON-002, CON-006, CON-008, RISK-003, RISK-013, RISK-108, RISK-123, ADR-001, ADR-004, ADR-005, ADR-007, ADR-009, DEC-014
Verification: VER-001, VER-005, VER-024, VER-031, VER-058, VER-108
Problem: An approved lister has nothing to publish yet. Every listing needs a tour and a street clip that were filmed in the app, never uploaded from elsewhere, each stamped with a date and a place (FR-005, FR-007). A tour must stay within komy's length limits (NFR-002) and must survive a lost connection (NFR-013). An occupied home may not be filmed until the tenant has given permission and is away (FR-035). Today only the app blocks a lister without a role. The server must itself refuse every listing action from an account that is not an approved lister (T-030 review info 10).
Actor: a made-up landlord, agent or caretaker whose registration was approved in SLICE-013; for an occupied home, a made-up tenant who confirms permission with a code
Outcome: An approved lister starts a listing. They give the home's county (any of Kenya's counties), its exact address and the number of bedrooms, and say whether a tenant lives there. The exact address goes only to the vault, and only a general area is kept with the listing. For an occupied home, filming does not open until the tenant has confirmed by a code sent to their phone through the stand-in and the lister has confirmed the tenant is away. The lister films the tour and the street clip with the live camera only. A tour is accepted only within 3 to 8 minutes, or up to 12 for more than 4 bedrooms. Each recording keeps its filming date, and its filming place goes to the vault. Each upload resumes from where it stopped after the connection is cut, with no refilming and no duplicate. The server can switch filming off without a new app build.
Business-value: gives every listing an in-app tour and clip that cannot be copied from elsewhere (BR-001, FR-005), the core promise of OUTCOME-001, with the occupied-home rule (FR-035) and weak-signal resilience (NFR-013) in place from the start
Risk-class: sensitive
Risk-class-rationale: it records the exact address, the filming location and a tenant's phone number, and opens the camera and location on the lister's phone (RISK-013, RISK-003), even though everything here is made up
Smallest-viable-slice: an approved lister's draft listing with county, exact address (in the vault) and occupied flag; the tenant permission gate; live-camera-only recording of the tour and the clip with the length rule and the stamp; resumable upload; the server filming switch
Why-not-smaller: without the server-side role check, an unapproved account could start listings (FR-001 (3)); without the tenant gate, an occupied home could be filmed (FR-035 (1)); without the length rule, the stamp and the resumable upload, no tour meets FR-005, NFR-002 and NFR-013, and the later steps have no tour to point sizes at
Blast-radius: the product phone app's new listing screens, the server's listings and media records, the local file store, the video-service stand-in and the vault; no real person, home or video; the trial is untouched (S3)
In-scope: server-side refusal of every listing action for an account that is not an approved lister of a listing role (landlord, agent or caretaker), whatever the app sends; the draft listing (05-data-and-risk "Home and listing": state draft); the county chosen from Kenya's counties as a country setting (ADR-007, BR-011); the exact address and precise point kept only in the vault, with a general area kept separately (05-data-and-risk "Data concepts"); the number of bedrooms; the occupied flag; the tenant permission record, with a code sent to the tenant's made-up number through the text-message stand-in, recorded with its date, and the lister's confirmation that the tenant is away; in-app recording of the tour and of the street clip from the live camera only, kept in the app's private storage until the server confirms the whole file, never offered from or written to the phone's gallery (04-system-design Runtime flow 2, "Uploads"); the recorder's minimum and maximum length for the home's bedroom count, and the server's re-check of the uploaded length (04-system-design "Quality targets"); the filming date on each recording and the filming location stamp kept in the vault, never carried into playback copies (FR-005, ADR-005); resumable upload to the file store under one upload ticket per media id, and the copy accepted by the video-service stand-in (Integrations "Media upload", "Video"); a server switch that turns filming off or on without a new app build, and a forced-update screen for an app version the server marks unsafe (04-system-design "Rollback", RISK-108); the app interface stays additive within its version, so the app at Base-sha still works against the new server; English and Swahili for every new screen and message
Out-of-scope: checklist, sizes, tour points and living facts (TASK-011); naming the landlord, the landlord ID check and the landlord's approval (TASK-012); subscription and publishing, marking rented and tenant withdrawal (TASK-013); the contract step (reading R-D, SLICE-004); public pages and search (SLICE-003); a real camera, real location, a real network cut and the real video service (SLICE-015); the hold effect of a removed tour (E24, SLICE-004); Qatar (CON-001)
Fixed-decisions: ADR-001 (one TypeScript modular monolith); ADR-004 and DEC-014 (React Native with Expo, Android only, no measuring code); ADR-005 (exact address, precise point and filming location stamp in the vault, readable and decryptable only by the server's identity); ADR-007 (counties and length limits in the country settings); ADR-009 and DEC-007 (video service and text messages behind adapters, on stand-ins here); Q-014 and Q-049 (tenant code, tenant away); Q-023 and Q-050 (3 to 8 minutes, or up to 12 for more than 4 bedrooms); Q-095 (uploads resume); Q-133 (computer-run tests)
Delegated-choices: resumable upload protocol and chunk size, provided the upload resumes from the last confirmed chunk under one ticket per media id (04-system-design "Delegated to implementation"); the camera and location packages and how they are faked in computer-run tests; the general-area method, provided the exact point cannot be derived from it; how the switch is reached and what it is called, provided turning it off stops new filming at the app's next check without a release and each change is logged; how an app version is marked unsafe; tenant code length, expiry and number of tries, within ordinary practice, as for SLICE-013's codes; whether the tour keeps sound (if it does, the microphone permission is asked only when filming starts); screen design and the Swahili wording
Constraints: data handling policy and Q-115 (generated videos, made-up addresses and numbers only); NFR-003 and S6; RISK-013 (the exact address and precise point never leave the vault, except to the lister and the landlord of that listing); RISK-003 (occupied homes only with the tenant's code and while the tenant is away); RISK-123; CON-002 and CON-006 (the tenant's permission notice is draft wording until the lawyer confirms it); the prohibited paths (S3)
Permissions-and-dependencies: the phone app asks Android for the camera, for location (fine, with approximate as its required companion, Q-139 precedent) only while the app is open and only at filming, and for the microphone only if the tour keeps sound, also asked only at filming. It asks for no storage or gallery permission. New packages for the camera, location and resumable upload come from the public registries. No outside account or service.
Migration: additive database change only; no applied SLICE-013 migration is edited
Rollout: local copy only; no store and no hosted copy
Rollback: revert the task's commits; the SLICE-013 flows and the trial are untouched
Observability: each listing and media action is logged with a request id, the account and the listing id, never with the exact address, the precise point, the filming location or the tenant's number in clear; each upload logs its media id, the chunks confirmed and each resume; each filming-switch change is logged with who and when
Documentation: README note on the local file store, the video-service stand-in, how to cut the connection in the upload test, and that test videos are generated
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Through the app interface, an approved landlord, agent and caretaker can each start a listing. An account awaiting approval, a refused one, a landlord-only account, an account with no role, a staff account's session and no session are each refused by the server when they call the listing routes directly (not only in the app). A listing in each of three different Kenyan counties is accepted. Its exact address is found only in the vault, and the database holds a reference and a general area only | VER-001 | computer-run interface tests, no device or emulator | made-up accounts in each state, reached through the SLICE-013 flows; three made-up addresses in three counties | exact allow and refuse per account; zero exact addresses outside the vault | automated test plus storage inspection | tester (building team) |
| AC2 | For a home marked occupied, the filming screens stay closed until the tenant's code confirmation is recorded with its date and the lister has confirmed the tenant is away. The stand-in records one code message to the tenant's made-up number. A wrong or expired code is refused. Missing either the confirmation or the "tenant away" answer, filming is refused by the server as well as the app. A home marked empty needs neither | VER-031 | computer-run interface and screen tests with a controlled clock, no device or emulator | one occupied and one empty made-up home; a made-up tenant number | zero filming starts before both records; exact records and dates | automated test | tester (building team) |
| AC3 | The tour and street clip screens offer only the live camera, with no choice to pick a stored file and no gallery entry. A finished recording stays in the app's private storage and is never written to the gallery. Every stored tour and clip has a filming date, and its filming location is found only in the vault, not in the database, the file store's object metadata or the video stand-in's copy | VER-005 | computer-run screen tests with a faked camera and location, plus storage inspection, no device or emulator | generated test recordings; a faked filming location | zero file-picker or gallery actions; every recording dated; zero location values outside the vault | automated test plus inspection | tester (building team) |
| AC4 | For a home with 4 bedrooms, tours of 2 min 59 s and 8 min 1 s are refused, and tours of 3 min and 8 min are accepted. For a home with 5 bedrooms, tours of 8 min 1 s and 12 min are accepted and one of 12 min 1 s is refused. The recorder stops at the maximum, and the server also refuses an uploaded tour whose length is outside the limit, whatever the app reported | VER-024 | computer-run tests of the recorder logic and the server check, no device or emulator | generated test videos of the listed lengths; 4-bedroom and 5-bedroom made-up homes | exact accept and refuse at each listed length | automated test | tester (building team) |
| AC5 | A tour upload and a street clip upload are each cut part-way and then restored. Each resumes from its last confirmed chunk, with no refilming and no new ticket. Resending a chunk or the whole file under the same ticket makes no second tour or clip. The recording stays on the app until the server confirms the whole file. The listing shows the tour as ready only after the file store confirms it and the video stand-in has accepted the copy | VER-058 | computer-run tests with the connection cut on the computer, no device or emulator | generated test videos; a simulated cut at about half way, and a repeated resend | exactly one tour and one clip per listing; bytes before the cut not sent again; zero refilming | automated test | tester (building team) |
| AC6 | With filming switched off on the server, the app at this task's commit shows that filming is unavailable and starts no recording, with no new build. Switching it on restores filming, and each change is logged with who and when. The phone app at Base-sha 691d7e8 still passes its SLICE-013 sign-up, upload and status flows against this task's server. An app version marked unsafe gets the forced-update screen | VER-108 | computer-run interface and screen tests, no device or emulator | the app test suite at Base-sha run against the new server; a version marked unsafe | exact switch effect; zero failing Base-sha app flows; forced-update screen shown | automated test | tester (building team) |
| AC7 | Searching the server logs of AC1 to AC6, the database and the repository finds no exact address, precise point, filming location or tenant number in clear, and no secret. The files of every prohibited trial path are byte-for-byte equal to Base-sha | VER-005 | building session; git comparison against Base-sha | the AC1 to AC6 runs | zero values in clear outside the vault and the stand-in's own test records; zero changed bytes in trial paths | automated search, git comparison and inspection | data-owner |

## TASK-011 - The lister completes the guided steps (checklist, typed-in sizes with tour points, living facts) and cannot submit an incomplete listing
Owning-gate: 6
Links: SLICE-014, BR-001, BR-010, BR-011, FR-004, FR-006, FR-008, FR-009, FR-013, FR-027, NFR-005, CON-008, RISK-017, RISK-108, ADR-004, ADR-007, DEC-014, DEC-015
Verification: VER-004, VER-007, VER-008, VER-012, VER-037, VER-042
Problem: A tour alone does not let a renter judge a home. FR-004 needs the steps shown in order, and needs submission refused while any step is missing, with the missing step named. Every area the home has needs a typed-in floor area labelled "measured by hand", linked to its moment in the tour (FR-008, FR-013). All four living facts are needed (FR-009), and so is the confirmed checklist (FR-006). Camera measuring was dropped (Q-146), so the size step must accept only a typed-in number.
Actor: the approved lister from TASK-010, on the draft listing with its uploaded tour
Outcome: The app takes the lister through the steps in order: tour and street clip (TASK-010), show-me checklist, sizes, then living facts. For each area the home has (each room, the hall, kitchen and living room included, each bathroom, each balcony), the lister types the floor area in square metres measured with a tape, adds an odd-shape note where they measured the main rectangle, and marks the area's moment in the tour. Every size is stored and shown with the label "measured by hand". The lister ticks every checklist item and gives water, power, security and signal. Submitting is refused while any step, item, fact, size or tour point is missing, and the refusal names what is missing. A complete listing becomes ready to publish. The contract step is not in this slice (reading R-D).
Business-value: makes every listing complete and comparable (BR-001, BR-009, BR-010) and keeps the size promise behind komy's guardrail honest about how sizes were measured (FR-013, CON-003, OUTCOME-001)
Risk-class: standard
Risk-class-rationale: it stores listing content that will be public, with no ID, money or exact place in it; a wrong size label would mislead renters (RISK-017), so the label rule is tested
Smallest-viable-slice: the ordered steps, the checklist, the size step with label, odd-shape note and tour point, the four living facts, and the submit check
Why-not-smaller: each missing part lets an incomplete listing through FR-004 (2); without the tour point, FR-008 (2) fails and the design refuses publishing (Runtime flow 2)
Blast-radius: the listing screens and listing records on the local copy; no ID, money or exact place
In-scope: the order of the guided steps (FR-004 (1)) without the contract step (reading R-D); the draft checklist from the country settings (Q-027), each item ticked, with the ticked checklist stored with the listing (FR-006); the size step: the list of areas the lister records for the home (room kinds as above, and no entry for an area the home lacks), each with a floor area in square metres typed in, stored as typed in and labelled "measured by hand", an odd-shape note, and a tour point (the tour's media id and a time within it) set by moving the tour to the moment and tapping the area's name (04-system-design Runtime flow 2; 05-data-and-risk "Area measurement"); a new tour clears every tour point (F-033); the 5% comparison rule as one server function, used later by the match check and the tape sample: within when the shown area differs from the tape area (length times width) by at most 5% of the tape area, compared unrounded; the four living facts; the submit check naming each missing item; the state "ready to publish" (or, for a go-between's listing, "awaiting landlord", TASK-012); English and Swahili for every screen and message of this slice so far, with the missing-text check
Out-of-scope: renter-facing display of sizes next to the tour, and playing the tour from a size (SLICE-003); tape entry by renters or the size sample (SLICE-004, SLICE-005); the contract (SLICE-004, reading R-D); landlord matters (TASK-012); publishing (TASK-013)
Fixed-decisions: DEC-014 and DEC-015 (no measuring code, no camera measuring step, no measuring switch; ADR-004); Q-146, Q-147, Q-149 (sizes typed in from a tape, labelled "measured by hand", 5% applies to typed-in sizes); Q-048 and Q-060 (floor area in square metres, main rectangle for odd shapes, 5% of the tape floor area, exactly 5% within); ADR-007 (checklist and area kinds as country settings)
Delegated-choices: how area kinds are offered and named (for example "bedroom 1"), provided every room kind of BR-010 can be recorded and none is forced; input limits and decimals for a size, provided square metres are stored as typed; screen design; the Swahili wording
Constraints: RISK-017 (the size is the lister's own tape measurement, and nothing checks it before a viewing; the label says so); CON-003 (no size without its label); CON-008; the prohibited paths (S3)
Permissions-and-dependencies: none (no new Android permission, no outside account or service)
Migration: additive database change only
Rollout: local copy only
Rollback: revert the task's commits
Observability: each submit refusal is logged with the listing id and the missing step's name; size entries are logged without any person's details
Documentation: README note that the checklist is a draft list (Q-027) and that sizes are always typed in by hand
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The guided steps show in order: tour and clip, checklist, sizes, living facts. Starting from a complete listing and removing one thing at a time (the tour, the clip, each checklist item, each area's size, each area's tour point and each living fact), submitting is refused each time with that exact item named. Only the complete listing is accepted | VER-004 | computer-run interface and screen tests, no device or emulator | one complete made-up listing from TASK-010; one variant per missing item | exact refusal and missing item named for every variant; one acceptance | automated test | tester (building team) |
| AC2 | A made-up two-bedroom flat records bedroom 1, bedroom 2, hall, kitchen, living room, one bathroom and a balcony, each with a typed-in floor area in square metres, and one odd-shaped room with its note. Every stored area is a typed-in size marked "measured by hand", and every place the app shows a size shows the label with it. A flat with no balcony shows no balcony entry and is not refused for it. The size step offers no camera or measuring action, accepts only a typed number, and the app holds no measuring switch | VER-012 | computer-run interface and screen tests plus inspection of the app, no device or emulator | the two-bedroom made-up flat; a made-up flat without a balcony | every area has an m2 value and the label; zero camera or measuring actions; zero measuring switches | automated test plus inspection | tester (building team) |
| AC3 | For each area, the lister moves the tour to a moment and taps the area's name. The area then stores the tour's media id and that time, and the lister's preview plays the tour from that time when the size is tapped. Submitting is refused while any area has no tour point. Replacing the tour with a new recording clears every tour point, and submitting is refused until all of them are set again | VER-007 | computer-run interface and screen tests, no device or emulator | the AC2 flat; a second generated tour | exact media id and time stored; zero tour points left after a new tour | automated test | tester (building team) |
| AC4 | The 5% rule, given a tape area of 4.0 m by 3.0 m (12.0 m2), returns within for shown areas of 12.6 and 11.4, and outside for 12.7 and 11.3. Given 5.0 m by 2.0 m (10.0 m2), it returns within for exactly 10.5 and 9.5. Values are compared unrounded | VER-007 | computer-run unit test, no device or emulator | the listed values | exact result at each value | automated test | tester (building team) |
| AC5 | Submitting a listing with water, power, security or signal missing, one at a time, is refused with the missing fact named. A listing with all four facts is accepted, and the four facts are stored with it | VER-008 | computer-run interface tests, no device or emulator | the complete listing with each fact removed in turn | exact refusal per fact | automated test | tester (building team) |
| AC6 | Every screen and message of TASK-010 and this task shows in English and in Swahili, including the "measured by hand" label and the odd-shape note. Switching language on any screen changes it at once. The automated check finds no string without a Swahili text and none without an English text | VER-042 | computer-run screen test and string check, no device or emulator | the app's language files | zero missing strings in either language | automated check and screen test | tester (building team) |
| AC7 | The county choice offers every Kenyan county held in the country settings, and no county is refused. Made-up homes in three different counties, started in TASK-010, each complete the steps and become ready to publish (or "awaiting landlord" for a go-between's listing), with nothing in the steps limited to one city, budget or kind of home | VER-037 | computer-run interface tests, no device or emulator | the country settings' county list; three made-up homes in three counties | every county accepted; three listings ready | automated test plus inspection of the county list | tester (building team) |

## TASK-012 - For a go-between's listing, the approver or backup checks the landlord's own ID per listing, and the landlord approves the listing from their own account
Owning-gate: 6
Links: SLICE-014, BR-006, BR-014, FR-024, FR-027, FR-028, NFR-003, NFR-008, CON-002, CON-006, RISK-002, RISK-007, RISK-103, RISK-106, RISK-121, RISK-123, ADR-001, ADR-005, ADR-007
Verification: VER-025, VER-040, VER-043, VER-051
Problem: When an agent or caretaker lists, the landlord must have their own account, the approver or backup must have checked that landlord's ID, and the landlord must approve the listing before it goes live (FR-024 (5), FR-028). Under Q-170 that check happens per listing, and Q-181 settles reuse, refusal and when its clock starts. SLICE-013 left the landlord-only account "awaiting approval" and outside the registration queue (Q-175), with no way yet for the approver to reach its ID. The landlord's ID must still reach nobody but an approver or backup session (NFR-003), and that includes the go-between who listed.
Actor: the made-up agent or caretaker who completed a listing in TASK-011; the made-up landlord-only account named on it; the made-up approver and backup in the staff website
Outcome: A go-between's complete listing names a landlord-only account and carries the landlord's proof of owning the building, uploaded for that listing into the vault. Once the listing names the account and that account's ID is uploaded, a landlord ID check opens for the approver and backup. It is kept apart from the registration queue, shows its age in working days, and raises the 1-working-day alert. The approver or backup opens the landlord's ID view-only, with each view logged and the typed ID number not shown, and approves or refuses the check in one decision, with a reason when refusing. The decision, its date and who decided are recorded, and the landlord sees the result in the app and by one stand-in message. After a refusal the landlord uploads a new ID, which opens a new check while the listing waits. An approved check is reused for the landlord's later listings, and each listing records which check it relies on. The landlord sees the listing in their own account and approves or refuses it, with the code asked again. An approval is recorded with its date, as covering the ownership proof uploaded for that listing. A listing the landlord refuses never goes live. A go-between's listing becomes ready to publish only when the check it relies on is approved and the landlord has approved it.
Business-value: stops a go-between listing a home the landlord has not agreed to, which is the scam route FR-028 closes (BR-006, RISK-002, OUTCOME-001), and it does so with the per-listing ID check komy chose (Q-170, Q-181)
Risk-class: sensitive
Risk-class-rationale: it releases a landlord's ID to people and lets an account approve a listing in someone's name; the view-only, two-person, logged release is the main control on RISK-106 and RISK-121, and the code asked again on approval is the control on RISK-103
Smallest-viable-slice: naming the landlord-only account and uploading the per-listing ownership proof; the landlord ID check with its clock, age, alert, viewer and one decision; reuse and re-upload; the landlord's approve or refuse; the gate on going live
Why-not-smaller: without the check, FR-024 (5) and FR-028 (5) fail; without the landlord's approval, FR-028 (2) fails; without reuse and re-upload, Q-181 (a) and (b) are not met; without the age and alert, NFR-008 cannot be watched for this check
Blast-radius: the staff website, the landlord-only account's screens, the listing records and the vault on the local copy; no real person
In-scope: naming a landlord-only account on an agent's or caretaker's listing (reading R-E (iii)), without showing the go-between any of the landlord's ID details; upload of the landlord's proof of owning the building for that listing into the vault, which no listing, landlord or other non-approver account can open (NFR-003); the landlord ID check, one per uploaded landlord ID: it opens when the listing names the account and the account's ID is uploaded, whichever happens later (Q-181 (c)); a check awaiting decision also serves another listing naming the same landlord (reading R-E (i)); the check list in the staff website, shown only to the approver and backup and kept apart from the registration queue, which still reads registrations only, so the landlord-only account never enters it (T-031 finding 4, Q-175); age in working days and the 1-working-day alert to the approver and backup, as for registrations (R-B, R-C, NFR-008); the reused logged view-only viewer with pdf.js (Q-179), releasing the landlord's ID only to an approver or backup session and only while its check awaits a decision (T-032 least release), with no download or copy action, and without the typed ID number (Q-178); one decision per check, approve or refuse with a reason, storing the decision, date and decider (approver or backup); the result shown to the landlord in the app and sent as one stand-in message in the language recorded when the landlord's ID was submitted (T-032 lead resolution); after a refusal, the landlord's upload of a new ID, which runs the removed-person marker check as in SLICE-013 and opens a new check whose age counts from the new upload, while the earlier decision and reason stay recorded (Q-181 (b)); reuse of an approved check for the landlord's later listings, with no new check and no ID release, and each listing recording the id of the check it relies on (Q-181 (a)); the landlord's account showing the listings that name it, with their sizes, labels, facts, tour and clip; the landlord's approve or refuse, with the code asked again (04-system-design "Trust boundaries"), recording the approval with its date and as covering the ownership proof uploaded for that listing (FR-028 (6), Q-049); a refused listing never going live; the listing recording the landlord account as the only payee for any future fee (FR-028 (3)); the gate on "ready to publish" for a go-between's listing (S7); English and Swahili for every new landlord and lister screen and message, and staff screens as SLICE-013 built them
Out-of-scope: payouts and fees (SLICE-004, VER-020 (2)); a go-between naming an approved landlord lister (PQ-183); withdrawing a landlord's check or account (SLICE-005); the renter-role run of VER-025 (SLICE-004, A-001); deletion schedules (SLICE-006); the monthly decision-time report after launch (VER-051's live part, SLICE-007); the cloud vault set-up (SLICE-015, VER-112); naming real staff (Q-094)
Fixed-decisions: FR-024 (5) and FR-028 (1), (2), (4), (5), (6); Q-170 (per listing); Q-171 by analogy (one decision, reason when refused); Q-181 (a) reuse with the relied-on check recorded per listing, (b) a new upload starts a new check while the listing waits, (c) the clock starts once the listing names the account and its ID is uploaded; NFR-003 and ADR-005 (two people only, view-only, every view logged); NFR-008 with readings R-B and R-C; Q-175; Q-178; Q-179; Q-049 (landlord approval covers the uploaded ownership proof); Q-059 (the landlord approves while the go-between carries the listing duties)
Delegated-choices: how the go-between names the landlord account (for example by the landlord's confirmed phone number), provided the go-between learns no ID detail and an account that is not landlord-only cannot be named; how the alert reaches the approver and backup (as SLICE-013 chose); layout and wording of the check list and the landlord's screens; whether the landlord is sent a stand-in message when a listing names them; the Swahili wording
Constraints: data handling policy; NFR-003 and S6; S7; RISK-106 and RISK-121 (no person's account, komy's made-up owner account included, opens a landlord ID or ownership proof outside the approver and backup viewer); RISK-103 (the landlord's approval asks the code again); RISK-123; Q-094 (made-up staff only); the prohibited paths (S3)
Permissions-and-dependencies: none beyond SLICE-013's (the document picker already exists; no new Android permission, no outside account or service)
Migration: additive database change only
Rollout: local copy only
Rollback: revert the task's commits; registration decisions of SLICE-013 are unchanged
Observability: the staff action log and ID viewer log record each landlord check view and decision with who, when and which check, never document content or an ID number; each landlord approval or refusal is logged with the listing id and date; each check's age is visible to the approver and backup
Documentation: the tester's walk-through for komy gains a run of this task (see TASK-013 Documentation)
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | A made-up agent's complete listing cannot become ready to publish without naming a landlord-only account and uploading the landlord's ownership proof for it. Naming an account that is not landlord-only is refused. The ownership proof is found only in the vault. The go-between's screens and interface replies show no ID detail of the landlord. The landlord-only account never appears in the registration queue, before or after it is named | VER-043 | computer-run interface and screen tests, no device or emulator | an approved made-up agent and caretaker; landlord-only accounts L1 and L2 made through the SLICE-013 flows; a generated ownership-proof image | exact refusals; zero proofs outside the vault; zero landlord ID details to the go-between; zero queue entries for L1 and L2 | automated test plus storage inspection | tester (building team) |
| AC2 | With a controlled clock: L1 uploaded its ID on a Monday, and an agent's listing names L1 on Wednesday at 10:00. The check opens then and shows age 0 that day and 1 on Thursday at 10:00. L2 is named on a Friday at 10:00 but uploads its ID only on the next Monday at 10:00. Its check opens then, showing age 0 that day, 1 on Tuesday at 10:00 and 2 on Wednesday at 10:00. Counting follows R-B and R-C, and a holiday in the list is not counted. At age 1, the approver and the backup are each alerted once | VER-051 | computer-run tests with a controlled clock, no device or emulator | L1 and L2; one made-up holiday (a weekday) | exact ages at each listed time; exactly one alert per person per check | automated test with controlled clock | tester (building team) |
| AC3 | The approver and the backup each open L1's ID in the viewer while its check awaits a decision. Each opening is logged with who, when and which check. No download or copy action is offered, and the typed ID number is not shown. The same request made with the sessions of the listing agent or caretaker, L1 itself, another lister, the support account, komy's made-up owner account, and with no session returns no document. After the check is decided, the approver's own request also returns none | VER-025 | computer-run interface and screen tests, no device or emulator | every seeded account from SLICE-013 plus this task's accounts | every view logged; zero documents to other sessions; zero after the decision | automated access test across every route plus log inspection | tester (building team) |
| AC4 | The approver approves L1's check, and the backup decides another. Each decision stores the decision, the date and who decided. It is shown to the landlord in the app and sent as one stand-in message in the language L1 used when submitting its ID. Refusing without a reason is not accepted. Decision attempts from the support, owner, lister and landlord accounts are refused. The check offers approve or refuse for the check only, with no state for each document | VER-040 | computer-run interface and screen tests, no device or emulator | L1 submitted in Swahili, another landlord-only account submitted in English; every seeded account | exact stored fields; one message per decision in the recorded language; refusals as listed | automated test | tester (building team) |
| AC5 | L2's check is refused with a reason. The agent's listing naming L2 stays unpublishable and shows that it waits for the landlord's ID. L2 uploads a new ID, which passes the removed-person check and opens a new check with age 0 from that upload. The earlier refusal, its reason, who and when stay recorded. When the new check is approved, the listing records the new check's id. Then a caretaker's new listing naming L1, whose check was approved in AC4, opens no new check and releases no ID, and it records the id of L1's approved check | VER-040 | computer-run interface tests with a controlled clock, no device or emulator | L1 and L2 from AC2 to AC4; a second generated ID image for L2 | exact states and records in order; zero new checks and zero ID releases on reuse; check ids recorded per listing | automated test | tester (building team) |
| AC6 | L1 sees, in its own account, the listing that names it, with its sizes and "measured by hand" labels, facts, tour and clip. Approving asks the code again. Without the right code, the approval is refused. The approval is recorded with its date, as covering the ownership proof uploaded for that listing. A second listing that L1 refuses never becomes ready to publish. In both orders (check approved first, or landlord approval first), a go-between's listing becomes ready to publish only when both are done, and the listing records L1's account as its only payee | VER-043 | computer-run interface and screen tests, no device or emulator | L1; two agent listings and one caretaker listing naming L1 | exact states in each order; zero refused listings ready to publish; payee is the landlord account only | automated test | tester (building team) |
| AC7 | Searching the staff action log, the ID viewer log, the server logs, the database and the stand-in records of AC1 to AC6 finds no document content and no ID number in clear, and the repository holds no secret | VER-025 | building session | the AC1 to AC6 runs | zero document contents or ID numbers in clear | automated search and inspection | data-owner |

## TASK-013 - The lister pays the subscription on the stand-in and publishes with the verified badge; listings follow the grace and rented rules, the landlord account pays nothing, and a tenant withdrawal removes the tour
Owning-gate: 6
Links: SLICE-014, BR-001, BR-003, BR-004, BR-006, BR-007, BR-014, FR-003, FR-007, FR-011, FR-027, FR-028, FR-035, CON-001, CON-008, RISK-003, RISK-117, RISK-123, ADR-003, ADR-007, ADR-009
Verification: VER-001, VER-003, VER-006, VER-010, VER-042, VER-043, VER-050
Problem: A complete listing is not yet shown to anyone. Publishing needs an approved lister (FR-001 (3)) whose monthly subscription is paid or within its 7 days' grace (FR-003, BR-007). The landlord account that only approves must never be charged (FR-028, R-07, A-001, A-002). A rented home must close, and relisting it needs a new tour (FR-011). A tenant who withdraws permission must see the tour gone within 24 hours (FR-035 (3)).
Actor: the approved made-up listers (a landlord listing their own home, an agent with several homes, a caretaker); the landlord-only account L1; a made-up tenant
Outcome: A lister pays the monthly subscription on the payment stand-in and sees each payment with its amount and date. A failed payment is shown and counts as unpaid. The lister publishes each ready listing, and it shows the verified badge with the lister's approval date. One subscription covers all of the account's homes. An unpaid due date starts 7 days of grace, during which the listings stay shown. At the end of day 7 unpaid they stop being shown, and a payment inside the grace keeps them shown. The landlord-only account is never asked for or charged a subscription. Marking a home rented closes its listing, records who and when, and relisting needs a new tour with new tour points. After a tenant withdraws permission, the tour is no longer shown within 24 hours and does not come back until the home is re-filmed.
Business-value: produces the first published listings on the local copy, with the subscription income komy chose (BR-007, FR-003) and the rented and withdrawal rules in place (BR-003, FR-035), completing SLICE-014's outcome (OUTCOME-001)
Risk-class: sensitive
Risk-class-rationale: it charges money through the payment port (stand-in only) and decides which homes are shown; a wrong gate would show a listing that must not be shown, or charge the landlord account
Smallest-viable-slice: the subscription charge on the stand-in with history and grace, publishing with the badge, the landlord no-subscription rule, marking rented with relisting, and the withdrawal effect
Why-not-smaller: without the subscription gate, FR-003 and BR-007 fail; without the rented rule and relisting, FR-011 fails; without the withdrawal effect, FR-035 (3) fails; without the no-subscription check, A-001 and A-002 stay open
Blast-radius: the payment port and its stand-in, the listing states and the published-listing read on the local copy; no real money, person or home
In-scope: the subscription charge through the payment port (ADR-003) on its stand-in, with an idempotency key per charge; payment history per lister account with amount and date; failed charges shown and counted as unpaid; the made-up amount from the country settings (Q-030); the 7 days' grace from the due date (Q-093); the listing states of 05-data-and-risk "Home and listing" that this slice reaches: draft, awaiting landlord, live, in grace, not shown after grace, rented, removed by withdrawal; publishing only for an approved lister with a ready listing (and, for a go-between's listing, TASK-012's gate); the server's read of published listings, which shows only live and in-grace listings and never the exact address, precise point, filming location or any ID; the verified badge with the lister's approval date on each published listing (FR-002); the landlord-only account never charged, never shown a subscription screen and never gated by a subscription; marking rented by the account that listed or, for a go-between's listing, by the landlord account, with who and when recorded; the rented listing closed and its old tour never shown as current; relisting with a new tour, new tour points, and for a go-between's listing the landlord's approval again (reading R-E (ii)), reusing the approved check (Q-181 (a)); a tenant withdrawal through the test-only stand-in entry (Q-055), after which the tour is no longer shown within 24 hours and the listing is not shown with a tour until re-filmed; English and Swahili for every new screen and message; the tester's walk-through for komy
Out-of-scope: holds, signing days and reservations affected by a lapse (VER-003's hold part, P45 and P65 in SLICE-004); the hold effect of a removed tour (E24, SLICE-004); the country pause (FR-034, SLICE-005); the 6-month deletion clock after the grace (Q-098, SLICE-006); public pages and search (SLICE-003); real money, a provider sandbox and recurring mobile-money billing (SLICE-008, RQ-006); subscription tiers (Q-030)
Fixed-decisions: ADR-003 (payment port behind one adapter, idempotency key per instruction, stand-in here); FR-003 and BR-007 (one subscription per lister account, 7 days' grace); FR-028 and Q-051 R-07 (the landlord account pays no subscription); FR-011 and Q-016, Q-020 (closed when rented, new tour to relist); FR-035 and Q-049 (tour removed within 24 hours of a withdrawal); ADR-007 (amount and grace as country settings); DEC-016 (no real fee)
Delegated-choices: the due-date rule for the first and later months, provided one charge covers one month and the 7 days run from the due date; retry and reminder timing for a failed charge, provided reminders go through the stand-in only; how the withdrawal effect is timed, provided the tour is no longer shown within 24 hours; screen design; the Swahili wording
Constraints: DEC-016 and RISK-123 (stand-in money only, no real charge); RISK-117 and Q-121 (no running cost); BR-004 (no rent collection, no sale listing, no property management); CON-001 (Kenya only); data handling policy; the prohibited paths (S3)
Permissions-and-dependencies: none (no new Android permission; the payment port runs on its stand-in; no outside account or service)
Migration: additive database change only
Rollout: local copy only
Rollback: revert the task's commits
Observability: each subscription charge and its result are logged with the account, month, amount and idempotency key, never a phone number in clear; each publish, grace start, grace end, rented mark and withdrawal effect is logged with the listing id, who and when
Documentation: a plain-English walk-through for komy, written by the tester from a run on the local copy. A made-up agent films and completes a listing, the approver checks the made-up landlord's ID, the landlord approves, the agent pays and publishes, and a made-up landlord lists their own home. One subscription lapses through its grace, one home is marked rented and relisted, and one tenant withdraws. It holds no image of a document. README section on the subscription stand-in and the made-up amount
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | A lister whose registration awaits approval cannot publish, even with a complete listing. After the approver approves the registration and the subscription is paid, the same listing can be published. It then appears in the published listings with the verified badge and that lister's approval date. Neither the exact address nor the filming location appears there. A go-between's listing whose landlord ID check or landlord approval is missing cannot be published | VER-001 | computer-run interface tests, no device or emulator | made-up listers taken through the SLICE-013 decision flow; listings from TASK-011 and TASK-012 | exact refuse before approval and allow after; badge date equals the approval date; zero exact places shown | automated test | tester (building team) |
| AC2 | On the payment stand-in, a successful charge shows in the lister's history with amount and date. A failed charge is shown to the lister and counts as unpaid. A duplicated stand-in reply records one payment only. A made-up agent with three homes, each approved by a different landlord-only account, pays one subscription, and all three can be published. With a controlled clock and a due date left unpaid, the account's live listings stay shown on days 1 to 7 after the due date and stop being shown at the end of day 7. A payment made on day 5 keeps them shown past day 7. A payment made after day 7 shows them again | VER-003 | computer-run interface tests with the payment stand-in and a controlled clock, no device or emulator | the stand-in set to succeed, fail and duplicate; one agent with three landlord-approved listings; a second lister account with published listings | exactly one payment per charge; exact history entries; one subscription for three homes; exact shown or not shown at each day boundary | automated test with controlled clock | tester (building team) |
| AC3 | Over every listing published in AC1, AC2 and AC5, each one in the published listings has a street clip filmed in the app with its filming date, and a tour that is ready. No listing without a dated clip is ever in the published listings | VER-006 | computer-run interface tests, no device or emulator | the published made-up listings of this task | every published listing has a dated clip; zero without | automated test over the published set | tester (building team) |
| AC4 | The landlord-only account L1, which approved listings in TASK-012, has no subscription screen, gets no charge request on the stand-in, and has no subscription record. Its approvals and the listings it approved are not gated by any subscription of its own. They follow only the subscription of the go-between who listed them, so the go-between's lapse stops them being shown, while L1 is never asked to pay | VER-043 | computer-run interface tests with the payment stand-in and a controlled clock, no device or emulator | L1 and its listings from TASK-012; the stand-in's charge record | zero charge requests and zero subscription records for L1; exact gating by the go-between's subscription | automated test plus stand-in record inspection | tester (building team) |
| AC5 | The landlord listing their own home marks it rented, and the landlord L1 marks a go-between's listing rented. Each listing leaves the published listings, records who marked it and when, and never shows its old tour as current. Relisting is refused until a new tour is filmed and every tour point is set again. A relisted go-between's listing also waits for L1's approval again, with no new ID check | VER-010 | computer-run interface tests, no device or emulator | published listings from AC1 and AC2; generated new tours | exact states and records; zero old tours shown as current; zero new ID checks | automated test | tester (building team) |
| AC6 | With a controlled clock, a published occupied listing receives a tenant withdrawal through the test-only stand-in entry at 09:00 on one day. By 09:00 the next day its tour is no longer shown, and it stays without a tour until the home is re-filmed. The stand-in entry is absent from the live-copy configuration | VER-050 | computer-run tests with a controlled clock, no device or emulator | one published occupied made-up listing from TASK-010 and TASK-011 | tour not shown within 24 hours of the withdrawal; zero tours shown before re-filming | automated test with controlled clock | tester (building team) |
| AC7 | Every screen and message of the slice shows in English and Swahili, and the missing-text check finds none missing. Inspection at the task's last commit finds the files of every prohibited trial path byte-for-byte equal to Base-sha, the trial's own tests and build give the same result, and the repository holds no Qatar code and no sale, rent-collection or property-management feature. The tester's walk-through for komy exists, follows the Documentation item and holds no image of a document | VER-042 | building session; git comparison against Base-sha; computer-run string check | Base-sha 691d7e8; the app's language files; the walk-through | zero missing strings; zero changed bytes in trial paths; same trial test result; walk-through present as described | automated check, git comparison, trial test run and inspection | delivery-rep |

## Proposed questions (non-blocking, for the lead to record)
| Id | Question | Recommendation | Class | Needed by |
| --- | --- | --- | --- | --- |
| PQ-182 (product-owner) | Readings R-D and R-E. R-D: the contract step comes with the contract options in SLICE-004, so a listing here is published without one and takes no reservation until a contract is attached (R-06). R-E: (i) a landlord ID check awaiting a decision also serves another listing naming that landlord, with no second check; (ii) a rented home relisted by a go-between needs the landlord's approval again, reusing the approved ID check; (iii) in this slice only a landlord-only account can be named. Agree? Declining R-D means a new delivery version, and declining R-E (i) or (ii) means a new handoff version | Agree. Each reading follows the approved delivery map, FR-028 (2) and komy's "checked once per landlord" (Q-181) | non-blocking | handoff approval for SLICE-014 |
| PQ-183 (product-owner) | When an agent or caretaker lists for a landlord who is also an approved lister in their own right (their registration with ID and ownership proof was approved), may the agent name that account? And does that registration approval count as the landlord ID check the listing relies on? | Yes to both. The approver already checked that landlord's ID in the registration decision, and Q-181 (a) reuses an approved check | non-blocking | before SLICE-007 (real landlords) |
| Q-055 part (product-owner, data-owner) | How does a tenant withdraw filming permission in the live service (for example a code-confirmed step in a link sent to the tenant's phone, or a request to the support team)? | Decide before real homes are listed. The local copy uses a test-only stand-in entry | non-blocking | before SLICE-007 |
