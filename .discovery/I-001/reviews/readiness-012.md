# Review - readiness pass 012

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 012
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v012
Candidate-hash: sha256:55c96d310f9b4cdbeedbf751366664d37a5a498a790066dc458079059064a865
Inputs: the frozen candidate .discovery/I-001/baselines/handoff/v012/. I read MANIFEST.md in full. In artifacts/07-execution-handoff.md I read lines 1 to 310: the Packet, Repository and base (every drift record), Blocking questions, Accepted uncertainties, Approvals and residual-risk acceptance, Change control with S1 to S9, Existing tests, Owner's standing rules, Task order, and the "Executed work" records for TASK-001 to TASK-005, TASK-007 and TASK-008. I found the TASK-006 heading at line 476 but did not reread its body. Pass 011 found it unchanged, and nothing in v012 says it changed. I did not reread the bodies of the done tasks. DEC-001, DEC-008, DEC-010, DEC-011 and SRC-047 were listed but not needed. Other inputs: the charter .discovery/_toolkit/roles/independent-challenger.md, CLAUDE.md, and reviews/readiness-011.md in full, whose closure table carries passes 001 to 010. The charter puts risk acceptance in MANIFEST.md, so to check it I made read-only reads of .discovery/I-001/MANIFEST.md: the Risks table (lines 212 to 239) and the matching transition-log and slice-history lines (247, 352, 353, 355). I also read the RISK-201 node in the approved parent baseline .discovery/I-001/baselines/delivery/v002/artifacts/06-delivery-map.md (lines 185 to 198). One content search for "RISK-201" across .discovery/I-001 also returned matches in .discovery/I-001/drafts/. I did not open or use them. In the execution repository /home/user/nakuru-poultry-platform, `.git/HEAD` is `ref: refs/heads/main` and `.git/refs/heads/main` is 0fcc222af75387d04d05afa60416f5526815fe63, which equals Base-sha. I had no shell. I did not recompute the aggregate hash, run `git status`, `git ls-remote` or `pex.sh check-drift`, or repeat any measurement. The dispatch held no drafts, author reasoning or discussion summary. After the first write of this file, the coordinator asked for a format-only correction to the Residual-risks line (the ids only, as the template requires). I made that change and moved the explanation into the body. Verdict and findings are unchanged.
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-001, RISK-002, RISK-003, RISK-006, RISK-007, RISK-008, RISK-015, RISK-109, RISK-201

## Findings

None new.

## Residual risks named (explanation of the Residual-risks line)
- RISK-201: "Sign in" shows on two lines at 421 to 427 and 860 to 870 CSS pixels on the signed-out front page at Base-sha 0fcc222. It is a cosmetic change against CON-001 caused by the slice. MANIFEST.md "Risks" shows it accepted by komy (risk-owner) with receipt "user-turn:2026-12-04/I approve delivery v002 sha256:35bb9e81... Accept RISK-201".
- RISK-001, RISK-002, RISK-003, RISK-006, RISK-007, RISK-008, RISK-015 and RISK-109 are the other slice-linked residual risks. MANIFEST.md "Risks" already shows komy accepting them, and they are unchanged.
- The challenger accepts none of these risks. It only names them.

## Readiness checks (summary)
- **What changed from v011:** this is a bookkeeping change for readiness-011 F-023. Gate 5 was reopened by komy on 2026-12-04 (transition 08:45:51Z). The delivery map v002 adds node RISK-201 (Owning-gate 6, Treatment accept, Acceptance-owner risk-owner, Residual yes), links it from SLICE-001, and records it as Not-applicable on SLICE-003, 006, 007 and 009. komy approved delivery v002 as product-owner and as delivery-rep. MANIFEST.md "Risks" now has a RISK-201 row in state accepted, with komy's wording and receipt. In the packet, Delivery-baseline moves to v002, the approvals list carries both v002 approvals, and the residual-risk statement and TASK-008 note (b) cite RISK-201 by id with the MANIFEST receipt. Base-sha (0fcc222), requirements v011 and design v003 are unchanged, and so are the outcomes, criteria, ADRs, interfaces, stop conditions and TASK-006.
- **Minor wording, not a finding:** in the delivery map v002, the RISK-201 Treatment still says "acceptance still to be recorded by the risk-owner with pex.sh risk accept". That text was frozen before the acceptance, and MANIFEST.md now records the acceptance. The drift note for ddabe5b to 0fcc222 says "no ... residual risk ... changes". That holds for TASK-008's diff itself, because the T-007 sweep shows the wrap bands already at ddabe5b. The packet's residual-risk section is the place that carries RISK-201, and it does so.
- **Plannable without invention (TASK-006):** nothing changed from pass 011's assessment. TASK-006 has four criteria. Each names its input, observable output, environment, fixtures, tolerance, method and evidence owner. The delegated choices are bounded, and the execution notes settle the likely planner questions: the tablet width, the RISK-201 bands, the 6-pixel edge, the intermittent-test allowance and listings made after commit. TASK-006 changes nothing on the front page, so S3 and S4 bound it cleanly.
- **Criterion counts:** TASK-001 to TASK-008 have 3, 3, 7, 7, 7, 4, 4 and 7 criteria, all within 1 to 7.
- **Blocking questions:** none. The accepted uncertainties are unchanged. Under Q-080 (a), komy's tablet run, and with it the close of SLICE-001, probably waits for SLICE-002. The packet states this plainly for the owner (note (i)). It is a scheduling consequence of an owner decision, not a gap.
- **Residual risks:** each is named, and each has a human acceptance owner and a MANIFEST.md receipt (see "Residual risks named" above). Any residual found during execution goes to komy as risk-owner through the lead.
- **Base:** Repository, Target-branch (main) and the immutable Base-sha are present. As read in this pass, the clone's HEAD is on main and local main equals Base-sha. I did not check the remote or whether the working tree is clean. The lead's `pex.sh check-drift` is the control for that (S8).
- **No prescription:** apart from the allowed-boundary statements and the built facts recorded as history, nothing prescribes source files. There are no estimates.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002. TASK-001 is done. S1 was not reached. |
| F-002 | 001 | fixed | Closed in pass 002. |
| F-003 | 001 | fixed | Closed in pass 002. |
| F-004 | 001 | fixed | Closed in pass 002. |
| F-005 | 001 | fixed | Closed in pass 002. |
| F-006 | 001 | fixed | Closed in pass 002. The Q-080 (a) effect on closing SLICE-001 stays written for the owner (note (i)). |
| F-007 | 001 | fixed | Closed in pass 002. |
| F-008 | 001 | fixed | Closed in pass 002. |
| F-009 | 001 | fixed | Closed in pass 002. |
| F-010 | 002 | withdrawn | Withdrawn in pass 003, re-raised as F-012. |
| F-011 | 003 | fixed | Closed in pass 004. |
| F-012 | 003 | withdrawn | Withdrawn in pass 004, re-raised as F-013. |
| F-013 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-015. |
| F-014 | 004 | withdrawn | Withdrawn in pass 005, re-raised as F-016. |
| F-015 | 005 | fixed | Closed in pass 006. |
| F-016 | 005 | withdrawn | Withdrawn in pass 006, re-raised as F-018. |
| F-017 | 005 | fixed | Closed in pass 006. TASK-007 is done. |
| F-018 | 006 | withdrawn | Withdrawn in pass 007. |
| F-019 | 008 | fixed | Closed in pass 009. TASK-008 is merged at Base-sha. |
| F-020 | 009 | fixed | Closed in pass 010. |
| F-021 | 009 | fixed | Closed in pass 010. |
| F-022 | 010 | fixed | Closed in pass 011 by the owner's T-007 decisions. |
| F-023 | 011 | fixed | The cosmetic residual now has an id, RISK-201, defined in the approved delivery v002 and linked from SLICE-001. MANIFEST.md "Risks" records it as accepted by komy (risk-owner) with a receipt. The packet cites it by id in the residual-risk statement and in TASK-008 note (b). The pointer for a later front-page packet is kept. Pass 011 asked for exactly this route. |
