# Review - requirements pass 010

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 010
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v010
Candidate-hash: sha256:d7ad5a8ffde18d8ab0abea0f39c70bbe7b71b185a16475e85e352d9ac9e2d26f
Inputs: .discovery/I-001/baselines/requirements/v010/ (MANIFEST.md, artifacts/02-requirements.md in full, artifacts/evidence/SRC-041.md, and a search of artifacts/ for the wording F-052 and F-053 raised); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; reviews/requirements-001.md to requirements-009.md, plus baselines/requirements/v009/MANIFEST.md for comparing per-file hashes. The v010 and v009 bundle manifests list the same per-file hashes for every file except artifacts/02-requirements.md. So 00-brief.md, 01-stakeholders.md and all evidence records are byte-identical to what pass 009 reviewed. F-001 to F-051 are closed here based on pass 009's closure table, which still holds. The aggregate hash is the one given in the dispatch. The reviewer has no shell and could not recompute it. Drafts, the live initiative MANIFEST.md and the author's reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: PASS
Residual-risks: none

## Findings

### F-054 - [low] RISK-019 now moves Q-064 part (a) from "at launch" to "at the Gate 2 approval", but nothing marks this as a change to komy's recorded answer
- Where: 02-requirements.md RISK-019 Statement ("No acceptance is deferred to launch"), VER-017 Method ("decided by the risk-owner at the Gate 2 approval, not at launch"), the "The platform is not yet launched" exception row, and the review 009 rework row for F-053. These sit against artifacts/evidence/SRC-041.md Quotation ("the missed practice is recorded as a risk komy accepts at launch") and the 01-stakeholders.md SRC-041 register row. The "Re-derivation under option b" table has no row for Q-064.
- Problem: komy's recorded answer to Q-064 (a) puts the decision at launch. The requirements now put it at the Gate 2 approval. This answers F-053 and is the stricter choice: the decision comes earlier and nothing is left for later. But no new receipt backs it, and unlike earlier changes to answers (Q-042, Q-043, Q-044, Q-058), it has no superseded-answer row. The status note's read-back covers Q-064 "as they now stand below", so the lead could read back the new wording without telling komy that it differs from what komy said.
- Why it matters: this does not block the decision. RISK-019 states the new timing plainly, and the change takes nothing away from komy, because komy decides earlier rather than later. It only matters if komy hears the read-back as a repeat of komy's own answer rather than as a change.
- Requested change: when the lead reads back Q-064 at the approval, say plainly that part (a) now asks for the decision at Gate 2 instead of at launch, so komy confirms the change knowingly. Optionally, record this with a superseded-answer note next to the other re-derived answers.

Not raised as findings:
- The SRC-041 register row and the evidence record still quote "komy knowingly accepts" and "accepts at launch". These are faithful records of the receipt. The requirements no longer treat them as acceptances already made, which is what F-052 asked for.
- RISK-019's Treatment is labelled "proposed accept" even though part of it (the guide, FR-017) reduces the risk. The wording is clear enough for the risk-owner to decide.
- In the review 008 rework row, F-051 still says "practise once", while VER-017 says "done once". The two mean the same thing.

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
| F-029 | 003 | fixed | Closed in pass 004. The status note and the F-029 rework row still list Q-060 to Q-064. See F-054 for how Q-064 should be read back. |
| F-030 | 004 | fixed | Closed in pass 005. |
| F-031 | 004 | fixed | Closed in pass 005; still marked as superseded by Q-058 option a. |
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
| F-045 | 007 | fixed | Closed in pass 008. FR-017, VER-017 and RISK-019 are still present and linked. |
| F-046 | 007 | fixed | Closed in pass 008. |
| F-047 | 007 | fixed | Closed in pass 008. |
| F-048 | 008 | fixed | Closed in pass 009. 01-stakeholders.md and the evidence records are byte-identical to v009, so the register check still holds. |
| F-049 | 008 | fixed | Closed in pass 009. |
| F-050 | 008 | fixed | Closed in pass 009. |
| F-051 | 008 | fixed | Closed in pass 009. |
| F-052 | 009 | fixed | FR-017's acceptance oracle now holds only checkable facts: the guide exists before launch, it asks for no server output, and a record shows whether komy practised once alone and finished. RISK-019, its Treatment, VER-017 and the "not yet launched" row all present the Q-064 acceptance as proposed, for the risk-owner to accept or refuse at the Gate 2 approval with pex.sh risk accept. A search of the requirements finds no "knowingly accepts" wording left. |
| F-053 | 009 | fixed | I took the alternative pass 009 offered. Both residual parts (the untested real-server step, and a practice missed or unfinished by launch) are named in RISK-019 for the risk-owner to decide now. Refusal sends the requirement back for rework, and nothing is deferred to launch, so no recorder or trigger at launch is needed. The gap between this and komy's literal Q-064 (a) wording is raised as F-054. |
