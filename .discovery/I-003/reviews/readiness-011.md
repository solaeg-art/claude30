# Review - readiness pass 011

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 011
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v012
Candidate-hash: sha256:ecb6f42c5bc96795f48c02fa4f8bcc8e8bad0c9e9507431a710f2d1795c85c8f
Inputs: .discovery/I-003/baselines/handoff/v012 (artifacts/07-execution-handoff.md, MANIFEST.md with its file list: decisions DEC-007, DEC-008, DEC-014, DEC-015, DEC-016 and evidence SRC-030); a grep of design v011 04-system-design.md and 05-data-and-risk.md for the secret service wording, which the packet cites; .discovery/I-003/MANIFEST.md (Repository, Baselines, Approvals, Questions, Assumptions, Decisions, Risks, Invalidations, Transition log); charter .discovery/_toolkit/roles/independent-challenger.md; template REVIEW.md; CLAUDE.md; prior review readiness-010.md, which carries the closure rows of passes 001 to 009; a read-only look at /home/user/kenya-rentals/.git (HEAD, refs/heads/main, refs/remotes/origin/main). The dispatch carried background text copied from the coordinator session: owner answers about the test copy, the key risk and the permission steps, remarks about an environment variable, a pasted service-account file, and a note about an earlier interruption. It also carried a memory index about another initiative. This reviewer did not use any of it, and relied on owner answers only as MANIFEST.md records them. This reviewer has no shell, so it did not recompute the aggregate hash. The hash above is the one in the MANIFEST.md Baselines row for handoff/v012 (state candidate).
Verdict: READY WITH ACCEPTED RISKS
Residual-risks: no RISK id yet. (1) The Q-199 exposure (risk-owner): the key does not expire by itself, has no second factor, and Editor can act as the server's identity. komy answered Q-199, but it is not yet recorded as a risk acceptance in MANIFEST.md "Risks". (2) The sponsor's exposure: a leaked key or a wrong size could spend past USD 100 a month before anyone acts. The packet names it and does not accept it. Only komy can accept either one, as risk-owner and as sponsor, at handoff approval. This verdict does not accept them.

Checks that passed:
- Repository and base. The clone's HEAD is refs/heads/main. refs/heads/main and refs/remotes/origin/main are both cdf6afd259cfb909b34b2b52c471e6f5f662de5d, which equals Base-sha and MANIFEST.md "Repository". Target branch main, with Q-125 and its receipt.
- Questions. The blocking list is empty. Q-196 to Q-200 are answered with receipts, and the packet quotes them faithfully. Q-202 (readings R-F, R-G) is open, non-blocking and due at handoff approval. The packet says that declining it means a new handoff version, which is the pattern earlier passes accepted.
- Size and trace. There are five tasks with 7, 7, 7, 6 and 5 criteria, 32 in all. This is unchanged from v011, and every criterion still names its environment, fixtures, tolerance, method and evidence owner. No source files or estimates are prescribed.
- F-043 rework. The new section "How the building team checks the stores" names an inspection route for each store. The vault is checked through a guarded store check that answers only yes or no, counts, ids and times (TASK-015 AC3 tests this). The file store is not denied, and its reads are limited and logged. The database is reached only through the store check. Backups are covered by recorded reasoning with no restore, which matches TASK-014 Out-of-scope. TASK-015 AC1 is narrowed to match.
- F-044 rework. Server-side encryption of each vault object is fixed in TASK-014 Outcome, In-scope, AC2 and AC3. The vault has no default key, so no storage service identity needs an exception.
- F-045 rework. "Task order" now puts deletion before the key deadline, with a trigger 3 days before the latest date. There is a fallback for komy if the key has already gone. Deletion by opaque id needs no read or decrypt, and no new key is made for it. S7 and TASK-018 AC5 make a replacement key keep the first key's latest date (2027-01-31).

## Findings

### F-046 - [low] Which key encrypts the secret service, and the server's write and encrypt grants, are not stated
- Where: 07-execution-handoff.md TASK-014 Outcome ("Every secret of the server is held in the secret service, encrypted by the key service"), In-scope, AC3 ("exactly one identity with each permission", "exactly one exception in the deny rule"); "Answered: Q-200" (grant the server's identity "read on the vault bucket and decrypt on the vault key"); design v011 04-system-design.md line 317.
- Problem: A customer-managed key on the secret service is used by Google's own secret-service identity, not by the server. If a planner uses the vault key for it, that identity needs decrypt on the vault key. The deny rule with one exception (AC3) would then break the secrets. The packet does not say that the secrets use a key of their own. Also, the server writes vault objects and encrypts them itself (AC2), so it needs write on the vault bucket and encrypt on the vault key. The Q-200 steps list only read and decrypt.
- Why it matters: Both points are small. S10 already catches the missing grants, because the building team then writes an extra step for komy. A natural planner would also pick a separate key. Still, the packet leaves this to inference on the most sensitive store.
- Requested change: Say that the secret service uses a key other than the vault key, and that the deny rule covers only the vault key. List write and encrypt for the server among komy's owner steps, or state that S10 covers them.

### F-047 - [low] AC3's "exactly one identity with each permission" reads as allowed permissions, while Owner and Editor already allow vault reads across the project
- Where: 07-execution-handoff.md TASK-014 AC3 (Tolerance "exactly one identity with each permission"; Method "permission inspection").
- Problem: komy's Owner role and the building team's Editor role both grant object read on every bucket in the project through the project's allow policy. Only the deny rule takes that away. A literal inspection of who holds read on the vault therefore finds three identities, and the tolerance cannot pass as written. The intended meaning is effective access after the deny rule, as the rest of AC3 and AC4 show.
- Why it matters: A tester may fail AC3 on a correct set-up, or argue about it during execution.
- Requested change: State the tolerance as effective access, meaning allowed and not denied. Inspecting the deny rule's exception list, plus the refused attempts, is the evidence.

### F-048 - [low] Nothing checks that the file store's data-access logs are on and kept, yet the F-043 control and TASK-018 AC1 depend on them
- Where: 07-execution-handoff.md "How the building team checks the stores", File store paragraph ("data-access audit logs for Cloud Storage ... record any content read"); TASK-014 In-scope and AC5 (logs "for the vault bucket and the vault key" only); TASK-018 AC1 ("The data-access log shows no read of a phone-made object's content by the building-team identity").
- Problem: The file store is not denied to the building team. The packet makes up for this with Cloud Storage data-access logs. But TASK-014 scopes and checks logging, and routing to the locked bucket, only for the vault and its key. No criterion shows that file-store reads are logged from before the first phone recording, or that those logs are kept until TASK-018 AC1 runs. Without them, TASK-018 AC1's "no read" check could pass on an empty log.
- Why it matters: This is the only control on the file store's real plain-wall videos. An absent log would look the same as a clean one.
- Requested change: Add to TASK-014, in its In-scope and in a criterion such as AC4 or AC5, that Cloud Storage data-access logs cover the file store before TASK-016 starts, and say where they are kept until TASK-018 ends.

## Notes for the lead (not findings)
- The two residual exposures in the verdict line need komy's own decision at handoff approval: Q-199 as risk-owner, recorded as a risk acceptance, and the uncapped spend as sponsor. Neither is accepted by this review.
- In the fallback path of "Task order", where the key has gone before TASK-018 AC1, komy's written steps must also cover the AC1 checks: the store check through the staff website, and the log search. TASK-018 AC1 Environment already allows "komy's written steps", so the planner only has to include them.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in readiness-006 on the SLICE-001 packet. SLICE-001 stays parked and is not in this candidate. |
| F-002 | 001 | fixed | As F-001. No measuring item is in this candidate (DEC-014, DEC-015, TASK-015 AC5, TASK-016 AC6). |
| F-003 | 001 | fixed | As F-001 (Q-127, Q-160). |
| F-004 | 001 | fixed | As F-001 (Q-128). |
| F-005 | 001 | fixed | As F-001 (Q-129). |
| F-006 | 001 | fixed | As F-001 (Q-130). |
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
| F-020 | 004 | fixed | As F-001 (Q-136). |
| F-021 | 004 | fixed | As F-001 (Q-137, carried here as reading R-G). |
| F-022 | 004 | fixed | As F-001. |
| F-023 | 005 | fixed | As F-001. |
| F-024 | 005 | fixed | As F-001. |
| F-025 | 006 | fixed | R-F and R-G are registered as Q-202, with the consequence of declining stated. |
| F-026 | 006 | fixed | Trial paths are pinned byte-for-byte to Base-sha (TASK-014 AC7, TASK-015 AC5). |
| F-027 | 006 | fixed | Q-162 answered. Not reopened. |
| F-028 | 007 | fixed | Closed in readiness-009. Not reopened. |
| F-029 | 007 | fixed | Closed in readiness-009. Not reopened. |
| F-030 | 007 | fixed | Closed in readiness-009. Not reopened. |
| F-031 | 007 | fixed | Closed in readiness-008. Not reopened. |
| F-032 | 007 | fixed | Closed in readiness-008. Not reopened. |
| F-033 | 007 | fixed | Closed in readiness-009. Not reopened. |
| F-034 | 008 | fixed | Closed in readiness-009. Not reopened. |
| F-035 | 008 | fixed | Closed in readiness-009. Not reopened. |
| F-036 | 008 | withdrawn | Withdrawn in readiness-009. Not reopened. |
| F-037 | 009 | withdrawn | Withdrawn in readiness-010 (invalidated v009, SLICE-014 done). Not reopened. |
| F-038 | 009 | withdrawn | As F-037. |
| F-039 | 009 | withdrawn | As F-037 (settled by Q-193). |
| F-040 | 009 | withdrawn | As F-037. |
| F-041 | 009 | withdrawn | As F-037. |
| F-042 | 009 | withdrawn | As F-037. |
| F-043 | 010 | fixed | "How the building team checks the stores" names the route for each store: a guarded store check returning no values (TASK-015 AC3), the file store limited and logged, no direct database connection, and backups by recorded reasoning with no restore. TASK-015 AC1 is narrowed. F-048 covers a remaining gap in the logs. |
| F-044 | 010 | fixed | Server-side per-object encryption is fixed, with no default key on the vault (TASK-014 In-scope, AC2, AC3). F-046 covers the separate question of the secret-service key. |
| F-045 | 010 | fixed | "Task order" puts deletion before the key deadline, with a 3-day trigger and komy's fallback by opaque id. S7 and TASK-018 AC5 keep the first key's latest date for any replacement. |
