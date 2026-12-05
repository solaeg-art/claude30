# Review - readiness pass 014

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 014
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v014
Candidate-hash: sha256:2e59e138970dfbf5abc93ebabdd0c0cf92e2a34048762178236b86d4c412ade1
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v014/. I read MANIFEST.md in full. In artifacts/07-execution-handoff.md I read the Packet, "Repository and base" (the v014 rework note "Readiness rework after TASK-006 AC2 failed" in full, the drift records skimmed as unchanged history), Blocking questions, Accepted non-blocking uncertainties, Approvals and residual-risk acceptance, Change control (S1 to S9), Existing tests, Owner's standing rules, Task order, "TASK-006: in progress", the TASK-006 body with its four criteria, and the new TASK-009 body with its seven criteria. I did not reread the bodies of the done tasks (TASK-001 to TASK-005, TASK-007, TASK-008); the v014 note says they are unchanged. The decision and evidence files were listed, not opened. Other inputs: the charter .discovery/_toolkit/roles/independent-challenger.md, CLAUDE.md, .discovery/_toolkit/SYSTEM.md, the review template, and reviews/readiness-013.md, whose closure table carries passes 001 to 012. To check the packet's own statement that TASK-009 reaches past approved scope, I made read-only reads of the approved parents: requirements v013 CON-001 and NFR-002, design v005 "Delegated to implementation", and a grep of delivery v003 for "Existing pages". I read the Q-085, Q-086, handoff/v014 and state-log rows of .discovery/I-001/MANIFEST.md; the aggregate hash there equals the one reviewed. I had no shell: I did not recompute the hash, run git or `pex.sh check-drift`. The dispatch held no drafts, author reasoning or discussion summary.
Verdict: NOT READY
Residual-risks: none

## Findings

### F-024 - [high] TASK-009's shared-layout change goes beyond the approved baselines, and the packet leaves that open instead of resolving it
- Where: baselines/handoff/v014/artifacts/07-execution-handoff.md, "Repository and base" > "Readiness rework after TASK-006 AC2 failed" (second "Checked against" bullet); TASK-009 (Fixed-decisions, Constraints, In-scope, AC1, AC2, AC4, AC5); S4 as widened for TASK-009; Prohibited-paths exception for templates/web/_styles.html; "Accepted non-blocking uncertainties" Q-085; "Blocking questions: none". Parents: requirements v013 CON-001 and NFR-002; design v005 "Delegated to implementation" (menu line); delivery v003 SLICE-001 "Existing pages".
- Problem: TASK-009 changes templates/web/_styles.html, the shared signed-in layout of every existing signed-in page for every role (komy, helper, supplier, pickup agrovet). At tablet widths, the main menu moves from the top tabs row to the bottom menu. On phones, the top bar is tightened to fix a "Sign out" overflow that the packet itself shows was already in the pre-slice platform and has nothing to do with the "Learn" tab. The approved parents limit existing-page changes:
  - CON-001 (Gate 2) allows only "a new menu tab", the front-page "Learn" link and log settings.
  - Design v005 (Gate 4) delegates "how the menu tab and 'Learn' link are added, as long as only those two existing pages change".
  - Delivery v003 SLICE-001 (Gate 5) says "only the new menu tab and the front page's 'Learn' link change".

  The packet says all of this itself, then declines to classify it. It says that if anyone reads the menu part as a scope change, "TASK-009's menu part waits for that". Q-085 is recorded in MANIFEST.md as a Gate 6, non-blocking product-owner answer, and the blocking list says "none". The earlier S4 widenings (T-006 "option 1", readiness-008 F-019) were argued to fall inside the Q-053 exception, because they made room in the bar that holds the approved link. This one is different: the packet states it is not limited to that bar. Taking the question as put to me, I read it as a change to approved scope, at least for the 320-pixel top-bar part and the tablet-width menu move for every role. There is also a gap inside the approved requirements: NFR-002's 320 and 768 pixel measure (v013) cannot be met on the existing signed-in pages while CON-001 keeps those pages as they are. The packet says so too. That tension sits in requirements v013, and only Gate 2 can settle it.
- Why it matters: the planner cannot tell whether half of TASK-009 (AC1's top-bar and menu checks, AC2's sweep, part of AC4 and AC5) is in scope or "waits". Planning it now means choosing an answer on a scope question across Gates 2, 4 and 5, which the charter says the packet must not leave to the planner. SYSTEM.md rule 5 says a change to an approved baseline creates a new version and reopens the earliest owning gate. A Gate 6 owner answer and an S4 widening in the packet cannot amend CON-001, the design's delegation line or the slice's "Existing pages" statement. Approving v014 as it stands would leave those three baselines saying something different from what is built, for pages that real parties use.
- Requested change: the lead puts the classification to komy plainly, with the consequence summary for each capacity involved (product-owner for CON-001 and NFR-002, architect for the design delegation line, delivery-rep for SLICE-001). There are then two routes:
  - (a) If it is a scope change, the authorized human reopens with `invalidate --from-gate 2`. CON-001 then gains an explicit exception for the shared signed-in layout's width rules, or NFR-002 and VER-007 are changed so they do not need existing pages fixed. The design and delivery lines follow, and a new packet carries TASK-009 with nothing left conditional.
  - (b) If the lead and owner hold that it is not a scope change, the packet must record that decision and its reasoning against each of the three quoted parent lines. It must remove the "waits for that" condition, so that TASK-009's scope is unconditional.

  Either way, no part of TASK-009 should depend on an open reading. The written-items-list part (Q-086, AC3) is inside design v005's delegated "Content back-office layout" and is not affected by this finding.

## Observations (not findings)
- TASK-009 AC1 and AC2 require every role's home page to have scroll width equal to viewport width at 320 and 768 pixels, and from 320 to 1280 pixels. The T-008 readings cover only komy's pages. If a helper, supplier or pickup agrovet home page overflows because of its own content area, TASK-009 may not touch it (Out-of-scope: "any existing page's content area"; the stats grid). That would be an S4 stop, not a planner guess, so the packet handles it. A Base-sha reading of those homes before planning would show whether the stop is likely.
- TASK-009 is otherwise well formed. It has 7 criteria and traces to SLICE-001, NFR-002, CON-001, VER-007 and VER-005. It names exact inputs, outputs, environment, fixtures, tolerances, method and evidence owners. Its protected-test list (learn-links needs both `tabs` and `bnav` placements in the markup; "Sign out" text; item titles and "withdrawn" in the list body; access rules) is specific. AC6's rerun allowance is correctly left to the owner, with zero failures as the default.
- Base: Repository, Target-branch (main) and Base-sha 0fcc222 are unchanged from v013. No estimates are given. File scope is limited to an allowed boundary, which the charter allows.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. TASK-001 is done; S1 was not reached. |
| F-002 | 001 | fixed | Closed in pass 002. |
| F-003 | 001 | fixed | Closed in pass 002. |
| F-004 | 001 | fixed | Closed in pass 002. |
| F-005 | 001 | fixed | Closed in pass 002. |
| F-006 | 001 | fixed | Closed in pass 002. Since v013, the Q-080 (a) wait no longer applies to AC2 on a copy with no internet address. |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. |
| F-009 | 001 | fixed | Closed in pass 002. |
| F-010 | 002 | withdrawn | Withdrawn in pass 003, re-raised as F-012. |
| F-011 | 003 | fixed | Closed in pass 004. |
| F-012 | 003 | withdrawn | Withdrawn in pass 004, re-raised as F-013. |
| F-013 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-015. |
| F-014 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-016. |
| F-015 | 005 | fixed | Closed in pass 006. |
| F-016 | 005 | withdrawn | Withdrawn in pass 006, re-raised as F-018. |
| F-017 | 005 | fixed | Closed in pass 006. TASK-007 is done. |
| F-018 | 006 | withdrawn | Withdrawn in pass 007. |
| F-019 | 008 | fixed | Closed in pass 009. TASK-008 is merged at Base-sha. |
| F-020 | 009 | fixed | Closed in pass 010. |
| F-021 | 009 | fixed | Closed in pass 010. |
| F-022 | 010 | fixed | Closed in pass 011 by the owner's T-007 decisions. |
| F-023 | 011 | fixed | Closed in pass 012. RISK-201 is defined, linked from SLICE-001, and accepted in MANIFEST.md. |
