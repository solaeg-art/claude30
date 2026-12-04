# Review - requirements pass 014

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 014
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v014
Candidate-hash: sha256:8ac5ec0c045e414fe291f85c2a4a0aadd68a0bca3e547485228bc4668cb02271
Inputs: .discovery/I-001/baselines/requirements/v014/ (MANIFEST.md; artifacts/02-requirements.md status note, rework tables, NFR-002, CON-001, VER-005 and VER-007; artifacts/00-brief.md non-goals, GOAL-001 and OUTCOME-001; artifacts/01-stakeholders.md existing-parties row, "Add-on" glossary row and register rows SRC-039 to SRC-051; artifacts/evidence/SRC-051.md, which is new); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; reviews/requirements-013.md and, through its closure table, the earlier passes; baselines/requirements/v013/MANIFEST.md, used only to compare per-file hashes. Between v013 and v014 only 00-brief.md, 01-stakeholders.md and 02-requirements.md changed, and SRC-051 was added; every evidence record SRC-001 to SRC-049 has the same hash. The aggregate hash is the one given in the dispatch; the reviewer has no shell and could not recompute it. Drafts, the live initiative MANIFEST.md, later-gate baselines and the author's reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-060 - [medium] The new exception's "same items and labels at every width" rule may contradict the fix komy picked, and its baseline is undefined
- Where: 02-requirements.md CON-001 Statement, bounds (b) and (d); VER-005 Method ("at every width each role's menu items, labels and destinations ... are unchanged"); evidence SRC-051 (Q-085 question text: "On phones the app already shows the menu as a row of icons at the bottom of the screen").
- Problem: CON-001 names komy's Q-085 pick, "the existing phone-style bottom menu on tablet-sized screens as well", as the intended fix, and (d) plus VER-005 require each role's menu items and labels to be unchanged at every width. The only description of that phone menu in the candidate is the lead's "a row of icons". The candidate does not establish whether today's phone bottom menu shows text labels, or carries every item the top menu carries for each role (komy, helper, supplier, pickup agrovet). If it is icon-only or holds a subset, then at 768 pixels the picked fix removes visible labels or items compared with today's 768-pixel top menu, and fails (d) and VER-005 as written. VER-005 also does not say what "unchanged" is compared against at 320 and 768 pixels (today's rendering at the same width, or today's computer menu), nor whether "label" means visible text or the link's accessible name.
- Why it matters: either the owner's chosen fix breaks the rule written to permit it, or the planner and tester must guess what "labels unchanged" means. Both are business decisions the execution team must not invent.
- Requested change: record what the existing phone bottom menu shows (visible text or icons only, and which items for each role), with evidence. Then make (d) and VER-005 say exactly what must stay the same at 320 and 768 pixels and what it is compared with. If that menu drops visible labels or items, put that to komy as a decision rather than resolving it in the wording.

### F-061 - [medium] CON-001 says the exception exists so "every signed-in page fits", but nothing checks other roles' existing pages after the change
- Where: 02-requirements.md CON-001 Statement bound (b) and Rationale; VER-005 Method; VER-007 Method; NFR-002 Measure; 01-stakeholders.md existing-parties row.
- Problem: the exception changes the bar and menu on every signed-in page for every role, and at 768 pixels it adds a bottom menu where existing parties have never had one. Bound (b) states the purpose as "every signed-in page fits the screen with no sideways scrolling" at 320 and 768 pixels. But VER-007 checks only komy's publishing steps. VER-005 checks the bar and menu only at 1280 pixels, plus item invariance. The existing tests run unchanged, and nothing shows they run at narrow widths. Two things are left unclear. First, is fitting at 320 and 768 pixels a requirement for helper, supplier and pickup-agrovet pages, or only a limit on what the exception allows? Second, nothing guards against the new tablet-width layout making those pages worse, for example a fixed bottom menu covering a form's submit control, or the bar still overflowing. The existing parties are real production users whose stakeholder row reads "not yet" consulted.
- Why it matters: a change explicitly allowed to touch every real user's signed-in page has no check on the people most exposed to it. "Fits every signed-in page" also reads as a promise that no verification node backs.
- Requested change: say whether the fit at 320 and 768 pixels must hold for existing roles' signed-in pages. If it must, verify it. If it need not, narrow (b)'s wording to match. Either way, add a guardrail with a check that at 320 and 768 pixels the changed bar and menu do not hide or overlap any control on existing roles' pages, and do not add sideways scrolling that is not there today.

### F-062 - [low] Factual claim about the authenticator-code page has no cited evidence
- Where: 02-requirements.md CON-001 Statement bound (e): "the authenticator-code page, which already shows the signed-in top bar, is covered".
- Problem: this statement about the code at base SHA decides whether a sign-in step falls inside the exception. It cites no evidence record, and SRC-051 does not mention it.
- Why it matters: if the claim is wrong, the exception's edge is misplaced. A sign-in page could then change without permission, or be wrongly left out.
- Requested change: cite evidence for the claim (for example the T-008 run or a repository read at caa931d8), or mark it as an assumption.

Checks made on the changes since v013, not raised as findings:
- SRC-051 keeps komy's four picked labels apart from the lead's texts. Its medium confidence matches the register row. It honestly notes that the pixel figures, the "Find all, then fix" pick and the question texts rest on the lead's dispatch. The SRC-051 register row also corrects the scope question's omission of the Q-054 log-settings exception.
- CON-001's new exception matches the option komy picked ("Change the rule properly"). The brief's non-goal, OUTCOME-001's guardrail, the existing-parties row and the "Add-on" glossary row all list it. The Q-086 article cards are placed in the new content back-office pages, which Q-052 already allows. This agrees with the Q-086 question text ("the list of written articles").
- NFR-002's "complete step" tolerance is checkable. It quotes the lead-written texts and says they are the lead's.
- GOAL-001 (owning gate 1) still states "without changing the existing platform's ..." with no exceptions, as it did through earlier passes. This pass does not reopen it.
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
| F-011 | 001 | fixed | Closed in pass 002; the brief changed only in the non-goal and OUTCOME-001 guardrail, which now list the new exception. |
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
| F-029 | 003 | fixed | Closed in pass 004; the new picks have their own record (SRC-051). |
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
| F-048 | 008 | fixed | Closed in pass 009; the new SRC-051 register row matches its record (medium); SRC-001 to SRC-049 have the same hashes as in v013. |
| F-049 | 008 | fixed | Closed in pass 009. |
| F-050 | 008 | fixed | Closed in pass 009. |
| F-051 | 008 | fixed | Closed in pass 009. |
| F-052 | 009 | fixed | Closed in pass 010. |
| F-053 | 009 | fixed | Closed in pass 010. |
| F-054 | 010 | fixed | Closed in pass 011. |
| F-055 | 011 | withdrawn | Withdrawn in pass 012 only so that it could be restated as F-056; its substance is fixed under F-056. |
| F-056 | 012 | fixed | Closed in pass 013; VER-013 unchanged. |
| F-057 | 012 | fixed | Closed in pass 013; SRC-049 unchanged. |
| F-058 | 012 | fixed | Closed in pass 013; the widths in NFR-002 and VER-007 are unchanged. |
| F-059 | 012 | fixed | Closed in pass 013; the 768-pixel width is unchanged. |
