# Review - requirements pass 008

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 008
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v008
Candidate-hash: sha256:a3ddf8ea01bcd877beb501db95dc082f29a6540a33592ab2afa0b31e6c19baab
Inputs: .discovery/I-001/baselines/requirements/v008/ (MANIFEST.md, artifacts/00-brief.md, 01-stakeholders.md, 02-requirements.md, artifacts/evidence/SRC-038, SRC-039, SRC-040); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; reviews/requirements-001.md to requirements-007.md. F-001 to F-044 are closed here based on pass 007's closure table. They were re-checked only where v008 changed the text. The aggregate hash is the one given in the dispatch. The reviewer has no shell and could not recompute it; the per-file hashes are in the bundle MANIFEST.md. Drafts, the live initiative MANIFEST.md and the author's reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-048 - [low] Register lag a fifth time, now for SRC-040. The "check every row last" step was not adopted
- Where: 01-stakeholders.md Source register row SRC-040 ("high ... no evidence record yet"); artifacts/evidence/SRC-040.md (exists, Confidence: medium, "The owner's own words are 'Q-063 suggestion' ... Medium for that reason"); 02-requirements.md Rework of review 007 row F-046 ("every register row SRC-001 to SRC-039 re-checked").
- Problem: this is the same lag found in F-035, F-039, F-044 and F-046. The check stopped again one source short of the newest. F-046 asked for the row-by-row check to be the last step before every freeze. The rework row shows it was done before SRC-040's record was added.
- Why it matters: the register overstates the evidence for FR-017, VER-017 and the RISK-019 treatment. That evidence is a "suggestion" receipt the researcher cannot see. The risk-owner will accept RISK-019 at approval based on it.
- Requested change: make the SRC-040 row match its record. Then make the register check the actual final step before freezing, done after the last evidence record exists, and record it that way in the rework row.

### F-049 - [medium] Two gaps in the recovery rehearsal: whether it holds up launch, and whether a test-copy drill shows the production step works
- Where: 02-requirements.md FR-017 Statement and Acceptance-oracle ("exists before launch ... komy has completed it once alone on a test copy"); VER-017 Method ("if komy cannot finish, the guide is corrected and the drill repeated") and Environment ("a test copy with made-up data, before launch"); BR-001 Statement (launch is the day komy switches the platform on "after the launch preconditions LP-1 to LP-11 are met"); RISK-019 Treatment; CON-006 (the production hosting company is `unknown`); SRC-038 Analysis (the step is "a Django shell on the production host as the schema owner"); SRC-040 Quotation ("practises it once").
- Problem: (a) FR-017 and VER-017 require the rehearsal "before launch", and VER-017 repeats the drill until komy finishes. But launch is defined only by LP-1 to LP-11, and F-036 and Q-061 already removed I-001 launch conditions once. The record does not say whether an unfinished or failed rehearsal holds up launch, or whether the pages go public anyway with RISK-019 untreated. Q-063's "practises it once" and VER-017's "repeat until finished" also read differently. (b) The drill runs on a test copy. The real step is a shell on the production host, and that hosting company is still unknown. Getting into that host's console is the part most likely to differ from the test copy and the part komy is least likely to manage on a tablet. A successful test-copy drill does not show komy can do it in production.
- Why it matters: F-045 was raised so the risk-owner would not accept RISK-019 believing a tested fallback exists when it is not. Under (b) that is still partly true. Under (a) the planner or tester cannot tell whether VER-017 evidence must exist for the packet to be done or for the platform to launch. That is a scope and launch decision they should not make.
- Requested change: say whether completing VER-017 is a launch condition for the pages, or a target that can be missed with RISK-019 accepted as it stands, and make Q-063's "once" and VER-017's repeat rule agree. State for the risk-owner, in RISK-019 and VER-017, that the test-copy drill does not cover reaching the production host's console. Either add a check once the production host is known, for example alongside VER-016, or record that part as untested.

### F-050 - [low] RISK-019 and RISK-006 have no graph edge to their new treatment, and its priority is lower than the treatment rule used elsewhere
- Where: 02-requirements.md RISK-019 (Links: BR-003, FR-006; Verification: VER-003); RISK-006 (Verification: VER-003); VER-003 Method ("the sign-in recovery guide is checked by VER-017"); FR-017 Priority ("should"); FR-005 Rationale ("This is the proposed treatment of RISK-001 and RISK-002, so its proposed priority matches theirs").
- Problem: the file header says prose mentions do not create edges. RISK-019's treatment is now FR-017 and VER-017, but neither id is in its `Links` or `Verification`. The only route goes through prose in VER-003. FR-017 is the RISK-019 treatment, yet it is proposed as "should". FR-005 set the rule that a risk treatment's priority follows the risk's.
- Why it matters: a trace from RISK-019 will not reach FR-017 or VER-017, so the Gate 6 check that every risk is carried into the packet could miss the guide. A "should" can be cut from the Now slice, which would quietly remove RISK-019's treatment.
- Requested change: add the FR-017 and VER-017 edges to RISK-019, and to RISK-006 where they apply. Give FR-017's proposed priority a reason that fits the FR-005 rule, or say why it differs, so that komy decides with that in view.

### F-051 - [low] The F-047 fix left FR-014's statement grammatically conditional for the cookie and YouTube clauses
- Where: 02-requirements.md FR-014 Statement ("...(Q-058); only if that period is not known or has no limit, the note says plainly '...' instead (Q-061), that the pages set no cookies for readers who are not signed in, and that YouTube may set its own cookies...").
- Problem: as now punctuated, the no-cookies and YouTube clauses follow the "only if" clause, so they can be read as needed only when the host's period is unknown. The oracle, the glossary entry "Privacy note" and target process step 5 are all unconditional.
- Why it matters: this is minor, because the oracle is unambiguous. But FR-014 is the requirement a builder reads first for what the note must say.
- Requested change: restructure the statement so the Q-061 alternative only replaces the host-period clause and every other clause clearly applies always.

Not raised as findings: SRC-040 notes that waiting for SMS is accepted as a choice, not as a recorded accepted risk. RISK-019's Treatment already puts it to komy as risk-owner at the Gate 2 approval, which is the right place. SRC-039 and SRC-040 again note Q-048's flat "7 days". That is reconciled by the re-derivation row "Q-032 and Q-048 flat '7 days'", and Q-048 is on the read-back list. "I-002 all suggestions" and "yes I-002 too" are outside this initiative.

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
| F-006 | 001 | fixed | Closed in pass 002; FR-009 unchanged. |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. |
| F-009 | 001 | fixed | Closed in pass 002. |
| F-010 | 001 | fixed | Closed in pass 002. |
| F-011 | 001 | fixed | Closed in pass 002; the provenance note is unchanged. |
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
| F-029 | 003 | fixed | Closed in pass 004. The status note and the F-029 rework row now both list Q-060 to Q-063. |
| F-030 | 004 | fixed | Closed in pass 005. |
| F-031 | 004 | fixed | Closed in pass 005; still marked as superseded by Q-058 option a. |
| F-032 | 004 | fixed | Closed in pass 005. |
| F-033 | 004 | fixed | Closed in pass 005. |
| F-034 | 004 | fixed | Closed in pass 005. |
| F-035 | 004 | fixed | Closed in pass 005. |
| F-036 | 005 | fixed | Closed in pass 006. A related question about whether the VER-017 rehearsal is a new launch condition is raised as F-049. |
| F-037 | 005 | fixed | Closed in pass 006. |
| F-038 | 005 | fixed | Closed in pass 006. |
| F-039 | 005 | fixed | Closed in pass 006. |
| F-040 | 005 | fixed | Closed in pass 006. |
| F-041 | 006 | fixed | Closed in pass 007. |
| F-042 | 006 | fixed | Closed in pass 007. |
| F-043 | 006 | fixed | Closed in pass 007. |
| F-044 | 006 | fixed | Closed in pass 007. |
| F-045 | 007 | fixed | New FR-017 makes the guide an I-001 deliverable, traced to BR-003, with its own check VER-017: komy alone, on the tablet, on a test copy, before launch, result recorded. RISK-019, RISK-006, VER-003 and the SMS exception row now say plainly that if komy gets stuck, publishing and withdrawal wait for the sign-in texts (Q-063, SRC-040). Remaining gaps (launch gating, test copy versus production, trace edges, priority) are raised as F-049 and F-050. |
| F-046 | 007 | fixed | The SRC-039 row now matches its record (medium, record exists). The same lag recurs for SRC-040 and is raised as F-048. |
| F-047 | 007 | fixed | BR-002 and both host-log exception rows now carry the "only if unknown or unlimited" condition. "The pages go public either way" is a separate sentence in BR-002, FR-014 and CON-006. The F-029 row lists Q-060 to Q-063. The glossary "Privacy note" entry carries the Q-061 case. A new wording issue in FR-014's sentence is raised as F-051. |
