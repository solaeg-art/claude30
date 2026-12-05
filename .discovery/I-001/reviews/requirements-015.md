# Review - requirements pass 015

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 015
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v015
Candidate-hash: sha256:5ccafef6c0b2f3baf1b654ac2a266a7898b3f9d880bff784342a5f86a0d21347
Inputs: .discovery/I-001/baselines/requirements/v015/ (MANIFEST.md; artifacts/02-requirements.md in full; artifacts/00-brief.md brownfield baseline and non-goals; artifacts/01-stakeholders.md existing-parties row, "Add-on" glossary row and register rows SRC-039 to SRC-052; artifacts/evidence/SRC-052.md, which is new; artifacts/evidence/SRC-032.md, unchanged, for comparison with SRC-052); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/SYSTEM.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; reviews/requirements-014.md and, through its closure table, the earlier passes; baselines/requirements/v014/MANIFEST.md, used only to compare per-file hashes. Between v014 and v015 only 00-brief.md, 01-stakeholders.md and 02-requirements.md changed, and SRC-052 was added; every evidence record SRC-001 to SRC-051 has the same hash. The aggregate hash is the one given in the dispatch; the reviewer has no shell and could not recompute it. Drafts, the live initiative MANIFEST.md, later-gate baselines and the author's reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-063 - [high] Two different "base SHAs", and the one used for the menu comparison seems to already contain this initiative's own "Learn" tab
- Where: 02-requirements.md CON-001 Statement bounds (d) and (f) ("as read from the repository at Base-sha 0fcc222", "at Base-sha 0fcc222") and the same node's last sentences ("Every test and build check that passes at base SHA caa931d8"); VER-005 Method (test suite "from base SHA caa931d8", menu and (f) comparisons "at Base-sha 0fcc222"); 00-brief.md "Brownfield baseline" (base SHA caa931d839459d1e98657627053669b0752766c0, repository github solaeg-art/kenya-poultry); evidence SRC-052 Location (working tree /home/user/nakuru-poultry-platform, "which the lead reports is at main 0fcc222 ... (= MANIFEST Base-sha)"); evidence SRC-032 Location (templates/web/_nav.html lines 1-17 at caa931d8).
- Problem: The candidate now names two base commits. The brief, the existing-test rule in CON-001 and VER-005, and every earlier repository record use caa931d8. CON-001 (d), (f) and VER-005's menu checks use 0fcc222. The only support for 0fcc222 being "the Base-sha" is the lead's report, quoted in SRC-052. The researcher did not check it. The candidate does not say how the two commits relate. The evidence suggests 0fcc222 is later and already contains I-001 build work. At caa931d8, SRC-032 quotes _nav.html as lines 1-17. At 0fcc222, SRC-052 quotes lines 1-21, and the four extra lines are exactly a "Learn (/learn/sw/)" item for each role (lines 6, 12, 17, 20). That looks like the new menu tab that CON-001's first exception allows. So "the items it has today" in (d) is the menu after this initiative's own change, not today's production menu. More seriously, guardrail (f) says existing pages must be "no worse" than at 0fcc222. If 0fcc222 already holds I-001 changes, any harm those changes did to existing roles' pages becomes part of the baseline, and the guardrail cannot see it. The repository location also differs: a GitHub repository in the brief, a local folder with another name in SRC-052. Nothing says they are the same repository.
- Why it matters: The no-worse guardrail was added in answer to F-061 to protect real helpers, suppliers and pickup agrovets. A post-change baseline weakens it without anyone saying so. The planner and tester would also face two "today"s in one verification node and would have to pick one, which is a decision they must not invent.
- Requested change: Name one pre-initiative baseline commit for every "as today" and "no worse" comparison, with evidence that it is the commit the existing platform serves today (or the agreed brownfield baseline), and say how it relates to caa931d8 and the repository in the brief. If the base SHA has really moved (for example because earlier I-001 work was merged), record that and its reason in the candidate. Make sure the (d) list and the (f) baseline do not count I-001's own changes as "today". State which (d) item is the new tab and which items existed before.

### F-064 - [medium] The rationale says the top bar overflow "predates the blog and academy work", but the evidence does not show that, and komy chose the exception on that premise
- Where: 02-requirements.md CON-001 Rationale ("a problem that predates the blog and academy work"); evidence SRC-052 claims 2 and 3 and the lead-observed T-008 paragraph; evidence SRC-051 (komy's "Change the rule properly" pick).
- Problem: The only measurement of the overflow (to 1037 pixels at 768 pixels, "Sign out" to 356 pixels at 320 pixels) comes from the T-008 run on a test copy of the built work. It was taken with the "Learn" item present, which adds a sixth item to komy's and the helper's menu (see F-063). No record shows the bar overflowing at caa931d8, before the new tab existed. SRC-052 notes that nothing in the bar wraps or shrinks (no flex-wrap, brand white-space:nowrap), so one extra item could plausibly be what pushes the bar past 768 pixels. Neither direction is shown. If the new tab causes or worsens the overflow, then the problem was not inherited: I-001's own change caused it on every role's pages. The option komy picked, and the "no worse" framing, would then rest on a false premise.
- Why it matters: Agents must not present an assumption as a fact (SYSTEM.md non-negotiable 1; charter, "assumptions presented as facts"). komy's choice to widen CON-001, and the risk to existing parties, may look different if the new tab is the cause. In that case, other options such as a shorter label or a different place for the tab may stop being out of scope.
- Requested change: Either give evidence (a measurement or repository analysis at the pre-initiative baseline) that the bar already overflows at 768 and 320 pixels without the new tab, or mark the statement as an unverified assumption. If the new tab causes or worsens the overflow, put that fact to komy and record komy's answer before relying on SRC-051's pick.

### F-065 - [low] CON-001 (d) turns build choices for the new tab (label, icon, place in the menu, "/learn/sw/" address) into fixed requirements
- Where: 02-requirements.md CON-001 Statement bound (d) (the per-role lists ending "Learn (/learn/sw/)", "the same visible text label ..., icon and destination"); VER-005 Method.
- Problem: The new tab's label "Learn", its icon, its last place in each role's menu and its Swahili-language address /learn/sw/ come from code read at 0fcc222. No recorded answer from komy or Gate 3 decision covers them. The rest of the candidate leaves page structure and language handling to Gate 3, and FR-007 says the reader can choose either language. Bound (d) now requires these details to stay exactly as written, at every width, for every role, and VER-005 checks them.
- Why it matters: A rule meant to protect the existing menu now also fixes how the new feature looks and where it links, before design (charter: "solutions that pre-empt Gate 3"). A later design change, for example sending signed-in readers to their own language or renaming the tab, would break CON-001.
- Requested change: In (d), apply "unchanged" to the items that existed before I-001 only. Give the new tab's requirement separately (BR-001 and VER-013 already require that the tab exists for every role), and leave its label, icon, position and address to design unless komy decides them.

Checks made on the changes since v014, not raised as findings:
- SRC-052 supports the F-060 point well. Both menus include the same per-role partial, each label is visible text (the icon is aria-hidden), and the bottom menu shows below 760 pixels. The register row matches the record (medium). Its weaknesses are the commit and repository questions in F-063, not the template reading.
- CON-001 (b)'s narrowed wording no longer promises that every page fits. Whole-page fit is now only for NFR-002's publishing steps, and (f) gives existing roles a checkable guardrail ("every control can be scrolled into view without the bar or menu over it"; no new sideways scrolling). VER-005 checks it with one made-up account per role at 320 and 768 pixels. Only its baseline commit is in doubt (F-063).
- CON-001 (e) now cites SRC-052 claim 4 for the authenticator-code page. The T-008 observation is correctly attributed to the lead.
- The brief's non-goal now lists the menu bounds and the no-worse rule, consistent with CON-001.
- The existing parties' representative is still unassigned and they are "not yet" consulted. The candidate says so openly. This pass does not reopen it, but the approver should see it next to F-063 and F-064.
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
| F-011 | 001 | fixed | Closed in pass 002; the brief's brownfield-baseline provenance is unchanged (its relation to SRC-052's commit is raised as F-063). |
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
| F-048 | 008 | fixed | Closed in pass 009; the new SRC-052 register row matches its record (medium); SRC-001 to SRC-051 have the same hashes as in v014. |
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
| F-060 | 014 | fixed | SRC-052 records what the phone bottom menu shows: the same per-role list as the top tabs, with visible text labels. CON-001 (d) defines "label" as the words on screen, and VER-005 names what is compared at 320, 768 and 1280 pixels. Which commit counts as "today" is a new problem, raised as F-063. |
| F-061 | 014 | fixed | CON-001 (b) narrowed, guardrail (f) added, and VER-005 checks (f) for every role at 320 and 768 pixels. The baseline commit for "no worse" is raised as F-063. |
| F-062 | 014 | fixed | CON-001 (e) cites SRC-052 claim 4 (/komy/otp/ renders base.html with the actor set) and the lead-attributed T-008 run. |
