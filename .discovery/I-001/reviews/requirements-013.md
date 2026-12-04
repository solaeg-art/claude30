# Review - requirements pass 013

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 013
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v013
Candidate-hash: sha256:5aec079482ec69934926563f217348bce2f571e1dc8b2191b7c48dead565cca9
Inputs: .discovery/I-001/baselines/requirements/v013/ (MANIFEST.md; artifacts/02-requirements.md in full; artifacts/evidence/SRC-049.md, which is new; the register rows SRC-039 to SRC-049 of artifacts/01-stakeholders.md; a search of artifacts/ for SRC-048, SRC-049 and Q-081 to Q-084); .discovery/_toolkit/roles/independent-challenger.md; CLAUDE.md; reviews/requirements-012.md and, through its closure table, the earlier passes; baselines/requirements/v012/MANIFEST.md, used only to compare per-file hashes. The two bundle manifests list the same hash for 00-brief.md and for every evidence record SRC-001 to SRC-043 and SRC-048. Only 01-stakeholders.md and 02-requirements.md changed, and SRC-049 was added. The aggregate hash is the one given in the dispatch. The reviewer has no shell and could not recompute it. Drafts, the live initiative MANIFEST.md and the author's reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: PASS
Residual-risks: none

## Findings

No new findings.

Checks made on the changes since v012:
- F-056: VER-013's wording check now names both Swahili texts, "Ununuzi wa pamoja unakuja hivi karibuni" (Q-067, SRC-043) and "Jiunge na ununuzi wa pamoja" (Q-066, SRC-042). This matches FR-009's Statement and Acceptance-oracle. A rework row for reviews 011 and 012 records it.
- F-057: SRC-049 is a researcher-written record. It quotes komy's four picked labels apart from the lead's question and option texts, and it says who wrote each quote. For Q-083 it quotes the option komy picked ("The tester runs it automatically; no hand check by you") and the option komy did not pick ("Keep a quick hand check by you as well, on any device"). So the candidate now shows komy was told the automated run replaces komy's hand check and was offered the alternative. NFR-002, VER-007, FR-017, RISK-019 and VER-017 cite SRC-049. The SRC-048 register row now points to SRC-049 for the point SRC-048 lists as not shown, so the two no longer contradict each other. Medium confidence is the same in the record and in the register row.
- F-058: the 1280-pixel width now comes from the option komy picked for Q-084. SRC-049 says honestly that the numbers are the lead's option text and not komy's words. "komy to confirm" is gone from NFR-002 and VER-007. The status note covers the reopening and Q-081 to Q-084.
- F-059: NFR-002's Measure and VER-007 add a 768-pixel tablet width, chosen by komy (Q-084). The candidate records komy's choice and does not choose for komy.
- NFR-002 still cites Q-082 next to Q-084. The rework row and SRC-049 both say Q-084 overtakes Q-082's two widths, so nobody citing the node gets the width list wrong.

Not raised as findings:
- SRC-049's "Conflicts and incentives" section says the drafts had not yet caught up with Q-084. That was true of the drafts the researcher read. The frozen 02-requirements.md and 01-stakeholders.md have caught up. This matches how pass 012 treated SRC-048's remark about the draft register.
- SRC-049 notes that three of the four picks were the "(Recommended)" option, and that the lead wrote every option. The record states this as a limit, and the register gives medium confidence. The one change that matters most, Q-083 (no hand check), had no recommended tag, and komy was offered the hand check as the alternative. This is enough for Gate 2.
- "A standard web browser" in NFR-002 and VER-007 does not name a browser. Which browser the tester uses is a Gate 3 or Gate 6 matter. The measure can be checked as written.
- Every RISK Treatment still says "acceptance still to be recorded". This verdict accepts no risk. RISK-019's two residual parts are for the risk-owner to decide at the Gate 2 approval.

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
| F-011 | 001 | fixed | Closed in pass 002; the brief is byte-identical to v012. |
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
| F-029 | 003 | fixed | Closed in pass 004. The Q-081 to Q-084 answers now have their own record (SRC-049). |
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
| F-045 | 007 | fixed | Closed in pass 008. FR-017, VER-017 and RISK-019 are still linked; "on any device" now rests on SRC-049 (Q-081). |
| F-046 | 007 | fixed | Closed in pass 008. |
| F-047 | 007 | fixed | Closed in pass 008. |
| F-048 | 008 | fixed | Closed in pass 009. The new SRC-049 register row matches its record (medium); SRC-001 to SRC-043 and SRC-048 are byte-identical to v012. |
| F-049 | 008 | fixed | Closed in pass 009. |
| F-050 | 008 | fixed | Closed in pass 009. |
| F-051 | 008 | fixed | Closed in pass 009. |
| F-052 | 009 | fixed | Closed in pass 010; FR-017's oracle changed only by citing SRC-049. |
| F-053 | 009 | fixed | Closed in pass 010; RISK-019 still says no acceptance is deferred to launch. |
| F-054 | 010 | fixed | Closed in pass 011; RISK-019's Q-064 (a) wording is unchanged. |
| F-055 | 011 | withdrawn | Withdrawn in pass 012 only so that it could be restated as F-056. Its substance is fixed under F-056. |
| F-056 | 012 | fixed | VER-013 now checks "Ununuzi wa pamoja unakuja hivi karibuni" as well as "Jiunge na ununuzi wa pamoja"; there is a rework row for reviews 011 and 012. |
| F-057 | 012 | fixed | SRC-049 records Q-081 to Q-084, keeping komy's picked labels apart from the lead's texts, and shows komy was told about the hand check and offered it (Q-083). The nodes cite SRC-049. The SRC-048 register row no longer contradicts it. |
| F-058 | 012 | fixed | The 1280-pixel width comes from komy's Q-084 pick; "komy to confirm" is gone; the status note covers the reopening. |
| F-059 | 012 | fixed | A 768-pixel tablet width is added to NFR-002 and VER-007, chosen by komy (Q-084). |
