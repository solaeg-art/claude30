# Review - requirements pass 005

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 005
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v005
Candidate-hash: sha256:6c71fe14cbe370627befb684f8ed4c87b215e5b538462079ab477de8381080f1
Inputs: .discovery/I-001/baselines/requirements/v005/ (MANIFEST.md, artifacts/00-brief.md, 01-stakeholders.md, 02-requirements.md, artifacts/evidence/SRC-035 and SRC-036); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; reviews/requirements-001.md to requirements-004.md (findings F-001 to F-029 are closed here on the strength of pass 004's closure table, re-checked only where v005 changed the text). The aggregate hash is the one in the dispatch. The reviewer has no shell and could not recompute it; per-file hashes are in the bundle MANIFEST.md. Drafts, the live initiative MANIFEST.md and author reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-036 - [medium] The 7-day host "launch condition" conflicts with the launch definition, and it reopens the go-public question
- Where: 02-requirements.md CON-006 ("choosing a host that allows it is a launch condition"), BR-001 Statement ("after the launch preconditions LP-1 to LP-11 are met, Q-057"), Re-derivation rows Q-057 and Q-058, VER-016 Environment ("the production host, before launch"), Exceptions row "Technical logs ... not deleted within 7 days"; 00-brief.md Deployment constraints (LP-1 to LP-11 recorded through the earlier initiative), OUTCOME-001 Target; SRC-035 (Q-057, Q-058).
- Problem: BR-001 says launch happens once LP-1 to LP-11 are met. Those conditions belong to the earlier initiative. Q-058 and CON-006 add one more condition: a host that keeps logs 7 days or less. They do not say which launch it holds back:
  (a) the whole platform's launch, which would add an LP-12 to another initiative's list, possibly forcing a change of the platform's production host (the provider is `unknown`), and so delaying group buying; or
  (b) only the blog and academy going public, which needs the pages to have their own go-public control.
  Option (b) contradicts Q-057's "the pages go public that day". It is also exactly the question F-030 asked, which Q-057 had answered by tying the pages to the platform. Neither case is recorded, and neither is the decision to change hosts if the current production provider fails VER-016.
- Why it matters: a planner cannot tell whether to build a separate go-public switch for the pages. A failed VER-016 has no recorded outcome other than "launch waits", and it is not clear whose launch waits or who decides on a host change. A host change affects the whole platform, which CON-001 otherwise protects.
- Requested change: ask the product-owner and the architect which launch the 7-day host condition holds back. If it is the platform's launch, record it as an addition to the launch preconditions, with the owner of that list. If it is only the pages, record that the pages need their own go-public control and correct Q-057's "the pages go public that day" to match. Record who decides on a host change, and what happens, if VER-016 fails.

### F-037 - [medium] The "no Kenyan host can" fallback cannot be checked, its scope is the analyst's reading, and several oracles ignore it
- Where: 02-requirements.md CON-006 (exception), Re-derivation row Q-058 ("Precedence: ... applies only to the hosting provider's own logs"), VER-016 Method ("only if no Kenyan host can meet that"), FR-014 Acceptance-oracle, BR-002 Acceptance-oracle ("no log on the platform or its host holds a visitor's address 7 days after the visit"), NFR-003 Measure; 00-brief.md Non-goals ("no technical log with an address kept beyond 7 days"); 01-stakeholders.md Glossary "Privacy note"; SRC-035 Analysis and Conflicts.
- Problem: three things are wrong with the fallback.
  1. The trigger is "no Kenyan host can meet 7 days". That means looking at every Kenyan host, not the one being used. No method, list of hosts, or owner is given for that judgement, and VER-016 inspects only the production host. A person checking VER-016 could not tell when the fallback is allowed.
  2. SRC-035 says plainly that the owner's answer "does not say whether the Q-032 rule is then waived" and that "the rows do not say which wins". The candidate settles this in the Re-derivation row: the fallback covers the provider's own logs only, and the platform's logs always stay at 7 days. It cites SRC-035 as the source. But that precedence is the analyst's reading of a conflict the evidence leaves open. It is not marked as a proposal, unlike the Priority and Treatment values the status note lists.
  3. Even where the fallback applies, the BR-002 oracle, the brief's non-goal, and the glossary's privacy note still promise an unconditional 7 days. So does the NFR-003 measure, which covers "the hosting provider's logs". Under the fallback, these would fail or would mislead.
- Why it matters: this is a data-owner decision about what readers are told. As written, a tester would have to choose between the unconditional oracle and CON-006's exception. Whoever runs VER-016 would also be deciding alone whether "no Kenyan host can" is true.
- Requested change: give the fallback trigger a method a person can check, and name who judges it. Alternatively, have the data-owner narrow the trigger to something checkable, for example "the chosen production provider cannot". Mark the precedence as the analyst's proposal, to be read back to the data-owner at approval, or record it as a direct answer. Make the BR-002 oracle, the brief's non-goal and the glossary entry carry the same exception, or say why they do not.

### F-038 - [low] The group-buying link text is unspecified for test copies after launch, and old wording remains
- Where: 02-requirements.md FR-009 Statement and Acceptance-oracle ("on test copies before launch, the link reads 'Group buying coming soon'"; "The Swahili wording of both is set by komy at approval"), VER-013; 01-stakeholders.md Stakeholder map rows "Group-buying suppliers" and "Registered group-buying farmers" ("each page carries a 'Group buying coming soon' link"); 00-brief.md Conflicts item 8 ("each page carries a 'Group buying coming soon' link").
- Problem: test copies still exist after launch, and FR-009 does not say which text they show then. The wording depends on whether the platform has launched, not on the environment, so the build must know the launch state. That ties back to F-036. "At approval" could mean the Gate 2 approval or each item's approval. The stakeholder map and brief item 8 still describe the pre-Q-056 wording.
- Why it matters: the tester has no expected text for a test copy after launch. Stale rows contradict FR-009.
- Requested change: say which text test copies show after launch. Say which approval sets the Swahili wording. Update the two stakeholder rows and brief item 8 to Q-056.

### F-039 - [low] Register lag again, provenance of the recovery runbook overstated, and the brief's personal-data list is stale
- Where: 01-stakeholders.md Source register rows SRC-035 ("high ... no evidence record yet") and SRC-036 ("Analyst's check at base SHA caa931d8 (git show) ... high ... No evidence record yet"); artifacts/evidence/SRC-035.md and SRC-036.md (both exist, both medium); 02-requirements.md Rework of review 004 row F-035 ("backed by the analyst's base-SHA check (SRC-036)"), Exceptions row "komy is unavailable or cannot sign in"; 00-brief.md Non-goals ("In production the pages involve only this personal data: pictures ..., reader addresses ..., and komy's own existing account (CON-004)").
- Problem: the register shows the same lag F-035 raised for SRC-034, now for SRC-035 and SRC-036. More importantly, the SRC-036 row and the F-035 rework row say the recovery runbook was read at the base SHA with `git show`. But the SRC-036 record says it was read from the working tree at 315ec4d, with no shell for `git show`, and that commit edits runbooks. The brief's non-goal still gives the old "only" list. It leaves out the supplier names that CON-004 now includes, and the Q-058 exception.
- Why it matters: the runbook is the only fallback if komy loses access, and its base-SHA version is not actually confirmed. The non-goal contradicts CON-004, on which the profile reasoning rests (F-027, F-034).
- Requested change: correct the SRC-035 and SRC-036 rows, including their confidence. Either confirm the runbook at the base SHA, or state that it was read at 315ec4d. Bring the brief's non-goal into line with CON-004.

### F-040 - [low] Publishing and withdrawal depend on SMS sign-in codes, with no fallback recorded
- Where: 02-requirements.md Exceptions row "komy is unavailable or cannot sign in", FR-006, BR-003; SRC-036 Analysis ("komy's publishing access depends on SMS working").
- Problem: the back-office sign-in starts with a code sent by SMS. Before launch the stand-in delivers it; from launch day the real SMS provider does. The exception row covers only a lost phone or a lost authenticator, which are reset from the host console. It does not cover SMS codes failing to arrive. In that case komy cannot withdraw a wrong or harmful item (FR-006, RISK-002, RISK-006).
- Why it matters: this matters most at launch, when the real SMS provider is new and komy is entering all content. A harmful item could stay public with no stated way to remove it.
- Requested change: record what happens when sign-in codes do not arrive. That can be an existing platform procedure, if one exists, or a statement that the risk is carried, with RISK-006 or RISK-015 updated for the risk-owner to decide.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002; still holds (CON-004, FR-004 now say "no real item" before launch). |
| F-002 | 001 | fixed | Closed in pass 002; separate web approval unchanged (FR-008). |
| F-003 | 001 | fixed | Closed in pass 002; the production-host gap, raised as F-031, is fixed; the remaining scope issues are F-036 and F-037. |
| F-004 | 001 | fixed | Closed in pass 002. |
| F-005 | 001 | fixed | Closed in pass 002. |
| F-006 | 001 | fixed | Closed in pass 002; the link passes on nothing about the reader (FR-009). |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. |
| F-009 | 001 | fixed | Closed in pass 002. |
| F-010 | 001 | fixed | Closed in pass 002. |
| F-011 | 001 | fixed | Closed in pass 002; the provenance note is carried; SRC-036's provenance is raised as F-039. |
| F-012 | 001 | fixed | Closed in pass 002. |
| F-013 | 001 | fixed | Closed in pass 002. |
| F-014 | 002 | fixed | Closed in pass 003; the existing sign-in is now described accurately (phone code plus authenticator, SRC-036). |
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
| F-026 | 003 | fixed | Closed in pass 004; RISK-008's title and VER-012's evidence owner are now corrected. |
| F-027 | 003 | fixed | Closed in pass 004; the brief's non-goal still has the old list (F-039). |
| F-028 | 003 | fixed | Closed in pass 004. |
| F-029 | 003 | fixed | Closed in pass 004; the read-back list now includes Q-056 to Q-059. The Q-058 precedence should be named in it explicitly (F-037). |
| F-030 | 004 | fixed | Launch is defined (Q-057, glossary). FR-004 now says "no real item" and allows made-up items on test copies. BR-001 and OUTCOME-001 record the dependency on launch. Q-058 reopens the go-public question; that is raised as F-036. |
| F-031 | 004 | fixed | VER-016 checks the production host before launch, with the data-owner as evidence owner. The provider is recorded as `unknown`, and a fallback is recorded (Q-058). The fallback's trigger and scope are raised as F-037, and the outcome if VER-016 fails as F-036. |
| F-032 | 004 | fixed | Q-059 covers every route. BR-002, the exception row and the OUTCOME-001 guardrail are updated. |
| F-033 | 004 | fixed | Q-056 sets "Join group buying" from launch. komy sets the Swahili wording at approval, which is one of the requested options. The text on test copies after launch and the stale rows are raised as F-038. |
| F-034 | 004 | fixed | CON-004 lists the supplier names the check reads and says they are never published. The brief's profile text no longer says "read none of it". The stale non-goal list is raised as F-039. |
| F-035 | 004 | fixed | The SRC-034 row, the "Add-on" and "Test copy" glossary entries, RISK-008's title, VER-012's evidence owner, the F-029 row and the VER-013 role list (now matching SRC-036) are corrected. The runbook now has an evidence record (SRC-036). The same register lag recurs for SRC-035 and SRC-036, and the runbook's base-SHA provenance is overstated; both are raised as F-039. |
