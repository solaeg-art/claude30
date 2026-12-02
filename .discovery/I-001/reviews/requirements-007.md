# Review - requirements pass 007

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 007
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v007
Candidate-hash: sha256:971bd7c3c5f9128081f24ecc64b60c0b148fd545727b94c8b67ba8b5c3af693d
Inputs: .discovery/I-001/baselines/requirements/v007/ (MANIFEST.md, artifacts/00-brief.md, 01-stakeholders.md, 02-requirements.md, artifacts/evidence/SRC-038 and SRC-039); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; reviews/requirements-001.md to requirements-006.md. F-001 to F-040 are closed here on the strength of pass 006's closure table. They were re-checked only where v007 changed the text. The aggregate hash is the one given in the dispatch. The reviewer has no shell and could not recompute it; the per-file hashes are in the bundle MANIFEST.md. Drafts, the live initiative MANIFEST.md and the author's reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-045 - [medium] The SMS-outage recovery guide has no owner in the requirements and is checked only for existing, not for working
- Where: 02-requirements.md RISK-019 Statement and Treatment; RISK-006 Statement; Exceptions row "Sign-in codes stop arriving (SMS outage)"; VER-003 Method ("before launch, inspection that the sign-in-recovery guide for an SMS outage exists and needs no server output to be shared"); NFR-002 Measure ("0 steps need a PC"); artifacts/evidence/SRC-039 Analysis ("Not settled: who checks the guide works before launch (for example in a drill on a test copy), and what happens if komy cannot complete the step alone"); SRC-038 Analysis (the step is a Django shell on the production host as the schema owner).
- Problem: under the replaced Q-062, the guide is now the only way komy can withdraw a harmful item during an SMS outage. It appears only inside risk text and one VER clause. No FR, CON or NFR says it is something I-001 delivers, who produces it (a Claude session, but in which team, and before which gate or slice), or what it must let komy do. The only check is that it exists and asks for no server output. Nothing checks that komy can follow it alone, on a tablet, to a working sign-in, for example in a rehearsal on a test copy. RISK-019 itself says komy "may not be able to do" the step from a tablet, and NFR-002's "0 steps need a PC" does not cover it. If komy gets stuck, the record implies "wait for SMS", but it does not say that in one place.
- Why it matters: the planner would have to decide whether the guide is in the Now slice and how it is accepted. That is a scope decision. The risk-owner will accept or refuse RISK-019 at approval, believing a tested fallback exists, when the record only promises an untested document. The researcher flagged this gap (SRC-039), and the candidate does not answer it.
- Requested change: say whether the guide is a deliverable of I-001 and where it is traced (a requirement, or a named precondition outside the execution packet with its owner). Either add a pre-launch rehearsal on a test copy, done by komy alone on a tablet, to its verification, or state for the risk-owner that the guide is untested. State plainly in RISK-019 that if komy cannot finish the step, the fallback is to wait for SMS.

### F-046 - [low] Register lag a fourth time, now for SRC-039, despite the F-044 rework saying every row was checked
- Where: 01-stakeholders.md Source register row SRC-039 ("high ... no evidence record yet"); artifacts/evidence/SRC-039.md (exists, Confidence: medium, "Medium: a direct receipt for an option the researcher cannot see"); 02-requirements.md Rework of review 006 row F-044 ("Every register row was checked against its evidence record: confidence matches for SRC-001 to SRC-037").
- Problem: the same lag found in F-035, F-039 and F-044 is back for the newest source. The check stopped at SRC-037, and SRC-039 was added afterwards without being checked.
- Why it matters: the register overstates how strongly the owner's answer backs the SMS-outage fallback that RISK-019 rests on (the owner's own words are only "a, yes I-002 too").
- Requested change: correct the SRC-039 row to match its record. Repeat the row-by-row check as the last step before every freeze, not before the newest sources are added.

### F-047 - [low] Q-061's plain statement reads as unconditional in BR-002 and the host-logs exception row, and two lists are stale
- Where: 02-requirements.md BR-002 Statement ("may be unknown or unlimited; the privacy note says plainly 'Our hosting company may keep ...'"); Exceptions row "The hosting company keeps its own logs with reader addresses" (Manual fallback column); FR-014 Statement (the clause "and the pages still go public (Q-061)" sits inside the list of what the note says); 02-requirements.md Rework of review 003 row F-029 (still lists only "Q-042 to Q-049, Q-053 to Q-055 and Q-056 to Q-059"); 01-stakeholders.md Glossary "Privacy note" (no Q-061 case).
- Problem: FR-014, its oracle, VER-016, CON-006 and Target process step 5 say the plain statement is used only when the host's period is unknown or has no limit, and the real period is stated otherwise. BR-002's statement and the exception row can be read as "always use the plain statement". FR-014's statement mixes a go-public rule into the note's content list. The F-029 row and the glossary entry miss the Q-060 to Q-062 and Q-061 updates that the status note and FR-014 now carry.
- Why it matters: the oracles are unambiguous, so a tester would get it right. A reader of the must requirement or of the glossary could still write the note differently from FR-014. The lead could read back from the stale F-029 row and leave out Q-060 to Q-062.
- Requested change: make BR-002 and the exception row carry the same condition as FR-014. Separate the go-public rule from the note's contents in FR-014. Bring the F-029 row and the glossary entry into line with the status note and FR-014.

Not raised as findings: SRC-038 and SRC-039 say Q-048's flat "7 days" is not reconciled with Q-058 and Q-061. The re-derivation table row "Q-032 and Q-048 flat '7 days'" does reconcile it, and Q-048 is on the read-back list. The words "yes I-002 too" in SRC-039 are outside this initiative.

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
| F-027 | 003 | fixed | Closed in pass 004; the profile reasoning now matches (F-041). |
| F-028 | 003 | fixed | Closed in pass 004. |
| F-029 | 003 | fixed | Closed in pass 004. The status note's read-back list now includes Q-060 to Q-062. The stale F-029 rework row is raised as F-047. |
| F-030 | 004 | fixed | Closed in pass 005; Q-057 still stands. |
| F-031 | 004 | fixed | Closed in pass 005; its rework row is now marked as superseded by Q-058 option a. |
| F-032 | 004 | fixed | Closed in pass 005. |
| F-033 | 004 | fixed | Closed in pass 005. |
| F-034 | 004 | fixed | Closed in pass 005. |
| F-035 | 004 | fixed | Closed in pass 005. |
| F-036 | 005 | fixed | Closed in pass 006; Q-061 confirms the pages go public whatever VER-016 finds. |
| F-037 | 005 | fixed | Closed in pass 006. |
| F-038 | 005 | fixed | Closed in pass 006. |
| F-039 | 005 | fixed | Closed in pass 006. |
| F-040 | 005 | fixed | Closed in pass 006; the F-040 rework row now matches RISK-019. |
| F-041 | 006 | fixed | BR-002's statement now binds the 7 days to logs the platform controls and treats the host's own logs separately. Target process step 5, brief item 6, the brief's non-goal and the profile reasoning carry the Q-058 option a rule. The profile reasoning names the open-ended host period "For the sponsor at approval". The F-031 row is marked as superseded. A leftover conditional-wording issue is raised as F-047. |
| F-042 | 006 | fixed | Q-061 (SRC-038), a data-owner answer, records what the note says and that the pages still go public when the host's period is unknown or unlimited. FR-014, its oracle, VER-016, CON-006, the BR-002 oracle and the exception row carry it. |
| F-043 | 006 | fixed | RISK-006 and the F-040 row no longer say the runbook covers an SMS outage. Q-060 to Q-062 are on the read-back list. The replaced Q-062 (SRC-039) names komy, alone, following a guide written before launch. That guide's ownership and verification are raised as F-045. |
| F-044 | 006 | fixed | The SRC-037 row now matches its record (medium, record exists). The same lag has recurred for SRC-039 and is raised as F-046. |
