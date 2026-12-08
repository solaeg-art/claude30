# Review - design pass 004

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 004
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v004
Candidate-hash: sha256:8bc1b3b29dc1cb6b48e41e69ad670beec6fa653a6601228c0ef1d1e2e689bbf5
Inputs: .discovery/I-002/baselines/design/v004/ (MANIFEST.md; 04-system-design.md in full; adr/ADR-005, ADR-007, ADR-012 and ADR-015 in full; 05-data-and-risk.md lines 1 to 102 and 396 to 543, plus searches); .discovery/I-002/baselines/requirements/v012/artifacts/02-requirements.md (searched for CON-001); .discovery/_toolkit/roles/architecture-reviewer.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; .discovery/I-002/reviews/design-001.md, design-002.md and design-003.md. Not read: the T-020 task record and screenshots, the live MANIFEST (Questions, Invalidations, receipts), I-001's records and the platform repository. These are outside this charter's inputs. So I could not check the register entries E-1 to E-5, the receipts for Q-082, Q-083, Q-103, Q-104 and Q-107, the measured widths, or the claims about `_nav.html` and the other shared files at 7d076b3 against their sources.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary for the lead

v004 answers all eight findings from pass 003, and each fix holds up:
- F-019: komy's allowance and the T-020 facts are now in a register (E-1
  to E-5) with MANIFEST receipts. The CON-001 trace row states the look
  change with the switch on, and the packet must name the allowance.
- F-020: the fit no longer uses `:has()`. A hidden planner marker plus the
  `~` sibling selector works in every browser, so the claim about narrow
  phones is now true. VER-211 rejects functional pseudo-classes and
  repeats the front-page check in a second browser engine.
- F-021: the Q-104 insertion is described exactly and can be checked byte
  for byte. Q-103 and Q-104 are cited with receipts, and the width lists
  match.
- F-023 to F-026: catch-all 200 route, logger-level redaction ahead of
  `mail_admins`, word lists re-checked instead of compared, the
  fingerprint compared at every admission, and a defined show-then-release
  order with a tidy-up repair. Each has a matching VER case.

One medium finding blocks approval:
- F-027: "Readiness" now says komy answered Q-082 ("only me, same day")
  and Q-083 (a, 3 years) for v002, and accepted RISK-213. The rest of the
  candidate was never updated to match. "Operational ownership", 05
  "Retention", RISK-014, RISK-210, RISK-213, "In plain words" and
  "Questions for komy" still treat PQ-82 and PQ-83 as open. 05 says that
  no deletion is built until PQ-83 is answered. The 4-hour recreate target
  is assigned to "whoever PQ-82 names", but the recorded answer names komy
  alone, "same day". The packet would get two different instructions for
  retention deletion and for recovery times.

One low finding:
- F-028: the hidden marker relies on the browser's default `[hidden]`
  style, and no check confirms that it takes no space once the switch is
  on.

For the lead, not design defects:
- The risk acceptances the candidate cites (RISK-208, 209, 210, 212 and
  213, user-turn 2026-12-01) were given against v002's wording. Whether
  they carry over to v004 is for the lead and komy to confirm with
  `pex.sh`. The other `Residual: yes` risks still need the risk-owner's
  decision.
- This review accepts no risk.

## Findings

### F-027 - [medium] The recorded answers to Q-082 and Q-083 are not carried into the design, which still treats them as open
- Where: 04-system-design.md "Readiness for design review" (Q-082 "only komy can log in ... the same day", Q-083 a "3 years", RISK-213 accepted), compared with: 04 "In plain words" ("Two things are needed from you ... PQ-82 ... PQ-83"), "Operational ownership" ("Until it is answered, the times below are the targets the design assumes"; table column "Assumed response (pending PQ-82)"; "whoever PQ-82 names, with a building-team session ... within 4 hours"), "Capacity" Storage ("proposed 3 years"), "Questions for komy" (PQ-82 "class: blocking for design approval"; Q-107 still marked "blocking"), "How the answers since Gate 3 land" (no Q-082 or Q-083 row); 05 header ("Design pass 003 ... after design review pass 001"), "In plain words", "Retention, residency and deletion" platform-database row ("until PQ-83 is answered no deletion is built for them"), "Backup, restore and recovery" ("by whoever PQ-82 ... assumed, not assured, until PQ-82 is answered"), "Failure modes" rows, RISK-014, RISK-210 ("pending PQ-82"), RISK-213 Statement and Treatment ("Until PQ-82 is answered ... the answer replaces the assumed times")
- Problem: The candidate says in one place that both questions were answered for v002, and everywhere else that they are open. The answers have consequences the design has not drawn:
  - Q-083 (a) sets a 3-year period. 05 still says no deletion of the planner's platform-database records is built until PQ-83 is answered. So it is unclear whether the daily planner job deletes those records after 3 years, which is what "Retention" otherwise describes.
  - Q-082 says only komy can do the repair steps, the same day. "Operational ownership" and RISK-014 still assume an unnamed person who recreates a lost planner database "within 4 hours" with a building-team session. They also assign steps 1, 2 and 4 of the restore runbook (schema-owner commands on the host) to "whoever PQ-82 names". The design itself describes komy as solo, non-technical and working from a tablet. With komy as the only actor, the design does not say whether these targets still hold, how komy runs schema-owner commands, or whether the times become "same day".
  - RISK-213's text still says the answer "replaces the assumed times", but no times were replaced.
- Why it matters: The charter asks for retention and deletion, and for operational ownership tied to named people and capacities. The slicer and the building team read 04 and 05, not the "Readiness" paragraph. As written, they could leave out the 3-year deletion, or carry recovery targets that contradict komy's own answer. A risk the owner accepted against one wording would then be described differently in the approved design.
- Requested change:
  - Land Q-082 and Q-083 in the design as answered, citing their receipts. Add them to "How the answers land" and remove them from the open questions. Mark Q-107 as answered there too.
  - In 05 "Retention", state the 3-year period and that the daily planner job deletes those records.
  - In "Operational ownership", the "Backup, restore and recovery" text, the "Failure modes" rows, RISK-014, RISK-210 and RISK-213, name komy as the performer. State the response times that follow from "same day", and say how a non-technical operator performs the schema-owner steps (for example, guided by a building-team session). If the 4-hour recreate target no longer holds, say so in RISK-014 and RISK-213 for the risk-owner.
  - Bring the header lines of 04 and 05 up to date.

### F-028 - [low] The hidden marker depends on the browser's default `[hidden]` style, and nothing checks that it takes no space with the switch on
- Where: adr/ADR-015.md Decision ("Planner marker ... has the `hidden` attribute, so it takes no space"; `_nav.html` marker "a new first line ... so in each menu the marker precedes every entry") and Consequences ("even a browser ignoring that attribute would lay out an empty inline element of zero width"); 04 "Sources for the shared-style rework" E-5 ("no existing rule selects by child position in the menus or the front-page header"); 05 VER-211 (3) and (4)
- Problem:
  - The `hidden` attribute hides an element only through the browser's default `display:none`. Any page rule that sets `display` on that element overrides it, for example a rule on every child of the menu, or on every element of the marker's tag inside the top bar or bottom bar.
  - E-5 rules out rules that select by child position, but not rules that select by element type or by any child (`*`).
  - The Consequences statement does not hold in a flex or grid container. There, an empty item that is displayed still adds one `gap`. If the bar gives its children `flex:1` or fixed columns, the item also takes a share of the width.
  - The marker is rendered only with the switch on, so VER-211 (3) cannot see it. VER-211 (4) checks that everything fits and that values meet their floors. It does not check that the marker has no box, so a marker that takes space at a width that still fits would pass unnoticed. That would be a look change outside ADR-015's listed properties.
  - The `.tabs .<marker> ~ a` selector also assumes that `_nav.html` is included directly inside the `.tabs` container, with tab links as plain `a` siblings. Only E-5 supports this, and I could not check it. If it is wrong, the width check fails and building stops, so it is guarded.
- Why it matters: VER-211 is the proof for CON-001 and RISK-207 (`Residual: no`). A silent extra gap on every signed-in page, or on the public front page, is the kind of unlisted look change the ADR rules out.
- Requested change:
  - Add to VER-211 (4) that, at every width and on every page checked with the switch on, the marker's computed `display` is `none` (or its box and its effect on the bar's gap are zero).
  - Either extend E-5's claim to say that no existing rule sets `display` on the marker's element type or on every child of these containers, or remove the "zero width" sentence from ADR-015's Consequences.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. Flow 16, Settle and Release, and the failure rows are unchanged in v004, apart from the F-026 ordering, which is consistent with them. |
| F-002 | 001 | fixed | Closed in pass 002. The one locked step keeps steps (1) to (4). The new step (0) only adds a refusal. |
| F-003 | 001 | fixed | Closed in pass 002. The three-step resume stays. Step 2 now also re-checks text (F-024) and keeps its idempotent batches and retry. |
| F-004 | 001 | fixed | Closed in pass 002. Unchanged in v004. The catch-all route (F-023) extends the same 200-page rule. |
| F-005 | 001 | fixed | Closed in pass 002. Flow 17 is unchanged. Admission now also compares the fingerprint (F-025). |
| F-006 | 001 | fixed | Closed in pass 002. "Rollback" steps 1 to 6 are unchanged. Who performs them is raised in F-027. |
| F-007 | 001 | fixed | Closed in pass 002. Flow 2b is unchanged. |
| F-008 | 001 | fixed | Closed in pass 002. The visitor-address rule and SPIKE-006 are unchanged. |
| F-009 | 001 | fixed | Closed in pass 002. TB-1, TB-4 and VER-209 are unchanged. |
| F-010 | 001 | fixed | Closed in pass 002. The counting rule in flow 12 is unchanged. |
| F-011 | 001 | fixed | Closed in pass 002. Q-083 (a) has not been carried into 05. This is raised as F-027. |
| F-012 | 001 | fixed | Closed in pass 002. Unchanged. |
| F-013 | 001 | fixed | Closed in pass 002. ADR-015 still edits no I-001 line. Its only edit of an existing line is the Q-104 insertion, which can be checked byte for byte. |
| F-014 | 001 | fixed | Closed in pass 002. Q-082 has not been carried into "Operational ownership". This is raised as F-027. |
| F-015 | 002 | withdrawn | Re-raised in pass 003 as F-023, which is now fixed. |
| F-016 | 002 | withdrawn | Re-raised in pass 003 as F-024, which is now fixed. |
| F-017 | 002 | withdrawn | Re-raised in pass 003 as F-025, which is now fixed. |
| F-018 | 002 | withdrawn | Re-raised in pass 003 as F-026, which is now fixed. |
| F-019 | 003 | fixed | Register E-1 to E-5 cites the T-020 facts, komy's allowance (E-3, MANIFEST invalidation with its receipt) and Q-107 (E-4, with its receipt). The CON-001 trace row states the look change with the switch on, its limits and the "later packet explicitly allows" clause. ADR-015 and RISK-207 say the packet must name the allowance. I could not check the sources themselves (see Inputs). |
| F-020 | 003 | fixed | Both blocks now select through a hidden marker with `~` (CSS 2.1), with no `:has()` and no other relational selector, so the narrow-phone fit works in every browser. The wrong consequence statement is gone. VER-211 (2) rejects functional pseudo-classes, and VER-211 (5) adds a second browser engine. A remaining gap about the marker's own box is raised as F-028. |
| F-021 | 003 | fixed | The Q-104 insertion is defined (I-002's link tag before `</nav>` on the section-bar line, no line break, the only edit of an existing line, checked by deletion and a byte-for-byte compare) and cited with its receipt. Q-103 A is cited. The 04 width lists match ADR-015 and VER-211. |
| F-022 | 003 | fixed | The 04 header, "Rollout" (`sensitive_workflows=enabled`, Q-097, RISK-214) and "Readiness" are updated, and F-023 to F-026 are answered by number. The new "Readiness" text contradicts other sections. That is raised separately as F-027. |
| F-023 | 003 | fixed | A catch-all route answers every unmatched path under `/planner/` with 200. Public views catch their own errors. A logger-level filter on `django.request` and `django.security` removes the request object and token-shaped path values before any handler runs, `mail_admins` included. VER-201 covers malformed paths and a forced error with a made-up admin address, and SPIKE-005 records whether an admin address is set. |
| F-024 | 003 | fixed | The resume compares only rule-table versions. Held text with unchanged tables is re-checked against the current word lists with no AI request, and it is deleted and remade only if it fails. This matches FR-014's oracle (6) and Q-020. Flow 9, ADR-012 and VER-208 (6) agree. |
| F-025 | 003 | fixed | The one locked step compares the running process's money-settings fingerprint with the recorded one at every admission, as step (0). This is stated in "Money rules", "Deployment" and ADR-007, and tested by VER-210 (5). |
| F-026 | 003 | fixed | The order is now stated: write the plan as final shown, then release. The hourly tidy-up releases any open set-aside whose live plan has its final design shown, and the same applies to a held final design shown after a resume. "Money rules", flows 4 and 12, ADR-007 and VER-206 (8) agree. |
