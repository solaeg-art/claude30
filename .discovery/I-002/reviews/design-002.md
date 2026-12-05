# Review - design pass 002

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 002
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v002
Candidate-hash: sha256:7a77129f5231f24893b3b7e5516188bb4cfa756c9897a419f9ed73c8c5348c5f
Inputs: .discovery/I-002/baselines/design/v002/ (MANIFEST.md, 04-system-design.md, 05-data-and-risk.md, adr/ADR-002, ADR-005, ADR-007, ADR-012, ADR-013, ADR-014, ADR-015, evidence/SRC-057.md; 03-options.md searched only); .discovery/I-002/baselines/requirements/v012/artifacts/02-requirements.md (FR-004, FR-006, FR-008, FR-010, FR-014, FR-018, NFR-003, NFR-005); .discovery/_toolkit/roles/architecture-reviewer.md; .discovery/_toolkit/discovery-flow.md (Gate 4); .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/I-002/reviews/design-001.md. Not read: the live `decisions/` and `evidence/` folders outside the frozen candidate, I-001's records and the platform repository. These are outside this charter's inputs. So I could not check ADR-015's statements about I-001's approved edits against I-001's own records, or the candidate's quotes from the repository.
Verdict: PASS
Residual-risks: none

## Summary for the lead

All 14 findings from pass 001 are fixed in v002. The fixes include:
- a 5-minute limit on any running request, so a plan cannot stay stuck (flow 16);
- one locked step that re-checks the harm pause and the day's count of 60;
- a three-step resume that keeps the pause in place until every held result that must not be shown has been removed;
- a 200 "not available" page while the production switch is off, with the hourly jobs still running;
- re-sizing of untouched set-asides when the money settings change;
- a corrective restore runbook;
- a unique form token;
- a trusted front-door address rule;
- form protection kept on komy's actions;
- one moment at which a final design is counted;
- a named owner and mechanism for record retention (PQ-83);
- the DEC-017 mechanism only;
- ADR-015 for edits to shared files;
- named production steps with assumed times, and the gap carried as RISK-213.

Every requirement is still traced. The design marks its own choices as choices and does not decide them. It sends these to the lead: the DEC-016 reading of "hides", the stop on new plans for the rest of a restore day, and the open production front door.

I found four new low findings. None of them blocks approval:
- F-015: some malformed plan-link addresses can still reach a "not found" log line, and the error-email path is not covered.
- F-016: the resume compares word-list versions as well as rule tables, which goes beyond FR-014's wording.
- F-017: the design does not say where the money-settings fingerprint is checked, so old processes may keep starting requests after a re-size.
- F-018: the gap between showing a final design and releasing its set-aside is not covered by any repair.

Open human matters, which are not design defects:
- **Q-082 (PQ-82)** is blocking for design approval, as the candidate itself says. The approval cannot go ahead until komy answers it, or until he accepts RISK-213 with the gap stated.
- **Q-083 (PQ-83)** is due before Gate 4 approval. Until it is answered, no deletion is built for the platform-database planner records.

The residual risks (RISK-001 to RISK-015 where marked, and RISK-201 to RISK-206 and RISK-208 to RISK-213) are for komy as risk-owner. This review accepts none of them.

## Findings

### F-015 - [low] Some malformed plan-link addresses and the error-email path can still carry a token outside the always-200 rule
- Where: 04-system-design.md "Integrations and public contracts" (Planner addresses), "Deployment" (Logs), "Failure, retry..." row "Plan link"; ADR-005 Decision; 05 RISK-201, VER-201; evidence SRC-057 (analysis: `mail_admins` attached at ERROR when DEBUG is off)
- Problem: The rule that every planner response is 200 covers these cases:
  - a GET of the plan-link pattern `/planner/<lang>/p/<token>/`, for known, unknown and deleted tokens;
  - every planner address while the switch is off.

  It does not say what happens, with the switch on, to a path that starts like a plan link but does not match the pattern. Examples are a link with characters added after the final slash (chat apps often attach a closing bracket or other punctuation to a link) and an unknown language segment. Such a path would get Django's 404, and `django.request` would log "Not Found: <path>" with the full token. The redaction filter is the only remaining protection, and the design does not say that it matches a token inside a path that is not a plan-link path.

  SRC-057 also records that Django attaches `mail_admins` at ERROR when DEBUG is off. An unhandled 5xx error on a planner POST could then email the request, including its body (the token and the farmer's answers), if the platform configures any admin address. Redacting the message text does not touch the request object attached to the log record. The design does not mention this path.
- Why it matters: BR-005 and FR-006 say logs never keep the link (RISK-201). Email is a copy that the 5-day journal limit does not govern, so the 31-day promise could fail.
- Requested change:
  - State that every path under the planner prefixes, including malformed plan-link paths, answers the same 200 page, or that the redaction filter covers any token-shaped value in any planner path.
  - State how unhandled planner errors are kept out of error emails. Options include excluding the request body from error reports for planner views, or confirming that no admin email address is set.
  - Add both cases to VER-201 and to SPIKE-005's log inventory.

### F-016 - [low] The resume treats a changed word list like a changed rule table, which goes beyond FR-014's wording without saying so
- Where: 04-system-design.md flow 9 steps 1 to 3 ("the set of loaded table and word-list versions"); ADR-012 Decision; 05 "Data concepts and ownership" (Plan: "every table and word list it used"); VER-208
- Problem: FR-014 (v012) says a held result is shown with no new AI request if none of "the version of each checked rule and table it used" was replaced during the pause. The design records word-list versions in the resume set and compares against them, so a change to the medicine or structural word list during a pause deletes every held result and forces a remake. No rule table needs to have changed for this to happen. FR-014's oracle (6) expects the held result to be shown without a request in that case. The candidate does not flag this reading to the lead the way it flags its other readings.
- Why it matters: The behaviour is on the safe side, but it adds AI requests and cost that the approved requirements do not call for. It is also a requirement reading made inside the design (charter: no human decision quietly made).
- Requested change: Either limit the resume comparison to the checked rule tables that FR-014 and FR-017 name, or keep word lists in the comparison and send that reading to the lead for the risk-owner. A third option is to re-run the text check on a held result against the new word lists, without an AI request. Whichever is chosen, state it in flow 9 and ADR-012 and cover it in VER-208.

### F-017 - [low] Where the money-settings fingerprint is checked is not stated, so old processes may keep starting requests after a re-size
- Where: 04-system-design.md "Deployment" (Money settings at release), flow 17, "Money rules" (the one locked step), "Failure, retry..." row "Money settings"; ADR-007 Decision; VER-210 (4)
- Problem: The re-sizing step runs, and records the new fingerprint, "before the new web process starts". The old web processes still serve requests at that point. "Production refuses to serve planner requests if the fingerprint differs" can be read two ways:
  - as a check made at process start, which is how VER-210 (4) tests it;
  - as a check made at every admission.

  If the check is made only at process start, the old processes keep starting preliminary plans after the re-size, with set-asides at the old, smaller final-design most-cost. The step has already run, so nothing re-sizes those set-asides.
- Why it matters: NFR-005 requires that no waiting plan's first final-design attempt is refused because of the cap. The only exception it allows is komy's rate change. Set-asides that are too small break that measure in exactly the case flow 17 was added to prevent (F-005).
- Requested change: Make the one locked step compare the running process's money-settings fingerprint with the recorded one, and refuse when they differ, and say that it does so. Add to VER-210 a case where an old process tries to start a request after the step has run.

### F-018 - [low] The gap between storing a shown final design and releasing its set-aside is not covered by any repair
- Where: 04-system-design.md flow 4 ("stores the final ... shows it ... releases what is left of the set-aside"), flow 12 (a held final design "then releases what is left of its set-aside" at the opening after the resume), "Money rules" Release and Tidy-up, "Consistency model"
- Problem: Showing a final design changes the plan in the planner database and releases the set-aside in the platform database. These are two separate steps, and the design does not say which comes first. The "Consistency model" paragraph lists the possible inconsistencies, and this one is not among them:
  - If the plan is written first and the process stops before the release, the plan is "final" and still holds its set-aside reference. The tidy-up releases only set-asides whose reference no live plan holds, so the money stays kept back until the plan is deleted. Every visit pushes that deletion back.
  - If the release comes first, a stop before the write leaves a plan whose next confirm no longer has its set-aside.

  The same gap applies when a held final design is shown after a resume.
- Why it matters: FR-008 says a set-aside is released when the final design is shown. A set-aside left open by mistake makes new preliminary plans pause earlier. This is on the safe side for the cap, but nothing ever repairs it.
- Requested change: State the order. Then either release in the same settle transaction that decides "shown", or have the hourly tidy-up release open set-asides whose plan is in a state with its final design shown. Add the case to VER-206.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Flow 16 marks every attempt (writing, confirming, writing_remake) as running for at most 5 minutes. After that, the next press or the hourly sweep clears it to its starting state, and the hold is released at its most-cost. Settle and Release now cover a plan deleted while its request runs: the result is discarded and the money is settled. A request that was only slow is also covered. The state diagram, failure table, ADR-002, ADR-007 and VER-206 (1) to (3) match. |
| F-002 | 001 | fixed | "Money rules", "The one locked step", re-checks the harm pause (open or resuming) and the day's count of 60 inside the month-row lock for every kind of request. Recording a harm report, and every other writer, takes the same lock. The early checks are only fast turn-aways. VER-207 (1) and (2) test two submits at 59 and a harm report recorded during admission. |
| F-003 | 001 | fixed | Flow 9 defines a three-step resume. "Resuming" counts as a pause. A refusal happens before the planner database is touched. Removal runs in idempotent batches. The pause ends only under the lock, once no held result with changed versions remains and the loaded versions are unchanged. Retries come from "Finish resume" and the hourly job. Removal is not lazy, so FR-014's "at the resume" holds. VER-208 (1) to (4) cover this. The word-list scope of the comparison is raised separately as F-016. |
| F-004 | 001 | fixed | With the switch off, every planner address answers one fixed 200 page. No not-found line is written (SRC-057; SRC-054 for production logging). The redaction filter, the hourly and daily jobs and the heartbeat run in every switch state. VER-201 and VER-204 are extended. The DEC-016 reading of "hides" is properly flagged to the lead. Malformed paths with the switch on are raised separately as F-015. |
| F-005 | 001 | fixed | Flow 17 and "Money rules" re-size every set-aside not yet drawn on, under the lock, whenever the model, price table or limits change. The change is refused while the re-sized total would not fit. Mismatched settings fail closed. VER-210 covers this. Where the fingerprint check happens is raised separately as F-017. |
| F-006 | 001 | fixed | The "Rollback" restore runbook is now corrective: the switch stays off, missing set-asides are re-created, running attempts are cleared, the missing cost is recorded from komy's Console reading (counted twice where unsure, on the safe side), the day's count is set to 60 after a same-day restore, and komy re-records his actions. VER-206 (7) covers this. The restore-day stop is flagged to the lead as a design choice. |
| F-007 | 001 | fixed | Flow 2b claims the token by a unique insert into the planner database before any money step. The losing request touches no money and no count. VER-207 (4) covers this. |
| F-008 | 001 | fixed | The address is the rightmost `X-Forwarded-For` entry, but only from the configured trusted front-door address, and the Caddy file is unchanged (SRC-053, SRC-054, SRC-056). A missing header is alerted. VER-203 adds distinct-address and forged-header checks on the hosted test copy. The production front door is stated as a gap and re-checked under SPIKE-006 before launch. |
| F-009 | 001 | fixed | TB-1, TB-4, flow 8 and ADR-005 state that komy's planner actions keep the platform's form protection and komy check, and that the exemption applies only to public planner POST addresses. 05 has a new threat row, and VER-209 covers this. |
| F-010 | 001 | fixed | Flow 12 ("Counting") and ADR-012 now give one counting moment: when the final design is produced (stored shown or held), in that moment's EAT month. This matches FR-014 v012. VER-208 (5) covers this. |
| F-011 | 001 | fixed | 05 "Retention, residency and deletion" now gives a lifecycle for each platform-database record. Released ledger entries are deleted within about an hour. The other records are kept for the period the data-owner sets in PQ-83 (Q-083) and are then deleted by the daily job. The open period is a human answer that is due before Gate 4 approval, not a gap in the design. |
| F-012 | 001 | fixed | "Delegated to implementation" now covers only the arithmetic. "Money rules" (Rate change) and ADR-007 fix DEC-017 Record 2's mechanism: amounts stay in dollars, and no stored amount is rewritten. |
| F-013 | 001 | fixed | I-002 now has its own display rule, and I-001's rule is not edited. ADR-015 makes the shared-file list and the ordering rule contractual, with a stop-and-return if the width check fails. The detailed placement wording has been removed. As in pass 001, I could not check the statements about I-001's records against those records (see Inputs). |
| F-014 | 001 | fixed | The "Operational ownership" table names who does each production step and the assumed response time. The open fact goes to komy as PQ-82 (Q-082), and the gap is carried in RISK-213, with RISK-014 and RISK-210, for the risk-owner. This is what pass 001 asked for. Approval still waits on Q-082, or on komy accepting RISK-213. |
