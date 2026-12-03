# Review - requirements pass 011

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 011
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v011
Candidate-hash: sha256:859793a829779da58821b376ce561aa6c9ff2b7013b50011ee227adb26a72814
Inputs: .discovery/I-001/baselines/requirements/v011/ (MANIFEST.md; artifacts/00-brief.md and artifacts/02-requirements.md in full; artifacts/evidence/SRC-042.md and SRC-043.md, which are new; the SRC-040 to SRC-043 register rows of artifacts/01-stakeholders.md; a search of artifacts/ for the Q-066 and Q-067 wording); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; .discovery/pex.config; reviews/requirements-001.md to requirements-010.md; baselines/requirements/v010/MANIFEST.md, used only to compare per-file hashes. The v011 and v010 bundle manifests list the same hash for every evidence record from SRC-001 to SRC-041. Only 00-brief.md, 01-stakeholders.md and 02-requirements.md changed, and SRC-042 and SRC-043 were added. The aggregate hash is the one given in the dispatch. The reviewer has no shell and could not recompute it. Drafts, the live initiative MANIFEST.md and the author's reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: PASS
Residual-risks: none

## Findings

### F-055 - [low] VER-013 does not check the Swahili "coming soon" wording that FR-009 now requires
- Where: 02-requirements.md VER-013 Method, against FR-009 Statement and Acceptance-oracle (Q-067, SRC-043).
- Problem: FR-009's oracle now names both Swahili wordings: "Jiunge na ununuzi wa pamoja" from launch day, and "Ununuzi wa pamoja unakuja hivi karibuni" before launch day. VER-013's wording check lists only the first of these. Nothing verifies the Q-067 wording.
- Why it matters: this is a small gap, and the tester could infer the check from FR-009. But VER-013 is where the readiness packet will get its criteria, so a check left out there may be left out of the packet. komy confirmed the wording explicitly (Q-067), so dropping it would be a silent loss.
- Requested change: add the Swahili "Group buying coming soon" wording to VER-013's wording check.

Not raised as findings:
- F-054 is answered by SRC-042. That record shows komy confirmed the 16 read-back answers "including the Q-064(a) change, told explicitly". komy's literal receipt was short ("1-16 correct, ..."), so the words "told explicitly" are the lead's note of what was read back, not komy's own words. SRC-042 is rated medium for this reason. That is enough for this gate.
- SRC-042 and SRC-043 point out that the live initiative MANIFEST still has its Q-064 row reading "accepts at launch", and that its Risks table is empty. Neither is part of the frozen candidate. The empty Risks table is expected, because no risk has been accepted yet. The lead may want to annotate the Q-064 row so it matches RISK-019 before the risk-owner records acceptances.
- The SRC-041 register row still ends "to be read back at approval", although the read-back has now happened (Q-065). That note is out of date but causes no harm.
- FR-009 says "Ununuzi wa pamoja unakuja hivi karibuni" is shown "only [on] test copies ... before launch", while the same requirement says "every copy, test copies included" before launch day. The two agree in practice, because no copy is public before launch.
- The status note correctly separates confirming a treatment (Q-065) from accepting a risk (pex.sh risk accept). Every RISK Treatment keeps "acceptance still to be recorded". This verdict accepts no risk.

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
| F-006 | 001 | fixed | Closed in pass 002; FR-009 changed only by adding the Q-067 wording. |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. |
| F-009 | 001 | fixed | Closed in pass 002. |
| F-010 | 001 | fixed | Closed in pass 002. |
| F-011 | 001 | fixed | Closed in pass 002; the brief's provenance note is unchanged. |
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
| F-029 | 003 | fixed | Closed in pass 004. The read-back has now taken place: komy confirmed all 16 answers (Q-065, SRC-042). |
| F-030 | 004 | fixed | Closed in pass 005. |
| F-031 | 004 | fixed | Closed in pass 005; still marked as superseded by Q-058 option a. |
| F-032 | 004 | fixed | Closed in pass 005. |
| F-033 | 004 | fixed | Closed in pass 005. The Swahili wording is now set (Q-066, Q-067). |
| F-034 | 004 | fixed | Closed in pass 005. |
| F-035 | 004 | fixed | Closed in pass 005. |
| F-036 | 005 | fixed | Closed in pass 006. |
| F-037 | 005 | fixed | Closed in pass 006. |
| F-038 | 005 | fixed | Closed in pass 006. The Swahili for both link wordings is now in FR-009. |
| F-039 | 005 | fixed | Closed in pass 006. |
| F-040 | 005 | fixed | Closed in pass 006. |
| F-041 | 006 | fixed | Closed in pass 007. |
| F-042 | 006 | fixed | Closed in pass 007. |
| F-043 | 006 | fixed | Closed in pass 007. |
| F-044 | 006 | fixed | Closed in pass 007. |
| F-045 | 007 | fixed | Closed in pass 008. FR-017, VER-017 and RISK-019 are still present and linked. |
| F-046 | 007 | fixed | Closed in pass 008. |
| F-047 | 007 | fixed | Closed in pass 008. |
| F-048 | 008 | fixed | Closed in pass 009. The new SRC-042 (medium) and SRC-043 (high) register rows match the confidence in their evidence records. SRC-001 to SRC-041 are byte-identical to v010. |
| F-049 | 008 | fixed | Closed in pass 009. |
| F-050 | 008 | fixed | Closed in pass 009. |
| F-051 | 008 | fixed | Closed in pass 009. |
| F-052 | 009 | fixed | Closed in pass 010; FR-017's oracle is unchanged. |
| F-053 | 009 | fixed | Closed in pass 010; RISK-019 still says no acceptance is deferred to launch. |
| F-054 | 010 | fixed | RISK-019 now states that Q-064 (a) moved from launch to the Gate 2 approval and that komy confirmed the change after being told explicitly. The status note and the review 010 rework row say the same. SRC-042 records the confirmation ("including the Q-064(a) change, told explicitly"); see the note above about whose words those are. |
