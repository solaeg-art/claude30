# Review - readiness pass 010

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 010
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v011
Candidate-hash: sha256:b578e9f7aac1fccffbe5022f14a5ad8d20d96c8af916c25a15cbb44640acb7c6
Inputs: .discovery/I-003/baselines/handoff/v011 (artifacts/07-execution-handoff.md, the decisions directory listing DEC-007, DEC-008, DEC-014, DEC-015, DEC-016, evidence SRC-030 listing, and MANIFEST.md). The approved parents the packet cites: delivery v006 06-delivery-map (SLICE-015); design v011 04-system-design ("Deployment", "Trust boundaries", "Vault permissions"), 05-data-and-risk (RISK-113, RISK-117, RISK-121) and adr/ADR-005. Also .discovery/I-003/MANIFEST.md (Repository, Baselines, Approvals, Questions Q-191 to Q-202, Assumptions, Risks, Invalidations, Transition log); charter .discovery/_toolkit/roles/independent-challenger.md; template REVIEW.md; CLAUDE.md; .discovery/_toolkit/SYSTEM.md; prior review readiness-009.md, which carries the closure rows of passes 001 to 008; a read-only look at /home/user/kenya-rentals/.git (HEAD, refs/heads/main, refs/remotes/origin/main). The dispatch carried background text copied from the coordinator session: owner answers about the test copy, the key risk and the permission steps; remarks about an environment variable; a pasted service-account file; and a note about an earlier interruption. It also carried a memory index. This reviewer did not use any of it, and relied on owner answers only as MANIFEST.md records them. This reviewer has no shell, so it did not recompute the aggregate hash. The hash above is the one in the MANIFEST.md Baselines row for handoff/v011 (state candidate).
Verdict: NOT READY
Residual-risks: none (the Q-199 exposure and the sponsor's uncapped-spend exposure are named by the packet and listed under "Notes for the lead")

Checks that passed:
- Repository and base. The clone's HEAD is refs/heads/main. refs/heads/main and refs/remotes/origin/main are both cdf6afd259cfb909b34b2b52c471e6f5f662de5d, which equals Base-sha and MANIFEST.md "Repository". Target branch main, with Q-125 and its receipt. Agent-toolkit version and commit match MANIFEST.md.
- Questions. The blocking list is empty. Q-196 to Q-200 are blocking and answered with receipts, and the packet quotes each one faithfully. Q-201 is answered. Q-202 (readings R-F, R-G) is open, non-blocking and due at handoff approval, and the packet says that declining it means a new handoff version. This is the same pattern earlier passes accepted. Q-117, Q-169, Q-027, Q-030, Q-055 and Q-183 are open but do not bind a test copy with made-up data, and each has a stated stand-in.
- Traceability and size. There are five tasks with 7, 7, 7, 6 and 5 criteria, 32 in all, matching the header. Together the task Links cover every SLICE-015 link in delivery v006 except OUTCOME-001, which the Business-value lines name. The Verification lists cover VER-005, VER-012, VER-024, VER-058, VER-059, VER-108, VER-111 and VER-112. A-003 is carried by TASK-016 and TASK-017. Every carried device check in delivery v006 "Includes" has a criterion: picker and no copy, prompts, gallery, clock, network cut, playback, manifest, Swahili, JBIG2 and colour-profile PDFs, current browser and Fetch Metadata. No source files or estimates are prescribed.
- Delivery v006 options the packet had to settle. The stand-ins are kept, with no provider sandbox. The guarded test-only entries are named (TASK-015 AC3). The source-address limit is covered (TASK-015 AC4). HTTPS is covered (TASK-015 AC1).
- The differences from approved text are stated openly. "Time-limited" and "second factor" against the design's Cloud console row are set out under Q-199 with the owner's acceptance. This is not a silent reopen.
- Constraints and stops. The key's text never appears anywhere (S7, TASK-014 AC7). Only made-up data is used, and the only real items are the ones Q-198 allows (S1, S11). The cost level is at the design's 80% alert (S8). Missing regional features go to S9. No wider role is asked for (S10). The trial paths must stay byte-for-byte equal (TASK-014 AC7, TASK-015 AC5). Execution accepts no risk.

## Findings

### F-043 - [medium] The packet does not say how the building team checks the vault, file store, database and backups that the same packet shuts it out of
- Where: 07-execution-handoff.md TASK-015 AC1 ("The database and the buckets refuse a direct connection from the building session's own identity"); TASK-014 In-scope ("the database and the buckets accepting connections only from the server's identity"); TASK-016 AC3 (the building team finds "that its filming place is in the vault only, not in the database, the file store object or its metadata"); TASK-018 AC1 (gone "from the vault, with no soft-deleted copy or older version"; "a search of the database, the server logs and the backups' contents"); TASK-014 Out-of-scope ("backups and restore drills"); S6 ("by any route other than running as the server"); design v011 ADR-005 (ID documents released only to an approver or backup session).
- Problem: Three criteria need the building team to look inside the vault, the file store objects and their metadata, the database, and the database backups. TASK-014 and TASK-015 make all of these refuse the building team's identity. The only route the packet leaves open is to run code as the server's identity. The packet treats that route as an accepted weakness (Q-199), not as a way to inspect. The checks also touch real data. The filming places are real (Q-198), and checking that one "is in the vault" or "is gone" could mean reading it. Searching "the backups' contents" needs a Cloud SQL restore, and TASK-014 puts restores out of scope. There is also a side point. Editor holds object read across the project, so only a second deny rule, which is not one of komy's three Q-200 steps, would make the file store bucket refuse the building team. So TASK-015 AC1 cannot pass for the file store as the packet is written.
- Why it matters: The planner has to invent a security method. One choice is whether the building team may read, or only confirm, real filming places through the server's identity, which bypasses the vault alert and ADR-005's "approver or backup only". Another is whether to restore a backup, with its cost and a copy of the data. A third is whether to add a deny rule on the file store. Different planners would choose differently, and each choice changes who reaches the slice's only real data.
- Requested change: State the approved inspection route for each store, for example a logged, guarded server route that reports only existence, counts and metadata and never a filming place's value, or checks done by komy. Say whether the "backups" check is a restore or a reasoned check of where the data was ever written. Either add the file store deny rule to komy's steps or narrow TASK-015 AC1 to what Editor can be refused.

### F-044 - [medium] "Exactly one identity" may hold decrypt on the vault key, but the packet does not say how the vault is encrypted
- Where: 07-execution-handoff.md TASK-014 Outcome and AC2 ("a vault bucket encrypted with its own key"); TASK-014 AC3 (Tolerance "exactly one identity with each permission"; "A deny rule refuses both to every other identity"); design v011 "Vault permissions" ("Designer background knowledge, unverified"); ADR-005.
- Problem: The packet does not say whether the vault is encrypted by the bucket, with the key service key set as the bucket's default key, or whether the server encrypts each object itself with the vault key, as the local copy's vault key suggests. If the bucket does it, Google's storage service uses its own service identity to encrypt and decrypt with the key. That identity must then hold decrypt, and a deny rule for "every other identity" would refuse it, so the vault could not be written or read. If the server does it, AC3 can hold, but the packet never says that this is the method.
- Why it matters: This is an architecture choice about the most sensitive store. It decides whether AC3's tolerance can be met at all. A planner who picks the bucket method will hit a contradiction part-way through. That is not one of the listed feature gaps in S9, so it would have to be argued under S4 during execution.
- Requested change: Fix the encryption method for the vault on the test copy. If it is the bucket's default key, name the storage service identity as the one allowed exception in the deny rule and in AC3's tolerance. If the server encrypts, say so, and say that the bucket itself uses no vault-key default.

### F-045 - [low] The 30-day key deadline can arrive before the real-data deletion, and a replacement key's deadline is not stated
- Where: 07-execution-handoff.md "Task order" ("the key is deleted ... in any case by 30 days after the key was made ... even if earlier tasks are not finished"); TASK-018 Delegated-choices ("provided the key is deleted last") and AC1, AC5; S7 ("komy deletes the key and makes a new one before work goes on"); Q-199.
- Problem: If day 30 comes first, the key is deleted while TASK-018 AC1 (deleting the real videos and filming places, Q-198) may still be undone. Only the building team's tools are set up to do that deletion and check it. The packet does not say who then deletes the real data, or whether a new key, and a new owner answer, is needed. S7 also allows a replacement key, but the packet does not say whether Q-199's 30 days restart for it or still count from the first key.
- Why it matters: Two owner instructions, Q-198 (delete the real data) and Q-199 (delete the key by day 30), can conflict, and the planner or the lead would have to choose between them.
- Requested change: State what happens when day 30 arrives first, for example that the AC1 deletion is done before the key goes, or that it becomes a stop and return. State how Q-199's latest date applies to a key made under S7.

## Notes for the lead (not findings)
- The Q-199 exposure (risk-owner) is answered in MANIFEST.md Questions but not yet recorded as a residual-risk acceptance. The packet says the lead records it at handoff approval. A later READY WITH ACCEPTED RISKS verdict would list it.
- The packet names, and does not accept, the sponsor's exposure that a leaked key or a wrong size could spend past USD 100 before anyone acts. RISK-117, as accepted on 2026-12-24, covers an uncertain estimate, not spending started with a leaked credential. It needs the sponsor's own decision at approval.
- Google may need extra owner-only steps to set a deny rule on only the vault bucket and key, for example resource tags and the role that may set deny rules. S10 already covers this, because the building team writes the step for komy.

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
| F-025 | 006 | fixed | The readings pattern holds again: R-F and R-G are registered as Q-202, with the consequence of declining stated. |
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
| F-037 | 009 | withdrawn | It concerned TASK-013 of handoff v009, which is invalidated. SLICE-014 is done (cdf6afd). MANIFEST.md A-004 passed it to the TASK-013 building planner. In this packet every phone home is marked empty, so it does not arise. |
| F-038 | 009 | withdrawn | It concerned TASK-012 of the invalidated v009. SLICE-014 is done, and A-004 passed it to the building planner. No holiday case is in this candidate. |
| F-039 | 009 | withdrawn | It concerned TASK-013 of the invalidated v009. Settled during building by Q-193 (grace ends 00:00 Kenya time at the start of day 8). Not in this candidate. |
| F-040 | 009 | withdrawn | It concerned TASK-010 of the invalidated v009. A-004 passed it to the building planner. No tenant number is used in this candidate. |
| F-041 | 009 | withdrawn | It concerned TASK-010 of the invalidated v009. A-004 passed it to the building planner. SLICE-014 is done. |
| F-042 | 009 | withdrawn | It concerned TASK-013 of the invalidated v009. A-004 passed it to the building planner. SLICE-014 is done. |
