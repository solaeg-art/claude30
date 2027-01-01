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
Candidate: baselines/handoff/v015
Candidate-hash: sha256:ec0de79b97de0feafe2bee2b7f06b9c83a2ef738da3bed4c49f0bffc90b444a3
Inputs: .discovery/I-003/baselines/handoff/v015 (artifacts/07-execution-handoff.md, and MANIFEST.md with its file list: decisions DEC-007, DEC-008, DEC-014, DEC-015, DEC-016 and evidence SRC-030); a grep of delivery v009 06-delivery-map.md for RISK-125 and RISK-126, which the packet cites; .discovery/I-003/MANIFEST.md (Status, Repository, Baselines, Approvals, Questions Q-201 to Q-203, Risks, Invalidations, Transition log); charter .discovery/_toolkit/roles/independent-challenger.md; template REVIEW.md; CLAUDE.md; prior review readiness-011.md, which carries the closure rows of passes 001 to 010; a read-only look at /home/user/kenya-rentals/.git (HEAD, refs/heads/main, refs/remotes/origin/main). The dispatch carried background text copied from the coordinator session: owner answers about the delivery plan versions and the two risks, and a note about an earlier interruption. It also carried a memory index with standing approvals for another initiative (I-002). This reviewer did not use any of it, and relied on owner answers only as MANIFEST.md records them. This reviewer has no shell, so it did not recompute the aggregate hash. The hash above is the one in the dispatch, and it equals the MANIFEST.md Baselines row for handoff/v015 (state candidate).
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-013, RISK-108, RISK-113, RISK-117, RISK-118, RISK-121, RISK-123, RISK-125, RISK-126

Checks that passed:
- Repository and base. The clone's HEAD is refs/heads/main. refs/heads/main and refs/remotes/origin/main are both cdf6afd259cfb909b34b2b52c471e6f5f662de5d, which equals Base-sha and MANIFEST.md "Repository". Target branch main, with Q-125 and its receipt.
- Parents. Requirements v017, design v011 and delivery v009 in the packet match the bundle MANIFEST.md parents and the approved rows. Delivery v009 is approved by komy as product-owner and delivery-rep (2027-01-01T18:31:07Z) and defines RISK-125 and RISK-126 in its "Slice risks", linked from SLICE-015.
- Questions. The blocking list is empty. Q-196 to Q-201 and Q-203 are answered with receipts in MANIFEST.md. Q-202 is also answered there ("Agree (Recommended)", R-F and R-G both hold), so the two readings the packet relies on are now confirmed. See F-049 for the packet's stale wording.
- Residual risks. Every RISK id the tasks link (RISK-013, RISK-108, RISK-113, RISK-117, RISK-118, RISK-121, RISK-123, RISK-125, RISK-126) is in state accepted in MANIFEST.md "Risks", each by komy, with the owner role the packet names: sponsor for RISK-117 and RISK-126, risk-owner for the rest. This closes the two exposures readiness-011 named without a RISK id.
- Size and trace. Five tasks with 7, 7, 7, 6 and 5 criteria, 32 in all. Each task traces to SLICE-015, its requirements and its VER ids. Every criterion names its environment, fixtures, tolerance, method and evidence owner. No source files or estimates are prescribed.
- F-046, F-047 and F-048 reworks, checked below in the closure table.

## Findings

### F-049 - [low] The packet still calls Q-202 open and says no new delivery version was made, which MANIFEST.md and the packet's own approvals contradict
- Where: 07-execution-handoff.md header note ("Q-202 is answered at handoff approval"); "Accepted non-blocking uncertainties" ("Readings komy is asked to confirm at handoff approval", "If komy declines reading R-F or R-G"); "Questions register" row Q-202 (state open); "Answered: Q-199", "How it is recorded" ("No new delivery version"); register row Q-199 ("recorded with the handoff approval"). Q-203 is cited under RISK-126 but has no row in the register.
- Problem: MANIFEST.md records Q-202 as answered ("Agree (Recommended)"), and RISK-125 and RISK-126 were recorded through a new delivery version (v009) and accepted with pex before this freeze. The packet's own "Approvals and residual-risk acceptance" says so. Three passages still describe the earlier plan.
- Why it matters: Small. Nothing here forces the planner to invent a decision, because both readings are fully written out and the risks are accepted. But the packet is a contract, and a planner or tester reading "open" or "no new delivery version" could ask whether R-F and R-G are in force, or which record to trust.
- Requested change: At the next version for any reason, mark Q-202 answered with its receipt, add Q-203 to the register, and make "How it is recorded" match delivery v009 and the RISK-125 acceptance. This does not block this candidate.

## Notes for the lead (not findings)
- TASK-018 AC5, "a call made with the deleted key is refused": an access token minted before the deletion may still work for a short time. The tester should make the refused call by signing in again with the key, not by reusing a cached token. komy's steps or the tester's method can say so, and no business decision is needed.
- The verdict lists residual risks only. It does not accept them. All nine are already accepted by komy in MANIFEST.md. Handoff approval stays komy's decision.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in readiness-006 on the SLICE-001 packet. SLICE-001 stays parked and is not in this candidate. |
| F-002 | 001 | fixed | As F-001. No measuring item is in this candidate (DEC-014, DEC-015). |
| F-003 | 001 | fixed | As F-001. |
| F-004 | 001 | fixed | As F-001. |
| F-005 | 001 | fixed | As F-001. |
| F-006 | 001 | fixed | As F-001. |
| F-007 | 001 | fixed | As F-001. |
| F-008 | 001 | fixed | Clean-tree-policy cites Q-125 with its receipt. |
| F-009 | 001 | fixed | The refs are stated, and this reviewer confirmed them in the clone at cdf6afd. |
| F-010 | 002 | fixed | No criterion needs an emulator (Q-133). Phone checks are by hand, and S5 covers the rest. |
| F-011 | 002 | fixed | As F-001. |
| F-012 | 002 | fixed | As F-001. |
| F-013 | 002 | fixed | As F-001. |
| F-014 | 003 | fixed | As F-001 (Q-134, applied again in TASK-016 In-scope). |
| F-015 | 003 | fixed | As F-001. |
| F-016 | 003 | fixed | Automated criteria name their environment, and test tools are delegated. |
| F-017 | 003 | fixed | As F-001. |
| F-018 | 003 | fixed | As F-001 (Q-134). |
| F-019 | 003 | fixed | As F-001. |
| F-020 | 004 | fixed | As F-001. |
| F-021 | 004 | fixed | As F-001 (carried here as reading R-G, now answered in Q-202). |
| F-022 | 004 | fixed | As F-001. |
| F-023 | 005 | fixed | As F-001. |
| F-024 | 005 | fixed | As F-001. |
| F-025 | 006 | fixed | R-F and R-G are registered as Q-202, which MANIFEST.md now records as answered. |
| F-026 | 006 | fixed | Trial paths are pinned byte-for-byte to Base-sha (TASK-014 AC7, TASK-015 AC5). |
| F-027 | 006 | fixed | Not reopened. |
| F-028 | 007 | fixed | Closed in readiness-009. Not reopened. |
| F-029 | 007 | fixed | Closed in readiness-009. Not reopened. |
| F-030 | 007 | fixed | Closed in readiness-009. Not reopened. |
| F-031 | 007 | fixed | Closed in readiness-008. Not reopened. |
| F-032 | 007 | fixed | Closed in readiness-008. Not reopened. |
| F-033 | 007 | fixed | Closed in readiness-009. Not reopened. |
| F-034 | 008 | fixed | Closed in readiness-009. Not reopened. |
| F-035 | 008 | fixed | Closed in readiness-009. Not reopened. |
| F-036 | 008 | withdrawn | Withdrawn in readiness-009. Not reopened. |
| F-037 | 009 | withdrawn | Withdrawn in readiness-010. Not reopened. |
| F-038 | 009 | withdrawn | As F-037. |
| F-039 | 009 | withdrawn | As F-037. |
| F-040 | 009 | withdrawn | As F-037. |
| F-041 | 009 | withdrawn | As F-037. |
| F-042 | 009 | withdrawn | As F-037. |
| F-043 | 010 | fixed | Closed in readiness-011. The file-store log gap it left is closed under F-048. |
| F-044 | 010 | fixed | Closed in readiness-011. The secret-service key is closed under F-046. |
| F-045 | 010 | fixed | Closed in readiness-011. Not reopened. |
| F-046 | 011 | fixed | TASK-014 Outcome says the secrets use a key other than the vault key. In-scope limits the deny rule to the vault bucket and vault key, never the secret service's key or the file store. It adds the server's write on the vault bucket and encrypt on the vault key as owner steps under S10 if Google's allow policy does not already give them. |
| F-047 | 011 | fixed | TASK-014 AC3 now counts effective access (allowed and not denied), names the project-wide Owner and Editor allows, and takes the deny rule's exception list plus the refused, logged attempts as the evidence. |
| F-048 | 011 | fixed | TASK-014 In-scope turns on Cloud Storage data-access logs for the vault and the file store, checked before TASK-016, in a locked africa-south1 log bucket kept until TASK-018 ends. AC5 shows a logged test read of a made-up file-store object before TASK-016 and a refused retention change. |
