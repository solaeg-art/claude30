# Review - design pass 008

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 008
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v008
Candidate-hash: sha256:e8fba84262f885d8de1bd919b65b6e6f5336dc189c9cc12712c932f405a5ad03
Inputs: .discovery/I-001/baselines/design/v008/ (MANIFEST.md; adr/ADR-014.md in full; 04-system-design.md "Signed-in top bar and menu on small screens", "Delegated to implementation" through the end, including "Rework of review design-007 (pass 008)"; 05-data-and-risk.md header, RISK-110 and RISK-111); baselines/design/v007/MANIFEST.md, used only to compare per-file hashes; approved requirements bundle .discovery/I-001/baselines/requirements/v017/ (cited by the candidate's MANIFEST; no requirement text changed since pass 007, so nothing further re-read); .discovery/I-001/MANIFEST.md rows Q-088 and Q-089 and the state-log rows for design-007 and v008; charter .discovery/_toolkit/roles/architecture-reviewer.md; guidance /home/user/claude30/CLAUDE.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; prior design review design-007.md in full (it carries the closure state of F-001 to F-031). The reviewer has no shell and could not recompute the aggregate hash; it is the one given in the dispatch. No drafts or author reasoning were read.
Verdict: PASS
Residual-risks: none

## Why the verdict is PASS

Compared with v007, only 04-system-design.md, 05-data-and-risk.md and
adr/ADR-014.md changed. Every ADR other than ADR-014, every DEC, 03-options.md
and every evidence file has the same hash as in v007, so F-001 to F-031 stay
closed. The one open finding, F-032, is fixed:
- ADR-014 Decision, the small-screen section in 04 and "Delegated to
  implementation" all say that the measured widths had no scrollbar, and that
  the condition must hold with a classic vertical scrollbar taking page width.
- The build re-check, at the chosen width and at 1280 pixels, is now done on a
  page tall enough to scroll with such a scrollbar. Any sideways scrolling is
  a failure.
- The stated lower bound is raised to about 1143 pixels (1126 + 17).
- The stop route now names "any sideways scrolling in the re-check" as a
  trigger.

A builder can no longer meet the written condition while small-laptop users
still see sideways scrolling.

Reviewer's arithmetic check, an inference only:
- At 1143 with a 17-pixel scrollbar, the page lays out in 1126 pixels.
  komy's bar ends at about 1126/2 + 563 = 1126, right at the edge. So 1143 is
  the true minimum, and the measured re-check decides the exact value.
- At 1280 with a scrollbar, the bar ends at about 1195 against 1263 of room.
  CON-001 (c) and VER-005 are unaffected.

All three design-007 pass notes were also taken up:
- The stale "unmeasured" sentence was replaced.
- The injected-style origin of the 51-pixel figure is recorded.
- A real overhang larger than komy accepted is now a fifth stop case that
  returns to the product-owner (ADR-014, 04, RISK-111).

No new finding.

## Findings

None new in this pass.

## Checks on the pass 008 changes (no finding)

- **Hashes.** The v007 to v008 per-file comparison matches the "Rework of review design-007 (pass 008)" table: only 04, 05 and ADR-014 changed. No SRC was added or changed. That fits, because the scrollbar change is a measurement condition, not a new measured fact.
- **No human decision made inside the design.**
  - Raising the lower bound follows from komy's own Q-088 rule, "tablets and small laptops get the bottom menu until the bar fits the screen". It also follows from ADR-014's "fits" definition, no sideways scrolling.
  - The designer did not choose a new layout or a new width. The builder still chooses within komy's range, and every failure goes back to the product-owner.
- **Monotonic fit still holds.** A scrollbar lowers the page width by a fixed amount, and above 1024 the content edge grows at half the rate of the width. So a pass at the chosen width with a scrollbar implies a pass at every wider width, with or without one. Checking the chosen width and 1280 is enough.
- **Overlay-scrollbar browsers** (phones, many tablets, some laptops) take no page width. The classic-scrollbar case is the worst case, so checking that case covers the others.
- **Execution boundary.** The design names the measured condition and the bound, not files, classes or a specific style rule. F-016 stays closed.

## Pass notes (not findings)

- **Small drift from komy's Q-089 wording.** komy accepted that screens "narrower than about 1,130 px" get the bottom menu. The real minimum is now about 1143, and the builder may choose up to 1280. This applies komy's Q-088 "until the bar fits the screen" rule honestly, so it is not a finding. But the lead should tell komy in plain words at design approval: "small laptops up to about 1,150 pixels wide (or a bit more, depending on the build) get the bottom menu".
- **RISK-111 treatment still says "at least about 1126 pixels".** This is not wrong, because 1143 is at least 1126, and ADR-014 is binding. But it is the number the risk-owner reads when accepting RISK-111. It could be brought into line with "about 1143" in any later edit. It is not worth another pass on its own.
- **"About 51 / 30 pixels" has no stated tolerance.** If the build reports, say, 53 pixels, the stop case is ambiguous. The safe reading is that any doubt goes to the lead, who asks the product-owner, and the builder decides nothing. The slicer can make that the acceptance-criterion wording, or state a tolerance agreed with komy.
- **Review count.** This is the eighth pass on this gate. Every finding from F-001 to F-032 is closed. The lead should tell the human about the pass count.
- This verdict approves nothing and accepts no risk. RISK-101 to RISK-105 and RISK-108 to RISK-111 still need their risk-owner through `pex.sh risk accept` before design approval. Design approval itself stays with the human owners.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 003. Unchanged in v008. |
| F-002 | 001 | fixed | Closed in pass 003. ADR-005 has the same hash. |
| F-003 | 001 | fixed | Closed in pass 003. ADR-011 has the same hash. |
| F-004 | 001 | fixed | Closed in pass 003 (DEC-011 Option B; ADR-013 has the same hash). |
| F-005 | 001 | fixed | Closed in pass 003. ADR-009 has the same hash. |
| F-006 | 001 | fixed | Closed in pass 003. |
| F-007 | 001 | fixed | Closed in pass 003. ADR-006 has the same hash. |
| F-008 | 001 | fixed | Closed in pass 003. ADR-012 has the same hash. |
| F-009 | 001 | fixed | Closed in pass 003. |
| F-010 | 001 | fixed | Closed in pass 003. |
| F-011 | 001 | fixed | Closed in pass 003. |
| F-012 | 001 | fixed | Closed in pass 003. |
| F-013 | 001 | fixed | Closed in pass 003. |
| F-014 | 001 | fixed | Closed in pass 003. ADR-007 has the same hash. |
| F-015 | 001 | fixed | Closed in pass 003. |
| F-016 | 001 | fixed | Closed in pass 003. ADR-014 still names shared layout and styles and a measured condition, not source files. |
| F-017 | 002 | fixed | Closed in pass 003. |
| F-018 | 002 | fixed | Closed in pass 003. |
| F-019 | 002 | fixed | Closed in pass 003. |
| F-020 | 002 | fixed | Closed in pass 003. |
| F-021 | 002 | fixed | Closed in pass 003. |
| F-022 | 002 | fixed | Closed in pass 003. |
| F-023 | 003 | withdrawn | Withdrawn in pass 004 only to be restated as F-027, which was fixed in pass 005. |
| F-024 | 003 | withdrawn | Withdrawn in pass 004 only to be restated as F-028, which was fixed in pass 005. |
| F-025 | 003 | withdrawn | Withdrawn in pass 004 only to be restated as F-029, which was fixed in pass 005. |
| F-026 | 004 | fixed | Closed in pass 005. |
| F-027 | 004 | fixed | Closed in pass 005. Unchanged in v008. |
| F-028 | 004 | fixed | Closed in pass 005. |
| F-029 | 004 | fixed | Closed in pass 005. |
| F-030 | 006 | fixed | Closed in pass 007. The pass 008 changes keep the measured basis, the "fits" definition, komy's Q-088 and Q-089 answers and the stop route, and add to them. |
| F-031 | 006 | fixed | Closed in pass 007. ADR-014 Context and "Options not taken" are unchanged on this point. |
| F-032 | 007 | fixed | ADR-014 Decision, 04 "Signed-in top bar and menu on small screens" (Change, If the conditions cannot be met) and "Delegated to implementation" now say the widths had no scrollbar. The build re-checks every role at the chosen width and at 1280 on a page tall enough to scroll, with a classic vertical scrollbar taking page width. Any sideways scrolling fails and triggers the stop route. The stated lower bound is about 1143 pixels. |
