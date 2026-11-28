# Review - design pass 001

Gate: design
Pass: 001
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v001
Candidate-hash: sha256:40818eb523d6b9428e7cc59ddb8cc3e3a329f4b0a5d8cdaeedf001980edbe9e1
Inputs: .discovery/I-001/baselines/design/v001/ (MANIFEST.md and artifacts: 03-options.md, 04-system-design.md, 05-data-and-risk.md, adr/ADR-001..010, decisions/DEC-001..010, evidence/SRC-025, SRC-045); approved requirements .discovery/I-001/baselines/requirements/v011/ (02-requirements.md); charter .discovery/_toolkit/roles/architecture-reviewer.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; guidance /home/user/claude30/CLAUDE.md and .discovery/pex.config; prior design reviews: none
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-001 - [high] Tip web approval has no automatic supplier check and no both-texts check
- Where: 04-system-design.md Runtime flows 6 (Tip approved for the web) and Flow 3; ADR-002; 05-data-and-risk.md Lineage and quality
- Problem: Flow 3 refuses approval of an item when a current supplier name is found in its texts. Flow 6, the tip web-approval flow, only shows komy the supplier names and asks for the four confirmations. It names no automatic refusal when a tip's English or Swahili text contains a registered supplier name. It also does not check that both texts are present. "Lineage and quality" lists the approval-time rules for items only. The design also does not say exactly which fields the supplier check reads for each kind of item (for example a video's title and description, or link text versus link address).
- Why it matters: FR-016's oracle says "An article, lesson or tip whose text names a registered group-buying supplier cannot be approved", and VER-012 tests tips explicitly. As designed, a tip could be web-approved while naming a group-buying supplier (BR-006, a must).
- Requested change: Make the automatic supplier refusal (and the both-languages rule where it applies) part of the tip web-approval flow, checked against the web text as shown. State which fields the check reads for each item kind (article, lesson, video entry, tip).

### F-002 - [high] The 7-day log promise rests on a retention mechanism that may not exist as written, and "addresses are never written" is overstated
- Where: ADR-005; 04-system-design.md Deployment and Observability; 05-data-and-risk.md Retention, VER-104, RISK-102
- Problem: (1) ADR-005 says container output is "kept 6 days or less by the deploy files' log settings". Docker's standard per-container log options (json-file or local driver) rotate by size and file count, not by age. A quiet, low-traffic log can therefore keep lines for weeks or months. A limit by age needs a different mechanism, for example the journald driver with a host journal retention setting, or a scheduled deletion job. The design does not say which one, and the job option contradicts ADR-005's claim that the promise "does not depend on a deletion job running". (2) ADR-005 treats "no access log" as meaning no addresses are written. SRC-025 says Caddy and gunicorn still write runtime and error logs, and Caddy (a Go server) can record the client's address in error lines, for example failed secure-connection handshakes. So addresses can reach container output without any access log. VER-104 only inspects log formats and settings files, so it cannot catch this.
- Why it matters: CON-006 and BR-002 are musts. If both points hold, the primary control is the time limit on retention, not the absence of writing, and the stated mechanism for that limit may not work on a default Docker host. RISK-013 would then be under-treated until the day-8 inspection finds it.
- Requested change: Name a concrete age-based retention mechanism for container output that works on the platform's container setup, and state what it needs from the host. Treat retention as the load-bearing control in ADR-005 and RISK-102. Extend VER-104 (or VER-002) to check that the age limit is configured, not just that log formats contain no address field. Make SPIKE-003's inventory explicitly cover Caddy and gunicorn error output.

### F-003 - [medium] "Edit clears approval" does not say that picture, video and placement changes count as edits
- Where: 04-system-design.md Flow 3 ("Any later edit clears the approval"), Flow 5; 05-data-and-risk.md Data concepts (Picture, Item)
- Problem: Pictures are separate rows that "belong to one item", and komy can delete them on their own. The design never says that adding, replacing or deleting a picture, or changing the YouTube video id, the video's language or the placement, clears the item's approval.
- Why it matters: If adding a picture to an approved item is not an edit, a photo of a recognisable person goes public with no consent confirmation for it (FR-005, FR-015, RISK-017). A swapped video id would publish a video komy never watched against the rules (FR-011, FR-016).
- Requested change: Define "edit" to cover every change that alters what readers see, including child records (pictures) and video fields, and say how this is verified (VER-003, VER-004).

### F-004 - [medium] Hiding reader pages on production until launch day is a product behaviour no decision covers
- Where: 04-system-design.md Flow 8 and Failure table (Launch-day setting); ADR-009; VER-103; RISK-104
- Problem: DEC-009 Option B (decided) covers only the link wording. ADR-009 adds a second, production-only rule: reader pages answer "not found" until the launch day is set and reached. The approved requirements (Rework of review 005, F-036) state that "the pages need no separate go-public control". The design does not record who chose this go-public control. It also does not say how a copy knows it is production, which per DEC-009's own comparison (Option C) would be a deploy or console step that komy does not do from the tablet.
- Why it matters: A human product decision appears to have been made inside the design (charter: honest tradeoffs). The production check is a new environment-dependent switch, so a wrong value hides the pages on production or exposes early entries.
- Requested change: Either take this behaviour to the product-owner as a decision (a new or superseding DEC), or remove it and show how BR-001's "before launch, no real article is visible" holds without it. If it stays, state how production is identified and who sets that.

### F-005 - [medium] The launch-day value on test copies is undefined, so FR-009's "every copy" cannot be met as designed
- Where: ADR-009 ("every test-copy setup runbook and the demo seed set it"); RISK-104; VER-103
- Problem: FR-009 requires every copy to switch wording on the real launch day. The launch date is not known in advance (DEC-009 reason, Q-068), so a seed or runbook cannot set the right value before launch. After launch, someone must enter the real date on each test copy. The design does not say what value the seed writes, who sets it on each test copy, or where test copies get the real date from.
- Why it matters: If the seed writes a date in the past, test copies show "Join group buying" before launch. If it leaves the setting unset, copies rebuilt after launch show "coming soon". Either way FR-009 and VER-013/VER-101 fail on some copy.
- Requested change: State the rule for each phase: what the seed does before launch, and how the real date reaches each test copy after launch, by whom, and from the tablet where possible. Fold that into RISK-104's treatment and VER-103.

### F-006 - [medium] List pages have no bound against the 100 KB page limit
- Where: 04-system-design.md Capacity (up to 500 items) and Flow 3 (page weight check at approval); VER-102
- Problem: The approval-time weight check (VER-102) covers an item's own page. The blog list and academy list grow with every published item, and the design says nothing about pagination, a cap on entries, or whether lists show pictures. NFR-001 applies to every page, and VER-006 measures both lists.
- Why it matters: Over time a list page can go over 100 KB and fail a must pass/fail measure, and no approval-time check would catch it.
- Requested change: Bound list-page weight by design (for example pagination or a fixed number of entries without pictures), and make that bound part of verification.

### F-007 - [medium] "The original upload is never written to disk" conflicts with normal upload handling, and memory sizing is missing
- Where: ADR-006; 04-system-design.md Flow 5 and TB-C; DEC-006 Option A risks
- Problem: Uploads are accepted up to 15 MB. Django by default writes any upload larger than about 2.5 MB to a temporary file on disk before the view runs. Keeping it in memory needs a deliberate upload-handling choice. Changing the shared setting would touch every view (CON-001); a per-view handler would avoid that. The design picks neither. The pixel cap value, and the peak memory per decode on the two existing gunicorn workers on the host's machine size, are not stated.
- Why it matters: DEC-006 (decided) required that the original is never stored, "even briefly on disk, beyond the request". As designed, originals with location data would sit in temporary files. Without a memory bound, a large photo can exhaust a worker (RISK-103, availability).
- Requested change: State how originals are kept off disk without changing shared behaviour, or bring the trade-off to the data-owner. Give the pixel cap and the expected peak memory per upload against the worker count, and confirm both in SPIKE-002.

### F-008 - [medium] A restore can bring withdrawn items back to the public
- Where: 05-data-and-risk.md Backup, restore and recovery; 04-system-design.md Rollback
- Problem: The design notes that approvals and counts made after the restore point are lost. It does not note that withdrawals, edits that cleared an approval, tip web-approval withdrawals and picture deletions made after the restore point are also lost. A restore to up to 1 hour earlier can therefore republish an item komy withdrew as wrong or harmful. RISK-105 covers only deleted pictures.
- Why it matters: FR-006 and RISK-006 rely on withdrawal taking effect. After a restore, a harmful item could be public again with no one noticing.
- Requested change: Add a restore-runbook step and check (VER-015) for komy to re-apply withdrawals and deletions made after the restore point, or treat this as a named risk with an owner.

### F-009 - [medium] Who may fetch a picture is not stated
- Where: ADR-007; 04-system-design.md TB-A; 05-data-and-risk.md Classification (Drafts are internal) and Threat analysis (enumeration)
- Problem: TB-A says only published items are queried and unpublished ids answer like missing ones. The picture-serving view is described only as "a reader view that sets no cookie". It is not stated that the view refuses pictures of draft, withdrawn or cleared items, or pictures not referenced by a published item. Nor does it say whether that rule applies on production before launch (F-004).
- Why it matters: A picture of a person whose consent was never confirmed, or was withdrawn with the item, would stay reachable by address (FR-004, FR-015, CON-004).
- Requested change: State the access rule for picture responses, consistent with item visibility, and include it in VER-003.

### F-010 - [medium] Existing EventLog/AccessLog behaviour on reader pages and on the supplier read is unstated
- Where: 04-system-design.md Containers (parties app, `unscoped_reads`), TB-F, Flow 1; ADR-003; DEC-003 Option A risks
- Problem: DEC-003 notes that EventLog and AccessLog hold actor ids and "would name signed-in visitors". The design forbids using them for counting, but does not say whether any existing middleware or shared code writes an AccessLog or EventLog entry when a signed-in party opens a reader page. If one does, there is a stored record linking a party to a page read, which NFR-003 sets at 0. Separately, reading all supplier parties' names is by nature a cross-party read. The design says the `unscoped_reads` build check "must keep passing" but not how. It also does not say whether the platform's policy requires an access-log entry when komy reads supplier names, which may be personal data.
- Why it matters: BR-002 and NFR-003 (0 records linking a signed-in party to a page read) could be broken by existing behaviour. Or the supplier read could force a change to a build check, which CON-001 forbids.
- Requested change: State, from the repository, whether reader views produce any EventLog or AccessLog entries for signed-in visitors and how that is ruled out without changing existing behaviour. State how the supplier-name read fits the `unscoped_reads` check and the existing access-logging rules.

### F-011 - [low] Approval should bind to the version komy reviewed; `updated_at` is a weak proxy for "the tip changed"
- Where: 04-system-design.md Flows 3 and 6, Failure table (approval race, tip changed); ADR-002
- Problem: The approval transaction locks the item, but nothing ties the approval to the text and pictures komy saw on the approval page. An edit made in between (for example in a second tab) could be approved unseen. Tip web approval compares the tip's `updated_at`. A bulk update can change the text without moving that time, which would miss a change. Any non-text save, such as SMS approval actions, moves it, which wrongly clears the web approval.
- Why it matters: Edit-clears-approval (FR-004) and the tip isolation (FR-008) rely on detecting change exactly.
- Requested change: Make approval carry the version or fingerprint that was shown, and refuse it if the item has changed since. For tips, consider comparing a fingerprint of both texts, or state the guarantee `updated_at` gives.

### F-012 - [low] Counting failures are silent
- Where: 04-system-design.md Failure table (Counting) and Observability; 05-data-and-risk.md Failure modes ("Counts flat")
- Problem: A failed counter write is dropped with no log line and no signal. Detection relies on komy noticing flat counts during a monthly reading.
- Why it matters: The 3-month outcome reading (VER-011) could lose weeks of data before anyone notices.
- Requested change: Log counter-write failures (with no reader data), or give another signal tied to FR-010, with an owner.

### F-013 - [low] How komy approves the fixed wordings held in code is unstated
- Where: ADR-008 (catalogue in code); 04-system-design.md Delegated to implementation ("reader-facing wordings are komy's at approval"); FR-012, FR-014; VER-016
- Problem: The video note, privacy note and Swahili link wordings live in a code catalogue (DEC-008, decided). The requirements say their final wording is komy's at approval. The design does not say when and how komy approves catalogue text, or how the host log period found by VER-016 gets into the privacy note, since that needs a code release.
- Why it matters: FR-012, FR-014 and FR-009's wordings may ship without komy's recorded approval, and the privacy note may lag VER-016's result.
- Requested change: Name the approval step and evidence for catalogue wordings, and the path from the VER-016 result to the live note.

### F-014 - [low] Pictures served with no-store, against DEC-007's stated follow-up
- Where: ADR-007 ("the existing no-store header applies"); DEC-007 Option A downstream consequences ("a picture-serving view and its cache rule")
- Problem: DEC-007 expected Gate 4 to give pictures their own cache rule. ADR-007 keeps no-store, so returning readers download every picture again. The trade-off (simplicity versus repeat data cost for readers on phone data) is not argued.
- Why it matters: It works against the data-cost aim behind NFR-001 and RISK-011, though it does not break the first-load measure.
- Requested change: Either define a cache rule for published pictures that is safe after withdrawal, or record why no-store is kept.

### F-015 - [low] Counting the play step as a second visit changes what the outcome number means
- Where: ADR-003 ("the play step counts as an opening"); 04-system-design.md Flow 4
- Problem: A reader who opens a video page and taps play adds 2 visits to the same item's count. The choice was delegated to Gate 4, but it widens RISK-005 (visits overstate readers), and the sponsor reads that number against the target.
- Why it matters: OUTCOME-001's reading changes without the sponsor being told.
- Requested change: Note the effect in RISK-005's context, or make it visible to the sponsor, and fix VER-011's expected counts for the play step.

### F-016 - [low] Execution boundary and editorial slips
- Where: 04-system-design.md header ("ADRs are in `drafts/adr/`"), Containers ("`_nav.html`"), Stack selection ("About 150 lines with tests")
- Problem: The frozen ADRs are in `artifacts/adr/`. Naming an existing template file prescribes a source file, and "about 150 lines" is an estimate. The charter keeps both out of the design unless an ADR makes them contractual.
- Why it matters: It reduces the building team's freedom and confuses readers of the bundle.
- Requested change: Correct the path. Describe the nav change as behaviour (a tab for every signed-in role) and drop the size estimate.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| none | - | - | First design pass; there are no earlier design findings |
