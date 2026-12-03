# Review - requirements pass 004

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 004
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v004
Candidate-hash: sha256:ad34c8b16f23801738c437e50c6ddaffe35cf13f9d9905a29ae8a3fcd610e69a
Inputs: .discovery/I-001/baselines/requirements/v004/ (MANIFEST.md, artifacts/00-brief.md, 01-stakeholders.md, 02-requirements.md, artifacts/evidence/SRC-025, SRC-031 to SRC-034); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; reviews/requirements-001.md, requirements-002.md and requirements-003.md. The aggregate hash is the one in the dispatch. The reviewer has no shell and could not recompute it; per-file hashes are in the bundle MANIFEST.md. Drafts, the live initiative MANIFEST.md and author reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-030 - [medium] "Launch" is not defined, and FR-004 contradicts the test copies
- Where: 02-requirements.md FR-004 Statement ("before launch no item appears at all"), BR-001 Statement and Acceptance-oracle, FR-001, FR-002 ("once the platform launches"), Target process steps 3 and 6, Exceptions row "The platform is not yet launched"; 00-brief.md Deployment constraints (production waits for LP-1 to LP-11), Q-030 option b.
- Problem: Option b makes "the platform launches" the moment the pages go public, and the moment the 3-month target window starts. The candidate never says what launch is. It could be the day production first serves real parties, the day LP-1 to LP-11 are all met, or a switch komy turns on (the platform already has pillar switches, SRC-013). It also does not say whether the pages need their own "go public" control. FR-004 says that before launch "no item appears at all". But BR-001, CON-004 and every VER need test copies to show made-up published items before launch, and BR-001's oracle says only "no real article". BR-001 does not list the platform launch, or the earlier initiative's launch preconditions, as a dependency.
- Why it matters: a planner could not tell whether to build a launch gate (a switch or date that hides the pages) or rely on production not existing yet. A tester reading FR-004 literally would fail every test copy. Readers get nothing until a launch that has no date, and this is not recorded as a dependency of the outcome.
- Requested change: ask the product-owner what event counts as "launch" for these pages, and whether the pages need their own go-public control or simply follow production. Make FR-004 say "no real item" (or limit it to production), as BR-001 does. Record the dependency on the platform's launch in BR-001 and OUTCOME-001.

### F-031 - [medium] The 7-day promise on the production host is neither evidenced nor verified, and it has no fallback
- Where: 02-requirements.md CON-006, BR-002, NFR-003, RISK-013 ("Production hosting logs were not checked"), VER-002 (Environment "test environment"), Exceptions row "Technical logs with reader addresses are not deleted within 7 days", FR-014; Re-derivation row Q-045; SRC-025, SRC-031.
- Problem: Under option b, the host is no longer something Gate 3 picks. It is "the platform's host (Kenya for production)". That phrase appears only in the lead's read-back (SRC-031), and no evidence names the production provider or its logs. SRC-025 covers only the Droplet test copy. VER-002 checks CON-006 in the test environment only, so nothing checks the production host, which is where real readers' addresses appear. The one lever left is the Q-054 log-settings change. It cannot reach logs the hosting provider keeps itself, such as network, load-balancer or attack-protection logs. The exception row's fallback is "follows the platform's existing operations", which does not say what happens if the provider keeps addresses longer than 7 days. Meanwhile the public privacy note (FR-014) promises 7 days.
- Why it matters: earlier, picking the host was the answer to provider-side logs (Q-045). Option b removed that answer and put nothing in its place. If the production provider cannot meet 7 days, someone has to decide among three choices: change the note, change the host, or delay going public. Today the planner or tester would have to make that business decision.
- Requested change: add a verification that runs against the production host before the pages go public, checking its settings or the provider's documentation. Name who owns that evidence. Ask the data-owner what happens if the provider cannot meet 7 days, and record the answer as the exception row's fallback. Record what is known about the production provider, or mark it `unknown`.

### F-032 - [low] The main way in now passes through the front page's cookie, but Q-028 was accepted for a different path
- Where: 02-requirements.md Exceptions row "Reader follows the group-buying link to the existing front page", BR-001 and Q-053 (the "Learn" link on the public front page), FR-014; 00-brief.md OUTCOME-001 Guardrail ("no cookie or address is stored"); SRC-033 Conflicts; SRC-034 Analysis.
- Problem: SRC-033 notes that a reader who comes in through the "Learn" link gets the front page's form-protection cookie on their first page, before reaching any blog page. Q-028's re-answer talks only about the cookie "reached via the group-buying link". SRC-034 says this conflict is settled, but it only settles the group-buying-link wording, not the Learn-link path. The exception row and the guardrail still describe only the group-buying-link path.
- Why it matters: for most readers who are not signed in, the "no cookie" promise is broken on the first page they open. Whether the data-owner accepts that for the main way in is not recorded.
- Requested change: have the data-owner confirm that Q-028's acceptance also covers readers who arrive through the "Learn" link. Add an exception row for that path, and make the OUTCOME-001 guardrail match.

### F-033 - [low] "Group buying coming soon" will be wrong on the day the pages go public
- Where: 02-requirements.md FR-009, Open items PQ-56, RISK-007; SRC-034 (Q-020, Q-049).
- Problem: under option b the pages go public only when the platform launches, which is when group buying opens. So the required link text "Group buying coming soon" is untrue from the first day the public can see it. PQ-56 is treated as a later question. But FR-009's oracle requires that exact text on every page, and the Swahili text is not given.
- Why it matters: the builder needs the exact text in both languages. As it stands, the oracle would pass a link that tells readers something false.
- Requested change: ask PQ-56 before or at the Gate 2 approval. It is one short question, and its answer only changes the wording. Record the final link text in English and Swahili, or say that komy sets it at approval.

### F-034 - [low] The supplier check reads real party records, but CON-004 and the brief do not mention it
- Where: 02-requirements.md CON-004 (list of personal data), FR-005 (the current supplier list shown in full at approval), FR-016; 00-brief.md Profile recommendation ("they read none of it (CON-001)"); SRC-032 (suppliers are Party rows).
- Problem: FR-016 and FR-005 make the approval step read the real supplier party records in production and show them to komy. Suppliers may be individual traders, so these records may hold personal data. CON-004 says its list of personal data the pages may involve is exact, and the list leaves these records out. The brief says the pages read none of the platform's real data.
- Why it matters: the sponsor's profile reasoning and Q-051 rest on that exact list (review 003, F-027).
- Requested change: either add the supplier names the check reads to the CON-004 list, or state that the check uses only business names and no personal details. Correct the brief's "read none of it".

### F-035 - [low] Wording remnants and an unsourced runbook
- Where: 01-stakeholders.md Source register row SRC-034 ("no evidence record yet", confidence high), but artifacts/evidence/SRC-034.md exists and is rated medium; Glossary "Add-on" ("New pages added beside the existing platform; nothing existing changes") and "Test copy (hosted staging) ... unchanged by I-001"; 02-requirements.md RISK-008 title ("because no list is checked"); VER-012 Evidence-owner ("product-owner for the manual check", but no manual step is described); Rework table row F-029 (lists Q-042 to Q-049, while the status note also lists Q-053 to Q-055); VER-013 names the roles "komy, helper, supplier, pick-up point", while SRC-033 quotes "helpers, suppliers, agrovets and komy"; Exceptions row "komy is unavailable or cannot sign in" cites docs/runbooks/back-office-recovery.md, which no evidence record covers.
- Problem: these are leftovers from earlier framings, or claims with no source behind them.
- Why it matters: they are minor. But the runbook citation is the only fallback for komy losing access, and nothing shows the runbook exists. The role-list mismatch could also leave one role's menu unchecked.
- Requested change: correct the SRC-034 row, the two glossary entries, RISK-008's title, VER-012's evidence owner and the F-029 rework row. Make the VER-013 role list match the platform's roles. Either back the runbook citation with evidence or mark it `unknown`.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. Still holds under option b: before launch, test copies hold made-up articles only (CON-004). See F-030 for FR-004's wording. |
| F-002 | 001 | fixed | Closed in pass 002. The separate web approval still applies (Q-031, FR-008). |
| F-003 | 001 | fixed | Closed in pass 002. BR-002, NFR-003 and CON-006 cover every log on the platform's host. Production verification is raised as F-031. |
| F-004 | 001 | fixed | Closed in pass 002. |
| F-005 | 001 | fixed | Closed in pass 002. RISK-005 matches Q-033. |
| F-006 | 001 | fixed | Closed in pass 002. The note is now a link again (Q-049, SRC-034); FR-009 passes on nothing about the reader. |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. |
| F-009 | 001 | fixed | Closed in pass 002. |
| F-010 | 001 | fixed | Closed in pass 002. |
| F-011 | 001 | fixed | Closed in pass 002. Remnants were carried as F-021, then F-028. |
| F-012 | 001 | fixed | Closed in pass 002. |
| F-013 | 001 | fixed | Closed in pass 002. |
| F-014 | 002 | fixed | Closed in pass 003. Under option b, the platform's existing back-office sign-in and second factor are used (BR-003, VER-003, RISK-015). |
| F-015 | 002 | fixed | Closed in pass 003. |
| F-016 | 002 | fixed | Closed in pass 003. "The blog and academy pages" is defined for option b. |
| F-017 | 002 | fixed | Closed in pass 003. FR-016 now uses the platform's real supplier records. |
| F-018 | 002 | fixed | Closed in pass 003. Option b made the host choice moot; the gap that leaves is raised as F-031. |
| F-019 | 002 | fixed | Closed in pass 003. NFR-005 and VER-015 now rest on the platform's existing backups and restore drill. |
| F-020 | 002 | fixed | Closed in pass 003. |
| F-021 | 002 | fixed | Closed in pass 003. |
| F-022 | 002 | fixed | Closed in pass 003. |
| F-023 | 002 | fixed | Closed in pass 003. FR-014 is reworded for readers who are not signed in. |
| F-024 | 003 | fixed | Under option b there is no second website. komy runs the pages as part of the platform (Q-052, SRC-031, high confidence), and backups, restore and logs follow the platform's existing operations (NFR-005, VER-015, CON-006, the stakeholder map row). The production log gap is raised as F-031, and the unsourced recovery runbook as F-035. |
| F-025 | 003 | fixed | CON-002 now binds the new pages' code and templates. VER-005 covers them, and RISK-003 is rewritten to match. |
| F-026 | 003 | fixed | VER-012 checks the platform's registered suppliers. Videos are watched by komy (FR-005, FR-016, RISK-008), and the consent confirmation is the fourth confirmation, checked in VER-004. Leftover wording (RISK-008 title, VER-012 evidence owner) is raised as F-035. |
| F-027 | 003 | fixed | CON-004 and the brief's non-goal now list the personal data the pages may involve, and Q-050 is bound to that list. The supplier records the check reads are raised as F-034. |
| F-028 | 003 | fixed | FR-001 to FR-003 are correct under option b. FR-013, CON-002, RISK-013 and the SRC-029 row are corrected. The new SRC-034 row lag and glossary leftovers are raised as F-035. |
| F-029 | 003 | fixed | The candidate records that the lead will read back Q-042 to Q-049 and Q-053 to Q-055 to komy one at a time at the Gate 2 approval, and that priorities and treatments are proposals. This is one of the two options requested. The read-back itself is the lead's and komy's step at approval, and the reviewer cannot check it. The rework row's shorter list is raised as F-035. |
