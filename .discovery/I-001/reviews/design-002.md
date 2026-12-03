# Review - design pass 002

Gate: design
Pass: 002
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v002
Candidate-hash: sha256:853cf575446ba58b2844149c2fb885fd201bf3acb1aca517a704df4b9813375f
Inputs: .discovery/I-001/baselines/design/v002/ (MANIFEST.md and artifacts: 03-options.md, 04-system-design.md, 05-data-and-risk.md, adr/ADR-001..011, decisions/DEC-001..010, evidence/SRC-001..045 as bundled); approved requirements .discovery/I-001/baselines/requirements/v011/ (02-requirements.md); charter .discovery/_toolkit/roles/architecture-reviewer.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; guidance /home/user/claude30/CLAUDE.md and .discovery/pex.config; prior design review .discovery/I-001/reviews/design-001.md
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-017 - [medium] komy's answers Q-070 to Q-073 and the new repository facts have no evidence in the frozen candidate
- Where: 04-system-design.md header ("komy's answers ... recorded in MANIFEST.md"), "Existing logging and access rules (F-010)"; 05-data-and-risk.md header; ADR-003, ADR-009, ADR-011; evidence/ (SRC-001 to SRC-045, unchanged from v001); MANIFEST.md (v002)
- Problem: The design now rests on four new human answers. Q-070: production hides the reader pages until launch day, and the play step is not counted. Q-071: picture and video changes clear approval. Q-072: how fixed wordings are approved. Q-073: a host-choice condition. The header says these are "recorded in MANIFEST.md", but the frozen MANIFEST.md lists only file hashes. The bundle adds no evidence record for them, so it never names who answered, in which capacity, or with what receipt. The requirements gate recorded every owner answer as an SRC record (for example SRC-042, SRC-043). Q-070 matters most here: it brings back a go-public control that requirements rework F-036 said was not needed, and it reaches beyond what DEC-009 (Option B, wording only) decided. Design-001 F-004 asked for a new or superseding DEC for it. Separately, the F-010 section states repository facts from "the designer's own `git show` reads" with no evidence record: who writes the access log, that the party model is not guarded, and what the policy module's header says.
- Why it matters: The gate approvers and later reviewers cannot check, from the bundle, that a product decision and a data-handling decision were made by the right human capacity. The no-trace argument for signed-in readers (NFR-003, a must) depends on repository facts no one can trace.
- Requested change: Bring each of Q-070 to Q-073 into the candidate as evidence with the receipt and capacity, or as decided DECs. For Q-070's production hiding, say whether DEC-009 needs a superseding record. Add an evidence record for the repository facts the F-010 section relies on.

### F-018 - [medium] The post-restore re-application step cannot run "before the web process starts", and its scope is inconsistent
- Where: 04-system-design.md Rollback ("After a database restore"), Flow 7, Observability (alert email row); 05-data-and-risk.md Backup, restore and recovery; RISK-108; VER-107
- Problem: (1) The runbook step has komy re-apply withdrawals and deletions "from the tablet" "before the web process is started". komy's only way to withdraw or delete is the content back office, which runs in the web process. As written, the step cannot be done. If the web process starts first, the reader pages serve the restored, withdrawn items until komy finishes, and the 12-hour recovery time and komy's availability control how long that lasts. (2) Flow 7 sends the alert email only for withdrawals and picture deletions. The Observability table, RISK-108 and VER-107 also include approval clearings. The design does not say what "re-applying" a clearing means, since the edit itself is lost in the restore and the older approved version comes back public. (3) It does not say when the email is sent: in the request or by the worker, before or after the commit, and with what retry if sending fails. A lost email silently removes the only record the restore step depends on.
- Why it matters: FR-006 and RISK-006 rely on withdrawal holding. As designed, a restore can republish a harmful item, and the treatment that is supposed to prevent this cannot be carried out in the order stated.
- Requested change: Give a workable order. One example: the web process comes back with the reader pages and pictures held unavailable until komy has re-applied the actions, then they are released. Make the email triggers match across Flow 7, Observability, RISK-108 and VER-107. State what komy does for a lost clearing. State the email's send timing and what happens on failure.

### F-019 - [medium] The log age limit is load-bearing but is checked only at setup and on day 8
- Where: ADR-005; 04-system-design.md Deployment and Observability ("Journal oldest-entry age status file ... Setup check fails if over 6 days"); 05-data-and-risk.md Failure modes ("Journal retention stops working"), RISK-102; DEC-005 Option A and Option B downstream consequences
- Problem: ADR-005 now correctly treats time-limited retention as the main control, because error output can carry addresses. DEC-005 chose Option A on the premise that the promise "holds even if a deletion job fails". Now that the design treats retention as the main control, that premise no longer holds, and the case is the one DEC-005 Option B covered with "monitoring that rotation ran". The design writes an oldest-entry status file, but only the setup check and the one-time day-8 inspection read it. If the vacuum timer or journald settings stop working months later, nothing raises an alert. The status file's owner is "komy as operator", but no reading step is named. The design also does not say that the active journal file is rotated before the daily vacuum. Vacuuming by time removes only archived files, so a quiet active file could hold entries past the limit unless time-based rotation or an explicit rotate step guarantees it.
- Why it matters: CON-006 and BR-002 are musts ("always"). A silent failure of the main control breaks the 7-day promise with no detection (RISK-013, RISK-102).
- Requested change: Add an ongoing check of the oldest-entry age that reaches someone through an existing alert channel, with an owner. State how the active file is rotated so the vacuum can remove it, and have SPIKE-003 confirm this on a quiet copy. Tell the data-owner that Option A's "holds even if deletion fails" no longer applies, so the residual part of RISK-102 is accepted knowingly.

### F-020 - [low] "Only the first opening of the page counts" reads as de-duplication, which FR-010 forbids
- Where: 04-system-design.md Flow 4; ADR-003; 05-data-and-risk.md "Play step and VER-011"
- Problem: The intent is that the play step adds nothing. But "only the first opening of a page counts" can be read as counting a reader once. FR-010's oracle says every opening counts, reloads included, and de-duplication would need per-reader state, which BR-002 forbids.
- Why it matters: A builder could implement de-duplication. That would break FR-010 and VER-011 and could add state about readers.
- Requested change: Reword so that each page opening (reloads included) counts once and the play step adds nothing.

### F-021 - [low] On production before launch day, the "Learn" link and the menu tab lead to "not found"
- Where: 04-system-design.md Flow 8, Containers (existing web app row); ADR-009; BR-001 oracle
- Problem: Q-070 hides reader pages on production until launch day. The design does not say whether the front page's "Learn" link and the new tab in every signed-in role's menu are also hidden on production before then. If they are shown, existing signed-in parties and visitors get a "not found" page from the platform's own navigation.
- Why it matters: The design does not say what visible behaviour production has before launch, and the tab and link fall under CON-001's allowed exceptions.
- Requested change: State whether the link and tab follow the same production rule, and cover it in VER-103.

### F-022 - [low] Where the list entries' summary comes from is undefined
- Where: 04-system-design.md "Page weight of lists" (summary of at most 200 characters), "Approval and publication" (fingerprint inputs, supplier check fields); 05-data-and-risk.md Data concepts (Item)
- Problem: List entries show a summary, but Item has no summary field, and a summary is not among the fingerprint inputs or the supplier-check fields. If komy writes it separately, a reader-visible text could change without clearing approval, could name a supplier unchecked, and needs both languages. If it comes from the text, the cut rule (marks, links) is unstated. The same applies to how web tips and video entries appear in the list.
- Why it matters: FR-004 (edit clears approval) and FR-016 could be bypassed through the list page.
- Requested change: State where the summary comes from. If komy writes it, add it to the fingerprint, the supplier check and the both-languages rule.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Flow 6 and ADR-002 refuse tip web approval when either web text is empty or names a supplier. The fields checked per kind are listed in "Approval and publication", and Lineage and quality matches. |
| F-002 | 001 | fixed | ADR-005 names a concrete age-based mechanism: the journald driver, 5-day journal retention, daily files and a vacuum timer. It treats retention as the main control, VER-104 checks the age limit, and SPIKE-003 covers Caddy and gunicorn error output. The ongoing-detection and rotation gap is new finding F-019. |
| F-003 | 001 | fixed | The content fingerprint (ADR-011) covers pictures (bytes hash), captions, video fields and placement, and VER-108 tests it. |
| F-004 | 001 | fixed | The behaviour is now attributed to komy (Q-070), and ADR-009 says how production is identified (an existing environment setting set by the deploy settings, not komy) and what a wrong value does. The missing evidence and receipt for Q-070 is new finding F-017. |
| F-005 | 001 | fixed | ADR-009, RISK-104 and VER-103 state the per-phase rule. Seeds leave the setting unset before launch. komy sets it on production on launch day. After launch, a recorded date in code covers rebuilt copies and each running copy's operator sets it. The residual part is in RISK-104. |
| F-006 | 001 | fixed | Lists show 10 text-only entries per page with length caps and no pictures, and VER-105 checks this. The summary's source is new finding F-022. |
| F-007 | 001 | fixed | ADR-006 uses a per-view in-memory upload handler with a 15 MB cap, keeps CSRF protection and leaves shared settings unchanged. Pixel caps (50 MP JPEG, 12 MP PNG), an expected peak under 100 MB and a 1 GB container minimum are stated, and SPIKE-002 measures them. |
| F-008 | 001 | fixed | A restore-runbook step, VER-107 and the named risk RISK-108 (risk-owner) are added as requested. The step's order and scope are not workable as written: new finding F-018. |
| F-009 | 001 | fixed | The "Picture access" rule matches item visibility, including production before launch, and VER-106 tests it. |
| F-010 | 001 | fixed | The design states who writes the access and event logs, the rule that reader views make no policy role checks and no event calls, and how the supplier read fits `unscoped_reads` and the access-logging rules, with tests in VER-002 and SPIKE-004. These facts have no evidence record: new finding F-017. |
| F-011 | 001 | fixed | Approval carries the fingerprint shown and is refused on a mismatch. Web tips use a fingerprint of both texts instead of `updated_at`, and VER-108 covers this. |
| F-012 | 001 | fixed | A failed counter write logs a warning with the page key only, and zero-count days are marked on the counts page. |
| F-013 | 001 | fixed | komy approves the versioned list of wordings in chat, the approval is recorded, VER-109 compares the catalogue with it, and the path for the host period is stated. |
| F-014 | 001 | fixed | ADR-007 records why no-store is kept: changing it would touch shared middleware (CON-001), and no-store makes withdrawal take effect on phones and proxies. Repeat downloads are bounded. |
| F-015 | 001 | fixed | The play step is no longer counted (Q-070), so RISK-005 is unchanged, and VER-011's expectation is stated. The ambiguous wording is new finding F-020. |
| F-016 | 001 | fixed | The ADR path is corrected, the menu change is described as behaviour and the size estimate is removed. No source files are prescribed outside ADR-backed contracts. |
