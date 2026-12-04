# Review - design pass 006

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 006
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v006
Candidate-hash: sha256:349a7e22b6301daa4a4203edf6101ac00d2e160515dda861a1f553f6eda30488
Inputs: .discovery/I-001/baselines/design/v006/ (MANIFEST.md; 04-system-design.md in full; 05-data-and-risk.md header, risks, RISK-110 and VER-101 to VER-110; 03-options.md decision table and "Applying requirements v017"; adr/ADR-014.md and decisions/DEC-013.md in full; evidence SRC-051, SRC-052 and SRC-053 in full); baselines/design/v005/MANIFEST.md, used only to compare per-file hashes; approved requirements .discovery/I-001/baselines/requirements/v017/artifacts/02-requirements.md (status header, the second 2026-12-04 reopening and review 014 to 016 rework tables, NFR-002, CON-001, VER-005, VER-007); .discovery/I-001/decisions/DEC-013.md (record status only, to confirm it matches the bundled copy); charter .discovery/_toolkit/roles/architecture-reviewer.md; guidance /home/user/claude30/CLAUDE.md and .discovery/_toolkit/SYSTEM.md; template .discovery/_toolkit/templates/initiative/REVIEW.md; prior design reviews design-003.md (verdict only), design-004.md and design-005.md. The reviewer has no shell and could not recompute the aggregate hash; it is the one given in the dispatch. No drafts or author reasoning were read.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Why the verdict is CHANGES_REQUESTED

Compared with v005, only 03-options.md, 04-system-design.md and
05-data-and-risk.md changed. ADR-014, DEC-013 and SRC-051 to SRC-054 were
added. Every other ADR, decision and evidence file has the same hash as in
v005, which design-005 checked. Most of the v017 changes are correct (see
"Checks on the v017 changes"). One medium finding drives the verdict. ADR-014
fixes the 1280-pixel top bar "as at caa931d8, with only the Learn tab added",
and DEC-013 keeps the Learn tab as built. But the evidence in the bundle
suggests that, with the Learn tab, komy's and the helper's top bar no longer
fit their own width-limited container at 1280 pixels. The design neither
measures this nor says what happens if it is true (F-030). This can be
settled with one measurement and a sentence. Checking now is cheaper than
finding a conflict with CON-001 (c) during the build.

## Findings

### F-030 - [medium] Whether the 1280-pixel bar and the switch-over width can be met with the Learn tab as built is unmeasured, and the design gives no route if they cannot
- Where: adr/ADR-014.md Decision ("at most 1280 pixels; at 1280 pixels the top bar and tabs look and work as at caa931d8, with only the Learn tab added"); 04-system-design.md "Signed-in top bar and menu on small screens" (Change); "Delegated to implementation" (switch-over width); "Spikes carried" (no new spike); evidence SRC-052 claim 3 and quote of `_styles.html` line 17, SRC-053 claims 1 and 3
- Problem: ADR-014 picks the switch-over width at implementation time, under three conditions: above 768, at or above the width every role's full top bar with the Learn tab needs, and at most 1280. It also leaves no layout room at 1280. The evidence does not show that these conditions can all be met:
  - SRC-053 says the Learn tab's effect for helper, supplier and pickup is unmeasured. Nobody has measured any role's bar at 1280 with the Learn tab.
  - The bar's inner row has `max-width:64rem` (1024 pixels, SRC-052). At 1280 the main content's right edge is 1136, which suggests padding is counted inside that 1024. If so, about 992 pixels are left for the bar's content.
  - Reviewer's arithmetic, an inference only: from SRC-053's 768-pixel figures, komy's bar content needs about 1021 pixels with the Learn tab (16 to 1037). The helper's needs about 1038 (caa931d8's 959, plus the roughly 95 pixels the tab added for komy). Both are more than about 992.
  - So at 1280 the bar's content may run past its container, or tab labels such as "Back office" may wrap onto two lines. Either would be a visible change from caa931d8, beyond the added tab.
  - The rule "the width every role's full top bar needs" does not say whether the bar must fit the screen or its 64rem container. If it must fit the container, no screen width meets it.
- Why it matters: CON-001 (c) and VER-005 require the 1280-pixel bar to look and work as at caa931d8 apart from the new tab. If that cannot be met with the tab as built, the builder must either change the layout at 1280, which ADR-014 does not allow, or change the tab, which DEC-013 Option A fixed. That would quietly make a human decision during implementation, or surface as a late reopen. The DEC-013 brief did not cover this point.
- Requested change: Measure, or carry as a short spike before slicing, every role's top bar with the Learn tab at 1280 and at the candidate switch-over widths. Say whether "fits" means within the screen or within the 64rem container. State what happens if no width meets ADR-014's conditions or the 1280 rule: for example, which layout-only adjustment at 1280 CON-001 (c) would allow, or that the question goes back to the product-owner (the DEC-013 Option B ground) or to Gate 2. Do not leave it to the builder.

### F-031 - [low] ADR-014 says the only alternatives break CON-001, but leaves out the wrapping option komy declined
- Where: adr/ADR-014.md Context (last sentence); decisions/DEC-013.md "What the designer found" (last bullet) and Recommendation ("Q-085 leaves only one viable layout"); evidence SRC-051 (Q-085 options)
- Problem: ADR-014 lists the alternatives as a "Menu" button that hides the items and a tab row that scrolls sideways, and says both break CON-001 (d) or (b). SRC-051 shows that Q-085 also offered "Let the menu wrap" ("let it flow onto a second line when it doesn't fit"). That option does not obviously break (b) or (d). komy declined it. The ADR does not record it or the reason it was not chosen.
- Why it matters: An ADR should show the real options and who closed each one. As written, a later reader would think CON-001 forced this layout, when it was komy's choice in Q-085. If ADR-014 is ever revisited, for example because of F-030, wrapping is the obvious fallback, and the record should say who rejected it.
- Requested change: Add the wrapping alternative to ADR-014's Context or Consequences, recorded as declined by komy's Q-085 answer (SRC-051), not as ruled out by CON-001.

## Checks on the v017 changes (no finding)

- **Hashes.** The per-file hash comparison with v005 matches the "Applying requirements v017" table. Flow 7, the logging rules, the web-tip title section and ADR-012 are unchanged, so F-026 to F-029 stay fixed.
- **DEC-013 recorded and followed.** The bundled DEC-013 has Record 2: decided by komy as product-owner, Option A, with a receipt. It matches `.discovery/I-001/decisions/DEC-013.md`. The 03, 04 and 05 headers and the decision table all show DEC-013 as decided with its outcome. The "Learn tab as built" details (label, icon, last place, /learn/sw/) match SRC-052's `_nav.html` lines. CON-001 (d) leaves these to the design, and they now rest on DEC-013, so the design made no human decision itself. The Option A con (an English label on a menu that opens Swahili pages) is disclosed.
- **CON-001 (a) to (f) coverage.**
  - (a) and (b): only the shared base layout and styles change. The bottom menu is used at 320 and 768 pixels, and the phone top bar is tightened by layout only, with no text removed.
  - (d): the per-role list stays one list, so items, order, labels, icons and destinations stay as they are, by construction (SRC-052 claim 1).
  - (e): no page body, front page, pre-code sign-in page or existing test changes. The authenticator-code page is covered through the shared layout.
  - (f): one shared room-below rule, at least the menu's full height including the safe-area inset. That keeps the last control clear on pages without their own fixed elements.
  - (c): see F-030.
- **NFR-002 and VER-007.** The Rollout paragraph now uses v017's definition of a complete step. The Q-086 cards are inside the new content back office, as v017 says (no exception needed), and are delegated within VER-007.
- **VER-005.** The design runs a caa931d8 copy beside the candidate, with made-up data and never production. This matches VER-005's comparison point and its named sample.
- **RISK-110.** Residual, owner risk-owner, verified by VER-005. The statement names the sample limit that CON-001 (f) itself admits. The treatment matches VER-005's form-ending page per role. Low likelihood and low impact are reasonable.
- **Reversibility.** ADR-014 is reversible by reverting shared style rules, with no data change.

## Pass notes (not findings)

- **Bottom padding at tablet widths.** The room-below rule changes the main area's bottom padding at widths where the top tabs used to show (3rem at caa931d8). That changes existing page layout. CON-001 (f) requires it ("never cover a control"), so it is within the exception. VER-005's comparison should expect it.
- **ADR-014 links FR-009.** ADR-014 and DEC-013 list FR-009 (the group-buying link wording) as a link. Nothing in ADR-014 touches that wording. This is harmless, but the slicer should not read it as a dependency.
- **Rollout order.** The proposed slice order in "Rollout" does not mention the small-screen bar and menu change or the Q-086 cards. Slicing owns the order (Gate 5), and the "Applying requirements v017" downstream note in DEC-013 covers it.
- **Phone top bar at 320.** ADR-014 needs 36 to 53 pixels saved by layout only (SRC-053). SRC-052 says the chip shows the role ("Komy"), not a person's name, so its length is fixed. This looks achievable; VER-005 confirms it.
- **Review count.** This is the sixth review pass on this gate. Under discovery-flow.md the lead raises that with the human. This pass deals with new v017 material, not leftovers from earlier passes.
- This verdict approves nothing and accepts no risk. RISK-101 to RISK-105, RISK-108, RISK-109 and the new RISK-110 still need their risk-owner through `pex.sh risk accept` before design approval.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 003. Flow 6 and the supplier-check fields are unchanged in v006. |
| F-002 | 001 | fixed | Closed in pass 003. ADR-005 has the same hash as in v005. |
| F-003 | 001 | fixed | Closed in pass 003. ADR-011 has the same hash. |
| F-004 | 001 | fixed | Closed in pass 003 (DEC-011 Option B; ADR-013 has the same hash). |
| F-005 | 001 | fixed | Closed in pass 003. ADR-009 has the same hash, and RISK-104's wording is unchanged. |
| F-006 | 001 | fixed | Closed in pass 003. List pagination is unchanged. |
| F-007 | 001 | fixed | Closed in pass 003. ADR-006 has the same hash. |
| F-008 | 001 | fixed | Closed in pass 003. Flow 7 and ADR-012 are unchanged. |
| F-009 | 001 | fixed | Closed in pass 003. |
| F-010 | 001 | fixed | Closed in pass 003. |
| F-011 | 001 | fixed | Closed in pass 003. |
| F-012 | 001 | fixed | Closed in pass 003. |
| F-013 | 001 | fixed | Closed in pass 003. |
| F-014 | 001 | fixed | Closed in pass 003. ADR-007 has the same hash. |
| F-015 | 001 | fixed | Closed in pass 003. |
| F-016 | 001 | fixed | Closed in pass 003. ADR-014 names shared layout and styles only, not source files. Its mention of TASK-005 describes existing work, not a prescription. |
| F-017 | 002 | fixed | Closed in pass 003. SRC-046 and SRC-047 have the same hashes as in v005. |
| F-018 | 002 | fixed | Closed in pass 003. |
| F-019 | 002 | fixed | Closed in pass 003. |
| F-020 | 002 | fixed | Closed in pass 003. |
| F-021 | 002 | fixed | Closed in pass 003. The Learn tab shows in whichever menu the width selects, still with no launch-day condition. |
| F-022 | 002 | fixed | Closed in pass 003. |
| F-023 | 003 | withdrawn | Withdrawn in pass 004 only so it could be restated as F-027. Its substance was fixed under F-027 in pass 005. |
| F-024 | 003 | withdrawn | Withdrawn in pass 004 only so it could be restated as F-028. Its substance was fixed under F-028 in pass 005. |
| F-025 | 003 | withdrawn | Withdrawn in pass 004 only so it could be restated as F-029. Its substance was fixed under F-029 in pass 005. |
| F-026 | 004 | fixed | Closed in pass 005. The headers now also list DEC-013 as decided. |
| F-027 | 004 | fixed | Closed in pass 005. Flow 7, VER-107 and ADR-012 are unchanged in v006. |
| F-028 | 004 | fixed | Closed in pass 005. "Existing logging and access rules" is unchanged. |
| F-029 | 004 | fixed | Closed in pass 005. "Web tip list title and date" is unchanged. |
