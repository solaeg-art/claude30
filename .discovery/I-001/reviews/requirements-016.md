# Review - requirements pass 016

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 016
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v016
Candidate-hash: sha256:19328b7ca21fede10cb9881784705156af1de029bb064c3bf81e4eb195a45516
Inputs: .discovery/I-001/baselines/requirements/v016/ (MANIFEST.md; artifacts/02-requirements.md in full; artifacts/00-brief.md non-goals, GOAL-001 and OUTCOME-001; artifacts/01-stakeholders.md existing-parties row and source register; evidence SRC-050, SRC-053 and SRC-054, which are new to this bundle; evidence SRC-052, unchanged, for the menu and style rules); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/SYSTEM.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; reviews/requirements-014.md (F-061 text) and requirements-015.md and, through their closure tables, the earlier passes; baselines/requirements/v015/MANIFEST.md, used only to compare per-file hashes. Between v015 and v016 only 00-brief.md, 01-stakeholders.md and 02-requirements.md changed, and SRC-050, SRC-053 and SRC-054 were added; SRC-001 to SRC-049, SRC-051 and SRC-052 have the same hashes as in v015. The aggregate hash is the one given in the dispatch; the reviewer has no shell and could not recompute it. Drafts, the live initiative MANIFEST.md, later-gate baselines and the author's reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-066 - [medium] The no-worse guardrail only protects the pages the menu links to, but the bar and menu change on every signed-in page, and the intended fix puts a fixed bottom menu on tablet screens
- Where: 02-requirements.md CON-001 Statement bounds (a), (b) and (f); VER-005 Method; evidence SRC-052 (templates/web/_styles.html lines 28, 29 and 32).
- Problem: Bounds (a) and (b) let the layout of the shared bar and menu change "on every signed-in page" for every role. Guardrail (f), the rule that keeps existing pages "no worse", applies only "on each page that role's pre-initiative menu items (d) link to and on the authenticator-code page". It does not apply to any other signed-in page that helpers, suppliers, pickup agrovets or komy use, such as pages opened from a menu page (record details, forms). This is a limit on the rule itself, not only on the test sample. The risk is concrete. SRC-052 shows the phone bottom menu is fixed to the bottom of the screen (`.bnav{position:fixed;...bottom:0}`). Below 760 pixels every page keeps extra space at the bottom so the menu does not cover content (`main{... padding:1rem 1rem 6.5rem}`). From 760 pixels that space drops to 3rem and the bottom menu is hidden. Q-085's intended fix shows the bottom menu on tablet-sized screens too (768 pixels). If the bottom space is not widened as well, the fixed menu can sit over the last control on a page, for example a form's submit button. On a page the menu does not link to, that would break nothing in CON-001 and VER-005 would not catch it.
- Why it matters: F-061 asked for a guardrail so that the changed bar and menu do not hide or overlap any control on existing roles' pages. The people this protects are real users whose representative is still unassigned and who have "not yet" been consulted (01-stakeholders.md). A covered submit button on a helper's or supplier's form is the kind of harm the guardrail exists to prevent, and the narrowed rule lets it through.
- Requested change: Make guardrail (f) apply to every signed-in page that shows the shared bar and menu, for every role, at 320 and 768 pixels. Keep the check in VER-005 to a named sample if a full check is not practical, but say which pages are in the sample. Include at least one page per role that is not a menu destination and ends in a control at the bottom of the page, such as a form. Name the sample's limit openly.

### F-067 - [low] SRC-050 is newly cited but has no source register row, and it backs the "0fcc222 carries TASK-001 to TASK-008" claim only in passing
- Where: 02-requirements.md CON-001 Statement and Source ("SRC-050 (Base-sha 0fcc222 carries TASK-001 to TASK-008)"), Rework of review 015 row F-063; 01-stakeholders.md Source register (rows go from SRC-049 to SRC-051); evidence SRC-050 Location.
- Problem: SRC-050 joins the requirements bundle in v016 and CON-001 cites it, but the source register has no SRC-050 row, so it has no recorded confidence or caveat in the stakeholder map. Earlier passes required every cited record to have a matching register row (F-044, F-046, F-048). The content is also thin for this use. SRC-050 is about alert de-duplication, komy's read scope and the tip title field. The only support for "0fcc222 carries TASK-001 to TASK-008" is a phrase in its Location field ("several merges after caa931d: TASK-001 to TASK-008"). That phrase has no quotation and no analysed claim, and it rests on the lead's report. SRC-053 claim 6 directly supports the narrower fact the candidate needs: 0fcc222 adds the "Learn" menu items to `_nav.html`.
- Why it matters: The fix for F-063 no longer depends on this claim, because caa931d8 is now the only comparison point. That is why this is low. Still, a cited source with no register row, and a claim resting on a parenthetical, are the evidence gaps this gate has closed before.
- Requested change: Add an SRC-050 register row whose confidence and caveats match the record. Either cite SRC-053 for the point that 0fcc222 already holds I-001 build work, or describe the SRC-050 support as the lead's report, so that the claim is no stronger than its evidence.

Checks made on the changes since v015, not raised as findings:
- One comparison point. CON-001 (b) to (f), VER-005 and the brief's non-goal compare only with caa931d8 and say why 0fcc222 is never used. SRC-053 records the repository's origin as github solaeg-art/kenya-poultry (the lead's report). The local clone's sync with GitHub is not shown, but that does not matter: the comparison is with a fixed commit.
- (d) now lists the pre-initiative items per role from SRC-053's measured menus, matching SRC-052 minus the four "Learn" lines. That the icons are unchanged is inferred from the `_nav.html` diff being +4 lines only (SRC-053 claim 6), which is sound.
- The overflow claim is now measured at caa931d8 (SRC-053, medium) and attributed to the lead. The candidate states the lead's conflict of interest, the two different run setups, and what was not measured for helper, supplier and pickup at 0fcc222. komy's Q-087 read-back (SRC-054) matches SRC-053's figures, and CON-001's Rationale says what the read-back left out.
- (d) and VER-005 no longer fix the new tab's label, icon, position or address. Those are left to design (Gate 4), and BR-001 and VER-013 still require the tab.
- The existing parties' representative is still unassigned and "not yet" consulted. The candidate says so openly. The approver should see this next to F-066.
- Every RISK Treatment still awaits acceptance. This verdict accepts no risk.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002; still holds. |
| F-002 | 001 | fixed | Closed in pass 002; still holds. |
| F-003 | 001 | fixed | Closed in pass 002; still holds. |
| F-004 | 001 | fixed | Closed in pass 002. |
| F-005 | 001 | fixed | Closed in pass 002. |
| F-006 | 001 | fixed | Closed in pass 002; FR-009's wording rule is unchanged. |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. |
| F-009 | 001 | fixed | Closed in pass 002. |
| F-010 | 001 | fixed | Closed in pass 002. |
| F-011 | 001 | fixed | Closed in pass 002; the brief's brownfield baseline (caa931d8) is now the single comparison point in CON-001. |
| F-012 | 001 | fixed | Closed in pass 002. |
| F-013 | 001 | fixed | Closed in pass 002. |
| F-014 | 002 | fixed | Closed in pass 003. |
| F-015 | 002 | fixed | Closed in pass 003. |
| F-016 | 002 | fixed | Closed in pass 003. |
| F-017 | 002 | fixed | Closed in pass 003. |
| F-018 | 002 | fixed | Closed in pass 003. |
| F-019 | 002 | fixed | Closed in pass 003. |
| F-020 | 002 | fixed | Closed in pass 003. |
| F-021 | 002 | fixed | Closed in pass 003. |
| F-022 | 002 | fixed | Closed in pass 003. |
| F-023 | 002 | fixed | Closed in pass 003. |
| F-024 | 003 | fixed | Closed in pass 004. |
| F-025 | 003 | fixed | Closed in pass 004. |
| F-026 | 003 | fixed | Closed in pass 004. |
| F-027 | 003 | fixed | Closed in pass 004. |
| F-028 | 003 | fixed | Closed in pass 004. |
| F-029 | 003 | fixed | Closed in pass 004. |
| F-030 | 004 | fixed | Closed in pass 005. |
| F-031 | 004 | fixed | Closed in pass 005. |
| F-032 | 004 | fixed | Closed in pass 005. |
| F-033 | 004 | fixed | Closed in pass 005. |
| F-034 | 004 | fixed | Closed in pass 005. |
| F-035 | 004 | fixed | Closed in pass 005. |
| F-036 | 005 | fixed | Closed in pass 006. |
| F-037 | 005 | fixed | Closed in pass 006. |
| F-038 | 005 | fixed | Closed in pass 006. |
| F-039 | 005 | fixed | Closed in pass 006. |
| F-040 | 005 | fixed | Closed in pass 006. |
| F-041 | 006 | fixed | Closed in pass 007. |
| F-042 | 006 | fixed | Closed in pass 007. |
| F-043 | 006 | fixed | Closed in pass 007. |
| F-044 | 006 | fixed | Closed in pass 007. |
| F-045 | 007 | fixed | Closed in pass 008. |
| F-046 | 007 | fixed | Closed in pass 008. |
| F-047 | 007 | fixed | Closed in pass 008. |
| F-048 | 008 | fixed | Closed in pass 009. The new SRC-053 and SRC-054 register rows match their records (medium). The missing SRC-050 row is raised separately as F-067. |
| F-049 | 008 | fixed | Closed in pass 009. |
| F-050 | 008 | fixed | Closed in pass 009. |
| F-051 | 008 | fixed | Closed in pass 009. |
| F-052 | 009 | fixed | Closed in pass 010. |
| F-053 | 009 | fixed | Closed in pass 010. |
| F-054 | 010 | fixed | Closed in pass 011. |
| F-055 | 011 | withdrawn | Withdrawn in pass 012 only so that it could be restated as F-056; its substance is fixed under F-056. |
| F-056 | 012 | fixed | Closed in pass 013; VER-013 unchanged. |
| F-057 | 012 | fixed | Closed in pass 013; SRC-049 unchanged. |
| F-058 | 012 | fixed | Closed in pass 013; NFR-002 and VER-007 widths unchanged. |
| F-059 | 012 | fixed | Closed in pass 013; the 768-pixel width is unchanged. |
| F-060 | 014 | fixed | Closed in pass 015; (d) now lists the menu items from the pre-initiative SRC-053 measurement. |
| F-061 | 014 | fixed | Closed in pass 015. The guardrail's limit to menu-linked pages is raised as a new finding, F-066. |
| F-062 | 014 | fixed | Closed in pass 015; (e) also cites SRC-053 for the shared base layout and styles being unchanged between caa931d8 and 0fcc222. |
| F-063 | 015 | fixed | Every "as today", "unchanged" and "no worse" in CON-001 and VER-005 now compares with caa931d8 only, the pre-initiative base SHA in the brief. The relation to the execution clone is recorded (SRC-053, the lead's report). The candidate says 0fcc222 already holds I-001 work and is never used for comparison. (d) lists the items each role had before I-001 and names "Learn" as the new tab. |
| F-064 | 015 | fixed | The "predates" claim is now backed by the lead's measurement at caa931d8 (SRC-053, medium), with its caveats and conflict stated. The candidate records that the new tab made komy's 768-pixel overflow worse and that the other roles were not measured at 0fcc222. komy reconfirmed the choice after the read-back (Q-087, SRC-054), and the read-back's omissions are disclosed in CON-001's Rationale. |
| F-065 | 015 | fixed | "Unchanged" in (d) now covers only the items that existed before I-001. The new tab's label, icon, place and address are left to design, and VER-005 no longer checks them. |
