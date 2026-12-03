# Review - requirements pass 006

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 006
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v006
Candidate-hash: sha256:cdb0c6c5a802c800f2ffcf04e59e394ef6a25b2954f7a485f208e8718214da78
Inputs: .discovery/I-001/baselines/requirements/v006/ (MANIFEST.md, artifacts/00-brief.md, 01-stakeholders.md, 02-requirements.md, artifacts/evidence/SRC-036 and SRC-037); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; reviews/requirements-001.md to requirements-005.md. F-001 to F-035 are closed here on the strength of pass 005's closure table. They were re-checked only where v006 changed the text. The aggregate hash is the one given in the dispatch. The reviewer has no shell and could not recompute it; the per-file hashes are in the bundle MANIFEST.md. Drafts, the live initiative MANIFEST.md and the author's reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-041 - [medium] Unconditional "7 days on the host" statements survive Q-058 option a, including in BR-002 and the profile reasoning
- Where: 02-requirements.md BR-002 Statement ("This covers every log that could hold one on the platform's host ...: the application's output, web-server and proxy logs, firewall and other host logs, and logs kept by the hosting provider"); 02-requirements.md Target process step 5 ("A short privacy note says readers' internet addresses may be kept in logs for up to 7 days ... technical logs with addresses are deleted within 7 days (Q-032)"); 00-brief.md Profile recommendation, Customer data bullet ("technical logs with addresses last at most 7 days on the platform's host, and a privacy note says so"; "reader addresses in logs for at most 7 days"); 00-brief.md Conflicts item 6, last sentence ("tells readers about the 7-day logs"); 02-requirements.md Rework of review 004 row F-031 (still describes the withdrawn launch condition and the "no Kenyan host can" fallback, and has no pointer to Q-058 option a).
- Problem: Q-058 option a (SRC-037) says only our own logs are held to 7 days. The hosting company's own logs may keep addresses for whatever period the host uses, and the privacy note discloses it. CON-006, FR-014, the BR-002 oracle, NFR-003, the glossary and the brief's non-goal now say this. Several places still do not:
  1. BR-002's statement first separates our own logs from the host's own logs. The next sentence ("This covers ... logs kept by the hosting provider") then puts the provider's logs back under the 7-day rule. A must requirement's statement now contradicts its own oracle.
  2. Target process step 5 still describes the old flat 7-day note.
  3. The brief's profile reasoning still says logs last at most 7 days on the host. Under option a, the hosting company may keep reader addresses for an unknown period that could be long (CON-006: provider and retention `unknown`). CON-004 already lists this as personal data the pages involve.
- Why it matters: a tester reading BR-002's statement would check the provider's logs against 7 days, while the oracle checks them against the note. The sponsor's profile decision ("standard", customer-data trigger removed) rests on reasoning that no longer matches what the data-owner accepted. The brief says the sponsor "may revisit the profile" if any item is judged a customer-data exposure. The sponsor can only judge that if the reasoning shows the change.
- Requested change: make BR-002's statement, Target process step 5 and brief item 6 carry the Q-058 option a rule. Update the profile reasoning so it states that the hosting company's own logs may keep reader addresses for a period not yet known, which is disclosed, not bounded. Name this for the sponsor at approval. Mark the F-031 rework row as superseded by Q-058 option a.

### F-042 - [low] No recorded outcome if VER-016 cannot find the hosting company's period, or finds no limit
- Where: 02-requirements.md VER-016 Method; FR-014 Statement, Example ("[period found by VER-016]") and Acceptance-oracle ("the hosting company's real period found by VER-016"); BR-002 Acceptance-oracle ("no longer than the period the privacy note states"); CON-006 (provider and retention `unknown`); Exceptions row "The hosting company keeps its own logs with reader addresses".
- Problem: VER-016 is no longer a launch condition, but the FR-014 oracle needs a real period in the note when the pages go public. Two exception paths are not covered. (a) The provider's documentation is silent and support does not answer before launch. (b) The provider keeps such logs with no stated limit. In both cases the note has no true period to state, and the BR-002 oracle has no period to check against. The candidate does not say whether the pages still go public, and if so what the note says. It also does not say who decides.
- Why it matters: a planner or tester would have to make up the note's wording, or a go/no-go rule, for a data-owner decision. Without a recorded answer, "not a launch condition" and "the note states the real period" can conflict on launch day.
- Requested change: ask the data-owner what the note says, and whether the pages still go public, when the host's period cannot be found or has no limit. Record the answer in FR-014 and VER-016, or add it to the open items with its class.

### F-043 - [low] The SMS-outage answer is overstated in two places, Q-060 is missing from the read-back list, and no one is named for the host-console step
- Where: 02-requirements.md RISK-006 Statement ("komy cannot withdraw it until access is recovered with the existing back-office recovery runbook (Q-060, SRC-036)"); Rework of review 005 row F-040 ("komy uses the existing back-office recovery runbook"); RISK-019 Statement and Treatment ("need a technical host-console step that komy, working from a tablet, may not be able to do"); the status note's F-029 read-back list (Q-042 to Q-049, Q-053 to Q-055, Q-056 to Q-059); SRC-037 Quotation and Analysis (Q-060 is "suggestion: ..." accepted with "Q060 suggestions"; the option texts are the lead's).
- Problem: RISK-019, the exception row and SRC-037 all say the runbook does not cover an SMS outage. RISK-006 and the F-040 rework row still say access is recovered with that runbook. RISK-019's fallback is a host-console step that the record itself says komy may not manage, and no person or capacity is named to carry it out. Q-060 is a lead suggestion accepted in one word, the same pattern as the answers in the read-back list, but it is not on that list.
- Why it matters: the risk-owner will decide on RISK-019 at approval. RISK-006 tells that same person something more reassuring than the evidence supports. If no one is named for the host-console step, the fallback may in practice mean waiting for SMS to return, with a harmful item still public.
- Requested change: align RISK-006 and the F-040 row with RISK-019. Say who performs the host-console step, or state that the fallback is "wait for SMS" when no such person exists. Add Q-060 to the answers the lead reads back at approval.

### F-044 - [low] Register lag again, for SRC-037
- Where: 01-stakeholders.md Source register row SRC-037 ("high ... no evidence record yet"); artifacts/evidence/SRC-037.md (exists, Confidence: medium, "Medium for that reason": the owner's own words are only "a" and "Q060 suggestions").
- Problem: this is the third time the same lag has appeared (F-035 for SRC-034, F-039 for SRC-035 and SRC-036). The register shows high confidence and no record, but the record exists and gives medium, with a reason.
- Why it matters: the register overstates how strongly the owner's answers back the changed log rule and the SMS-outage fallback.
- Requested change: correct the SRC-037 row to match its record. Consider checking every register row against its evidence record before freezing, so this finding stops recurring.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002; still holds (FR-004 and CON-004 unchanged in substance). |
| F-002 | 001 | fixed | Closed in pass 002; the separate web approval is unchanged (FR-008). |
| F-003 | 001 | fixed | Closed in pass 002; the host scope issues it led to (F-036, F-037) are fixed below. |
| F-004 | 001 | fixed | Closed in pass 002. |
| F-005 | 001 | fixed | Closed in pass 002. |
| F-006 | 001 | fixed | Closed in pass 002; the link passes on nothing about the reader (FR-009). |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. |
| F-009 | 001 | fixed | Closed in pass 002. |
| F-010 | 001 | fixed | Closed in pass 002. |
| F-011 | 001 | fixed | Closed in pass 002; the provenance note is carried, and SRC-036's provenance is now stated (F-039). |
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
| F-027 | 003 | fixed | Closed in pass 004. The brief's non-goal now matches CON-004. The profile reasoning's stale 7-day wording is raised as F-041. |
| F-028 | 003 | fixed | Closed in pass 004. |
| F-029 | 003 | fixed | Closed in pass 004. The read-back list still covers Q-045 and Q-058. The missing Q-060 is raised as F-043. |
| F-030 | 004 | fixed | Closed in pass 005; Q-057 still stands, and the pages go public on launch day. |
| F-031 | 004 | fixed | Closed in pass 005. The launch condition it led to has been withdrawn by Q-058 option a. The F-031 rework row is stale (F-041). |
| F-032 | 004 | fixed | Closed in pass 005. |
| F-033 | 004 | fixed | Closed in pass 005; its follow-up F-038 is fixed below. |
| F-034 | 004 | fixed | Closed in pass 005. |
| F-035 | 004 | fixed | Closed in pass 005. |
| F-036 | 005 | fixed | Q-058 and Q-045 option a (SRC-037) remove the host's own logs as a launch condition. So nothing is added to LP-1 to LP-11, no separate go-public control is needed, and Q-057's "the pages go public that day" stands. BR-001 no longer depends on CON-006, and VER-016 says "not a launch condition". |
| F-037 | 005 | fixed | The "no Kenyan host can" trigger and the analyst's precedence wording are withdrawn. CON-006, FR-014, the BR-002 oracle, NFR-003, VER-016, the brief's non-goal and the glossary carry one rule, which is a direct owner answer, not a proposal. The leftover unconditional statements in BR-002's statement, Target process step 5 and the profile reasoning are raised as F-041. |
| F-038 | 005 | fixed | FR-009 makes the wording follow launch day on every copy, test copies included. The Swahili wording is set at the Gate 2 approval. The stakeholder rows and brief item 8 are updated, and VER-013 matches. |
| F-039 | 005 | fixed | The SRC-035 and SRC-036 rows match their records (medium, record exists). SRC-036 now states the 315ec4d working-tree read and, separately, the analyst's own base-SHA check. This is consistent with the brief's provenance note that the later commit touches only two other runbooks. The brief's non-goal matches CON-004. The same register lag for SRC-037 is raised as F-044. |
| F-040 | 005 | fixed | Q-060 records what happens. The exception row and the new RISK-019 state honestly that the runbook does not cover an SMS outage, and the risk is put to the risk-owner. The overstated wording in RISK-006, the F-040 row and the unnamed host-console operator are raised as F-043. |
