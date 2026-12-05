# Review - requirements pass 017

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 017
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v017
Candidate-hash: sha256:dadaef86f87ffa1ed02f386fc4929e2fc80b8f21eaae9cb8d9adc7654c969259
Inputs: .discovery/I-001/baselines/requirements/v017/ (MANIFEST.md; artifacts/02-requirements.md in full; artifacts/00-brief.md non-goals and OUTCOME-001 guardrail; artifacts/01-stakeholders.md existing-parties row and source register rows SRC-039 to SRC-054; evidence SRC-050); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; reviews/requirements-016.md and, through its closure table, the earlier passes; baselines/requirements/v016/MANIFEST.md, used only to compare per-file hashes. Between v016 and v017 only 01-stakeholders.md and 02-requirements.md changed. 00-brief.md and every evidence record (SRC-001 to SRC-043, SRC-048 to SRC-054) have the same hashes as in v016. The aggregate hash is the one given in the dispatch. The reviewer has no shell and could not recompute it. .discovery/_toolkit/SYSTEM.md was named in the dispatch but was not needed for this pass's delta and was not re-read. Drafts, the live initiative MANIFEST.md, later-gate baselines and the author's reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: PASS
Residual-risks: none

## Findings

No new findings.

Checks made on the changes since v016, not raised as findings:
- F-066. CON-001 (f) now applies at 320 and 768 pixels to every signed-in page that shows the shared bar and menu, for every role. That includes pages opened from menu pages, such as record details and forms, and the authenticator-code page. "Never cover a control" now means every control can be scrolled into view with no bar or menu over it, which catches the fixed bottom menu sitting over a submit button (SRC-052). VER-005 names its sample. It covers each role's pre-initiative menu destinations, the authenticator-code page, and at least one page per role that the menu does not link to and that ends in a form with a button. It also checks the last control on each sampled page with the page scrolled to the bottom. The sample's limit is stated openly. The brief's non-goal ("every role's existing pages left no worse") matches the wider rule.
- F-067. The new SRC-050 register row matches its record. Confidence is medium on both, and the caveat states that the researcher had no shell. The row describes the "TASK-001 to TASK-008" phrase as the lead's report, given without quotation or analysis. CON-001 now rests "0fcc222 already holds I-001 build work" on SRC-053 (the Learn items, from the lead's git diff). It cites SRC-050 only as "the lead's report ... not analysed there". The claim is no stronger than its evidence.
- The rework rows for reviews 014 and 015 still describe (f) and (d) as they stood when those rows were written. Those rows are history. The live rule is in CON-001 and VER-005, so this does not contradict anything.
- VER-005's comparison with "the same page at the same width at caa931d8" requires the tester to render the platform at caa931d8 as well as at the build under test. The Environment line says only "continuous test run on the execution repository". A planner can derive the extra render from the Method without making a business decision. It is noted here for Gate 6.
- At 1280 pixels, (c) keeps the bar and menu as at caa931d8, plus the new tab. SRC-053 found no overflow at 1280 before I-001, and komy's widest measured bar after the new tab is 1037 pixels. Leaving the no-worse guardrail out at 1280 therefore leaves no visible gap.
- These points from pass 016 still stand, and the approver should see them. No one has yet been assigned to speak for the existing parties (helpers, suppliers, pickup agrovets), and they have "not yet" been consulted (01-stakeholders.md). The new tab's effect on the bar for helper, supplier and pickup at 0fcc222 is unmeasured. The candidate says so in CON-001's Rationale, and the Q-087 read-back did not mention it.
- No risk acceptance is recorded yet: every RISK Treatment says it awaits acceptance with pex.sh risk accept. This PASS accepts no risk and is not the approval.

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
| F-006 | 001 | fixed | Closed in pass 002; FR-009's wording rule unchanged. |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. |
| F-009 | 001 | fixed | Closed in pass 002. |
| F-010 | 001 | fixed | Closed in pass 002. |
| F-011 | 001 | fixed | Closed in pass 002; caa931d8 remains the single comparison point in CON-001. |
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
| F-048 | 008 | fixed | Closed in pass 009; the SRC-050 register row now also exists (see F-067). |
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
| F-059 | 012 | fixed | Closed in pass 013; the 768-pixel width unchanged. |
| F-060 | 014 | fixed | Closed in pass 015; (d) unchanged. |
| F-061 | 014 | fixed | Closed in pass 015; its narrowing is resolved by F-066. |
| F-062 | 014 | fixed | Closed in pass 015; (e) unchanged. |
| F-063 | 015 | fixed | Closed in pass 016; caa931d8 is still the only comparison point. |
| F-064 | 015 | fixed | Closed in pass 016; CON-001's Rationale unchanged. |
| F-065 | 015 | fixed | Closed in pass 016; (d) and VER-005 still leave the new tab's label, icon, place and address to design. |
| F-066 | 016 | fixed | CON-001 (f) now covers every signed-in page showing the shared bar and menu, for every role, at 320 and 768 pixels, including non-menu pages such as record details and forms. "Cover no control" is defined as every control scrollable into view without the bar or menu over it. VER-005 names its sample: menu destinations, the authenticator-code page, and at least one non-menu form page per role, or a record saying the role has none. It checks the last control with the page scrolled to the bottom against the fixed bottom menu, and it states the sample's limit. |
| F-067 | 016 | fixed | An SRC-050 register row now exists and matches its record (medium, no-shell caveat). It labels "TASK-001 to TASK-008" as the lead's report, without quotation or analysis. CON-001 rests the point that 0fcc222 holds I-001 work on SRC-053 and cites SRC-050 only as the lead's report. |
