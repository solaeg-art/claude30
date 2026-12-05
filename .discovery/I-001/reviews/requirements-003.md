# Review - requirements pass 003

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 003
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v003
Candidate-hash: sha256:1d3ca12f49c0603a6b6a4c29bd6f18aa3923ad06deb1a69e6048910d0a693d18
Inputs: .discovery/I-001/baselines/requirements/v003/ (MANIFEST.md, artifacts/00-brief.md, 01-stakeholders.md, 02-requirements.md, artifacts/evidence/SRC-025, 029, 030); .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; .discovery/pex.config; reviews/requirements-001.md and requirements-002.md. The aggregate hash is the one given in the dispatch; the reviewer has no shell and could not recompute it (per-file hashes are in the bundle MANIFEST.md). Drafts, the live initiative MANIFEST.md and author reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-024 - [medium] Nobody is named who can run the new site's backups, restores and log deletion
- Where: 02-requirements.md NFR-005, VER-015, CON-006, BR-002, Exceptions rows "The public blog site is rebuilt, moved or fails" and "Technical logs with reader addresses are not deleted within 7 days"; Target process step 6; 01-stakeholders.md Stakeholder map; CLAUDE.md (owner is non-technical, works from a tablet).
- Problem: option 3 makes I-001 a new, separately hosted public website. The requirements now depend on someone running it: weekly backups, restoring after a fault, deleting logs by hand when they are not removed in 7 days, keeping the host's settings in line with CON-006, and keeping the site's software up to date. The only person named is komy, who is non-technical, works alone from a tablet, and has no PC (NFR-002). The fallbacks "komy deletes them by hand" and "from the latest weekly backup" name no one who can actually carry them out. Nothing says whether backups are automatic, who starts a restore, or who keeps the site secure and updated. No stakeholder row covers the site's operator, and no risk covers the burden or cost of running a second website.
- Why it matters: these are business decisions about who operates the site and what komy can do alone, not design details. Without them, Gate 3 would have to decide whether everything must be fully automatic and hands-off, or assume a technical operator who does not exist. RISK-013 and RISK-016 rely on these fallbacks.
- Requested change: ask the sponsor and product-owner who operates the public blog site. That means who runs and checks backups, who restores, who deletes logs, and who keeps the site updated. Ask also whether each of these must be automatic, or doable by komy from a tablet. Record the answers as requirements or stakeholder rows. Correct the two exception rows. If running the site is a burden komy accepts, add a risk with its owner.

### F-025 - [medium] The no-fee, no-money-path and no-integration guardrails are not shown to bind or be checked on the new site
- Where: 02-requirements.md CON-001, CON-002, VER-005 (Environment "the execution repository"), VER-012, RISK-003; 00-brief.md OUTCOME-001 Guardrail, "Automated rules that already guard the existing platform"; pex.config handoff_consumption=git-reference.
- Problem: CON-002's build checks guard the existing repository, and VER-005 runs the existing suite on "the execution repository". The public blog site is described as separate, but nothing says whether it lives in that repository or elsewhere. That choice is rightly a Gate 3 matter. But the requirements do not say that CON-002's rules (no fee, no payment, SMS-provider, credit-bureau or messaging-app integration) bind the new site's own code and settings. No verification covers the new site against them either. VER-012 covers content only, and VER-005 covers only the existing platform. RISK-003 still reasons about the existing platform's templates.
- Why it matters: the outcome guardrail says no fee, payment or messaging-app integration appears. As written, it would be verified only on code the initiative does not change. If Gate 3 puts the site in a new repository or hosting setup, the guardrail goes unchecked there, and the planner would have to decide whether the old checks apply.
- Requested change: state that CON-002 (and the bilingual rule, if it is meant to) binds the public blog site wherever it lives. Add or widen a verification so the site itself is checked against it, whatever Gate 3 decides about where the code lives. Update RISK-003 to match.

### F-026 - [low] VER-012 and some oracles no longer match the supplier list, and the picture-consent confirmation is unverified
- Where: 02-requirements.md VER-012 (Method "names a supplier registered in group buying"; Evidence-owner "product-owner for the manual check"), BR-006 oracle, FR-016 oracle, FR-005 Statement, FR-015, VER-002, VER-004.
- Problem: BR-006 and FR-016 now check against komy's back-office list. VER-012's method still checks against "a supplier registered in group buying", which the separate site cannot see (remnant of F-017). VER-012 names a product-owner manual check but describes none. A video's spoken content cannot be checked automatically for supplier names, so FR-016's "an item naming a listed supplier cannot be approved" holds only for text. FR-015 says komy confirms at approval that every recognisable person agreed. But FR-005 lists only three confirmations, and no VER checks the consent confirmation (VER-002 checks only location data).
- Why it matters: a tester following VER-012 would check against data that does not exist on the site, and one confirmation that the risk treatment for RISK-017 depends on has no check.
- Requested change: align VER-012's method with the list in FR-016. Say that videos are checked for supplier names manually by komy (and update RISK-008). Add the picture-consent confirmation to FR-005 or to a VER.

### F-027 - [low] CON-004 says "no real personal data" while allowing pictures of people who agreed
- Where: 02-requirements.md CON-004, BR-002, FR-015, Open items Q-050; 00-brief.md Profile recommendation (customer data), Non-goals ("public blog site, which holds no personal data").
- Problem: a recognisable face is personal data even with the person's agreement. Reader internet addresses in 7-day logs and komy's own sign-in details are also personal data held by the site. If Q-050 is answered "record the agreement on the site", the site would also hold consent records. CON-004 and the non-goal still say the site holds "no real personal data", and the profile reasoning rests on that.
- Why it matters: the statement is broader than the decisions behind it. Q-051 (privacy handling for the site) is classed non-blocking partly because the site is said to hold no personal data.
- Requested change: reword CON-004 and the non-goal to name exactly what personal data the site may hold: consented pictures, 7-day logs and komy's own account. Note in Q-050 that the answer must stay within CON-004. Let the sponsor see the corrected list when confirming the profile.

### F-028 - [low] Naming and evidence remnants (remainder of F-016 and F-021)
- Where: 02-requirements.md FR-001 and FR-002 ("The platform shows"), FR-003 ("the platform stores"), FR-013 ("the platform's pages"), CON-002 ("allowed on the academy pages"), RISK-013 ("Evidence about the public blog site (SRC-025)"); 01-stakeholders.md Source register row SRC-029 ("no evidence record yet"); SRC-025 (describes the Droplet test copy).
- Problem: four must requirements still say the platform shows or stores things, which, read literally, contradicts CON-001 (the platform does not change). CON-002 limits YouTube to academy pages, while CON-005 and Q-029 allow blog posts too. RISK-013 calls SRC-025 evidence about the public blog site, but SRC-025 describes the Droplet deploy files. The SRC-029 register row says no evidence record exists, but artifacts/evidence/SRC-029.md is in the bundle.
- Why it matters: this is minor, but a planner reading FR-001 alone could think the existing platform gets new pages.
- Requested change: use "the public blog site" in FR-001, FR-002, FR-003 and FR-013. Bring CON-002 in line with CON-005. Correct RISK-013's description of SRC-025 and the SRC-029 register row.

### F-029 - [low] Eight decisions rest on a blanket "all suggestions" acceptance
- Where: 01-stakeholders.md Source register row SRC-030 (medium); SRC-030 Analysis and Conflicts; 02-requirements.md BR-003, BR-005, FR-014, FR-015, FR-016, NFR-005, CON-006 (Q-042 to Q-049).
- Problem: SRC-030 records that the owner's only words were "all suggestions" and "all suggestions, close leftovers". It also records that the researcher could not confirm the MANIFEST texts match what komy was shown. These answers set the publishing security model, the host criterion, the backup rule, the picture rule and the privacy note.
- Why it matters: the requirements present these as komy's decisions. The evidence shows komy accepted the lead's framing in a block, so komy may not have weighed each choice.
- Requested change: at the Gate 2 approval, read Q-042 to Q-049 back to komy one at a time, in plain words, as the answers now stand in the requirements. Or record in the candidate that the approval covers each one explicitly. No rewording of the requirements is needed if komy confirms.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. Still holds under option 3: the public blog site is separate, so the launch preconditions and CON-004 no longer clash (BR-001, CON-004). |
| F-002 | 001 | fixed | Closed in pass 002; separate web approval still applies, with hand copying (Q-043). |
| F-003 | 001 | fixed | Closed in pass 002; BR-002, NFR-003 and CON-006 cover every log on the new site's host. |
| F-004 | 001 | fixed | Closed in pass 002. |
| F-005 | 001 | fixed | Closed in pass 002; the visit definition has since changed (Q-033), and RISK-005 is updated. |
| F-006 | 001 | fixed | Closed in pass 002; the note has no link (Q-049). |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. |
| F-009 | 001 | fixed | Closed in pass 002. |
| F-010 | 001 | fixed | Closed in pass 002. |
| F-011 | 001 | fixed | Closed in pass 002; remnants carried as F-021, then F-028. |
| F-012 | 001 | fixed | Closed in pass 002. |
| F-013 | 001 | fixed | Closed in pass 002; CON-001 and GOAL-001 still share wording. |
| F-014 | 002 | fixed | Q-042: only komy publishes, with a password plus an authenticator code, and no one else holds access (BR-003, VER-003, RISK-015). Account recovery is reasonably left to Gate 3. Who operates the site is raised as F-024. |
| F-015 | 002 | fixed | Q-033 drops the reload rule, so nothing has to recognise a returning browser (FR-010, VER-011, RISK-005). |
| F-016 | 002 | fixed | Option 3 removes the Droplet question, and "the public blog site" is defined. Leftover "platform" wording is raised as F-028. |
| F-017 | 002 | fixed | Q-044 and FR-016 give the check a list on the site. VER-012's leftover wording and the video gap are raised as F-026. |
| F-018 | 002 | fixed | CON-006 (Q-045) makes the host's retention a Gate 3 selection criterion, verified in VER-002. Whether the hand-deletion fallback can be carried out is raised as F-024. |
| F-019 | 002 | fixed | NFR-005, VER-015 and RISK-016 (Q-046) require survival of a rebuild and a weekly backup. Who runs them is raised as F-024. |
| F-020 | 002 | fixed | The OUTCOME-001 guardrail now bans building measurements only, matching Q-021. |
| F-021 | 002 | fixed | The SRC-028 row is corrected. The candidate records that the earlier Q-019 and Q-024 answers survive in commit fb77912. SRC-030 confirms the Q-020, Q-028, Q-038 and Q-039 closings quote their replaced answers. The new SRC-029 row lag is raised as F-028. |
| F-022 | 002 | fixed | Q-047, FR-015, CON-004 and RISK-017 are recorded. The CON-004 wording is raised as F-027, and the unverified consent confirmation as F-026. |
| F-023 | 002 | fixed | FR-014 adds the privacy note, and FR-012 now names the page. The privacy-handling part is recorded as Q-051, non-blocking. That classification holds only if the answer cannot add build scope; see F-027. |
