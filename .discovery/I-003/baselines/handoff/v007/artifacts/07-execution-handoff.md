# Execution handoff packet

> Author: delivery slicer. This packet covers the Now slice only: SLICE-013,
> where a made-up lister signs up and komy's approver decides, on the local
> copy. It is part 1 of the three parts SLICE-002 was split into (Q-165).
>
> Everything runs in the design's "local" environment (04-system-design
> "Deployment"): the server and PostgreSQL in the building session, every
> bought part on its stand-in, and a controlled clock. Identities and
> documents are made up. No account, cost, phone or person is needed from
> komy.
>
> The packet is a contract. It fixes outcomes, constraints, interfaces and
> accepted decisions. It never prescribes source files, classes, algorithms or
> estimates; the execution planner owns file scope and estimates. Each task
> has 1 to 7 acceptance criteria. Tasks are numbered after TASK-006, which
> stays parked with SLICE-001.
>
> Sensitive profile (MANIFEST.md "Profile"): this packet can be written,
> frozen and reviewed. Whether it can be authorized for the building team
> follows the project's sensitive-work setting, which the lead checks.

## Packet
Initiative: I-003
Requirements-baseline: v017 sha256:cf8935b3bf6b96300a27f0318e071dcc9250df93bef36fcac5de1ed8d30164c1
Design-baseline: v011 sha256:47ea5c1f26a05cd702e294f3c3645c1d436dafa7d29ed801d6124fe05b18ffbc
Delivery-baseline: v004 sha256:b952e8655dbd82e822c53a23566174699196bff28f5d238b3917bf4c79f8ea67
Slice: SLICE-013
Repository: /home/user/kenya-rentals
Target-branch: main
Base-sha: 0365907da9036805ca1fa4417b7d715d52ae65fe
Clean-tree-policy: Execution starts from a clean working tree in the clone at Repository, checked out on main at Base-sha. Local main, HEAD and origin refs/heads/main must all be equal (see "Repository and base"). By komy's answer Q-125 (receipt user-turn:2026-12-24/It's new, so push to its default branch, with no pull request.), work lands directly on main with no pull request, after the building team's own review and test. If main has moved when the packet enters readiness review or is exported, the slicer assesses the changed paths, and no SHA is substituted silently.
Prohibited-paths: In the planning repository (claude30): `.discovery/`, `scripts/pex/`, `.claude/`, `CLAUDE.md`, `AGENTS.md`, `HOW-TO-USE.md`, `BUILD-STEPS.md`; execution writes no planning artifact, manifest or baseline. In the Kenya repository, everything that makes up the check-in trial at Base-sha stays byte-for-byte unchanged: `app/`, `build.gradle.kts`, `settings.gradle.kts`, `gradle.properties`, `gradle/`, `gradlew`, `gradlew.bat`, `release/`, `report/`, `docs/field-instructions.md` and `docs/note-for-komy.md` (delivery v004 decoupling; TASK-006 still uses build 0.2.0 exactly as reviewed). `README.md` and `.gitignore` may be extended but not have trial content removed. The product code is added beside the trial, not inside it.
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8
Build-test-constraints: (1) Local environment only (04-system-design "Deployment"): the server program and PostgreSQL run in the agent team's cloud Linux session; every bought part is reached through its adapter and runs on its stand-in (the text-message stand-in records messages; file and vault stores are local object stores); time comes from a controlled clock in tests. No cloud account, hosted service, provider sandbox or paid dependency is used. (2) The session has no hardware virtualisation, so no Android emulator runs. By komy's answer Q-133 (receipt user-turn:2026-12-25/Yes, do both), every automated criterion is computer-run with no device and no emulator: unit, interface and screen tests, fed with made-up input. Real-phone checks belong to SLICE-015. A criterion that could only be met with an emulator, device farm or phone is stop S5. (3) The phone app is React Native with Expo, in TypeScript, Android only (ADR-004, CON-008, DEC-014), and the server is one TypeScript modular monolith on PostgreSQL (ADR-001). Packages and the Android SDK come from their public registries and dl.google.com, which the session allows. (4) Made-up data only (Q-115, DEC-016, RISK-123): made-up names and phone numbers in a range that cannot reach a real phone, and generated ID, licence, ownership-proof and letter images that show no real person, document, face or address. No real document, photo or personal detail appears in code, tests, fixtures, logs or evidence (MANIFEST.md data handling policy). (5) Secrets for the local copy (the marker secret, the vault key, the session signing key) are made in the session, kept out of the repository and never printed in logs or evidence. (6) Any running cost stays within komy's building-phase limit of USD 100 a month (Q-121); this slice is expected to cost nothing.
Handoff-consumption: git-reference

## Repository and base
Read on 2026-12-29 with read-only commands.

| Ref | Commit | Relation to Base-sha |
| --- | --- | --- |
| Clone HEAD (`git rev-parse HEAD`; `git status --branch`: main tracking origin/main, working tree clean) | 0365907da9036805ca1fa4417b7d715d52ae65fe | Equal |
| Remote main (`git ls-remote origin`, refs/heads/main) | 0365907da9036805ca1fa4417b7d715d52ae65fe | Equal: no drift on the target branch |
| Remote HEAD (same call) | 0365907da9036805ca1fa4417b7d715d52ae65fe | Equal |
| Remote refs (same call) | HEAD and refs/heads/main only | No other branch |
| History (`git log` in the clone) | 0365907 T-029 build 0.2.0; a1048ee T-028; ce75b1f TASK-003; 82acb32 TASK-002; 68c903b TASK-001; 3daa11d initial commit | The clone is shallow, so Base-sha rests on the refs above |

At Base-sha the repository holds only the native Android check-in trial and
its report. Its top-level entries are `.gitignore`, `README.md`, `app`,
`build.gradle.kts`, `docs`, `gradle.properties`, `gradle`, `gradlew`,
`gradlew.bat`, `release`, `report` and `settings.gradle.kts`. There is no
product app, server or staff website yet. They are listed here only so the
prohibited paths can be checked; file scope stays the execution planner's.

## Blocking questions
none

## Accepted non-blocking uncertainties
- Reading R-B (for komy as product-owner to confirm at handoff approval; no new business rule): a "working day" for NFR-008 and VER-051 is Monday to Friday in Kenya time (East Africa Time). Public holidays come from a list held in the country settings (ADR-007). That list is empty on the local copy and is named by komy before real registrations (SLICE-007). It is raised as PQ-168.
- Accepted ID kinds for Kenya (FR-001 "Applies-to": set later): the kinds of ID document a lister may upload are a country setting (ADR-007). The local copy uses one made-up kind. komy names the real list before real registrations (PQ-169, needed by SLICE-007, not this slice).
- Consent and notice wording (DEC-008): the screen shown before an ID upload carries draft text in both languages, marked as draft. The Kenyan lawyer confirms it before any real data (VER-107, SLICE-006 and SLICE-007).
- Q-094 (support team, approver, backup): not needed here. Made-up staff accounts stand in for the approver and the one named backup. The real names come before SLICE-007.
- Q-166 (answered: "Before part 3"): the Google Cloud account is needed only before SLICE-015. Q-167 (answered: "Decide later"): the real phone is chosen before SLICE-015.
- Q-117 (open): keeping period for refused or withdrawn applicants. It does not bind here: no real data exists, and no deletion schedule is built in this slice (SLICE-006).
- "Delegated to implementation" (04-system-design): the framework, test tools, database access library, migration tool, screen design, language files and right-to-left method are left to the execution planner within the constraints that section states. The design was approved by komy as architect with that section in it.

### Owner answers that hold for this slice
- Q-006, Q-031, Q-032: landlords, agents and caretakers list. Agents show an estate-agent licence, and private landlords proof of owning the building. A caretaker shows a signed letter from the landlord plus the landlord's proof of owning the building. Every lister must show one; there are no ID-only listers.
- Q-007, Q-024: listers sign up with phone and ID. Only the registration approver (and the backup) may open IDs.
- Q-028: English and Swahili in Kenya.
- Q-040, Q-049, Q-059: when an agent or caretaker lists, the landlord has their own account with phone and ID, and the approver also checks the landlord's own ID. The listing approval itself is SLICE-014.
- Q-045: registrations are approved or refused within 2 working days, and one named backup may approve and open IDs when the approver is away.
- Q-051 (R-07): a landlord account used only to approve pays no subscription.
- Q-058, Q-063: a removed person is kept only as a scrambled marker of their ID number, enough to refuse a new sign-up, not readable back as the number. The 5 years count from removal (FR-025). Removal itself is SLICE-005; here, a seeded made-up marker is used to show the refusal.
- Q-087 (DEC-008 Option A): data hosted abroad with consent, safeguards and notice, so the consent screen comes before the ID upload (Runtime flow 1).
- Q-111: support limits count every day. This does not apply to registrations, whose limit counts working days (NFR-008, Runtime flow 6).
- Q-115: test copies hold made-up people only.
- Q-121: building-phase cost limit of USD 100 a month.
- Q-125: push to main with no pull request.
- Q-133: computer-run tests, no emulator.
- Q-164, Q-165: SLICE-002 was swapped to Now and split into three, of which this is part 1.

## Approvals and residual-risk acceptance
- requirements/v017 sha256:cf8935b3bf6b96300a27f0318e071dcc9250df93bef36fcac5de1ed8d30164c1: approved by komy (product-owner) on 2026-12-28T17:44:00Z, wording "Approve requirements (Recommended)".
- design/v011 sha256:47ea5c1f26a05cd702e294f3c3645c1d436dafa7d29ed801d6124fe05b18ffbc: approved by komy as architect (2026-12-28T18:34:33Z), risk-owner (18:34:51Z) and data-owner (18:34:52Z), wording "Approve design (Recommended)".
- delivery/v004 sha256:b952e8655dbd82e822c53a23566174699196bff28f5d238b3917bf4c79f8ea67: approved by komy (product-owner, delivery-rep) on 2026-12-29T17:49:33Z and 17:49:34Z, wording "Approve plan (Recommended)". SLICE-013 is Now; SLICE-013 and SLICE-014 need no account, cost, phone or person; SLICE-015 needs the cloud account first.
- Decisions in force for this slice: DEC-007 (bought parts behind adapters), DEC-008 (hosting abroad with consent, safeguards and notice), DEC-014 (Android-first phone app plus web, no measuring code), DEC-016 (no real person, home or fee until its conditions hold).

Residual risks linked to this slice (MANIFEST.md "Risks"):
- RISK-002, RISK-006 and RISK-007 (risk-owner): "Accept all 20", 2026-12-24.
- RISK-103, RISK-106 and RISK-121 (risk-owner) and RISK-117 (sponsor): "Accept and approve", 2026-12-24.
- RISK-123 (risk-owner): "Accept both (Recommended)", 2026-12-28.

Execution never accepts a risk.

## Change control
Material requirement or design changes found during execution return to the owning gate through the pre-execution lead (`pex.sh reject` / `pex.sh invalidate`). Execution never absorbs them silently.

### Stop-and-return conditions
Execution stops the affected task and reports to the pre-execution lead, with the evidence, without working around it, when any of these occurs:

- S1: any step would store, log or send a real person's name, phone number, ID, photo or document, or a real address, or would need a real identity to sign in (data handling policy, Q-115).
- S2: something beyond the local environment is needed: a cloud account, hosted service, provider sandbox, new outside account or paid dependency. Public package registries and dl.google.com are allowed.
- S3: a change would touch a prohibited path of the trial, or the trial's own tests or build would change result.
- S4: the design does not say something a criterion needs and no delegated choice covers it. Ask through the lead; do not guess.
- S5 (Q-133): a computer-run criterion cannot be run without a device or emulator. Execution does not move the criterion, change its fixture or drop it on its own; the lead decides.
- S6: anyone other than the approver or backup session could reach an ID or proof in any test, or the vault is readable by an identity other than the server's. This is a stop even if the criterion would otherwise pass (NFR-003, ADR-005).

### Task order
TASK-007 comes first: it sets up the local environment, the server, the
database, the phone app and sign-up. TASK-008 needs TASK-007's accounts.
TASK-009 needs TASK-008's submitted registrations. None needs a phone,
emulator, account or person.

The slice's result is something komy can be shown on the local copy: a
made-up lister and a made-up landlord signing up, and the approver or backup
deciding in the staff website. It is shown through the test reports and a
plain-English walk-through written by the tester.

## TASK-007 - A made-up lister signs up in the Android app with a confirmed phone number and a role, in English or Swahili, on the local copy
Owning-gate: 6
Links: SLICE-013, FR-001, FR-027, BR-006, BR-011, CON-001, CON-008, RISK-123, ADR-001, ADR-004, ADR-007, ADR-009, DEC-014
Verification: VER-001, VER-028, VER-042
Problem: Nothing of the product exists yet. Every later part (documents, approval, listing, reserving) needs a lister account tied to a confirmed phone number, and FR-001 says the account cannot be used until the number is confirmed.
Actor: a made-up landlord, agent or caretaker using the Android app on the local copy
Outcome: The person enters a phone number, receives a one-time code (through the text-message stand-in), types it in, and only then has a usable account. They choose whether they are the landlord, an agent or a caretaker, and the account shows "documents needed". They can switch between English and Swahili on every screen of this flow at any time. The server, database, app shell and staff website start together in the local environment with one documented command, and a controlled clock can be set in tests.
Business-value: gives every later step its identified lister (BR-006, FR-001) and sets up the local copy that SLICE-013 and SLICE-014 are built on, with no cost or account (OUTCOME-001)
Risk-class: sensitive
Risk-class-rationale: it creates the account, session and phone-number handling that guard every later ID and payout step (RISK-103), even though the data is made up
Smallest-viable-slice: phone code sign-up, role choice and the language switch, end to end from the app through the server to the database, plus the local environment that runs them
Why-not-smaller: without a confirmed phone the account may not be used (FR-001 (4)); without the role, the documents asked next cannot be chosen; without the local environment nothing can be tested
Blast-radius: the new product code only; the trial app and its builds are untouched (S3); no real person or service is reached
In-scope: the local environment (server, PostgreSQL, stand-ins, controlled clock) and its start command; the phone app's sign-up screens; the one-time code sent through the text-message adapter's stand-in, with a limited number of tries and an expiry; the device-bound session after confirmation (04-system-design "Trust boundaries"); the role choice; account states "phone not confirmed" and "documents needed"; English and Swahili text for every screen and message of this flow and a language switch; the country settings unit holding Kenya's values (ADR-007); one versioned app interface serving the app (04-system-design "Containers and boundaries"); a short README section on starting the local copy
Out-of-scope: document upload and the vault (TASK-008); the staff website's decisions (TASK-009); listing, subscription and publishing (SLICE-014); a hosted copy, a real text-message provider or a real phone (SLICE-015); Qatar (CON-001, SLICE-012)
Fixed-decisions: ADR-001 (one TypeScript modular monolith on PostgreSQL); ADR-004 and DEC-014 (React Native with Expo, Android only at launch, no measuring code); ADR-007 (country-specific values in one country settings unit); ADR-009 and DEC-007 (text messages behind one adapter, Africa's Talking later, a stand-in now); Q-028 (English and Swahili); Q-133 (computer-run tests)
Delegated-choices: framework, test tools, database access library and migration tool (04-system-design "Delegated to implementation"); code length, expiry and number of tries, within ordinary practice for one-time codes; session method, provided it is tied to the install and the code is asked again for sensitive actions later; the interface version marker; where the product code sits beside the trial; screen design and language-file method; the Swahili wording, provided every string has a Swahili text and the missing-text check passes
Constraints: data handling policy and Q-115 (made-up names and numbers only); RISK-123 (no real person enters any copy); CON-008; CON-001 (Kenya only in this repository); Q-121; the prohibited paths (S3)
Permissions-and-dependencies: no outside account or service. Public package registries and the Android SDK from dl.google.com in the building session. The phone app asks for no Android permission in this task
Migration: none. A new database starts empty, with its schema made by the chosen migration tool
Rollout: local copy only; no store, no hosted copy
Rollback: revert the task's commits; the trial is untouched
Observability: the server logs each sign-up step with a request id and no phone number in clear (a masked form at most); the text-message stand-in records what it was asked to send, readable by tests
Documentation: README section: what the local copy is, how to start it, how to run the tests, that it holds made-up data only, and that the trial app is separate and unchanged
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | From a clean clone at the task's last commit, the documented start command brings up the server, database and stand-ins in the building session. A health request answers OK. The test suite runs with a controlled clock and passes | VER-001 | building session, local environment | none beyond the repository | health OK; zero failing tests | automated run of the start command and the suite | tester (building team) |
| AC2 | A made-up person signs up with a made-up number. The stand-in records exactly one code message to that number. Typing the right code confirms the number and the account shows "documents needed". Before confirmation, every account action other than confirming is refused. A wrong code is refused, the tries run out after the chosen limit, and an expired code is refused | VER-001 | computer-run interface and screen tests, no device or emulator | made-up number; controlled clock past the code expiry | exact states and refusals; one message per code | automated test | tester (building team) |
| AC3 | During sign-up the person chooses landlord, agent or caretaker, and the account stores that role. The sign-up cannot finish without a role (FR-001 (2)). An account whose phone is not confirmed has no role screen | VER-001 | computer-run interface and screen tests, no device or emulator | three made-up people, one per role | exact role stored; refusal without a role | automated test | tester (building team) |
| AC4 | Every screen and message of this task's flow shows in English and in Swahili. Switching language on any screen changes it at once. An automated check finds no string without a Swahili text and none without an English text | VER-042 | computer-run screen test and string check, no device or emulator | the app's language files | zero missing strings in either language | automated check and screen test | tester (building team) |
| AC5 | Inspection of the repository at the task's last commit: the files of every prohibited trial path are byte-for-byte equal to Base-sha. The trial's own tests and build give the same result as at Base-sha. The repository holds no Qatar code and no sales, rent-collection or property-management feature | VER-028 | building session; git comparison against Base-sha | Base-sha 0365907 | zero changed bytes in trial paths; same trial test result | automated git comparison, trial test run and inspection | delivery-rep |
| AC6 | Searching the repository, the server logs of the AC2 and AC3 runs, and the stand-in records finds no phone number in clear outside the stand-in's own test records, and no secret (code secret, session key) in the repository | VER-001 | building session | the AC2 and AC3 runs | zero numbers in clear in logs; zero secrets in the repository | automated search and inspection | tester (building team) |

## TASK-008 - The lister submits an ID and the proof for their role into the vault, after the consent screen, and a removed person's ID is refused
Owning-gate: 6
Links: SLICE-013, FR-001, FR-028, BR-006, BR-014, NFR-003, CON-002, CON-006, RISK-002, RISK-006, RISK-007, RISK-106, RISK-121, RISK-123, ADR-005, DEC-008
Verification: VER-001, VER-025
Problem: The registration approver can only decide on a lister whose ID and role proof are on file. Those documents are the most sensitive data in the service (NFR-003, RISK-106), and DEC-008 needs consent and notice before they are kept abroad. FR-001 says a registration cannot be submitted with an ID alone. FR-025 says a removed person's ID number must be refused at sign-up.
Actor: the made-up lister from TASK-007; for an agent's or caretaker's registration, the made-up landlord whose home it is
Outcome: After the consent and notice screen, the lister uploads an ID and the proof their role needs: an agent's estate-agent licence; a private landlord's proof of owning the building; a caretaker's signed letter from the landlord plus the landlord's proof of owning the building. Submission is refused while any of these is missing, and with an ID alone. An agent or caretaker names the landlord, who opens their own account with a confirmed phone and their own ID. Every document goes straight to the vault, never to the ordinary file store or database, and the account shows "awaiting approval". An ID number matching a removed person's scrambled marker is refused before any document is uploaded.
Business-value: puts every lister's identity and right to list on file for the approver (BR-006, FR-001, FR-028), with consent first (DEC-008) and the vault rule in place from the start (NFR-003)
Risk-class: sensitive
Risk-class-rationale: it builds the ID store and its access rule. A slip would expose ID documents, even though the documents here are made up
Smallest-viable-slice: the consent screen, the per-role document set, the landlord account for go-between registrations, the vault with server-only access, and the marker check
Why-not-smaller: without the per-role set, an ID-only registration could be submitted; without the landlord's own account, FR-028 and FR-024 (5) have nothing to check; without the marker, a removed person could sign up again (FR-025)
Blast-radius: the new product code and the local vault; no real document or person; the trial is untouched
In-scope: the consent and notice screen before any upload, in both languages, with draft wording marked as draft; the per-role document set and its submission check; document upload into the vault, a separate store with its own key, readable and decryptable only by the server's own identity (ADR-005; 04-system-design "Vault permissions", as far as a local copy can show it); a refusal of any ID or proof request from the app, the public pages or any role, so documents are released only through TASK-009's approver and backup viewer; the agent or caretaker naming the landlord, and the landlord's account with confirmed phone, ID upload and no subscription (Q-051, R-07); the ID number taken in a form the marker can be made from; the removed-person marker made with a secret held outside the database, compared at sign-up, never readable back as the number (Q-058); account state "awaiting approval"; English and Swahili for every new screen and message
Out-of-scope: the approver's decision and the ID viewer (TASK-009); removing a person and making real markers (SLICE-005); deletion schedules (SLICE-006); listing approval by the landlord (SLICE-014); the cloud vault set-up, deny rules and audit logs (SLICE-015, VER-112); the lawyer's wording (SLICE-006, SLICE-007)
Fixed-decisions: ADR-005 (a separate sensitive store with its own keys, view-only release to two named people, a keyed marker for removed people); DEC-008 Option A (consent and notice before keeping ID and property data abroad); Q-031 and Q-032 (documents per role, no ID-only listers); Q-040, Q-049 and Q-059 (the landlord's own account and ID); Q-058 (marker only, not readable back); Q-051 (landlord account pays no subscription)
Delegated-choices: how the vault is realised on the local copy, provided it is a store apart from the ordinary file store and database, with its own key, and only the server's identity can read it; the marker method, provided it uses a secret kept outside the database and the number cannot be recovered from the marker without that secret; the accepted ID kind on the local copy (one made-up kind, as a country setting, PQ-169); upload limits for file size and type; how the landlord is invited (for example a code sent by the text-message stand-in); screen design; the Swahili wording
Constraints: data handling policy (generated document images only, showing no real person, document, face or address); NFR-003 (no role other than the approver and backup reaches a document); RISK-106 and RISK-121 (the vault and marker secret are the most sensitive parts); RISK-123; CON-002 and CON-006 (the consent screen's wording is draft until the lawyer confirms it); the prohibited paths (S3)
Permissions-and-dependencies: the phone app may ask Android for permission to pick a file or take a photo of a document, only at the moment of upload; no other permission. No outside account or service
Migration: additive database change only
Rollout: local copy only
Rollback: revert the task's commits, which removes the local vault store with its made-up documents
Observability: each document action is logged with a request id, the account and the kind of document, never the document or the ID number; a refused marker match is logged as "refused: removed person" with no number
Documentation: README note on what the vault is on the local copy, that it holds generated images only, and where the local secrets live (outside the repository)
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | No document can be uploaded before the consent and notice screen has been accepted on that account. The screen shows in both languages, and its acceptance is stored with its date and text version | VER-001 | computer-run interface and screen tests, no device or emulator | a made-up confirmed account; controlled clock | zero uploads before acceptance; acceptance stored with date and version | automated test | tester (building team) |
| AC2 | Submission is allowed only with the full set for the role. Landlord: ID plus proof of owning the building. Agent: ID plus estate-agent licence. Caretaker: ID plus signed landlord letter plus the landlord's proof of owning the building, plus a named landlord account. With an ID alone, or any part missing, submission is refused with the missing item named. A complete set gives "awaiting approval" | VER-001 | computer-run interface and screen tests, no device or emulator | generated document images for each role; one set per role with each part missing in turn | exact allow and refuse per set; exact missing item named | automated test | tester (building team) |
| AC3 | For an agent's and a caretaker's registration, the named landlord opens their own account with a confirmed phone and uploads their own ID. That account pays no subscription. The registration stays "awaiting approval" and shows the landlord's ID as "to be checked" | VER-001 | computer-run interface tests, no device or emulator | one made-up agent and one caretaker, each with a made-up landlord | exact states; zero subscription charges to the landlord account | automated test | tester (building team) |
| AC4 | After the AC2 and AC3 uploads, every document is found in the vault store and none in the ordinary file store or database (the database holds references only). The vault's contents are encrypted with its own key, and only the server's own identity is configured to read and decrypt them | VER-025 | building session, local copy | the AC2 and AC3 documents | zero documents outside the vault; one key for the vault only | automated storage inspection plus configuration inspection | tester (building team) |
| AC5 | Every app interface route, every public page and every staff route other than TASK-009's viewer is tried as anonymous, the lister who uploaded, another lister, a landlord, and a support-team account. None returns a document or a link that opens one | VER-025 | computer-run interface tests, no device or emulator | the AC2 and AC3 documents; one made-up account per role | zero documents or document links returned | automated access test across every route | tester (building team) |
| AC6 | With a seeded made-up removed-person marker for ID number N, a sign-up giving N is refused with "this ID cannot be registered" before any document is uploaded, and one giving another number is not refused. The marker table holds no form of N from which N can be read back without the secret, and the secret is not in the database or the repository | VER-001 | computer-run interface tests and inspection, no device or emulator | a seeded marker for a made-up number N; a second made-up number | exact refusal and acceptance; zero readable numbers in the marker data; secret absent from database and repository | automated test plus inspection | tester (building team) |
| AC7 | Searching the logs of AC1 to AC6, the database and the repository finds no document content and no ID number in clear | VER-025 | building session | the AC1 to AC6 runs | zero document contents and zero ID numbers in clear | automated search and inspection | data-owner |

## TASK-009 - The approver or the named backup decides each registration in the staff website, and the lister sees the result
Owning-gate: 6
Links: SLICE-013, FR-002, FR-024, FR-027, FR-028, BR-006, NFR-003, NFR-008, RISK-002, RISK-103, RISK-106, RISK-117, RISK-121, RISK-123, ADR-001, ADR-005, ADR-007
Verification: VER-002, VER-025, VER-040, VER-051
Problem: A registration is only useful once the registration approver, or the one named backup, has looked at the ID and proof and decided. FR-024 needs the decision, its date, who decided and any reason recorded and shown to the lister, within 2 working days (NFR-008). Only those two people may open IDs (NFR-003). The badge depends on that approval (FR-002).
Actor: the made-up registration approver and the made-up named backup in the staff website; the made-up lister who sees the result
Outcome: The approver and the backup sign in to the staff website with a password and a second factor. They see the queue of registrations awaiting approval, each with its age in working days (reading R-B), and are alerted when one reaches 1 working day. They open the ID and proof view-only, with every view logged, and record that they checked the landlord's own ID for an agent's or caretaker's registration. They approve, or refuse with a reason. A registration with an ID alone is refused. The lister sees the result in the app and by a text message through the stand-in. An approved lister is recorded as eligible for the verified badge, with the approval date, according to their role's proof. No other staff role, and no other account, can decide or open a document.
Business-value: makes a lister trusted (BR-006, FR-024) and gives the badge its basis (FR-002), with the access rule for IDs proven (NFR-003), so SLICE-014 can let an approved lister publish
Risk-class: sensitive
Risk-class-rationale: it releases ID documents to people. The view-only, two-person, logged rule is the main control on RISK-106 and RISK-121
Smallest-viable-slice: staff sign-in with a second factor, the queue with working-day age, the view-only logged viewer, the decision with reason, the lister's result, and badge eligibility
Why-not-smaller: without the second factor and the two-person rule, NFR-003 is not met; without the age, NFR-008 cannot be watched; without the recorded decision and the lister's result, FR-024 (1) and (3) fail
Blast-radius: the staff website, the decision records and the ID viewer, on the local copy; no real person
In-scope: the staff website's sign-in with password and second factor and short sessions (04-system-design "Trust boundaries"); exactly one approver and one backup account, seeded on the local copy, plus a made-up support-team account and komy's made-up owner account for the access tests; the registration queue with age in working days and the 1-working-day alert to the approver and backup; the view-only ID and proof viewer, releasing documents only to an approver or backup session, with each view logged (who, when, which document), and no download or copy action offered; the landlord ID check record; approve, and refuse with a reason; the rule that a registration with an ID alone is refused; the lister's result in the app and by a text message through the stand-in, in their language; badge eligibility with approval date by role (FR-002 (1), (2), (4)); every staff action logged with who and when; a holiday list in the country settings (ADR-007), empty on the local copy
Out-of-scope: showing the badge on listings (SLICE-014, SLICE-003); withdrawing an approval and removing the badge (FR-031, SLICE-005); the monthly decision-time report after launch (VER-051's live part, SLICE-007); naming real staff (Q-094); a hosted staff website (SLICE-015)
Fixed-decisions: FR-024 and Q-045 (approver or one named backup; decided within 2 working days; a reason when refused; ID alone refused); NFR-003 and ADR-005 (documents only to those two, view-only, every view logged); Q-049 (the approver checks the landlord's own ID); FR-002 (badge only with the approved ID plus the role's proof, with the approval date); reading R-B (working days, to be confirmed by komy); ADR-007 (holiday list as a country setting)
Delegated-choices: second-factor method, provided it needs no outside account or paid service on the local copy and tests can produce valid and invalid factors; session length, provided sessions are short and end on sign-out; how the alert reaches the approver and backup (a staff website notice, plus a stand-in message if chosen); queue layout and wording; how "view-only" is achieved, provided the viewer offers no download or copy action and the document is not stored on the staff device by the service; the Swahili wording of lister-facing messages
Constraints: data handling policy; NFR-003 and S6; RISK-121 (no person's account, komy's made-up owner account included, opens a document outside the approver and backup viewer); RISK-123; Q-094 (made-up staff only); Q-121; the prohibited paths (S3)
Permissions-and-dependencies: no outside account or service; the second factor works on the local copy without one
Migration: additive database change only
Rollout: local copy only
Rollback: revert the task's commits
Observability: the staff action log and the ID viewer log, each with who, when, what and no document content; the queue's age for each registration
Documentation: a plain-English walk-through for komy, written by the tester from a run on the local copy: a made-up landlord and a made-up caretaker sign up, the approver approves one and refuses one with a reason, the backup decides another, and the lister sees each result. It holds no screenshots of documents
Open-questions: Reading R-B (working days) is put to komy at handoff approval (PQ-168). It is non-blocking, because the holiday list is configurable and empty on the local copy

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The staff website refuses sign-in without the second factor, and with a wrong one. The approver and the backup can open the registration queue; the support-team account and komy's made-up owner account can sign in but cannot open the queue's decision actions or the ID viewer. Sessions end on sign-out | VER-040 | computer-run interface and screen tests, no device or emulator | seeded approver, backup, support and owner accounts | exact allow and refuse per account | automated test | tester (building team) |
| AC2 | With a controlled clock: a registration submitted on a Monday at 10:00 Kenya time shows age 0 working days that day, 1 on Tuesday at 10:00, and 2 on Wednesday at 10:00. One submitted on a Friday at 10:00 shows 1 on the next Monday at 10:00 and 2 on Tuesday at 10:00, so the weekend is not counted. A day placed in the holiday list is not counted. At 1 working day, the approver and the backup are alerted, once each | VER-051 | computer-run tests with a controlled clock, no device or emulator | registrations from TASK-008; one made-up holiday date in the list | exact ages at each time; exactly one alert per person | automated test with controlled clock | tester (building team) |
| AC3 | The approver opens a registration's ID and proof in the viewer. Each opening is logged with who, when and which document. The viewer offers no download or copy action. The same request made with any other account's session, including the support and owner accounts, and with no session, returns no document | VER-025 | computer-run interface and screen tests, no device or emulator | registrations from TASK-008; every seeded account | every view logged; zero documents to other sessions; zero download or copy actions | automated access test plus log inspection | tester (building team) |
| AC4 | The approver approves one registration, and the backup approves another. Each decision stores the decision, the date, who decided (approver or backup) and is shown to the lister in the app and by one stand-in message in the lister's language. A refusal needs a reason, which is stored and shown to the lister. A registration whose only approved document would be the ID is refused. Decision attempts from the support, owner, lister and landlord accounts are refused | VER-040 | computer-run interface and screen tests, no device or emulator | registrations from TASK-008; every seeded account | exact stored fields; one message per decision; refusals as listed | automated test | tester (building team) |
| AC5 | For an agent's and a caretaker's registration, approval cannot be recorded until the approver or backup has recorded the landlord's own ID check. Both records are stored with who and when | VER-040 | computer-run interface tests, no device or emulator | the agent and caretaker registrations of TASK-008 AC3 | exact refusal before the check; both records stored | automated test | tester (building team) |
| AC6 | Badge eligibility follows the role. An approved landlord with approved ownership proof, an approved agent with an approved licence, and an approved caretaker with both the landlord letter and the landlord's ownership proof approved are each eligible, showing their approval date. A lister whose proof is not approved, and a caretaker with only one of the two approved, are not eligible | VER-002 | computer-run interface tests, no device or emulator | one made-up lister per case | exact eligibility and date per case | automated test | tester (building team) |
| AC7 | Searching the staff action log, the ID viewer log, the server logs and the stand-in records of AC1 to AC6 finds no document content and no ID number in clear. The tester's walk-through for komy exists, follows the Documentation item and holds no image of a document | VER-025 | building session | the AC1 to AC6 runs; the walk-through | zero document contents or ID numbers in clear; walk-through present as described | automated search and inspection | data-owner |

## Proposed questions (non-blocking, for the lead to record)
| Id | Question | Recommendation | Class | Needed by |
| --- | --- | --- | --- | --- |
| PQ-168 (product-owner) | Reading R-B: for "2 working days" (NFR-008), is a working day Monday to Friday in Kenya time, with Kenyan public holidays from a list you name before real registrations? | Yes. The list stays empty on the local and test copies | non-blocking | handoff approval (reading); the holiday list before SLICE-007 |
| PQ-169 (product-owner) | Which ID documents may a Kenyan lister upload (for example national ID card, passport, alien ID card)? | Name them before real registrations; the local copy uses one made-up kind | non-blocking | before SLICE-007 |
