# Execution handoff packet

> Author: delivery slicer. This packet covers the Now slice only: SLICE-015.
> The lister and approver flows built in SLICE-013 and SLICE-014 run on a
> hosted test copy in Google Cloud africa-south1 (Johannesburg), and komy
> checks them by hand on one real Android phone, an Honor X9c (Q-197). It is
> part 3 of the three parts SLICE-002 was split into (Q-165).
>
> Status: ready to freeze. No blocking question is open. komy has answered
> Q-196 (her Google Cloud project `inspiring-lens-519517-r6` and the
> `building-team` service account, key saved), Q-199 (accept the key risk,
> delete the key within 30 days), Q-200 (she does the permission steps),
> Q-201 (keep the test copy running), Q-202 (readings R-F and R-G agreed),
> Q-203 (accept the cost risk) and Q-206 (go on without a deny rule). The
> remaining exposure of Q-206 is RISK-127, which komy accepted as
> risk-owner.
>
> People, homes, IDs and payments stay made up. The only real things are the
> phone, the plain wall or floor it films and the place it records while
> filming (Q-198). Those videos and places are deleted when the slice ends.
>
> The packet is a contract. It fixes outcomes, constraints, interfaces and
> accepted decisions. It never prescribes source files, classes, algorithms
> or estimates; the execution planner owns file scope and estimates. Each
> task has 1 to 7 acceptance criteria. Tasks are numbered after TASK-013, the
> last task of SLICE-014. TASK-006 stays parked with SLICE-001.
>
> Size: five trace-linked tasks with 32 criteria. TASK-014 and TASK-015 are
> the building team's. TASK-016 and TASK-017 are komy's checks by hand on the
> phone, from written steps. TASK-018 closes the slice: deletion and the end
> of the building team's access.
>
> Sensitive profile (MANIFEST.md "Profile"): this packet can be written,
> frozen and reviewed. Whether the building team may be authorized to use it
> depends on the project's sensitive-work setting, which the lead checks.

## Packet
Initiative: I-003
Requirements-baseline: v017 sha256:cf8935b3bf6b96300a27f0318e071dcc9250df93bef36fcac5de1ed8d30164c1
Design-baseline: v011 sha256:47ea5c1f26a05cd702e294f3c3645c1d436dafa7d29ed801d6124fe05b18ffbc
Delivery-baseline: v010 sha256:09d5475604c98ec5c8c40383b981953a8600c927541e12c7a317b94a9c266878
Slice: SLICE-015
Repository: /home/user/kenya-rentals
Target-branch: main
Base-sha: cdf6afd259cfb909b34b2b52c471e6f5f662de5d
Clean-tree-policy: Execution starts from a clean working tree in the clone at Repository, checked out on main at Base-sha. Local main, HEAD and origin refs/heads/main must all be equal (see "Repository and base"). By komy's answer Q-125 (receipt user-turn:2026-12-24/It's new, so push to its default branch, with no pull request.), work lands directly on main with no pull request, after the building team's own review and test. The leftover remote branches `t-032-staff-site` and `t-035-landlord-check` are not used and not built on. If main has moved when the packet enters readiness review or is exported, the slicer assesses the changed paths, and no SHA is substituted silently.
Prohibited-paths: In the planning repository (claude30): `.discovery/`, `scripts/pex/`, `.claude/`, `CLAUDE.md`, `AGENTS.md`, `HOW-TO-USE.md`, `BUILD-STEPS.md`. Execution writes no planning artifact, manifest or baseline, and no evidence of this slice goes into claude30, which is public (Q-143). In the Kenya repository, every file of the check-in trial at Base-sha must stay byte-for-byte unchanged: `app/`, `build.gradle.kts`, `settings.gradle.kts`, `gradle.properties`, `gradle/`, `gradlew`, `gradlew.bat`, `release/`, `report/`, `docs/field-instructions.md` and `docs/note-for-komy.md`. The released trial builds 0.1.0, 0.1.1 and 0.2.0, with the text beside each, stay unchanged, so TASK-006 still uses 0.2.0 exactly as reviewed. The product test builds of this slice are never placed in `release/`. `README.md` and `.gitignore` may be extended, but no trial content may be removed from them. The SLICE-013 and SLICE-014 product code may be extended. Its applied database migrations are not edited, so changes are additive.
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8
Build-test-constraints: (1) Environments: the design's "local" environment stays as it is for computer-run tests, and this slice adds the design's "test copy" (04-system-design "Deployment"): Cloud Run, Cloud SQL for PostgreSQL, a file store bucket and a vault bucket, the key service and the secret service, all in africa-south1, in komy's Google Cloud project `inspiring-lens-519517-r6` (Q-196, answered). No live copy is made. (2) Cloud access: only the service account `building-team@inspiring-lens-519517-r6.iam.gserviceaccount.com` that komy made (Q-196), with the Editor role on project `inspiring-lens-519517-r6` only. One-variable key handover: an environment variable holds one line, so the key is not stored as a JSON file. Only the key's private key is saved, as the cloud environment variable `GCP_PRIVATE_KEY`, with literal `\n` marks for its line breaks. The project ID and the client email are not secret and are written here. A new building session rebuilds the credential inside the session from `GCP_PRIVATE_KEY`, the project ID and the client email. If Google's tool needs the credential as a file, it is a private temporary file outside the repository, readable only by the session's user and deleted right after sign-in. The key's value never appears in the repository, any evidence, any log or command output, or chat, and is sent nowhere except to Google's own sign-in. No other cloud account, provider sandbox or paid outside service is used. (3) Bought parts on the test copy stay on their stand-ins: payment, text messages, video and push (settled by this packet, as delivery v010 allows). So no real phone number receives a code, no real money moves and no video leaves komy's project. The test copy's text-message stand-in records messages, and a code is read through the guarded readout in TASK-015. (4) The session has no hardware virtualisation, so no Android emulator runs (Q-133). Automated criteria run on the computer or against the test copy from the building session. Every check that needs the phone is done by hand by komy on the Honor X9c from written steps (Q-197), with a plain-text record as the evidence (Q-134, Q-137 precedent). (5) The phone app stays React Native with Expo, in TypeScript, Android only (ADR-004, CON-008, DEC-014), with no measuring code. The server stays one TypeScript modular monolith on PostgreSQL (ADR-001). Packages and the Android SDK come from their public registries and dl.google.com. Google Cloud's own command-line tool and client libraries are allowed. (6) Made-up data only (Q-115, DEC-016, RISK-123). Names and phone numbers are made up, in a range that cannot reach a real phone. ID and ownership-proof images and PDFs are generated and show no real person, document, face or address. Addresses are made up within real Kenyan county names. Only the phone's videos and filming places are real, and they follow Q-198. (7) Cost: the test copy stays within komy's building-phase limit of USD 100 a month (Q-121). komy's budget alert only warns and does not stop spending (see RISK-117 below). (8) Test states are reached only through the product's own flows, never by hand-setting database rows.
Handoff-consumption: git-reference

## Repository and base
Read on 2027-01-01 with read-only commands.

| Ref | Commit | Relation to Base-sha |
| --- | --- | --- |
| Clone HEAD (`git rev-parse HEAD`; `git status --branch`: main tracking origin/main, working tree clean) | cdf6afd259cfb909b34b2b52c471e6f5f662de5d | Equal |
| Remote main (`git ls-remote origin`, refs/heads/main) | cdf6afd259cfb909b34b2b52c471e6f5f662de5d | Equal: no drift on the target branch |
| Remote HEAD (same call) | cdf6afd259cfb909b34b2b52c471e6f5f662de5d | Equal |
| Remote refs/heads/t-032-staff-site (same call) | 838194cde74123b6a35a72bee61878cad5048fe1 | Not on main, not used |
| Remote refs/heads/t-035-landlord-check (same call) | 24e4873d3148a9461f3534d2d863aa3bbbdda396 | Not on main, not used |
| History (`git log` in the clone) | cdf6afd TASK-013 (T-036); 6e83319 TASK-012 (T-035); 68a4b5e TASK-011 (T-034); 7c25a13 TASK-010 (T-033); 691d7e8 TASK-009 (T-032); 4a59bf6; 103a56d; 0365907 build 0.2.0; earlier trial commits | The four SLICE-014 commits are the ones delivery v010 names |

Changed paths from 691d7e8 to cdf6afd outside `product/` (`git diff
--name-only`): only `README.md`. So every prohibited trial path is still as
it was. The top-level entries at Base-sha are `.gitignore`, `README.md`,
`app`, `build.gradle.kts`, `docs`, `gradle`, `gradle.properties`, `gradlew`,
`gradlew.bat`, `product`, `release`, `report` and `settings.gradle.kts`,
listed only so the prohibited paths can be checked. File scope stays with the
execution planner.

MANIFEST.md "Repository" reads Base-sha cdf6afd, equal to this packet's
Base-sha.

## Blocking questions
none

## Answered questions

### Answered: Q-196 - komy's Google Cloud account
- Q-196 (answered, sponsor and data-owner, "saved it", receipt
  user-turn:2027-01-01/saved it (project inspiring-lens-519517-r6)): komy's
  Google Cloud project is `inspiring-lens-519517-r6`, with billing and a USD
  100 budget alert. The service account is
  `building-team@inspiring-lens-519517-r6.iam.gserviceaccount.com`, with the
  Editor role on that project only. Its private key is saved as the cloud
  environment variable `GCP_PRIVATE_KEY`, as Build-test-constraints (2)
  describes. Access ends by deleting the key as Q-199 says. The key was made
  on or before 2027-01-01 (the answer's date), so it is deleted by
  2027-01-31 at the latest, unless komy's console shows an earlier making
  date, which then counts.

### Answered: Q-199 - The building team's access does not expire by itself
komy's answer (risk-owner), "Accept, delete within 30 days (Recommended)",
receipt user-turn:2027-01-01/Accept, delete within 30 days (Recommended):
option (a). She accepts the risk. The key is deleted when the slice ends, or
30 days after it is made, whichever comes first.

What she accepted, against the approved texts:
- Delivery v010 (unchanged from v006), SLICE-015 Includes, says "with the building team's access
  time-limited and logged". Design v011, "Trust boundaries", Cloud console
  row, says console access is by "Google accounts with second factor"; its
  "expires by itself" wording is for live access.
- The key does not expire by itself. A personal account has no organisation,
  and the setting that makes keys expire needs one. The 30-day latest date is
  kept by komy deleting the key (TASK-018 AC5).
- The key has no second factor. Anyone who gets its text can act as the
  building team on the project, including starting paid services, until it is
  deleted. The budget alert warns and does not stop spending.
- Editor can run code as the server's own identity, so the vault deny rule
  does not separate the building team's identity from the test copy's vault
  by that route. The vault holds made-up IDs and the real filming places of
  plain-wall videos only.
- "Logged" holds: the project's admin activity log records every change the
  key makes.

How it is recorded: as RISK-125, defined in delivery v009's "Slice risks"
and accepted by komy as risk-owner (see "Approvals and residual-risk
acceptance"). Delivery v009 was made for this, so that the risk could be
recorded as a numbered node. The charter forbids reopening an approved requirement, decision or design
silently. This difference is stated openly and accepted by its owner, and
the slice still gives access that is limited in time (by deletion) and
logged, so it is not a silent reopen. Note for the designer, not acted on
here: the Cloud console row could say in a later design version how
test-copy access is ended, as delivery v006 did for design-008 F-041.

### Answered: Q-200 - Who makes the vault's permission settings
komy's answer (sponsor and data-owner), "Yes, I'll do them (Recommended)",
receipt user-turn:2027-01-01/Yes, I'll do them (Recommended): option (a).
Google describes the Editor role as unable to manage roles and permissions,
so komy does these steps herself from written steps the building team writes
(TASK-014): grant the server's dedicated identity use of the vault key
(encrypt and decrypt), and switch on data-access audit logs for Cloud Storage
and Cloud KMS. The building team checks the result afterwards (TASK-014 AC3
to AC5). Her key grant is a permission change, so it also tests the alert
(TASK-014 AC4). The building team's identity gets no wider role (stop S10).

The deny rule was the third step. It is dropped for the test copy by Q-206
(below).

### Answered: Q-206 - No deny rule on the test copy
T-037 stopped at S9: a deny policy needs a Google organisation, and the role
that may set one cannot be granted on a project without one. komy's project
has none. komy's answer (risk-owner), "Go on without it (Recommended)",
receipt user-turn:2027-01-01/Block rule: Go on without it (Recommended):
- There is no deny rule on the test copy.
- The vault is guarded by encryption: the server encrypts each vault object
  with the vault key (TASK-014 AC2), and only the server's dedicated
  identity is granted use of that key. Google's Editor and Owner basic roles
  do not include Cloud KMS encrypt or decrypt. So the building-team identity
  and the default compute service account, which both hold Editor, can read
  a vault object's stored bytes but cannot decrypt them.
- Owner can grant itself key use: an Owner may change the key's permissions
  (Editor may not), so komy's own account, or anyone who takes it over, could
  give itself decrypt and then read vault objects. This shows in the admin
  activity log and raises the permission-change alert, but is not prevented
  (RISK-121, RISK-127). Editor can also act as the server's identity
  (RISK-125).
- The server runs as its own dedicated identity, never the default compute
  service account.
- The test copy holds only made-up data and plain-wall filming (Q-115,
  Q-198).
- The deny rule is required before the live copy holds any data: VER-112
  (live copy before any data) and RQ-009 (e) keep it, so the live copy needs
  a Google organisation or another way that meets VER-112. This packet
  changes nothing there.
- The remaining exposure is RISK-127 (risk-owner), defined in the delivery
  map's "Slice risks".

## Accepted non-blocking uncertainties
Readings komy confirmed (Q-202, "Agree (Recommended)", receipt
user-turn:2027-01-01/Rules: Agree (Recommended)). None adds a business rule.
Neither the execution planner nor the builder changes them.

- Reading R-F, the test-copy parts of VER-111 and VER-112. Both are written
  for the live copy "before any data". On this test copy the packet checks:
  for VER-111, the region, Cloud SQL for PostgreSQL with point-in-time
  recovery, backups in the region, the vault's own key, protection against
  key deletion, the marker secret in the secret service, and the cost signal;
  for VER-112, the server-only decrypt (the deny rule is dropped for the test copy by Q-206 and stays required before the live copy), a logged read
  by komy's daily account and by the building team's identity appearing in
  the audit log, the alert on access or a permission change, and the log
  bucket's retention lock. Left for the live copy (SLICE-006 and SLICE-007):
  the exit procedure, the RQ-009 provider results, the break-glass account
  with a hardware second factor, and alerting the approver (who is made up on
  the test copy, so alerts go to komy only).
- Reading R-G, the evidence rule. komy's plain-text record holds no names,
  places, phone numbers, ID numbers or other numbers that identify anyone,
  and no screenshot of a document. Times, durations, counts, app versions
  and the phone's model and Android version are allowed, because the checks
  need them. The receiving building session checks each record and removes
  anything not allowed before use (Q-137).
- Q-201 (answered, sponsor, "Keep it running", receipt
  user-turn:2027-01-01/Keep it running): the test copy stays up after the
  slice, with its made-up data, for later slices. Its cost stays within USD
  100 a month (Q-121). Expected running cost, a low-confidence estimate from
  the design's price evidence (SRC-030, Tier 2 rates about USD 0.0000216 per
  vCPU-second after the free 200,000): about USD 40 to 60 a month at the
  smallest sizes. The largest parts are the always-on timer worker (about USD
  20 to 50, depending on its CPU share) and the smallest Cloud SQL instance
  with its storage and backups (about USD 15 to 25). The request service
  scaling to zero, the buckets, keys, secrets and logs add a few dollars.
  TASK-014 AC6 replaces this estimate with a forecast from the chosen sizes,
  and TASK-018 AC4 records the month's forecast for the state left running.
  Once the key is deleted only komy can act on the test copy, so her written
  steps include how to pause it herself if a budget alert arrives.
- Bought parts stay on stand-ins on the test copy (Build-test-constraints
  (3)). The real text-message, video and push providers are first used in a
  later slice. So RISK-113 (provider data locations) is not yet reduced here.
  It is linked because the hosting provider itself is now real.
- Q-117, Q-169, Q-027, Q-030, Q-055, Q-183 (open): they do not bind here.
  The test copy keeps SLICE-014's made-up ID kind, draft checklist and
  made-up amount. No tenant withdrawal is made on the phone.
- RQ-009 (provider checks): they gate the live copy, not a test copy
  (delivery v010). If Cloud SQL for PostgreSQL, in-region backups or a
  needed key feature is missing in africa-south1, stop S9 applies. The design's
  fallback (AWS Cape Town, ADR-008) would need a different account, so it is
  not started here.
- "Delegated to implementation" (04-system-design): komy, as architect,
  approved the design with that section in it. The test copy's sizes, scaling
  and host names are added as delegated choices in TASK-014 and TASK-015,
  within the limits stated there.

### Owner answers that hold for this slice
- Q-196 ("saved it"): project `inspiring-lens-519517-r6`, service account
  `building-team@inspiring-lens-519517-r6.iam.gserviceaccount.com`, private
  key in `GCP_PRIVATE_KEY`, as listed under "Answered: Q-196". It replaces Q-166's earlier "Before part 3".
- Q-199 ("Accept, delete within 30 days (Recommended)", receipt
  user-turn:2027-01-01/Accept, delete within 30 days (Recommended)): komy
  accepts, as risk-owner, a key that does not expire by itself. It is deleted
  when the slice ends or 30 days after it is made, whichever comes first.
- Q-200 ("Yes, I'll do them (Recommended)", receipt
  user-turn:2027-01-01/Yes, I'll do them (Recommended)): komy grants the
  server's dedicated identity use of the vault key and switches on
  data-access audit logs from written steps. The building team checks them
  afterwards. The deny rule step is dropped by Q-206.
- Q-206 ("Go on without it (Recommended)", receipt
  user-turn:2027-01-01/Block rule: Go on without it (Recommended)): no deny
  rule on the test copy; the vault is guarded by server-side encryption with
  a key only the server's identity may use; made-up data and plain-wall
  filming only; the deny rule is required before the live copy.
- Q-201 ("Keep it running", receipt user-turn:2027-01-01/Keep it running):
  the test copy stays up after the slice, within USD 100 a month (Q-121).
- Q-197 ("Another phone: an Honor X9c (model only, no number)", receipt
  user-turn:2027-01-01/honor x9c): the one real phone is an Honor X9c. It
  needs a camera and must allow installing an app from a file. The test build
  is removed afterwards. It replaces Q-167's "Decide later".
- Q-198 ("Plain wall, delete after (Recommended)", receipt
  user-turn:2027-01-01/Plain wall, delete after (Recommended)): the phone
  films only a plain wall or floor, with no people, documents, windows or
  street in view. The videos and their filming places are deleted when the
  slice ends.
- Q-121 ("Building-phase cost limit USD 100 a month now", receipt
  user-turn:2026-12-24/Approve all): the test copy stays within USD 100 a
  month.
- Q-134 and Q-137 (trial precedent): komy downloads each build from the
  private kenya-rentals repository with her own GitHub sign-in, with no new
  account. The screen checks' evidence is a plain-text record with no
  screenshots, and it leaves out names, places, addresses and phone numbers.
  The receiving session checks for them and removes any before use.
- Q-143 (trial precedent): the evidence stays in the private kenya-rentals
  repository, because claude30 is public.
- Q-133: no emulator. Computer-run tests, and real-phone checks by hand.
- Q-115, DEC-016: made-up people, homes, IDs and payments only.
- Q-125: push to main with no pull request.
- Q-139: on Android 12 and later, approximate location is the required
  companion of fine location, used only while the app is open.
- Q-014, Q-049: an occupied home is filmed only after the tenant's code and
  while the tenant is away. On the phone, every test home is marked empty, so
  no tenant code is sent.
- Q-023, Q-050: a tour lasts 3 to 8 minutes, or up to 12 for homes with more
  than 4 bedrooms.
- Q-146, Q-147, Q-149: no camera measuring. Sizes are typed in from a tape and
  labelled "measured by hand".
- Q-095: uploads resume after a lost signal.
- Q-178, Q-179: the typed ID number is not shown to the approver. The logged
  view-only viewer with pdf.js is reused.
- Q-186: a recording that waits more than 7 days must be filmed again.
- Q-188: one size per bedroom, and expo-video for tour points and playback.
- Q-024, Q-087: only the approver and backup open IDs. Data is hosted abroad
  with consent and notice, a screen SLICE-013 already shows.
- Q-164, Q-165: one Now slice. SLICE-002 was split into three, of which this
  is part 3.
- MANIFEST assumption A-003: this packet carries the real-phone parts of
  VER-005, VER-012, VER-024 and VER-108 (TASK-016, TASK-017).

## Approvals and residual-risk acceptance
- requirements/v017 sha256:cf8935b3bf6b96300a27f0318e071dcc9250df93bef36fcac5de1ed8d30164c1: approved by komy (product-owner) on 2026-12-28T17:44:00Z, wording "Approve requirements (Recommended)".
- design/v011 sha256:47ea5c1f26a05cd702e294f3c3645c1d436dafa7d29ed801d6124fe05b18ffbc: approved by komy as architect (2026-12-28T18:34:33Z), risk-owner (18:34:51Z) and data-owner (18:34:52Z), wording "Approve design (Recommended)".
- delivery/v010 sha256:09d5475604c98ec5c8c40383b981953a8600c927541e12c7a317b94a9c266878: approved by komy as product-owner and delivery-rep (2027-01-01T19:11:21Z), wording "Approve plan (Recommended)". It is delivery v009's content (delivery v006 plus RISK-125 and RISK-126) plus RISK-127 for SLICE-015 (no deny rule on the test copy, Q-206). SLICE-015 goes on without a deny rule on the test copy, the vault guarded by server-only key use.
- Decisions in force for this slice: DEC-007 (bought parts behind adapters), DEC-008 (hosting abroad with consent, safeguards and notice), DEC-014 (Android-first phone app plus web, no measuring code), DEC-015 (no camera measuring), DEC-016 (no real person, home or fee until its conditions hold).

Residual risks linked to this slice (MANIFEST.md "Risks"):
- RISK-013 (risk-owner): "Accept all 20", 2026-12-24. Here the phone records a real filming place. It is kept only in the vault and deleted at the end (TASK-018).
- RISK-113, RISK-118 and RISK-121 (risk-owner) and RISK-117 (sponsor): "Accept and approve", 2026-12-24.
- RISK-108 (risk-owner): "Accept both (Recommended)", 2026-12-28.
- RISK-123 (risk-owner): "Accept both (Recommended)", 2026-12-28.

Residual risks this slice adds, all accepted (MANIFEST.md "Risks"):
- RISK-125 (risk-owner), defined in the delivery map's "Slice risks", accepted through Q-199: komy, "Accept, delete within 30 days (Recommended)",
  receipt user-turn:2027-01-01/Accept, delete within 30 days (Recommended):
  the building team's key does not expire by itself and has no second factor,
  and its Editor role can run code as the server's identity, so the vault
  deny rule does not fully separate the building team from the test copy's
  vault (made-up IDs only). The key is deleted when the slice ends or 30 days
  after it is made, whichever comes first. Accepted by komy as risk-owner,
  "Accept (Recommended)", receipt user-turn:2027-01-01/Key risk: Accept
  (Recommended); state accepted in MANIFEST.md.
- RISK-126 (sponsor), defined in the delivery map's "Slice risks", accepted by komy as sponsor (Q-203, then as RISK-126), "Accept (Recommended)", receipt user-turn:2027-01-01/Cost risk: Accept (Recommended); state accepted in MANIFEST.md. The budget alert warns but does not stop spending. A leaked
  key or a wrong size could spend past USD 100 a month before anyone acts.
  After the slice the test copy keeps running (Q-201) and only komy can act
  on it. RISK-117, as accepted on 2026-12-24, covers an uncertain estimate,
  not spending started with a leaked credential, so komy decided it as
  sponsor on its own. Limits in the packet:
  the key's latest date (Q-199), S7, S8 and komy's pause steps.
- RISK-127 (risk-owner), defined in the delivery map's "Slice risks": with no
  deny rule on the test copy (Q-206), anyone with Owner, or anyone able to
  grant use of the vault key, could read vault objects. komy's Q-206 answer
  chose this way on. Accepted by komy as risk-owner, "Accept (Recommended)",
  receipt user-turn:2027-01-01/Vault risk: Accept (Recommended); state
  accepted in MANIFEST.md.

Execution never accepts a risk.

## Change control
Material requirement or design changes found during execution return to the owning gate through the pre-execution lead (`pex.sh reject` / `pex.sh invalidate`). Execution never absorbs them silently.

### Stop-and-return conditions
When any of these occurs, execution stops the affected task and reports to
the pre-execution lead with the evidence. It does not work around the
problem.

- S1: a step would store, log or send a real person's name, phone number, ID,
  photo or document, or a real address, or would need a real identity to sign
  in. The only real items allowed are those Q-198 allows.
- S2: something beyond the test copy in `inspiring-lens-519517-r6` is needed: another
  cloud project or account, a provider sandbox, a purchased domain or a paid
  outside service.
- S3: a change would touch a prohibited trial path, or would change the result
  of the trial's own tests or build.
- S4: the design does not cover something a criterion needs, and no delegated
  choice covers it either.
- S5: a criterion that is not a hand check cannot run without a device or
  emulator.
- S6: in any test, someone other than an approver or backup session reaches
  an ID, ownership proof or landlord letter, or vault content can be decrypted
  by an identity other than the server's by any route other than running as
  the server or an Owner granting itself key use (RISK-125, RISK-127). This is a stop even if the criterion would otherwise pass (NFR-003,
  ADR-005).
- S7: the key's text appears in any output, log, file in the repository,
  evidence or message. The building team stops, tells the lead, and komy
  deletes the key and makes a new one before work goes on. A replacement key
  keeps the first key's latest date: Q-199's 30 days run from the first key,
  so every key for this slice is deleted by 2027-01-31 at the latest.
- S8: cost. The month's forecast for the test copy goes over USD 80 (80% of
  the Q-121 limit, the design's alert level), or komy receives a budget alert.
  The building team scales the test copy down to its smallest state and
  reports. komy decides what happens next. After the key is deleted, komy
  pauses the test copy herself from her written steps and tells the lead.
- S9: a needed Google Cloud feature is missing in africa-south1 or on a
  project with no organisation: Cloud SQL for PostgreSQL, in-region backups,
  a regional key, data-access audit logs or a locked log bucket. This is a
  design matter (ADR-005, ADR-008, RISK-118). Resolved once: the deny rule
  needs an organisation; T-037 stopped here and komy decided "Go on without
  it" (Q-206).
- S10: the Editor role is refused an action that TASK-014 or TASK-015 needs
  and that is not one of komy's Q-200 steps. The building team writes the
  step for komy or reports. It does not ask for a wider role.
- S11: a phone check records something Q-198 forbids (a person, document,
  window or street in view), or the phone is lost while it holds the test
  build. komy tells the lead the same day. The affected videos are deleted
  at once.

### How the building team checks the stores
This settles readiness-010 F-043 and F-044 within ADR-005 and Q-200. No
check reads a filming place's value, an ID document or a phone-made video's
content, and no check goes around the vault alert.

- Vault: encrypted by the server, per object, with the vault key (TASK-014
  In-scope). With no deny rule (Q-206), the building team's Editor role can
  read a vault object's stored bytes but cannot decrypt them. The building
  team does not read vault objects, apart from the one deliberate, logged read
  and refused decrypt in TASK-014 AC3. Checks go through
  the store check: a test-copy-only server route behind staff sign-in with
  the second factor, logged with who and when, absent from the live-copy
  settings (TASK-015 AC3). The server, acting as its own identity as it
  normally does, answers only yes or no for a given media id, counts by kind,
  ids and times. It never returns a value. Because the server's identity is
  the one allowed user of the vault key, this raises no alert and releases no
  ID, so ADR-005
  ("approver or backup only" for ID documents) holds.
- File store: the Editor role can read file store objects, and there is no
  deny rule on the test copy (Q-206). That access is limited like this: the file store holds only
  made-up data and the plain-wall videos Q-198 allows; the building team does
  not download or open phone-made objects, and checks them only through the
  store check (for example whether a stored original carries a location tag)
  and through object metadata; data-access audit logs for Cloud Storage,
  which komy switches on (Q-200), record any content read, and TASK-018 AC1
  checks that none was made by the building-team identity on a phone-made
  object.
- Database: the building team does not connect to it directly. The database
  holds references and general areas only, never a filming place. Checks go
  through the store check.
- Backups: no backup is restored in this slice (TASK-014 Out-of-scope). The
  backup check is a recorded reasoning: filming places are only ever written
  to the vault, which has no backup; the database, of which Cloud SQL makes
  the backups, never holds one, as the store check on the running database,
  the product's computer-run tests and a reading of its write paths show. So
  the backups hold none.
- Soft delete and versions: the building team reads the file store and vault
  bucket settings (metadata) to show that soft delete and object versions are
  off, or waits until any soft-deleted copy can no longer be restored, as
  TASK-018 says.

### Task order
TASK-014 comes first. It sets up
the test copy and its vault permissions. TASK-015 needs the test copy: it puts
the SLICE-013 and SLICE-014 flows on it, makes the phone build and writes
komy's steps. TASK-016 and TASK-017 are komy's hand checks on the phone, in
that order, on the same test copy. TASK-018 comes last. It needs every
record from TASK-016 and TASK-017. The test copy keeps running (Q-201), and
the key is deleted at its end, and in any case by 30 days after the first key
was made (Q-199), even if earlier tasks are not finished.

Deletion comes before the key deadline (Q-198 and Q-199 together). TASK-018
AC1, the deletion of the real videos and filming places and its check, is
always done before the key is deleted. If the latest date is 3 days away or
less and TASK-016 or TASK-017 is not finished, the building team does
TASK-018 AC1 at once, reports the unfinished checks to the lead as not done,
and then the key is deleted on time. If the key has already gone, or cannot
be used, before AC1 is done, komy deletes the phone-made objects herself from
her written steps in her own console: the file store and video stand-in
objects, and the vault objects, listed by their opaque ids, which the
building team records as ids only in the private repository as each recording
is made. Deleting needs no read or decrypt, and Owner may delete objects. The lead is told the same day, and no new key is made for this.

What komy sees at the end: on her own phone, a made-up landlord signs up,
picks a made-up ID from the phone's files, is approved by her in the staff
website, films a plain wall with the live camera, types in sizes, pays on the
stand-in and publishes. An upload cut by turning data off carries on where it
stopped, and the tour plays back. Her own cloud account sees only
unreadable encrypted bytes in the test copy's vault. Then the videos, filming places and test build are deleted,
and the building team's key is gone.

## TASK-014 - The hosted test copy is set up in africa-south1, with the vault readable only by the server, its keys and secrets in the cloud services, and its cost within the limit
Owning-gate: 6
Links: SLICE-015, BR-014, NFR-003, CON-002, RISK-113, RISK-117, RISK-118, RISK-121, RISK-123, RISK-125, RISK-126, RISK-127, ADR-001, ADR-005, ADR-008
Verification: VER-111, VER-112
Problem: The flows of SLICE-013 and SLICE-014 run only on the local copy. There, the vault key, the staff second-factor sealing key and the marker secret sit beside the data they protect (T-031 review info 8, T-032 review info 8). The design needs them in the cloud key and secret services, and needs a vault that only the server's identity can read, with a deny rule, audit logs and alerts (ADR-005, VER-112). The deny rule cannot be made on komy's project (Q-206), so the test copy relies on server-side encryption with a key only the server may use. The region must have the managed services the design assumes (RISK-118). The test copy must stay within USD 100 a month (Q-121).
Actor: the building team, using the building-team service account; komy, doing her owner-only steps from written steps (Q-200)
Outcome: A test copy exists in project `inspiring-lens-519517-r6`, with every part in africa-south1: the request service and the timer worker on Cloud Run, Cloud SQL for PostgreSQL with point-in-time recovery and backups kept in the region, a file store bucket, and a vault bucket whose objects the server encrypts itself with the vault key before storing them. Every secret of the server is held in the secret service, encrypted by a key of the key service other than the vault key. Only the server's dedicated identity may use the vault key, so only it can turn vault objects back into readable content. There is no deny rule (Q-206). Any read of a vault object or use of the vault key by another identity shows in the data-access audit log and raises an alert to komy. The month's forecast is at most USD 80.
Business-value: gives the slice, and later slices, a hosted copy shaped like the live one (ADR-008), and checks early the vault controls that keep IDs from anyone but the approver and backup (NFR-003, RISK-121), with made-up data only
Risk-class: sensitive
Risk-class-rationale: it sets who can reach the vault and the keys, and it spends komy's money; a wrong permission or a large size would expose the vault or exceed the limit
Smallest-viable-slice: the region's services at their smallest useful size, the two buckets and their keys, the secrets, the server's identity and the vault permissions with audit and alert, the cost forecast, and komy's written owner steps
Why-not-smaller: without the vault permissions and audit, VER-112's test-copy part has nothing to check; without the secrets in the cloud services, the local copy's weakness (keys beside the data) carries into the hosted copy; without the forecast, Q-121 cannot be kept
Blast-radius: komy's project `inspiring-lens-519517-r6` only, its bill, and the made-up data in it; no other project, no live copy; nothing in the repository's trial paths
In-scope: the services listed in the Outcome, as 04-system-design "Deployment" describes, in africa-south1; backups pinned to africa-south1; the server's own dedicated workload identity, separate from the building-team identity and from the default compute service account, which holds Editor and runs nothing of the server; the vault's encryption fixed as server-side per object: the server encrypts each vault object with the vault key through the key service before it is stored and decrypts it after reading, and the vault bucket has no default key from the key service (it uses Google's ordinary storage encryption underneath), so Google's storage service identity needs no right on the vault key, and only the server's identity is granted its use; the file store uses Google's ordinary storage encryption and never the vault key; the key's protection against deletion as the key service offers it; the marker secret, the vault key use, the staff second-factor sealing key, session keys and upload-ticket signing held in the secret service or key service, never in the repository, the container image or an environment file; the database with no public address, used only by the server; vault content decryptable only by the server's identity, since no deny rule exists (Q-206); the file store not public, with the Editor role's read of it limited as "How the building team checks the stores" says; no deny rule (Q-206); the secret service using a key other than the vault key; the server's write on the vault bucket, if Google's allow policy does not already give it, added as an owner step the building team writes for komy under S10, with no wider role for the building team; data-access audit logs for Cloud Storage (the vault bucket and the file store) and for the vault key (switched on by komy, Q-200), switched on and checked before TASK-016 starts, and routed to a log bucket in africa-south1 with a retention lock long enough to keep them until TASK-018 ends; an alert to komy on any access to the vault or its key by an identity other than the server's, and on any permission change to either; written owner steps for komy in plain English, one action per line with what she should see, naming the real project `inspiring-lens-519517-r6` and the service account `building-team@inspiring-lens-519517-r6.iam.gserviceaccount.com` wherever she must pick them in the console; a cost forecast for the month from the sizes chosen and Google's published prices for africa-south1, recorded with its date
Out-of-scope: a live copy and its intake switch; the exit procedure and the RQ-009 provider results (reading R-F, SLICE-006); the break-glass account (reading R-F); any real provider account; a custom domain; a second zone for the database; backups and restore drills (VER-106, SLICE-006)
Fixed-decisions: ADR-008 and DEC-008 (Google Cloud africa-south1; AWS Cape Town only as a design fallback, not started here); ADR-005 (separate vault and key, server identity only, audit, alert; its deny rule dropped for the test copy by Q-206 and required before the live copy); ADR-001 (one program as two services from one image); Q-121 (USD 100 a month); Q-196 (the project, the building-team identity and its key, as set up by komy)
Delegated-choices: machine sizes, instance counts and whether the request service keeps an instance warm on the test copy, provided the forecast is at most USD 80 and exactly one timer worker runs while the test copy is up; the retention period of the locked log bucket, provided it is at least as long as the slice; how the alert reaches komy (for example email), provided her address is kept in the cloud set-up only and never in the repository or evidence; names of the buckets, keys, secrets and the server's identity; how the building team builds and stores the container image inside the project
Constraints: Build-test-constraints (2) and S7 on the key's text; data handling policy (no personal data in the cloud set-up except komy's own alert address, kept outside the repository); NFR-003 and S6; RISK-118 and S9; RISK-117 and S8; S10 (no wider role is asked for)
Permissions-and-dependencies: uses komy's Google Cloud project and the building-team service account from Q-196, the only outside account in this slice. No new Android permission. No paid outside service beyond Google Cloud itself.
Migration: the product's existing database migrations run once on the new Cloud SQL database, in order, unedited
Rollout: test copy only; nothing reaches a store or a live copy
Rollback: scale the test copy down or remove the resources this task made in `inspiring-lens-519517-r6`; the repository keeps only additive changes, which can be reverted
Observability: every set-up action appears in the project's admin activity log under the building-team identity; the vault's data-access log and the alert are checked in AC3 and AC4; the cost forecast is recorded
Documentation: a README section on the test copy (what runs where, how it is started and scaled down, and that it holds made-up data only), holding no key, secret or personal detail; komy's written owner steps, kept in the private repository
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Listing the project's resources shows the Cloud Run request service and timer worker, the Cloud SQL for PostgreSQL instance, both buckets, the keys and the secrets, each located in africa-south1. The database has point-in-time recovery on, and its backup location is africa-south1, not a multi-region. The product's migrations ran once, in order | VER-111 | test copy; building session with the building-team identity | the resources of this task | zero resources outside africa-south1; point-in-time recovery on; backup location africa-south1 | inspection of the resource settings, recorded | data-owner |
| AC2 | Every vault object is encrypted by the server with the vault key before it is stored, and the vault bucket has no default key from the key service. The file store never uses the vault key. The key is protected against deletion as far as the key service allows. The marker secret, the staff second-factor sealing key, the session keys and the upload-ticket signing key are read by the server from the secret service. A search of the repository, the container image, the service settings and the server logs finds none of them and no key text | VER-111 | test copy; building session | the running test copy; the built image | zero secrets outside the secret and key services; zero vault objects stored unencrypted by the server; no vault-key default on any bucket | inspection and automated search | data-owner |
| AC3 | Counting effective access, only the server's dedicated identity can use the vault key to decrypt (and encrypt). No other identity holds a grant on the key, and the Editor and Owner basic roles include no Cloud KMS encrypt or decrypt. The Cloud Run services run as the server's dedicated identity, not the default compute service account. With the building-team identity, a read of a made-up vault object returns only encrypted bytes, and a decrypt with the vault key is refused. Both appear in the data-access audit log with that identity and the time | VER-112 | test copy; building session | one made-up vault object written through the product's own upload flow | exactly one identity with effective key use; zero services running as the default compute service account; zero readable content from the read; decrypt refused; both logged | automated attempt plus inspection of the key's permissions, the services' identities and the log | data-owner |
| AC4 | Following her written steps, komy opens a made-up vault object in the cloud console with her own daily account and sees only unreadable encrypted bytes. Her read appears in the data-access audit log. The alert reaches komy within 15 minutes of the building team's read in AC3 and within 15 minutes of her own permission change in her Q-200 steps. komy's record says what she saw, with times only | VER-112 | test copy; komy's tablet browser by hand, from written steps | komy's owner steps; the AC3 attempt | zero readable content shown; each alert within 15 minutes | hand check by komy with a plain-text record (reading R-G), plus audit log inspection | data-owner |
| AC5 | The audit logs of the vault and its key, and the Cloud Storage data-access logs of the file store, go to a log bucket in africa-south1 that has a retention lock lasting until at least TASK-018 ends. Before TASK-016 starts, one read of a made-up file store object by the building-team identity appears in that bucket. Trying to shorten its retention or delete it before the period ends is refused | VER-112 | test copy; building session | the log bucket; one made-up file store object | lock present until at least TASK-018 ends; the test read logged; change refused | inspection and attempted change | data-owner |
| AC6 | The recorded forecast for a month of the test copy, at the sizes chosen and Google's published africa-south1 prices, is at most USD 80, with its sources and date. Following her steps, komy confirms in billing that the budget for `inspiring-lens-519517-r6` is USD 100 and sends alerts to her | VER-111 | test copy; komy's billing page by hand | the chosen sizes; Google's price pages | forecast at most USD 80; budget at USD 100 with alerts on | calculation recorded, plus hand check by komy with a plain-text record | data-owner |
| AC7 | The building-team identity holds the Editor role on `inspiring-lens-519517-r6` and no role on any other project the building session can see. Every set-up action appears in the admin activity log under that identity. A search of the repository, evidence and the session's saved output finds no trace of the key's text. The files of every prohibited trial path are byte-for-byte equal to Base-sha | VER-112 | test copy; building session; git comparison against Base-sha | the task's actions and commits | zero roles elsewhere; zero key text found; zero changed bytes in trial paths | inspection, automated search and git comparison | data-owner |

## TASK-015 - The SLICE-013 and SLICE-014 flows run on the test copy over HTTPS, the phone test build is made, and komy's written steps are ready
Owning-gate: 6
Links: SLICE-015, FR-001, FR-005, NFR-003, CON-008, RISK-108, RISK-121, RISK-123, RISK-125, RISK-126, RISK-127, ADR-001, ADR-004, ADR-005, ADR-009
Verification: VER-059, VER-108, VER-112
Problem: The product only ran on the local copy, over plain HTTP on 127.0.0.1 (T-030 review info 9, T-034). Its test-only entries for tenant withdrawal and the payment stand-in carry no sign-in (T-036 review info 6 and 23), so they cannot be exposed on a hosted copy as they are. The limit on code requests counts only by phone number (T-030 review notes). No product Android build has been made or checked for its final permission list (T-034, T-036). The staff website was tested only in a simulated browser (T-032 review info 13 and low 12, T-035 and T-036 not-checked lists). komy needs written steps to check the phone by hand.
Actor: the building team; the made-up approver and backup in the staff website; komy, who reads the written steps
Outcome: The app and the staff website reach the test copy over HTTPS only. The SLICE-013 and SLICE-014 flows pass against the test copy, run from the building session with made-up data. The test-only entries and a readout of stand-in codes sent to made-up numbers exist on the test copy only behind staff sign-in with a second factor, with each use logged. The code-request limit also counts by source address. A product test build for the phone exists, with only the allowed permissions, no app-data backup and no plain HTTP. The staff website works in current browsers. komy has plain-English steps for TASK-016 to TASK-018.
Business-value: moves the SLICE-013 and SLICE-014 outcome from the building session to a hosted copy shaped like the live service (OUTCOME-001), ready for a real phone, and closes the carried security items before anything is exposed on the internet (NFR-003, RISK-121)
Risk-class: sensitive
Risk-class-rationale: it exposes the server on the internet for the first time, and it adds a guarded way to read sign-in codes; a mistake would let someone sign in as a made-up account or reach a stand-in control
Smallest-viable-slice: HTTPS; the guarded test-only entries and code readout; the source-address limit; the flows run against the test copy; the checked build; the browser checks; the written steps
Why-not-smaller: without HTTPS, design "Integrations" (app interface over HTTPS) fails; without the guard, the stand-in controls are open on the internet; without the readout, komy cannot get a sign-in code for a made-up number; without the build and steps, TASK-016 and TASK-017 cannot run
Blast-radius: the product server and staff website on the test copy, the product app build, and the stand-ins on the test copy; made-up data only; the trial is untouched (S3)
In-scope: HTTPS for the app interface and the staff website, with plain HTTP refused or sent to HTTPS carrying no data; the staff website on its own host name, as "Deployment" says, using host names the cloud gives with no purchased domain; the live-copy settings having none of the test-only entries; on the test copy, the tenant-withdrawal entry, the payment stand-in control and a readout showing the latest stand-in message to a made-up number, and the store check described under "How the building team checks the stores", each reachable only by a staff session signed in with the second factor, each use logged with who and when, and the readout refusing any number outside the made-up range; the code-request limit counting by source address as well as by number, taking the address the platform's own front end reports and not one the caller can set; the end-to-end run of the SLICE-013 and SLICE-014 flows against the test copy from the building session, with made-up accounts, generated documents and generated videos; a product Android test build, signed, with its SHA-256 recorded, pointing at the test copy and installable from a file, outside `release/`; its merged Android manifest limited to camera, fine and approximate location and internet, with no microphone, storage, media, wake-lock or network-state permission, no app-data backup to the phone's cloud backup, and no plain-HTTP traffic; a second build from the slice's final commit for TASK-017; the staff website checked in current Chromium and Firefox engines against the test copy, including made-up PDFs that use the JBIG2 and colour-profile paths, and the refusal of a document request without Fetch Metadata; a note in komy's steps that staff need a current browser; komy's written steps for TASK-016 to TASK-018 and a blank plain-text record form that follows reading R-G, with the generated made-up ID image and ownership proof she will pick on the phone; how komy gets the staff sign-in details for the made-up approver, kept out of the repository and evidence
Out-of-scope: a live copy; real providers (Build-test-constraints (3)); a Google Play release (SLICE-006); an iPhone build (SLICE-011); public pages and search (SLICE-003); renter flows (SLICE-004)
Fixed-decisions: design "Integrations and public contracts" (app interface over HTTPS with JSON; one versioned interface, current and previous app version served); "Trust boundaries" (staff website behind sign-in with a second factor, short sessions, every action logged); ADR-004 and DEC-014 (React Native with Expo, Android only, no measuring code); ADR-005 (vault release only to an approver or backup session); ADR-009 and DEC-007 (bought parts behind adapters, on stand-ins here); Q-178, Q-179; Q-134 (build downloaded by komy from the private repository)
Delegated-choices: how HTTPS is provided, within the cloud's own host names; the readout's layout, provided it shows only the latest message to one made-up number and no other number; the source-address limit values, within ordinary practice; the signing of the test builds, provided any signing key is kept in the secret service or discarded, and never in the repository, and komy's steps say whether the second build installs over the first or after uninstalling it; how the browser checks are run, provided the engines are current releases; how the made-up approver's sign-in details reach komy, provided no password or code is written in the repository, logs or evidence; wording and layout of komy's steps
Constraints: data handling policy; NFR-003 and S6; S1 (the readout never shows or stores a real number); S3; Build-test-constraints (3) and (6); RISK-123 (no live-copy switch and no real data on a test copy); RISK-108 (direct install from a file, no store release)
Permissions-and-dependencies: no new Android permission; the build's final list is camera, fine and approximate location, and internet, as SLICE-014 set (the microphone stays blocked, T-033). Browser engines and their test driver come from public registries. No outside account beyond Q-196.
Migration: additive database change only, if any
Rollout: test copy only; the test build is installed from a file on the one phone (Q-197)
Rollback: redeploy the previous Cloud Run revision; revert the task's commits
Observability: each use of a test-only entry or the readout is logged with the staff account, the target and the time, never a code in clear; each refused plain-HTTP request and each limit refusal is logged with a request id
Documentation: README notes on HTTPS, the guarded test-only entries and the readout, and the build's SHA-256; komy's written steps and record form in the private repository
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | The app interface and the staff website answer on HTTPS, and the staff website uses a host name of its own. A plain-HTTP request to either returns no data. The database has no public address and neither bucket is public: a request with no Google identity gets nothing from any of them. The vault's refusal of the building-team identity is TASK-014 AC3. The file store is not denied to that identity (see "How the building team checks the stores") | VER-112 | test copy; building session | requests from the building session | zero data over plain HTTP; zero data to requests with no identity | automated requests plus inspection | tester (building team) |
| AC2 | Run against the test copy from the building session with made-up data, the SLICE-013 and SLICE-014 flows pass end to end: sign-up with a stand-in code, consent, ID and proof upload, the approver's decision, a listing with a generated tour and clip, sizes with tour points, facts and checklist, a go-between's listing with the landlord's ID check and approval, subscription on the payment stand-in, publishing with the badge, marking rented and relisting. Exactly one timer worker runs | VER-059 | test copy; building session; no device or emulator | made-up accounts and generated files, reached only through the product's flows | every flow step passes; exactly one timer worker | automated run against the test copy | tester (building team) |
| AC3 | On the test copy, the tenant-withdrawal entry, the payment stand-in control, the code readout and the store check each refuse a call with no session, with a lister's or landlord's session, and with a staff session that has not passed the second factor. With an approver's full session they work, and each use is logged. The readout refuses a number outside the made-up range. The store check returns only yes or no answers, counts, ids and times, never a filming place, document or video content. A server started with the live-copy settings has none of the four routes | VER-112 | test copy and a server started with live settings; building session | made-up staff and lister accounts | exact refusals; each use logged; zero content in store-check answers; zero routes with live settings | automated test | tester (building team) |
| AC4 | From one source address, code requests for different made-up numbers are refused once the source-address limit is reached, while the per-number limit still applies. A caller-set forwarding header does not change the counted address | VER-112 | test copy; building session | made-up numbers in the made-up range | exact refusal at the limit; zero effect from a caller-set header | automated test | tester (building team) |
| AC5 | The first test build's merged Android manifest lists only camera, fine and approximate location, and internet. App-data backup is off and plain-HTTP traffic is not allowed. The build points at the test copy, holds no measuring code or switch, and its SHA-256 is recorded. It is not in `release/`, and the trial paths are byte-for-byte equal to Base-sha | VER-108 | building session; git comparison against Base-sha | the built test file | zero other permissions; backup off; no plain HTTP; zero changed bytes in trial paths | inspection of the built manifest and files, plus git comparison | tester (building team) |
| AC6 | In current Chromium and Firefox engines against the test copy, the made-up approver signs in with the second factor, opens the queue and the landlord check list, and views a generated ID image and generated PDFs that use the JBIG2 and colour-profile paths. Each either shows correctly or shows a plain message that it cannot be shown, with no download offered. A document request without Fetch Metadata is refused. komy's steps say staff need a current browser | VER-112 | test copy; building session with browser engines | generated made-up PDFs and images | each file shown or plainly refused; zero downloads; request refused | automated browser test plus inspection | tester (building team) |
| AC7 | komy's written steps for TASK-016 to TASK-018 and the blank record form exist in the private repository. Each step says what to do and what she should see, in plain English. They include the Q-198 filming rule, the generated files to put on the phone, and how to delete everything at the end. komy reads them and says whether each step is clear before TASK-016 starts | VER-059 | private kenya-rentals repository | the steps and form | every step has an action and an expected result; komy confirms each is clear | inspection, and komy's confirmation | delivery-rep |

## TASK-016 - On the Honor X9c, a made-up landlord signs up, is approved, films a plain wall with the live camera only, types in sizes and publishes
Owning-gate: 6
Links: SLICE-015, FR-001, FR-005, FR-013, NFR-002, CON-008, RISK-013, RISK-108, RISK-123, ADR-004, ADR-005, DEC-014, DEC-015
Verification: VER-005, VER-012, VER-024, VER-059
Problem: The filming, sizing and sign-up rules were only tested on the computer with a faked camera, location and file picker (Q-133). A real phone may behave differently: its permission prompts, its file picker, its gallery, its clock and its language rendering (T-031 review info 6, T-033 review info 17 and low 19, T-033 and T-036 not-checked lists). A-003 carries the real-phone parts of VER-005, VER-012 and VER-024 here.
Actor: komy, on her Honor X9c, following the written steps, acting as a made-up landlord who lists their own home and as the made-up approver in the staff website; the building team, who checks the test copy's records
Outcome: komy installs the first test build from a file and signs up as a made-up landlord with a made-up number, reading the code through the guarded readout. She picks the generated ID and ownership proof from the phone's files, and then approves the registration in the staff website. She starts a listing for an empty made-up home and films a plain wall or floor (Q-198). Android asks only for the camera and location, and only at filming. The app offers no stored video, keeps nothing in the gallery, and refuses or accepts tours at the length limits. She types in each size, labelled "measured by hand", marks its tour moment, completes the steps, pays on the stand-in and publishes. The building team confirms each tour's filming date and that its filming place is only in the vault.
Business-value: shows, on a real Android phone, that listings can only be filmed in the app and that sizes are always typed in and labelled, which is the core honesty promise (OUTCOME-001, BR-001 through FR-005 and FR-013), before any real landlord uses it
Risk-class: sensitive
Risk-class-rationale: a real phone records a real place and films a real room; Q-198 and RISK-013 keep them to a plain wall and the vault
Smallest-viable-slice: one landlord's sign-up and approval, two listings (up to 4 bedrooms, and 5 bedrooms for the longer limit), the filming and size steps, and publishing
Why-not-smaller: VER-024 needs both length limits, which need two homes; VER-005 needs a real attempt to add a stored video and a real gallery; VER-012 needs the real size step; the picker check needs a real sign-up
Blast-radius: komy's phone (the test build's private storage, its permissions, the files she downloads), and made-up records on the test copy; the real filming place in the vault only
In-scope: installing the first build from a file, downloaded by komy from the private repository with her own GitHub sign-in (Q-134); sign-up with a made-up number and the readout code; consent screen; picking the generated files from the phone's files, and checking no new copy appears in the phone's Files or Gallery apps; the approver's decision in komy's browser; the permission prompts at the first filming; the tour and street clip steps with no stored-video choice; leaving a recording by pressing Home; the tour length limits; the phone's own clock set one day ahead while filming once, then set back; the size step, checklist, facts, subscription on the stand-in and publishing with the badge; Swahili on the phone; the record of phone model and Android version
Out-of-scope: an occupied home and tenant codes; a go-between's listing (checked in TASK-015 AC2 on the test copy); uploads cut part-way, playback and release fallbacks (TASK-017); deletion (TASK-018); any second phone
Fixed-decisions: Q-197 (Honor X9c); Q-198 (plain wall or floor only; no people, documents, windows or street; deletion at the end); Q-023 and Q-050 (3 to 8 minutes, up to 12 for more than 4 bedrooms); Q-146 to Q-149 and DEC-015 (typed-in sizes, "measured by hand", no camera measuring); Q-139 (approximate location as the companion of fine location); Q-134, Q-137 and reading R-G (evidence)
Delegated-choices: the made-up names, number and home details in the steps; the order of steps within this task; how the building team matches komy's record to the test copy's records, provided the record holds nothing reading R-G forbids
Constraints: Q-198 and S11; S1; RISK-013 (the filming place goes only to the vault); reading R-G; the phone keeps no project data outside the test build's private storage, apart from the generated files komy downloads, which TASK-018 deletes
Permissions-and-dependencies: on the phone, komy allows installing an app from a file for the one app she downloads it with, as Android asks, and turns it off again afterwards. The test build asks only for the camera and location (TASK-015 AC5). No new account.
Migration: none
Rollout: one phone, installed from a file
Rollback: uninstall the test build (TASK-018)
Observability: each hand step in komy's record is matched by the building team to the test copy's request ids and times
Documentation: komy's record, checked and kept in the private repository; a short summary by the tester in plain English
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | komy installs the first test build from the downloaded file, and its SHA-256 matches TASK-015 AC5. She signs up as a made-up landlord with the made-up number and the code from the readout, sees the consent screen, and picks the generated ID and ownership proof from the phone's files. Both upload. Afterwards the phone's Files and Gallery apps show no new copy of either file. She approves the registration as the made-up approver in the staff website, and the app then shows the landlord as approved. Her record gives the phone model and Android version, and no iPhone build is used | VER-059 | Honor X9c and komy's browser, against the test copy, by hand from written steps | the first build; the generated ID and proof files; the made-up approver | every step as the written steps say; zero new file copies | hand check by komy with a plain-text record, matched by the tester to the test copy's records | tester (building team) |
| AC2 | At her first filming, Android asks for the camera and for location, offering "only while using the app" or similar. No prompt asks for the microphone, storage, photos, contacts or anything else, then or at any earlier step. If she declines the camera once, no recording starts and the app says why, and allowing it lets filming go on | VER-005 | Honor X9c against the test copy, by hand | the first listing, marked empty, up to 4 bedrooms | exact prompts as listed; zero other prompts | hand check by komy with a plain-text record | tester (building team) |
| AC3 | In the tour and street clip steps there is no way to choose a stored video from the phone. A recording left by pressing Home stops and is not kept as the tour. After filming the plain wall, the phone's Gallery shows no new video. Through the store check, the building team finds that each tour and clip on the test copy has a filming date and a filming place present in the vault (yes or no only), and that no filming place is in the database, in the file store object's stored location tags or its metadata, or in the video stand-in's copy. Nobody reads the place's value | VER-005 | Honor X9c against the test copy, by hand; building session for the storage check | the first listing; a plain wall or floor only | zero stored-video choices; zero gallery videos; every recording dated; zero places outside the vault | hand check by komy with a plain-text record, plus the store check by the tester | tester (building team) |
| AC4 | For the home with up to 4 bedrooms, a tour she stops between 2 min 50 s and 2 min 59 s by the app's timer is refused, and one stopped between 3 min 0 s and 3 min 10 s is accepted. Letting a tour run, the recorder stops by itself at 8 min 0 s. For a second listing with 5 bedrooms, the recorder runs past 8 min and stops by itself at 12 min 0 s | VER-024 | Honor X9c against the test copy, by hand | two made-up empty homes, with 2 and 5 bedrooms | stops at the listed times by the app's timer, within 1 s; exact refuse and accept | hand check by komy with a plain-text record, plus the tester's check of the stored lengths | tester (building team) |
| AC5 | With the phone's automatic time turned off and its clock set one day ahead, komy films one street clip, then sets the clock back. The clip's stored filming date on the test copy is the server's date, not the phone's | VER-005 | Honor X9c against the test copy, by hand; building session | the first listing | stored date equals the server's date | hand check by komy, plus record inspection by the tester | tester (building team) |
| AC6 | The size step offers no camera or measuring action and takes only a typed number. komy types a floor area for every area of the 2-bedroom home and marks each one's moment in the tour. Every size she sees shows "measured by hand". The app has no measuring switch. She completes the checklist and facts, pays the subscription on the stand-in and publishes, and the listing shows the verified badge | VER-012 | Honor X9c against the test copy, by hand | the first listing; made-up sizes in the steps | zero camera or measuring actions; every size labelled; published with badge | hand check by komy with a plain-text record, plus record inspection by the tester | tester (building team) |
| AC7 | Switching the app to Swahili, each screen the steps list shows Swahili text, with no empty boxes, cut-off words or English left on it, and switching back shows English | VER-059 | Honor X9c against the test copy, by hand | the screens listed in the steps | zero empty boxes, cut-off words or English on the listed screens | hand check by komy with a plain-text record | tester (building team) |

## TASK-017 - On the Honor X9c, uploads cut by turning data off carry on, the tour plays back, and the release fallbacks work
Owning-gate: 6
Links: SLICE-015, FR-005, NFR-013, CON-008, RISK-108, ADR-001, ADR-004, ADR-009, DEC-014
Verification: VER-058, VER-108
Problem: Upload resume was tested only with a connection cut on the computer (T-033). Playback, scrubbing and playing from a stored point were tested only in a simulation, with the wake-lock and network-state permissions blocked (T-034 review info 4). The filming switch, the forced-update screen and the previous build against the current server were checked only on the computer. A-003 carries the real-phone parts of VER-108 here.
Actor: komy on the Honor X9c, following the written steps; the building team, who switches settings on the server and checks the records
Outcome: A tour upload and a street clip upload, each cut by turning on flight mode part-way, carry on from where they stopped once data is back, with no refilming and no duplicate. The tour plays in the lister's preview, scrubs to a moment and plays from a size's stored moment. Turning filming off on the server stops filming in the app without a new build, and turning it on brings it back. A build marked unsafe shows the forced-update screen. The first build still works against the slice's final server, and the second build works too.
Business-value: shows, on a real phone, that listers on a weak signal do not lose their tour (NFR-013) and that the team can stop filming or force an update without a store release (RISK-108)
Risk-class: standard
Risk-class-rationale: it uses only made-up listings and plain-wall videos already covered by Q-198; a failure delays the slice but exposes nothing new
Smallest-viable-slice: one cut tour upload and one cut clip upload, one playback check, the switch, the forced update, and the two builds against the final server
Why-not-smaller: VER-058 names both a tour and a clip; VER-108 names the switch, the previous build and the forced update
Blast-radius: the test build on komy's phone, the test copy's media records and its server settings; made-up data
In-scope: flight mode on at about half of the shown upload progress, off after about one minute; the app's shown progress before and after; the building team's check that the bytes before the cut were not sent again and that one tour and one clip exist; the lister's preview playback for at least one minute, scrubbing, and playing from a size's moment; playback through a signed link that stops working after its time; the filming switch off and on; the build marked unsafe and then safe again; the final server revision deployed, the first build checked against it, and the second build installed and checked
Out-of-scope: tour start time on Kenyan 4G (VER-060, VER-109, SLICE-003); public playback (SLICE-003); the real video provider; Google Play releases
Fixed-decisions: design "Uploads" and "Media upload" (resumable, one ticket per media id, recording kept in the app's private storage until the server confirms); design "Rollback" (server switch, forced update, current and previous app version served); Q-095; Q-188 (expo-video); DEC-014 (no measuring switch)
Delegated-choices: which listing and recordings from TASK-016 are used, or new plain-wall recordings under Q-198; how long each signed link lasts, within the design; how the building team marks a build unsafe
Constraints: Q-198 and S11 for any new recording; reading R-G; S1
Permissions-and-dependencies: none (no new Android permission; the second build has the same list as the first, TASK-015 AC5)
Migration: none
Rollout: one phone; the second build replaces the first as komy's steps say
Rollback: mark the first build safe again; redeploy the previous server revision
Observability: each upload's chunks, resumes and media id are logged on the test copy, as SLICE-014 built; each switch and unsafe-mark change is logged with who and when
Documentation: komy's record and the tester's plain-English summary, in the private repository
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | During a tour upload, komy turns on flight mode at about half of the shown progress, waits about one minute and turns it off. The upload carries on from about where it stopped, not from the start, and finishes with no refilming. The building team finds one tour for the listing, one upload ticket, and no byte before the cut sent again | VER-058 | Honor X9c against the test copy, by hand; building session | a plain-wall tour of 3 to 4 minutes | progress resumes within 10 percentage points of where it stopped; exactly one tour; zero bytes resent | hand check by komy with a plain-text record, plus the tester's log and record check | tester (building team) |
| AC2 | The same as AC1 for a street clip: it carries on after flight mode is turned off, with no refilming, and the building team finds one clip and no byte sent again | VER-058 | Honor X9c against the test copy, by hand; building session | a plain-wall street clip | as AC1 | hand check by komy with a plain-text record, plus the tester's check | tester (building team) |
| AC3 | In the lister's preview the tour plays for at least one minute without stopping or the app closing. Dragging to a moment plays from there. Tapping a size plays from its stored moment. The building team finds that the playback link stops working after its set time | VER-058 | Honor X9c against the test copy, by hand; building session | the published listing from TASK-016 | start within 2 s of the stored moment; zero stops or closes in one minute; link refused after its time | hand check by komy with a plain-text record, plus the tester's link check | tester (building team) |
| AC4 | The building team turns filming off on the server. With no new build, after komy closes and reopens the app, it shows that filming is unavailable and no recording starts. When filming is turned back on, filming works after reopening. Each change is logged with who and when | VER-108 | Honor X9c against the test copy, by hand; building session | the first build | exact effect each way; zero new builds; both changes logged | hand check by komy with a plain-text record, plus log inspection | tester (building team) |
| AC5 | The building team marks the first build unsafe. On reopening, the app shows the forced-update screen and goes no further. When the build is marked safe again, the app works as before | VER-108 | Honor X9c against the test copy, by hand; building session | the first build | screen shown; zero further screens while unsafe | hand check by komy with a plain-text record | tester (building team) |
| AC6 | The building team deploys the slice's final server revision. The first build then still signs in, shows the published listing and opens the filming step against it. komy installs the second build from a file, its SHA-256 matching the one recorded, and it does the same. Neither build has a measuring switch | VER-108 | Honor X9c against the test copy, by hand; building session | the first and second builds; the final server revision | every listed step works on both builds; SHA-256 matches; zero measuring switches | hand check by komy with a plain-text record, plus deployment record | tester (building team) |

## TASK-018 - The slice closes: the real videos and filming places are deleted, the test build leaves the phone, the test copy is left as komy chose, and the building team's key is deleted
Owning-gate: 6
Links: SLICE-015, BR-014, NFR-003, RISK-013, RISK-117, RISK-121, RISK-123, RISK-125, RISK-126, RISK-127, ADR-005
Verification: VER-005, VER-112
Problem: The phone filmed a real room and recorded a real place. Q-198 requires the videos and places deleted when the slice ends. The test build and the generated files must leave the phone (Q-197). The building team's key does not expire by itself, so komy deletes it when the slice ends or 30 days after it is made, whichever comes first (Q-196, Q-199). The test copy keeps running after the slice for later slices (Q-201), within USD 100 a month (Q-121). After the key is deleted only komy can act on it, so it must first be left at sizes whose month fits that limit, and komy must have steps to pause it herself.
Actor: the building team; komy, following her written steps
Outcome: Every video and clip filmed on the phone, and every filming place it recorded, is gone from the test copy, with nothing left that can be restored. Nothing else ever held them. The evidence records follow reading R-G. The test build, its data and the generated files are off the phone. The test copy is left running at sizes whose month's forecast is within USD 100, and komy has written steps to pause it herself. komy deletes the building team's key, and a call made with it is refused.
Business-value: keeps komy's promise on the real filming place (Q-198, RISK-013) and closes the building team's access (Q-199), so the slice leaves no real data and no open credential behind
Risk-class: sensitive
Risk-class-rationale: it deletes the only real data of the slice and ends a credential; a missed copy or a key left in place would breach Q-198 or leave access open
Smallest-viable-slice: the deletion from the test copy with its check, the clean-up on the phone, the test copy's end state, and the key's deletion with its check
Why-not-smaller: each part is a direct owner instruction (Q-196, Q-197, Q-198)
Blast-radius: the test copy's file store, vault and video stand-in copies; the phone; the building-team key; made-up listings made on the phone
In-scope: permanent deletion of every recording made on the phone, its file store object, the video stand-in's copy and its filming place in the vault, including any soft-deleted copy or older version, or waiting until such copies can no longer be restored before the slice is called closed; the listings made on the phone taken down; the store check showing no phone-made object or filming place left in the file store, the video stand-in or the vault, and none in the database; a search of the logs and evidence showing no filming place; the data-access log showing no read of a phone-made object's content by the building-team identity; the backups checked by reasoning, not by a restore (see "How the building team checks the stores"); the check of komy's records under reading R-G before they are kept; komy uninstalling the test build and deleting the build files and generated documents she downloaded; the test copy left running (Q-201) at its smallest useful sizes, with the month's forecast recorded and stated to komy in plain words; komy's written steps for pausing it herself if a budget alert arrives; komy's deletion of the building-team key and removal of the cloud environment variable, from written steps; a call made with the deleted key being refused
Out-of-scope: deleting the made-up data of the test copy (it stays for later slices, Q-201); deleting the project; any live-copy deletion schedule (SLICE-006)
Fixed-decisions: Q-198 (delete the videos and filming places when the slice ends); Q-197 (the test build is removed afterwards); Q-196 (access ended by deleting the key); Q-199 (key deleted at slice end or 30 days after it is made, whichever first) and Q-201 (test copy keeps running within USD 100 a month)
Delegated-choices: how the deletion is done, provided it is checked with the store check and object metadata only and covers every store this slice used; the order of the deletion steps, provided AC1 comes before the key's deletion and the key is deleted last (see "Task order" for the deadline)
Constraints: S7 (no key text anywhere, including in the deletion steps); reading R-G; RISK-013; the made-up data of other tasks is not deleted (Q-201)
Permissions-and-dependencies: none (komy uses her own cloud account for the key; no new permission)
Migration: none
Rollout: not applicable; this task removes things
Rollback: none for the deletions, which are final by intent
Observability: each deletion is logged on the test copy with the media id and time, never the place; the key's deletion shows in the admin activity log
Documentation: the tester's closing note in plain English for komy, in the private repository: what was deleted, what remains on the test copy, its expected cost a month while it keeps running, how to pause it, and that the key is gone
Open-questions: none

### Acceptance criteria
| AC | Criterion | Verification | Environment | Fixtures | Tolerance | Method | Evidence owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC1 | Every recording made on the phone is gone from the file store and the video stand-in, and every filming place it recorded is gone from the vault, with no soft-deleted copy or older version that can still be restored. The listings made on the phone are no longer published. The store check finds none of their ids in any store and no filming place in the database, and a search of the server logs finds no filming place. The data-access log shows no read of a phone-made object's content by the building-team identity. The backups are covered by the recorded reasoning in "How the building team checks the stores", with no restore. All of this is done before the key is deleted | VER-005 | test copy; building session; or komy's written steps if the key has gone (see "Task order") | the media ids recorded in TASK-016 and TASK-017 | zero recordings or places left, restorable or not | store check, bucket settings and object metadata, log search, and recorded reasoning | data-owner |
| AC2 | Every plain-text record from TASK-014, TASK-016 and TASK-017 is checked by the receiving session before it is kept in the private repository. The kept records hold nothing reading R-G forbids, and no screenshot | VER-005 | private kenya-rentals repository | komy's records | zero forbidden items kept | inspection by the receiving session | data-owner |
| AC3 | Following her steps, komy uninstalls the test build, deletes the build files and the generated ID and proof files she downloaded, and turns off installing from a file for the app she used. The phone's Files and Gallery apps then show none of them | VER-005 | Honor X9c, by hand | the files listed in the steps | zero test files or builds left | hand check by komy with a plain-text record | data-owner |
| AC4 | The test copy is still running with its made-up data (Q-201). The recorded forecast for a month in that state, from its sizes and Google's published africa-south1 prices, is at most USD 80 and is stated to komy in the closing note. komy's written steps say how to pause it herself | VER-112 | test copy; building session | komy's Q-201 answer; the sizes left running | still running; forecast at most USD 80; pause steps present | inspection and recorded calculation | data-owner |
| AC5 | Last, komy deletes the building-team key and removes `GCP_PRIVATE_KEY` from the cloud environment, following her steps. Her console shows no key left for that service account. A call made with the deleted key is refused. This happens after AC1, when the slice ends, or 30 days after the first key was made if that comes first (Q-199). A replacement key made under S7 has the same latest date | VER-112 | komy's cloud console by hand; a building session still holding the old sign-in | the deleted key | zero keys listed; call refused | hand check by komy with a plain-text record, plus one refused call | data-owner |

## Slice risks
RISK-125, RISK-126 and RISK-127 are defined in the delivery map, section "Slice risks"
(delivery v010). komy accepted them (RISK-125 and RISK-127 as risk-owner, RISK-126 as
sponsor), as MANIFEST.md "Risks" records.

## Questions register (ids assigned by the lead)
| Id | Question | State | Class | Needed by |
| --- | --- | --- | --- | --- |
| Q-196 (sponsor, data-owner) | komy's Google Cloud account for the test copy | answered: project `inspiring-lens-519517-r6`, service account `building-team@inspiring-lens-519517-r6.iam.gserviceaccount.com`, private key in `GCP_PRIVATE_KEY` | was blocking | done |
| Q-199 (risk-owner) | The building team's key does not expire by itself and has no second factor | answered: accept, key deleted at slice end or 30 days after it is made, whichever first; recorded as RISK-125 in delivery v009 and accepted | was blocking | done |
| Q-200 (sponsor, data-owner) | Who makes the vault's permission settings | answered: komy does the steps from written steps, the building team checks after; the deny rule step dropped by Q-206 | was blocking | done |
| Q-201 (sponsor) | What happens to the test copy after the slice | answered: keep it running, within USD 100 a month (expected about USD 40 to 60, confirmed by TASK-014 AC6 and TASK-018 AC4) | non-blocking | done |
| Q-202 (product-owner, data-owner) | Readings R-F (which parts of VER-111 and VER-112 are checked on this test copy) and R-G (what komy's record may hold) | answered: "Agree (Recommended)", both hold | non-blocking | done |
| Q-203 (sponsor) | A leaked key or a wrongly sized service could spend past USD 100 a month before anyone acts | answered: "Accept (Recommended)"; recorded as RISK-126 in delivery v009 and accepted | non-blocking | done |
| Q-206 (risk-owner) | Stop S9: no deny rule is possible on a project without an organisation | answered: "Go on without it (Recommended)"; remaining exposure RISK-127 | was blocking | done |

No blocking question is open. Q-196 is answered.
