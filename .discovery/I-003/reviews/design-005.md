# Review - design pass 005

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 005
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v006
Candidate-hash: sha256:ab07e895f168136c0dd7249d26422855a92ec7a25b36f2b95878acd657d0851f
Inputs: .discovery/I-003/baselines/design/v006 (MANIFEST.md, parent requirements v015 sha256:e72e646e...7535 and previous v005 sha256:a4313f2b...92c4 as recorded; 04-system-design.md header, "In plain words", "Decided direction", "Owner limits the restore case never moves", States row "Needs support", C25, P77, "Restore and replay" (request journal, restore-case test, proof, lost staff decisions, limits during an unproved case, late receipts) and "Rework of design-001 to design-004" read in full; 05-data-and-risk.md data concepts row and mapping row for the request journal, "Recovery from a lost period", RISK-124, VER-106 and VER-107 read in full; adr/ADR-002 checked by search only; other parts checked by search only, on the strength of the rework table, which lists only F-023 to F-025 as changed since v005); .discovery/I-003/baselines/requirements/v015/artifacts/02-requirements.md (FR-025 statement read in full; "Hold end states" rules relied on as checked in design-004); .discovery/I-003/decisions DEC-001, DEC-003, DEC-005, DEC-007 to DEC-011 relied on as cited in the candidate and as checked in design-002 to design-004 (DEC-002, DEC-004, DEC-006 superseded, not relied on); charter .discovery/_toolkit/roles/architecture-reviewer.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; project guidance CLAUDE.md; prior reviews reviews/design-001.md to design-004.md. The candidate hash is the one the lead supplied; this reviewer had no shell and did not recompute it.
Verdict: PASS
Residual-risks: none

Summary: the rework closes all three findings of design-004. F-023: the old part (c) is gone. An ended hold is never a restore case. A payout that is only waiting to be confirmed sent is resent and reconciled, never refunded. A disagreement raised in the lost window during an E5 or E13 money wait is rebuilt from a new request journal kept outside the database and handled under rule 9. The E5 and E1 cases are in P77 and VER-106. F-024: proof now counts per app installation, and lost staff decisions are re-entered from the journal. F-025: one rule now covers every case, and P77 states the proof status of each sub-case. No critical, high or medium finding remains. Four new low findings concern edges of the new journal mechanism and one retention mapping. None of them blocks approval, but each should be closed in the next rework or carried into the Gate 5 packet.

## Findings

### F-026 - [low] If the journal falls back, "proved" has nothing to count, so a fallback case can count as proved at once
- Where: 04-system-design.md "Restore and replay" ("If the journal for the window is incomplete or unreadable, the fallback is the wider test ... every hold running at the restore point"; "When a restore case is proved (F-024)" ... "every app installation the journal lists for that hold in the lost window has replayed"); "Owner limits the restore case never moves" ("if the case is proved (every installation the journal lists has replayed ...)"); 05 "Recovery from a lost period"; RISK-124; VER-106.
- Problem: the fallback widens the set of cases because the journal cannot be trusted for the window. But proof is still defined only through what the journal lists. A hold whose lost writes fell in the journal gap lists no installation and no staff decision, so as written it counts as proved as soon as it is opened. Its limits then fire on the restored facts. The example is E17 (a) at S after a lost second signature, which is the gap F-021 closed. The design does not say how a fallback case becomes proved.
- Why it matters: the fallback runs exactly when the journal is least reliable. That is the moment when a row could otherwise fire on facts the restore made wrong (CON-007).
- Requested change: say how a fallback case becomes proved. For example, it is never proved by the journal alone and stays in doubt until support decides or E20 at 48 hours. Make RISK-124 and VER-106 (the sequence-gap check) match.

### F-027 - [low] A restore case whose payout or refund was already carried out in the lost window can still reach E20
- Where: 04-system-design.md "Restore and replay" ("Money instructions and payments lost in the restore are found again by the provider reconciliation before reopening"; the restore case's own "E20 at 48 hours refunds the renter"); C25; RISK-124 ("a refund where a payout was due").
- Problem: a hold that was running at the restore point can reach its outcome in the lost window. One example is E1 after both parties signed, if the payout goes out then. The server may also have instructed the payout, and the provider carried it out. The reconciliation finds that payment before reopening. The journal write makes the hold a restore case, and if support does not decide in 48 hours, E20 tells the provider to refund a fee that has already left the held account. The design does not say what an executed money instruction means for the case. It could count as a recovered server fact that proves the row, or as evidence only. It also does not say what happens when an E20 refund cannot be carried out.
- Why it matters: the result is a money instruction that cannot be carried out, or the business owing the renter a refund with no held fee to pay it from. Both are outcomes the v015 rows do not give.
- Requested change: say how a payout or refund that the reconciliation finds already carried out in the lost window is treated for its restore case. Either it proves the row it belongs to, or E20 is not instructed against money that has already left. Add the case to P77 and VER-106. If neither choice fits within v015, name the case in RISK-124 for the risk-owner.

### F-028 - [low] A staff decision lost in the window on an ended hold's disagreement is not protected from E20
- Where: 04-system-design.md "Lost staff decisions (F-024)" ("Until it is re-entered, its case's facts are in doubt"); "Limits during an unproved restore case (F-025)" ("For a hold that is not a restore case, every limit, including another case's E20 ... fires at its limit as without a restore"); "Which holds are restore cases" (an ended hold "is never a restore case").
- Problem: say a rule 9 disagreement was raised during an E5 or E13 money wait before the restore point, and support decided it in the lost window. After the restore, the database shows that disagreement as still undecided. The hold had ended, so it is not a restore case, and its 48-hour limit fires E20 at the limit. That can happen before the decision is re-entered, even though the design says the facts are "in doubt" until then. The landlord money may also already have been sent on the lost decision (F-027). The same applies to a disagreement that the journal shows was both raised and decided in the window.
- Why it matters: an E20 refund can override a decision support had actually made. That is the F-024 concern again, on the one kind of ended hold that rule 9 leaves open.
- Requested change: say that a disagreement whose decision the journal lists in the lost window does not take E20 at its limit until the decision is re-entered. Its row would take effect at the later of the limit and the re-entry, as for an unproved case. Alternatively, name the gap in RISK-124. Add the case to VER-106.

### F-029 - [low] The request journal's 7-day keeping period is not mapped to an FR-025 or CON-005 kind
- Where: 05-data-and-risk.md mapping table ("each to a kind FR-025 or CON-005 names, so no data has an unset period"; row "Request journal": "7 days, then deleted by the log service's retention setting (personal: account and installation ids only)"); data classification row "Request journal".
- Problem: the journal holds personal data (account and installation ids). v015 FR-025 does not name it, and the row gives a period the designer chose instead of an FR-025 or CON-005 kind. That contradicts what the table says about itself. For refused applicants, the design raised PQ-117 for the data-owner instead of choosing a period itself. Seven days is short and limits exposure, so the risk is small, but it is still a keeping choice made inside the design.
- Why it matters: FR-025 belongs to the data-owner. A keeping period for a new kind of personal data that nobody approved weakens the claim that the design made no human decisions quietly.
- Requested change: map the journal to a kind v015 already names, if one fits, or put the 7 days to the data-owner as a proposed question. The pilot with real data could also wait for the answer, as it does for Q-117.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Re-routed by DEC-010 (risk-owner) and DEC-011 (product-owner), both decided Option A. The Rollout table "Conditions before anything real", the live-copy intake switch, VER-107 and RISK-123 enforce the conditions. Unchanged since design-004. |
| F-002 | 001 | fixed | One code secret per party per viewing, checked only by the server (ADR-006, P61, VER-110). Unchanged. |
| F-003 | 001 | fixed | "Reviews during Presence provisional" applies Q-109 and v015 rule 10. W never pauses. Unchanged. |
| F-004 | 001 | fixed | v015 rule 3 (i) and (ii) continuation (C24). The longest hold is 432.5 h and A = P minus 411.5 h. Unchanged. |
| F-005 | 001 | fixed | CON-004 (Q-110) extending provider, 72 h lead extension (P78). The total-limit case goes to komy under DEC-003. RISK-102 stays residual. Unchanged. |
| F-006 | 001 | fixed | Support limits count elapsed time every day (Q-111, ADR-007). Unchanged. |
| F-007 | 001 | fixed | The service's own health records take over at 3 minutes (P55, VER-101). Unchanged. |
| F-008 | 001 | fixed | Signed receipts are replayed, and C25 bounds Needs support at 48 h or E20. v006 narrows the restore-case scope to running holds with a journal write (F-023). The edges of that scope are raised as F-026 to F-028. |
| F-009 | 001 | fixed | A payout due during the wait goes on time to the previous verified number (FR-021, C26, P79, VER-103). Unchanged. |
| F-010 | 001 | fixed | SRC-038 (Q-106) is cited and RISK-116 states the widened exposure. The parked rule goes to the Gate 5 delivery map. Unchanged. |
| F-011 | 001 | fixed | FR-025 (a) to (h) are applied and every concept is mapped. Q-117 gates step 5. The new request journal row is raised separately as F-029. |
| F-012 | 001 | fixed | Vault permission model, deny rule, locked audit logs, alerts and a break-glass account (VER-112). RISK-121 remains. Unchanged. |
| F-013 | 001 | fixed | Step 5 handles real personal data with no real money, only after the DEC-010 and DEC-011 conditions, the lawyer's checks and Q-117. Unchanged. |
| F-014 | 001 | fixed | "Coverage of requirements v015" traces every BR, FR, NFR, CON and RISK node. RISK-124 has been updated for F-023 and F-024. |
| F-015 | 001 | fixed | Automatic and manual recovery steps are separated, a named operator who has passed VER-106 is required before real money, and RISK-122 covers the gap until then. Unchanged. |
| F-016 | 001 | fixed | Details are marked contractual (ADR-002, ADR-003, ADR-006) or as examples within a delegated limit. The journal's content and placement are stated as part of the restore contract. |
| F-017 | 002 | fixed | The restore case pause is still limited to the Review pause list, and the owner limits run on, moved only by outages. Their effect on unproved cases is now stated once (F-025). |
| F-018 | 002 | fixed | SRC-040 is in the bundle and is cited with DEC-010 points 2 and 3, DEC-011 point 2 and DEC-011's Option A cons. Unchanged. |
| F-019 | 002 | fixed | A separate check-in location record is replaced after 90 days without editing the log (ADR-002 (1)). The registration record is mapped, and the remaining gap is Q-117. Unchanged. |
| F-020 | 002 | fixed | Replay starts from the phone, with the restore number and a replay connection that needs no session. Sign-up and sign-in also return receipts (ADR-002 (9), P77, VER-106). Unchanged. |
| F-021 | 003 | fixed | The test is applied once at reopening, before the timer worker resumes, and no limit row that a lost action could change fires on an unproved case. A late receipt is evidence only (rule 4), or grounds for rule 9 during a money wait. Now narrowed by F-023 and F-024. The fallback edge is raised as F-026. |
| F-022 | 003 | fixed | Q-117's answer, and the amendment or reading it leads to, confirmed with the lawyer, is a step 5 precondition and part of VER-107. Unchanged. |
| F-023 | 004 | fixed | Part (c) is removed: an ended hold is never a restore case and is never reopened (rule 4). A payout or refund that is only waiting to be confirmed sent is resent under its idempotency key and reconciled, never refunded. A disagreement raised during an E5 or E13 money wait in the lost window is rebuilt from the request journal, dated at its journal time, and holds the money as rule 9 does, decided within 48 h or E20 (rule 11). No new money rule and no later payout moment, so nothing needed to go to komy under CON-007. P77 and VER-106 now include an E5 case and an E1 case, and RISK-124 says that ended holds are not exposed to E20. |
| F-024 | 004 | fixed | Proof counts per app installation that the journal lists for the hold in the lost window, so a second or reinstalled phone does not prove the case (P77, VER-106). Staff decisions the journal lists are re-decided by support from the records and the journal line, logged, and dated at the original time. Until then the case stays unproved. Edges are raised as F-026 (no journal to count) and F-028 (an ended hold's lost staff decision). |
| F-025 | 004 | fixed | One rule: on a hold that is not a restore case, or on a proved case, another case's E20 fires at its limit. On an unproved case it takes effect at the later of the limit and proof or decision, with recovered facts applied first (a re-entered rejection gives E11). P77 states the proof status of every sub-case, and 05 and C25 match. |

Residual risks the risk-owner should see at design approval (named, none accepted here): RISK-124 (restore case decided, or refunded by E20, before its lost actions are recovered; its stated remainder should take in F-026 to F-028 unless the rework closes them), RISK-119 (lone offline renter), RISK-116 (widened while Q-105 (b) is parked), RISK-102 (provider extension failure, no limit on hold length), RISK-121 (owner-level console access to IDs, detected but not prevented), RISK-122 (no named operator, which also covers the step 5 real-data pilot), RISK-123 (real data before the conditions hold), RISK-120 (single-zone database against 99.5%), RISK-109 (support unstaffed, which RISK-124 makes worse after a restore), RISK-107 (hosting abroad) and RISK-103 (payout redirection). RISK-117 (cost, no ceiling) is for the sponsor.
