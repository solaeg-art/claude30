# Review - design pass 007

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 007
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v007
Candidate-hash: sha256:8fe4046a1a9e660348cde9f9a6ce910fdd8c08d70de733ba1ced85e2c1adc0cb
Inputs: .discovery/I-001/baselines/design/v007/ (MANIFEST.md; adr/ADR-014.md in full; evidence SRC-055 and SRC-056 in full; 04-system-design.md "Signed-in top bar and menu on small screens" to the end; 05-data-and-risk.md header and RISK-110, RISK-111 and VER-101 to VER-107; 03-options.md lines mentioning DEC-013, D14 and the decision table row); baselines/design/v006/MANIFEST.md, used only to compare per-file hashes; approved requirements .discovery/I-001/baselines/requirements/v017/artifacts/02-requirements.md (CON-001 statement and rationale, NFR-002 header, VER-005 method); .discovery/I-001/MANIFEST.md rows Q-085 to Q-089 and the state log rows that mention Q-085; charter .discovery/_toolkit/roles/architecture-reviewer.md; guidance /home/user/claude30/CLAUDE.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; prior design review design-006.md in full (it carries the closure state of F-001 to F-029). The reviewer has no shell and could not recompute the aggregate hash; it is the one given in the dispatch. No drafts or author reasoning were read.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Why the verdict is CHANGES_REQUESTED

Compared with v006, only 04-system-design.md, 05-data-and-risk.md and
adr/ADR-014.md changed, and SRC-055 and SRC-056 were added. Every other
file has the same hash as in v006. Both design-006 findings are fixed:
- The bar was measured for every role.
- "Fits" is defined.
- The switch-over range rests on measurements and on komy's Q-088 and Q-089
  answers.
- There is a stop-and-return route.
- The wrapping option is recorded as declined by komy.

One new low finding remains (F-032). The widths behind "at least about 1126
pixels" were measured in a browser where no scrollbar took up page width. On a
computer whose browser shows a normal vertical scrollbar, a switch-over width
near 1126 would give a small sideways scroll in a band just above it. That
breaks ADR-014's own "fits" rule, and the build re-check as worded would not
catch it. The fix is one sentence. It is the only item, so this pass requests
it now rather than carrying an open finding past design approval.

## Findings

### F-032 - [low] The switch-over minimum and the build re-check ignore the width a normal vertical scrollbar takes, so the lowest allowed width can still scroll sideways on computers
- Where: adr/ADR-014.md Decision ("at least the widest role's measured need: about 1126 pixels"; "The building team re-checks this as a measured condition ... at the chosen width and at 1280 pixels"); 04-system-design.md "Signed-in top bar and menu on small screens" (Change) and "Delegated to implementation" (switch-over width); evidence SRC-055 (method; innerLeft 128 at 1280), SRC-056 analysis item 4 (formula w/2 + 512 + overhang)
- Problem: All widths come from one formula: content right edge = half the layout width + 512 + overhang. SRC-055 and SRC-056 measured in Playwright Chromium. Their data show that the full window width was used for layout: at 1280 the row starts at 128 and ends at 1152, centred on 640. So no scrollbar took up width. Two things differ on many computer browsers:
  - A normal (non-overlay) vertical scrollbar, about 15 to 17 pixels, appears on any page taller than the window.
  - The width that switches CSS layouts includes that scrollbar, but the page lays out in the width left over.
  - Reviewer's arithmetic, an inference only: with a 17-pixel scrollbar and the switch set at 1130, the top tabs show. The layout width is about 1113 and komy's bar would end at about 1113/2 + 563 = 1120. That is about 7 pixels past the visible width, so there is sideways scrolling. The band ends at about 1126 + the scrollbar width (about 1143).
  - At 1280 there is enough room either way (about 1195 against 1263), so CON-001 (c) and VER-005 are not affected.
- Why it matters: ADR-014 defines "fits" as no sideways scrolling, and RISK-110's treatment counts on the top tabs showing "only where every role's bar fits". The design delegates the exact width to the builder with only a lower bound. A builder who follows ADR-014 literally can pick about 1126 to 1130. That builder can then pass the re-check in the same kind of browser setup that produced SRC-055 and still ship sideways scrolling to small-laptop users. The stop-and-return route would never trigger, because the check passes.
- Requested change: State the room a scrollbar takes. One way is to say the re-check at the chosen width is done with a vertical scrollbar taking up page width, or on a page tall enough to scroll in a browser that shows classic scrollbars. Another is to raise the stated lower bound by the scrollbar width (about 1126 plus about 17). Either way, the builder must not be able to meet the written condition while users still see sideways scrolling.

## Checks on the pass 007 changes (no finding)

- **Hashes.** The v006 to v007 per-file comparison matches the "Rework of review design-006 (pass 007)" table: 04, 05 and ADR-014 changed, and SRC-055 and SRC-056 were added. 03-options.md, every other ADR, every DEC and SRC-001 to SRC-054 are unchanged, so F-001 to F-029 stay fixed.
- **Evidence matches the design.** ADR-014, 04 and RISK-111 quote SRC-055 and SRC-056 correctly:
  - Before the Learn tab, every role fits inside its row from 1024 pixels.
  - As built, komy is 13 pixels past the row (because "Back office" wraps) and helper 30.
  - With komy's labels kept on one line, komy is 51 pixels past the row, ending at about 1203 at 1280.
  - The screen-fit widths are about 1126 (komy, one line), 1084 (helper) and 1050 (komy as built). Supplier fits from 1000 and pickup at every measured width.
  - SRC-056's correction of SRC-055's 1053 and 1070 figures was taken up everywhere I checked.
- **Human decisions, not designer decisions.**
  - The overhang at 1280 and keeping labels on one line rest on komy's answers to Q-088 and Q-089. Both are recorded in MANIFEST rows 218 and 219 with receipts, and komy answered as product-owner, who also owns CON-001.
  - The designer chose neither. The change at 1280 (labels back on one line) moves the bar closer to caa931d8, not further away.
  - Treating the overhang as "part of adding the tab" under CON-001 (c) and VER-005 is the requirement owner's reading. It is disclosed, and the Gate 2 reopen of CON-001 (c) is named as a fallback, so it is not hidden.
- **Stop route.** Three cases stop the build and send the question back through the lead to the product-owner:
  - No switch-over width up to 1280 at which every role's bar fits.
  - Any role's bar does not fit at 1280.
  - Keeping 1280 as built needs any change other than keeping labels on one line.

  The fallbacks named are the DEC-013 Option B ground, the declined wrapping option, and a Gate 2 reopen of CON-001 (c). The builder decides none of them. This closes F-030's main concern.
- **Monotonic fit.** Above 1024 the content edge grows at half the rate of the width. If the bar fits at the chosen width it fits at every wider width, so checking only the chosen width and 1280 is enough (apart from F-032).
- **F-031.** ADR-014 and 04 record "Let the menu wrap" as offered in Q-085 and declined by komy, not ruled out by CON-001. They also note that DEC-013's "only one viable layout" wording is superseded on this point while its decision stands. komy saw the wrapping option in Q-085, so DEC-013 was decided with it in view.
- **RISK-111.** Residual, acceptance-owner risk-owner, verified by VER-005. Likelihood is high and impact low, which is reasonable. The treatment names Q-088 and Q-089 and states that the risk-owner's acceptance is still to be recorded with `pex.sh risk accept`.
- **ADR links.** ADR-014 no longer lists FR-009 and now lists RISK-111. This resolves the design-006 pass note.

## Pass notes (not findings)

- **Stale sentence.** 04-system-design.md "Today (caa931d8)" still says the Learn tab's "effect for the other roles is unmeasured (SRC-053)". SRC-055 has since measured it. The next bullet gives the measured figures, so this is not misleading, but it could be tidied in the same edit as F-032.
- **The 51-pixel figure is from injected styles.** SRC-056 measured the one-line labels by adding a style to the page in the browser, not by changing the code. It warns that a real change "could measure differently". The stop route covers a bar that no longer fits the screen. It does not cover an overhang noticeably larger than the "about 50 px" komy accepted while the bar still fits the screen. The build's re-measurement should report the actual overhang so that the lead can tell whether komy's Q-089 answer still covers it. The slicer can carry this as an acceptance-criterion detail.
- **Tablets in landscape.** With the switch at about 1126 or more, landscape tablets around 1024 to 1200 pixels wide get the bottom menu. komy accepted this explicitly ("screens narrower than about 1,130 px (tablets, small laptops) get the bottom menu", Q-089).
- **Review count.** This is the seventh pass on this gate. F-032 is new and small, and every earlier finding is closed. The lead should tell the human about the pass count, as design-006 noted.
- This verdict approves nothing and accepts no risk. RISK-101 to RISK-105 and RISK-108 to RISK-111 still need their risk-owner through `pex.sh risk accept` before design approval.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 003. Unchanged in v007. |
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
| F-016 | 001 | fixed | Closed in pass 003. ADR-014 still names shared layout and styles only, not source files. |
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
| F-027 | 004 | fixed | Closed in pass 005. Unchanged in v007. |
| F-028 | 004 | fixed | Closed in pass 005. |
| F-029 | 004 | fixed | Closed in pass 005. |
| F-030 | 006 | fixed | Every role was measured at 760 to 1440 pixels on both commits (SRC-055), and the label check was added (SRC-056). "Fits" means within the screen, not the 64rem row. The switch-over range rests on the measurements. The overhang at 1280 and keeping labels on one line are komy's product-owner decisions (Q-088, Q-089), with RISK-111 for the risk-owner. When conditions fail, the build stops and the question returns to the product-owner, with named fallbacks. The remaining scrollbar gap in the lower bound is new and separate (F-032). |
| F-031 | 006 | fixed | ADR-014 Context and the "Options not taken" bullet in 04 record wrapping as declined by komy in Q-085, not ruled out by CON-001. They also state that DEC-013's "only one viable layout" wording is superseded on that point while the decision stands. |
