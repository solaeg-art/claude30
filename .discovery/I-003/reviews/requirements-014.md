# Review - requirements pass 014

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 014
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v017
Candidate-hash: sha256:cf8935b3bf6b96300a27f0318e071dcc9250df93bef36fcac5de1ed8d30164c1
Inputs: .discovery/I-003/baselines/requirements/v017/. I compared its MANIFEST.md with the v016 MANIFEST.md. Every evidence file carried over from v016 has the same hash. 00-brief.md, 01-stakeholders.md and 02-requirements.md changed. evidence/SRC-040.md, decisions/DEC-010.md and decisions/DEC-011.md are new to the bundle. I read SRC-040, DEC-010 (lines 1 to 40) and DEC-011 in full. In 02-requirements.md I read the header notes (lines 30 to 79), the exceptions row on camera measuring, reading R-34, BR-010, FR-013, NFR-005, RISK-017, VER-007, VER-039 and the closing Q-146 section with PQ-147 to PQ-150 (lines 2620 to 2674). In 00-brief.md I read lines 45 to 69 and 135 to 146 and the question status table (lines 460 to 489). In 01-stakeholders.md I read the SRC-040 and SRC-041 register rows. I also searched the candidate for RISK-017, R-34, PQ-147 to PQ-150, Q-082, Q-116, Q-124, SRC-040, DEC-010, DEC-011 and "closed". Guidance used: .discovery/_toolkit/roles/independent-challenger.md, .discovery/_toolkit/templates/initiative/REVIEW.md, CLAUDE.md, .discovery/_toolkit/SYSTEM.md and .discovery/I-003/MANIFEST.md. From the MANIFEST I used the Questions rows Q-115, Q-116 and Q-146 to Q-151, the Decisions table, the RISK-017 row and the 2026-12-28 invalidation row. Earlier reviews used: reviews/requirements-013.md, which raised F-055 to F-057 and carries the closures of F-001 to F-054. The dispatch context contained a memory index about standing approvals for another initiative (I-002) and a note that an earlier exchange was not shown. I did not use either, and neither approves this candidate. I did not read drafts/, git history or any design file. I have no Bash tool, so I could not recompute the aggregate hash (the value above is the one the dispatch gave and matches the MANIFEST row for requirements/v017) or run verify-evidence.sh. This pass checks the rework of F-055 to F-057 and the files new to the bundle. The unchanged hold rules were judged in earlier passes.
Verdict: PASS
Residual-risks: none

## Findings

### F-058 - [low] The proposed question labels PQ-147 to PQ-150 clash with questions Q-147 to Q-151 already in the register, and register Q-148 still asks komy to agree that RISK-017 is closed
- Where: artifacts/02-requirements.md, closing Q-146 section (PQ-147 to PQ-150, lines 2630 to 2673), BR-010 and FR-013 Open-questions, the header note (lines 49 to 67), RISK-017; 00-brief.md lines 57 to 63, 143 to 146 and 468. Compared with MANIFEST.md Questions Q-147 to Q-151.
- Problem: The register already holds the v016 follow-ups under other numbers. Q-147 is the item-11 reading, Q-148 is "RISK-017 ... closed by owner decision. Do you agree it is closed?", Q-149 is R-34, Q-150 is the sample and Q-151 is Q-116. In the candidate, PQ-147 is R-34, PQ-148 is the sample, PQ-149 is the item-11 reading and PQ-150 is Q-116. So the same number means a different question in the two places. Register Q-148 also contradicts the rework. The candidate now keeps RISK-017 open with "Residual: yes" and says its acceptance "is a risk acceptance, not a question".
- Why it matters: If komy is asked the open register questions as they are worded, she would be asked to agree that RISK-017 is closed. That is the framing F-055 removed. Answers recorded against "Q-149" or "PQ-149" could also land on the wrong rule, and one of those rules (R-34) decides whether a size gap counts as a mismatch with a refund and strikes.
- Requested change: Before komy is asked, the lead brings the register in line with the candidate. Q-148 is closed as replaced, because RISK-017 is now an open risk for acceptance. The candidate's PQ labels are matched to the register ids, either in the candidate or in the lead's question batch. This needs no change to any requirement. It does not block komy's decision as long as she is asked the candidate's wording.

### F-059 - [low] Two decided Gate 3 records, now in this bundle, still say that no real person, home or fee may enter until SPIKE-001 passes, and SPIKE-001 will never run
- Where: artifacts/decisions/DEC-010.md condition 1 (a) and artifacts/decisions/DEC-011.md condition 1 (a), both marked decided in MANIFEST.md Decisions. In the candidate: VER-039, RISK-017 Statement, the exceptions row "Camera measuring", and PQ-150, which covers only Q-116. The 2026-12-28 invalidation row lists DEC-010 but not DEC-011.
- Problem: Both decided records set three conditions that must all hold before any real person, home or fee is in the service, and condition (a) is SPIKE-001 passing komy's pass line. The candidate says SPIKE-001 is never run and that Q-082 and Q-124 no longer apply. It does not say that this launch condition in DEC-010 and DEC-011 now cannot be met and needs a new Gate 3 record. PQ-150 asks only about Q-116's decision record.
- Why it matters: As the records stand, the live service can never open. A designer then has two bad choices: treat the launch gate as blocked for good, or quietly drop condition (a). The second is the "pass mark quietly relaxed" outcome komy guarded against in Q-116. DEC-011 belongs to the product-owner and is missing from the invalidation impact list, so the Gate 3 recheck could miss it.
- Requested change: Record in the candidate, for example in VER-039, the RISK-017 note or PQ-150, that condition (a) of DEC-010 and DEC-011 depends on SPIKE-001 and must be replaced by a superseding Gate 3 record that each owner decides. The lead should include DEC-011 in the Gate 3 recheck. The requirements should not decide the new condition. This does not block the requirements content.

## Notes (not findings)
- F-055 is fixed. RISK-017 is restated around typed-in sizes, with "Residual: yes" and the risk-owner as acceptance owner. The two unstated assumptions (listers measure honestly and correctly, and a renter brings a tape measure) are named in BR-010, FR-013, NFR-005 and RISK-017. The after-launch sample is marked open in NFR-005, VER-007 and PQ-148, and adding any control is left to komy.
- The MANIFEST still shows RISK-017 as accepted under "Accept all 20", against its v015 wording. The text has changed, so that acceptance does not cover the restated risk. The risk-owner must accept the new wording before it is treated as accepted. This is the lead's step and is not a candidate defect.
- F-056 is fixed. R-34 is a stated reading with its Q-050 and SRC-041 sources, goes to komy in PQ-147, and BR-010 and the brief say that "no money or strike outcome changes" holds only if komy confirms it.
- F-057 is fixed. The brief and the header say Q-146 replaces Q-082, Q-083 and Q-124. Q-116 is handled by PQ-150. SRC-040 is in the bundle and the source register, and its quotations match MANIFEST rows Q-115 and Q-116.
- NFR-005 still sets "0 confirmed listings outside 5%" with no check before launch. That is now visible and owned under RISK-017, so I raise no new finding on it.
- A PASS means only that no finding blocks komy's decision. komy must still approve the requirements, and this review approves nothing and accepts no risk.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-002 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-003 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-004 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-005 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-006 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-007 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-008 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-009 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-010 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-011 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-012 | 001 | fixed | Closed in pass 002. Not reopened. |
| F-013 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-014 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-015 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-016 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-017 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-018 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-019 | 002 | fixed | Closed in pass 003. Not reopened. |
| F-020 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-021 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-022 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-023 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-024 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-025 | 003 | fixed | Closed in pass 004. Not reopened. |
| F-026 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-027 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-028 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-029 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-030 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-031 | 004 | fixed | Closed in pass 005. Not reopened. |
| F-032 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-033 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-034 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-035 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-036 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-037 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-038 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-039 | 005 | fixed | Closed in pass 006. Not reopened. |
| F-040 | 006 | withdrawn | Withdrawn in pass 007 because F-042 carried it. Not reopened. |
| F-041 | 006 | fixed | Closed in pass 007. Not reopened. |
| F-042 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-043 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-044 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-045 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-046 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-047 | 007 | fixed | Closed in pass 008. Not reopened. |
| F-048 | 008 | fixed | Closed in pass 009. Not reopened. |
| F-049 | 008 | fixed | Closed in pass 009. Not reopened. |
| F-050 | 009 | fixed | Closed in pass 010. Not reopened. |
| F-051 | 011 | fixed | Closed in pass 012. Not reopened. |
| F-052 | 011 | fixed | Closed in pass 012. Not reopened. |
| F-053 | 011 | fixed | Closed in pass 012. Not reopened. |
| F-054 | 012 | withdrawn | Withdrawn in pass 013 (komy's v015 approval names the reading). Not reopened. |
| F-055 | 013 | fixed | RISK-017 is restated around typed-in sizes with "Residual: yes" and the risk-owner as acceptance owner. The two assumptions are named in BR-010, FR-013, NFR-005 and RISK-017. The sample re-measurement is open as PQ-148. Fresh acceptance of the new wording is still the risk-owner's step (see Notes). |
| F-056 | 013 | fixed | Reading R-34 is stated with its Q-050 and SRC-041 sources and goes to komy as PQ-147. The "no money or strike outcome changes" claims are now conditional on R-34. |
| F-057 | 013 | fixed | The brief (lines 58 to 63 and 464, 468) and the header say Q-082, Q-083 and Q-124 are replaced. Q-116 is handled by PQ-150. SRC-040 is in the bundle and the register. The leftover DEC-010 and DEC-011 dependency is raised separately as F-059. |
