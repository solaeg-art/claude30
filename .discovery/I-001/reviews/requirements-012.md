# Review - requirements pass 012

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 012
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v012
Candidate-hash: sha256:ebf1fd9f198e3b1499b113974903271a9e5c15ee50c69acef634c724d908db57
Inputs: .discovery/I-001/baselines/requirements/v012/ (MANIFEST.md; artifacts/02-requirements.md and artifacts/01-stakeholders.md in full; artifacts/evidence/SRC-048.md, which is new; a search of artifacts/ for "tablet", Q-080 to Q-089 and SRC-044 to SRC-048); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/templates/initiative/REVIEW.md; .discovery/_toolkit/SYSTEM.md; CLAUDE.md; reviews/requirements-001.md to requirements-011.md; baselines/requirements/v011/MANIFEST.md, used only to compare per-file hashes. The two bundle manifests list the same hash for 00-brief.md and for every evidence record from SRC-001 to SRC-043. Only 01-stakeholders.md and 02-requirements.md changed, and SRC-048 was added. The aggregate hash is the one given in the dispatch. The reviewer has no shell and could not recompute it. Drafts, the live initiative MANIFEST.md and the author's reasoning were not read. The dispatch contained no drafts or author reasoning.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Findings

### F-056 - [low] F-055 is still open: VER-013 does not check the Swahili "coming soon" wording
- Where: 02-requirements.md VER-013 Method, against FR-009 Statement and Acceptance-oracle (Q-067, SRC-043). The rework section has no row for review 011.
- Problem: this restates F-055 from pass 011, which v012 did not fix. VER-013's wording check still names only "Jiunge na ununuzi wa pamoja". FR-009 also requires "Ununuzi wa pamoja unakuja hivi karibuni" before launch day, and nothing checks it. The candidate does not record F-055 as fixed or disputed.
- Why it matters: VER-013 is where the readiness packet will get its criteria. komy confirmed this wording explicitly (Q-067), and it can be lost without anyone noticing.
- Requested change: add the Swahili "Group buying coming soon" wording to VER-013's wording check. Then add a rework row for review 011, or dispute F-055 and give a reason.

### F-057 - [medium] The answers behind the reopening (Q-081, Q-082, Q-083) have no evidence record, and the claim they support goes beyond SRC-048
- Where: 02-requirements.md NFR-002 Source and Measure, VER-007 Method, FR-017 Source and Acceptance-oracle, RISK-019 Statement, VER-017 Method, and the "Rework of the 2026-12-04 reopening" table; 01-stakeholders.md register row SRC-048.
- Problem: NFR-002, VER-007, FR-017, RISK-019 and VER-017 now rest on Q-081 (practise on any device), Q-082 (a 320-pixel phone width and "a normal computer width") and Q-083 (komy confirmed the automated check by the building team's tester, with no hand check by komy). These are cited only as bare question ids. No evidence record in the candidate quotes komy's words for any of them. The register says only that they "are recorded in MANIFEST.md Questions", and that file is outside the frozen candidate. SRC-048, the only new record, says the opposite of what is now claimed. Its record says "Not shown by the evidence: whether komy was told that the automated check would replace the manual check", and it calls the automated test and the tester "the analyst's reading" that "may need a read-back". So the main change in this reopening, from komy's hand check to an automated test owned by the tester, rests on an answer this gate cannot see. The 320-pixel figure is also credited to komy (Q-082), but no record shows whether komy gave that number or picked it from the lead's option text. SRC-048 shows that distinction matters. Every earlier answer batch got its own record (SRC-042 and SRC-043 for Q-065 to Q-067), so this breaks the bundle's own practice.
- Why it matters: this rule takes away the only check that komy, the actual user, can publish on a real device. If komy's agreement was looser than "confirmed", a gap in verification that nobody approved would go through to design and the readiness packet. The challenger cannot confirm the claim from the frozen candidate.
- Requested change: add a researcher-written evidence record, or records, for Q-081 to Q-083. Each should quote komy's words and the option text komy picked, keep the two apart as SRC-048 does, and say whether komy was told that the automated tester run replaces komy's hand check. Then cite those records in place of the bare Q ids. Update SRC-048's "not shown" note or the register row so the two do not contradict each other.

### F-058 - [low] The 1280-pixel width is an analyst's number waiting for confirmation, but it is not tracked as an open question
- Where: 02-requirements.md NFR-002 Measure, VER-007 Method, the NFR-002 rework row ("komy to confirm 1280 pixels at the Gate 2 read-back"), the Open items table, and the status note ("No blocking question remains").
- Problem: NFR-002's measure includes a number that the analyst chose, and that is marked as waiting for komy. The Open items table does not list it, and it has no class or owner. The status note says no question remains. The status note also still says "Reviews 003 to 010 are addressed below" and says nothing about the reopening.
- Why it matters: the measure is honestly labelled, so this is a small gap. But a confirmation that is not tracked can be skipped at approval, and then an unconfirmed number would be fixed in the approved baseline.
- Requested change: record the 1280-pixel confirmation as a question in Open items, with its class and owner, or get komy's answer before the next freeze. Bring the status note up to date with the reopening.

### F-059 - [low] The new promise names a tablet, but neither test width is a tablet width
- Where: 02-requirements.md NFR-002 Statement, Scenario and Measure; VER-007 Method; 00-brief.md ("works from a tablet", SRC-012).
- Problem: the replacement promise, in the option komy picked, is that publishing works "phone, tablet or computer". The only test is an automated run at 320 and 1280 pixels. No width between those, where a tablet usually sits, is tested. The brief and RISK-019 say komy works from a tablet. The option text rules out "a hand test on each" device. It does not rule out an automated run at a tablet width.
- Why it matters: page layouts often break at in-between widths. The device komy actually uses would then be the one device the promise names but no check covers.
- Requested change: when the widths are read back (F-058), either add a tablet width to the automated run or record komy's choice that two widths are enough. Do not choose either outcome for komy.

Not raised as findings:
- SRC-048's confidence (medium) matches its register row. The record's remark that the register says "No evidence record SRC-048 exists yet" applied to the draft. The frozen row correctly says the record exists.
- SRC-044 to SRC-047 are not in this bundle. Nothing in the candidate cites them, so the gap in numbering causes no harm.
- Keeping the ids NFR-002 and VER-007 while replacing their content is acceptable. The rework table says the content of later-stage references (TASK-006) is reworked at those gates. The Gate 3 to Gate 6 artifacts were invalidated by the reopening and are not part of this review.
- Keeping "komy, working from a tablet" in RISK-019, and the tablet examples in FR-015 and the brief, is consistent. They describe komy's situation, not a promise.
- The automated run signs in "with the phone code and authenticator code" using a made-up komy on a test copy. How that is done in a test is a Gate 3 matter.
- Every RISK Treatment still says "acceptance still to be recorded". This verdict accepts no risk.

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
| F-006 | 001 | fixed | Closed in pass 002; FR-009 is unchanged from v011. |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. |
| F-009 | 001 | fixed | Closed in pass 002. |
| F-010 | 001 | fixed | Closed in pass 002. |
| F-011 | 001 | fixed | Closed in pass 002; the brief is byte-identical to v011. |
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
| F-029 | 003 | fixed | Closed in pass 004. The read-back took place (Q-065, SRC-042). The new Q-081 to Q-083 answers are a separate matter, raised as F-057. |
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
| F-045 | 007 | fixed | Closed in pass 008. FR-017, VER-017 and RISK-019 are still present and linked. Their practice is now "on any device" (Q-081); the evidence for Q-081 is raised as F-057. |
| F-046 | 007 | fixed | Closed in pass 008. |
| F-047 | 007 | fixed | Closed in pass 008. |
| F-048 | 008 | fixed | Closed in pass 009. The new SRC-048 register row matches its record (medium). SRC-001 to SRC-043 are byte-identical to v011. |
| F-049 | 008 | fixed | Closed in pass 009. |
| F-050 | 008 | fixed | Closed in pass 009. |
| F-051 | 008 | fixed | Closed in pass 009. |
| F-052 | 009 | fixed | Closed in pass 010; FR-017's oracle changed only by "on any device (Q-081)". |
| F-053 | 009 | fixed | Closed in pass 010; RISK-019 still says no acceptance is deferred to launch. |
| F-054 | 010 | fixed | Closed in pass 011; RISK-019's Q-064 (a) wording is unchanged. |
| F-055 | 011 | withdrawn | Not fixed in v012. It is withdrawn under this number only so that it is restated, unchanged, as F-056 and stays open there. It is not resolved. |
