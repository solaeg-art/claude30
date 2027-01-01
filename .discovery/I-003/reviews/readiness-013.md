# Review - readiness pass 013

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 013
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v016
Candidate-hash: sha256:9a921bf4a37b2c62f4c23b2a8eee16626c726b14a36a77558551baf2eee73588
Inputs: .discovery/I-003/baselines/handoff/v016 (artifacts/07-execution-handoff.md, and MANIFEST.md with its file list: decisions DEC-007, DEC-008, DEC-014, DEC-015, DEC-016 and evidence SRC-030); the "Slice risks" section of delivery v010 06-delivery-map.md (RISK-125 to RISK-127), which the packet cites; .discovery/I-003/MANIFEST.md (Status, Repository, Baselines, Approvals, Questions, Assumptions, Risks, Invalidations, Transition log); charter .discovery/_toolkit/roles/independent-challenger.md; template REVIEW.md; CLAUDE.md; prior review readiness-012.md, which carries the closure rows of passes 001 to 011; a read-only look at /home/user/kenya-rentals/.git (HEAD, refs/heads, refs/remotes/origin/main, logs/HEAD). The dispatch carried a background note copied from the coordinator session about an earlier interruption, and a memory index with standing approvals for another initiative (I-002). This reviewer did not use either, and relied on owner answers only as MANIFEST.md records them. .discovery/_toolkit/SYSTEM.md was named in the dispatch but was not needed beyond the charter. This reviewer has no shell, so it did not recompute the aggregate hash. The hash above is the one in the dispatch, and it equals the MANIFEST.md Baselines row for handoff/v016 (state candidate).
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: RISK-013, RISK-108, RISK-113, RISK-117, RISK-118, RISK-121, RISK-123, RISK-125, RISK-126, RISK-127

Checks that passed:
- Parents. Requirements v017, design v011 and delivery v010 in the packet match the bundle MANIFEST.md parents and the approved rows. Delivery v010 is approved by komy as product-owner and delivery-rep (2027-01-01T19:11:21Z). It defines RISK-127 in "Slice risks" and links it from SLICE-015.
- Repository and base. refs/heads/main and refs/remotes/origin/main are both cdf6afd259cfb909b34b2b52c471e6f5f662de5d, which equals Base-sha and MANIFEST.md "Repository". Target branch main, with Q-125 and its receipt. See F-052 for where the clone is checked out.
- Questions. The blocking list is empty. Q-206 is answered with a receipt in MANIFEST.md. The packet carries it into Build-test-constraints, reading R-F, TASK-014 (Outcome, In-scope, AC2, AC3), S6, S9 and "How the building team checks the stores". The deny rule stays required before the live copy (VER-112, RQ-009). Q-196 to Q-203 stay answered.
- Q-206 is carried faithfully. The vault moves from bucket-level protection to objects the server encrypts itself with the vault key. This is the only way the Q-206 answer can hold ("a key only the server identity may use"), because with a bucket default key any reader with object read would get plain content. It matches the delivery v010 approval wording ("the vault guarded by server-only key use"). The claim that Editor and Owner include no KMS decrypt is not taken on trust. TASK-014 AC3 tests it with a refused decrypt, and S6 stops the work if it fails.
- Residual risks. Every RISK id the tasks link is in state accepted in MANIFEST.md "Risks", each by komy, with the owner role the packet names: sponsor for RISK-117 and RISK-126, risk-owner for the rest. RISK-127 is accepted ("Vault risk: Accept (Recommended)"). The links match SLICE-015's list in delivery v010.
- Size and trace. Five tasks with 7, 7, 7, 6 and 5 criteria, 32 in all. Each task traces to SLICE-015, its requirements and its VER ids. Every criterion names its environment, fixtures, tolerance, method and evidence owner. No source files or estimates are prescribed.
- F-049 rework, checked in the closure table.

## Findings

### F-050 - [low] Nothing stops or checks a key made for the server's identity, so access could outlive the building team's key
- Where: 07-execution-handoff.md TASK-018 (Outcome "closes the building team's access", AC5); TASK-014 AC7; Build-test-constraints (2); RISK-125 treatment in delivery v010 "Slice risks".
- Problem: TASK-018 AC5 checks only that no key is left for the building-team service account. Google's Editor role is generally understood to include making keys for other service accounts in the project. That covers the server's dedicated identity, which is the one identity that can decrypt the vault, and the default compute service account. The packet never forbids making such a key, and no criterion checks that none exists at the end. RISK-125 accepts that Editor can act as the server only until the building-team key is deleted. A key for the server's identity would not expire on its own. It would still decrypt the vault after TASK-018, while the test copy keeps running for later slices (Q-201).
- Why it matters: Q-199 and TASK-018 promise that access ends when the key is deleted. A key left on the server's identity would break that promise without anyone seeing it, and it would get around the only vault safeguard left after Q-206. No business decision is needed to fix this, so it does not block.
- Requested change: State that the building team makes no user-managed key for any service account other than through komy's Q-196 key. Add a check, in TASK-014 AC7 or TASK-018 AC5, that the server's identity and the default compute service account have no user-managed keys at the end. The tester can confirm whether Editor can make such keys.

### F-051 - [low] Risk receipts and wording in the packet do not match MANIFEST.md or the Q-206 state
- Where: 07-execution-handoff.md "Approvals and residual-risk acceptance" (RISK-125 and RISK-126 entries); "Answered: Q-199", "How it is recorded"; delivery v010 RISK-125 Statement.
- Problem: (a) The packet says RISK-125 was accepted with "Accept (Recommended)", receipt "user-turn:2027-01-01/Key risk: Accept (Recommended)". MANIFEST.md records neither. Its RISK-125 row reads "Accept both (Recommended)", receipt "user-turn:2027-01-01/Re-accept: Accept both (Recommended)". The RISK-126 entry cites Q-203's receipt, not the RISK-126 row's receipt, which is the same re-accept turn. (b) The RISK-125 text says "the vault deny rule does not (fully) separate" the building team from the vault, but under Q-206 there is no deny rule on the test copy. (c) "How it is recorded" names delivery v009, but the packet's parent is v010.
- Why it matters: Small. All the risks are accepted, and MANIFEST.md governs. But the packet is a contract, and a receipt that cannot be traced is exactly what an audit of acceptance looks for.
- Requested change: At the next version for any reason, cite the RISK-125 and RISK-126 receipts as MANIFEST.md records them. Say that RISK-125's deny-rule clause now reads as "no deny rule exists (RISK-127)". Name delivery v010, which carries v009's content. This does not block this candidate.

### F-052 - [low] The clone is on the stopped T-037 branch, not on main as the packet says, and the packet does not say what T-037 left behind
- Where: 07-execution-handoff.md "Repository and base" (Clone HEAD row: "main tracking origin/main, working tree clean"); Clean-tree-policy.
- Problem: In /home/user/kenya-rentals, HEAD is refs/heads/t-037-test-copy. That branch is at cdf6afd with no commits of its own (logs/HEAD: "checkout: moving from main to t-037-test-copy"). So the commit still equals Base-sha, but the clone is not checked out on main. T-037 ran under handoff v015 until stop S9. Its working tree may hold uncommitted work written for the old deny-rule plan, and its cloud project may hold resources it made. The packet does not mention either. This reviewer cannot run git status, so it could not tell whether the tree is clean.
- Why it matters: Clean-tree-policy already says to start clean on main at Base-sha, and TASK-014 AC1, AC2 and AC7 would catch leftover cloud resources in the wrong region or with a vault default key. So no decision is left to invent. A builder who resumes the T-037 branch as it is, though, could carry v015 deny-rule assumptions forward.
- Requested change: The lead or the execution planner should confirm that the T-037 working tree is clean, or discard it, before work starts. T-037 should be re-planned against v016, with any cloud resources it made checked under TASK-014 AC1 and AC2. A later version should update the Repository table.

### F-053 - [low] TASK-018 AC5's environment invites the cached-token false result readiness-012 warned about
- Where: 07-execution-handoff.md TASK-018 AC5, Environment "a building session still holding the old sign-in"; MANIFEST.md assumption A-007.
- Problem: readiness-012 noted that an access token made before the key is deleted can keep working for a short time, so the refused call must come from signing in again with the deleted key. A-007 passes this note to the planner. The criterion's Environment column, though, points to a session "still holding the old sign-in", which reads as reusing the cached sign-in.
- Why it matters: If the tester reuses the cached sign-in, the call may succeed and AC5 fails for no real reason, or the tester waits without knowing why. This needs no business decision, and A-007 already covers it.
- Requested change: At the next version, say that the call is made by a fresh sign-in with the deleted key. Until then the planner applies A-007. This does not block this candidate.

## Notes for the lead (not findings)
- TASK-014 In-scope says the server encrypts each vault object "with the vault key through the key service". The key service encrypts only small inputs directly, so ID images, PDFs and the like will need the usual wrapped-key method. This is an implementation choice within the packet, not a business or architecture decision.
- Keeping the secret service under a key other than the vault key needs a grant on that key for Google's secret service identity. Editor cannot make that grant. S10 already routes it to komy's written steps, and the planner should list it with the Q-200 steps.
- The verdict lists residual risks only. It does not accept them. All ten are already accepted by komy in MANIFEST.md. Handoff approval stays komy's decision.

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
| F-009 | 001 | fixed | The refs are stated, and main and origin/main are confirmed at cdf6afd (see F-052 for the checked-out branch). |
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
| F-021 | 004 | fixed | As F-001 (carried here as reading R-G, answered in Q-202). |
| F-022 | 004 | fixed | As F-001. |
| F-023 | 005 | fixed | As F-001. |
| F-024 | 005 | fixed | As F-001. |
| F-025 | 006 | fixed | R-F and R-G are registered as Q-202, answered, and marked answered in the packet. |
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
| F-043 | 010 | fixed | Closed in readiness-011. The file-store log gap is closed under F-048. With Q-206, file-store reads by Editor are limited and logged as "How the building team checks the stores" says. |
| F-044 | 010 | fixed | Closed in readiness-011. The secret-service key is closed under F-046. |
| F-045 | 010 | fixed | Closed in readiness-011. Not reopened. |
| F-046 | 011 | fixed | TASK-014 Outcome and In-scope keep the secrets under a key other than the vault key. The server's vault write stays an owner step under S10. The deny-rule part is overtaken by Q-206, accepted as RISK-127. |
| F-047 | 011 | fixed | TASK-014 AC3 counts effective access. With no deny rule, it now rests on the key's permissions, the refused decrypt and the logged read, which fits Q-206. |
| F-048 | 011 | fixed | TASK-014 In-scope and AC5 keep the data-access logs for the vault, its key and the file store, in a locked africa-south1 log bucket. |
| F-049 | 012 | fixed | Q-202 is marked answered with its receipt in the register and the "Accepted non-blocking uncertainties" section. Q-203 has a register row. "How it is recorded" describes the delivery-version route and the RISK-125 acceptance. F-051 picks up the remaining receipt and version wording. |
