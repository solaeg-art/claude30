# Review - design pass 003

Gate: design
Pass: 003
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v003
Candidate-hash: sha256:0d95a6c3b953439bb873be0380f64ddd5790530945f4b8b408ab32ad391a817f
Inputs: .discovery/I-001/baselines/design/v003/ (MANIFEST.md and artifacts: 03-options.md, 04-system-design.md, 05-data-and-risk.md, adr/ADR-001..013, decisions/DEC-001..011, evidence as bundled, including SRC-046 and SRC-047); approved requirements .discovery/I-001/baselines/requirements/v011/ (01-stakeholders.md, 02-requirements.md); charter .discovery/_toolkit/roles/architecture-reviewer.md; review rules in .discovery/_toolkit/discovery-flow.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; guidance /home/user/claude30/CLAUDE.md; prior design reviews .discovery/I-001/reviews/design-001.md and design-002.md
Verdict: PASS
Residual-risks: none

## Findings

All three new findings are low. None blocks design approval. Each can be
handled in the next design revision, if there is one, or carried as a
non-blocking note to slicing and the execution packet.

### F-023 - [low] The post-restore notices rely on two behaviours of the existing alert function that the evidence does not show
- Where: 04-system-design.md Flow 7 and Observability (notice row); ADR-012; 05-data-and-risk.md RISK-108; VER-107; evidence SRC-047 claim 5
- Problem: Notices go through the existing alert function. SRC-047 says that function "creates the row (unless a duplicate falls inside the dedupe window)" and takes a `dedupe_key`. The design does not say which key a notice uses. If two withdrawals or deletions in a row share a key inside the window, the second notice may be skipped without anyone knowing. Separately, Flow 7 says that when the email fails, "the SMS still carries the record". SRC-047 shows the function calls `send_mail` synchronously before it queues the SMS. It does not show whether an email error stops the SMS from being queued.
- Why it matters: After a restore, the notices are komy's only list of withdrawals and deletions to re-apply. The back office lists only approvals made after the restore point. A skipped notice means a withdrawn item can come back public when komy releases the reader hold. That is the RISK-108 case, but through a cause that RISK-108 does not name.
- Requested change: State that every notice is unique per action, so it is never deduplicated, and that the SMS is queued even when the email fails. Extend VER-107 to check two notices sent close together and the SMS after an email failure.

### F-024 - [low] The policy-header rule behind "komy's supplier read needs no access-log entry" has no evidence
- Where: 04-system-design.md "Existing logging and access rules" (last paragraph); evidence SRC-047
- Problem: The design says "The policy module's header says komy, as controller, reads every record and only financing reads are access-logged". SRC-047 quotes `policy.py` lines 76-94 and shows only that successful reads create no access-log entry today. It does not quote the header or any rule it states. SRC-047 was also read from a working tree one commit after the base SHA. That commit is a runbooks change, so this is minor.
- Why it matters: Design-002 F-017 asked for evidence of "what the policy module's header says". Whether komy's reading of supplier names (possibly personal data, CON-004) must be access-logged is a rule, not just current behaviour. Right now the rule rests on the designer's reading alone.
- Requested change: Add the header text, or the rule it states, to the evidence. Or say that the conclusion rests only on current behaviour (SRC-047 claim 2).

### F-025 - [low] Where a web tip's list title comes from is not stated
- Where: 04-system-design.md "Page weight of lists" (title of at most 120 characters, and a date) and "List summaries (F-022)"
- Problem: F-022's rework now says where each kind of entry gets its summary. Every list entry also shows a title and a date. Written items and video entries have titles. The design never says where a web tip's title and date come from. They could come from an existing tip field, such as an internal name or code, or from the tip's text, or from the web-approval time.
- Why it matters: If a builder uses an existing tip field that is not one of the two texts, readers see text that the tip fingerprint, the supplier check and the both-languages rule do not cover. That is the same gap F-022 closed for summaries.
- Requested change: State where a web tip's list title and date come from. If the title is not taken from the two texts already checked, bring it under the fingerprint and the supplier check.

## Pass notes (not findings)

- DEC-011 (decided, Option B, product-owner) is applied the same way everywhere I checked: the header, Containers, Deployment, Flow 8, "Approval and publication", "Picture access", the failure table, Rollout, ADR-001, ADR-009, ADR-013, the Launch-day setting concept, RISK-104, VER-103 and the new RISK-109 and VER-110. I found no leftover production-hiding rule. ADR-013 records the externally visible choice.
- RISK-109 says what remains after treatment: an early approval on production can break BR-001's "before launch, no real article is visible anywhere". Only Q-055 and the VER-110 checks control it, so the risk-owner accepts it knowingly. The back-office reminder is offered to the product-owner as a question and is not designed in. That is correct.
- ADR-005 and RISK-102 tell the data-owner that the premise behind DEC-005 Option A no longer holds. The residual part goes to `pex.sh risk accept`, as it should.
- This is the third review pass on this gate. Under the review rules in discovery-flow.md, the lead raises that with the human.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Confirmed in v003. Flow 6, ADR-002 and Lineage and quality refuse tip web approval if either web text is empty or names a supplier. "Approval and publication" lists the fields checked for each kind of item. |
| F-002 | 001 | fixed | Confirmed in v003. ADR-005 names the journald driver, 5-day retention, daily files and a timer that rotates and then vacuums. Retention is the main control, and VER-104 and SPIKE-003 cover it. |
| F-003 | 001 | fixed | Confirmed in v003. The content fingerprint (ADR-011) covers pictures, captions, video fields and placement. Q-071 is in SRC-046, and VER-108 tests it. |
| F-004 | 001 | fixed | The go-public control is no longer decided inside the design. It went to the product-owner as DEC-011, and komy decided Option B (no hiding) with a recorded receipt. ADR-013 records it, and no environment-dependent rule remains. |
| F-005 | 001 | fixed | Confirmed in v003. ADR-009, RISK-104 and VER-103 state the rule for each phase. The residual part is in RISK-104 for the risk-owner. |
| F-006 | 001 | fixed | Confirmed in v003. Lists show 10 text-only entries per page with length limits, checked by VER-105. |
| F-007 | 001 | fixed | Confirmed in v003. ADR-006 uses an in-memory upload handler in that one view only. The pixel caps and expected peak memory are stated, and SPIKE-002 measures them. |
| F-008 | 001 | fixed | The restore treatment is now workable (ADR-012, VER-107, RISK-108; see F-018). The alert-function details left over are new finding F-023. |
| F-009 | 001 | fixed | Confirmed in v003. The "Picture access" rule follows item visibility, with no production condition left after DEC-011. VER-106 tests it. |
| F-010 | 001 | fixed | Confirmed in v003. The rules for reader views and the supplier read are stated, and SRC-047 now supports the repository facts. The policy-header rule left over is new finding F-024. |
| F-011 | 001 | fixed | Confirmed in v003. Approval carries the fingerprint shown and is refused if it changed. Web tips use a fingerprint of both texts, and VER-108 covers this. |
| F-012 | 001 | fixed | Confirmed in v003. A failed counter write logs a warning naming only the page key, and the counts page marks zero-count days. |
| F-013 | 001 | fixed | Confirmed in v003. komy approves the wordings as one list, Q-072 is in SRC-046, and VER-109 checks the catalogue. The path for the host period is stated. |
| F-014 | 001 | fixed | Confirmed in v003. ADR-007 records why pictures keep no-store. |
| F-015 | 001 | fixed | Confirmed in v003. The play step is not counted (Q-070 play part, SRC-046, with the swapped labels explained). RISK-005 and VER-011 are consistent with this. |
| F-016 | 001 | fixed | Confirmed in v003. The paths are correct, the menu change is described as behaviour, and there are no estimates or source files outside ADR contracts. |
| F-017 | 002 | fixed | SRC-046 records Q-070 to Q-073 with the receipt and the medium confidence explained. Per 01-stakeholders.md, komy holds every capacity. Q-070's production hiding went to DEC-011, which was decided with a receipt, and the design argues why DEC-009 needs no superseding record. SRC-047 records the repository facts. The policy-header claim left over is new finding F-024. |
| F-018 | 002 | fixed | ADR-012 gives an order that can run: the hold goes on in the restore shell step, then the web process starts, then komy re-applies the actions and releases the hold from the back office. Flow 7, Observability, RISK-108 and VER-107 use the same four triggers. Send timing (after commit, email at once, SMS queued), the email-failure behaviour and how to handle a lost clearing are all stated. The alert-function details left over are new finding F-023. |
| F-019 | 002 | fixed | The timer rotates the active files before vacuuming. A daily worker job reads the status file and raises the existing alert, the heartbeat alerts if that job stops, and komy is named as the person who receives it. SPIKE-003 checks a quiet copy, and VER-104 tests the alert. ADR-005 and RISK-102 tell the data-owner that DEC-005 Option A's premise changed. |
| F-020 | 002 | fixed | Flow 4, ADR-003 and "Play step and VER-011" now say that every page opening counts once, reloads included, that nothing recognises a returning reader, and that the play step adds nothing. |
| F-021 | 002 | fixed | Under DEC-011 Option B, the "Learn" link and menu tab show together with the pages on every copy, so they never lead to "not found". VER-103 checks that the setting changes only the wording. |
| F-022 | 002 | fixed | Summaries come from each kind's own reader-visible text, under a stated cut rule, so the fingerprint, supplier check and both-languages rule cover them. Where a web tip's title comes from is new finding F-025. |
