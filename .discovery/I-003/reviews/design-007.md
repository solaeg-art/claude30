# Review - design pass 007

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 007
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v010
Candidate-hash: sha256:282f7ff85998e71533a3432b28e5e3578857c66b0132593ea8dd5b3915abcec9
Inputs: .discovery/I-003/baselines/design/v010 (MANIFEST.md: parent requirements v017 sha256:cf8935b3...64c1, previous v009). In 04-system-design.md I read in full the header (lines 1 to 130), Runtime flows 1 to 11, "Restore and replay" from the request journal to the end of "Money already moved in the lost window", the Observability table, Rollout ("Conditions before anything real" and steps 1 to 7), the "Not delegated" paragraph, the head of "Coverage of requirements v017", the FR-008 coverage row, the whole rework table (F-001 to F-034) and "Update after Q-146". In 05-data-and-risk.md I read in full the header, "Data concepts and ownership", "Classification, purpose and access", "Retention, residency and deletion" with the mapping table, "Proposed questions" from PQ-117 to the end of the list (Q-150, PQ-153 to PQ-156, field-day person), the opening of RQ-006, the RISK-017 and RISK-111 notes, RISK-112 to RISK-124 and VER-101 to VER-113. I read adr/ADR-003.md and adr/ADR-004.md in full and 03-options.md lines 260 to 270. Everything else was checked by search only: F-026 to F-034, v015, VER-113, PQ-152 to PQ-156, Q-150, idempotency and duplicate, Rollout step 6. From requirements v017 02-requirements.md I checked FR-008 and nearby acceptance oracles by search (design-006 read FR-008 in full). Guidance: charter .discovery/_toolkit/roles/architecture-reviewer.md, CLAUDE.md and .discovery/I-003/MANIFEST.md (Questions to Q-151, Decisions, Risks, Invalidations, Transition log to the v010 freeze). I did not reread .discovery/_toolkit/SYSTEM.md in this pass. Prior reviews: reviews/design-006.md in full, which closes design-001 to design-005 by number. The dispatch context included a memory index about standing approvals for another initiative (I-002) and a recorded owner answer, "Send back to fix (Recommended)". I did not use the memory index. The owner answer appears in the MANIFEST transition log as the reason this rework exists. It approves nothing. I have no shell, so I could not recompute the aggregate hash. The value above is the one the lead supplied, and it matches the MANIFEST row for design/v010.
Verdict: PASS
Residual-risks: none

Summary: v010 fixes all five design-006 findings. RISK-124's statement is now true: it says an ended hold can still meet E20 through a rule 9 disagreement, and it names the journal-gap case, the fallback case (F-026) and the paid-out case (F-027, PQ-156) as residual. Restore and replay, P77 and VER-106 now cover F-026 to F-028. The journal's 7 days is put to the data-owner as PQ-155 and gated at Rollout step 5 and in VER-107 (F-029). Q-150 is answered and applied as Runtime flow 11 and VER-113, with a sample record concept and a mapping row (F-031). The DEC-016 letters are correct (F-032). Every area now has a tour point, and publishing is refused without one (F-033). 04 cites v017 (F-034). No critical, high or medium finding remains. The four new low findings come from the rework itself. Two of them touch what the risk-owner will be asked to accept in RISK-124, so the owners may want them fixed before approval. None blocks the decision.

## Findings

### F-035 - [low] PQ-156 says it must be answered "before real money, Rollout step 6", but step 6, VER-107 and the "Not delegated" list do not include it
- Where: 05-data-and-risk.md "Proposed questions" PQ-156 ("non-blocking for design approval; before real money, Rollout step 6"); RISK-124 Treatment ("remaining: ... a renter with no automatic refund where the landlord was paid in the lost window until PQ-156 is answered"); 04-system-design.md Rollout step 6 (lawyer, provider, cap A, named operator only); 05 VER-107 ("before real money (Rollout step 6), a named operator who has passed VER-106 (RISK-122) and the after-hold cap A approved by komy"); 04 "Delegated to implementation", "Not delegated (need komy)" paragraph.
- Problem: The F-027 rework makes an outcome that is not a v017 row: a restore case whose payout was already made stays open for komy, and the renter gets no automatic refund instead of the E20 that komy chose for C25 (Q-113). The design names this honestly and asks PQ-156. The question's own gate, though, is written only in its text. Nothing in step 6 or VER-107 stops real payments before it is answered. This is the same pattern design-001 F-022 raised for PQ-117.
- Why it matters: Real money could be switched on while the design's default (A) replaces an owner-decided refund, and before komy has chosen between A, B and C. The design also recommends B but builds A. If komy chooses B or C later, the restore flow and VER-106 change.
- Requested change: Add "komy has answered PQ-156" to Rollout step 6, to VER-107's before-real-money list and to "Not delegated". Or move the question to before design approval.

### F-036 - [low] Blocking a second refund relies on the provider honouring an idempotency key days later, and RQ-006 does not ask about that
- Where: 04-system-design.md "Money already moved in the lost window (F-027)" ("a later E20 refund goes under the same key, so the provider refuses it as a duplicate"); 05 RISK-124 Treatment ("a carried-out refund makes a later E20 refund a refused duplicate"); ADR-003 Decision (key "hold id + instruction kind"); 05 RQ-006 items (1) to (9), which do not mention idempotency keys or how long the provider keeps them; VER-106 (tested only against the payment stand-in).
- Problem: The refund carried out in the lost window and the later E20 refund are up to 48 hours or more apart. Whether a provider refuses a repeated key after that long is a property of the provider, and the design has not asked about it. The server already knows about the carried-out refund, because the reconciliation finds it before reopening. Yet the text has the server send the E20 instruction anyway and rely on the provider to refuse it.
- Why it matters: The risk-owner will be asked to accept RISK-124 on the treatment as worded. If the provider does not refuse the duplicate, the renter is refunded twice from held money that no longer exists, or from another hold's funds.
- Requested change: State that the server records a refund or payout found by the reconciliation against the hold's money instruction and never instructs a second one of that kind. Keep the provider key as a second guard only. Alternatively, add the key-keeping question to RQ-006 and word RISK-124 as conditional on its answer.

### F-037 - [low] The size sample record has no classification or access row, and PQ-154's "no sample visit before the answer" is enforced nowhere
- Where: 05-data-and-risk.md data concepts row "Size sample record" (tape photos taken inside real listed homes); "Classification, purpose and access" table (no sample record row); retention row "Size sample records" ("open ... kept meanwhile"); PQ-153 and PQ-154 ("before the first sample visit"; "no sample visit before the answer"); 04 Runtime flow 11 and VER-113 (the server draws 5 listings on the first day of every month after launch, with no condition).
- Problem: The new concept holds photos from inside real homes and the landlord's answer, but it has no class, purpose or reader list. The classification rules say staff screens show only what the case needs, but nothing says who may read sample records besides the "size sample" account. PQ-154 promises that no visit happens before the data-owner answers, but the monthly draw and the visit flow start at launch with no such check.
- Why it matters: This is the F-011 and F-029 pattern again: personal data from real homes with no stated access and an unenforced keeping decision.
- Requested change: Add a classification row for the size sample record, for example personal, with readers the size sample account, support and komy. Make the monthly draw wait for the PQ-154 answer, for example in VER-113, or as a launch condition next to Rollout step 6.

### F-038 - [low] ADR text still calls Q-150 open and cites v015
- Where: adr/ADR-004.md Consequences ("the after-launch sample whose number is open (RISK-017, Q-150)"); adr/ADR-003.md Context ("Requirements v015 set ...") and Decision ("because v015 holds no row for a hold past that total"); adr/ADR-007.md Context ("as requirements v015 state"). Compare 04 header ("every requirement id cited here is a node of v017") and 05 header.
- Problem: design-006 F-034 was fixed in 04, but the ADRs, which are the contractual records the building team reads, still point at v015 and at an unanswered Q-150. The rules cited are unchanged in v017, so the meaning is the same. The references are out of date.
- Why it matters: A planner checking an ADR rule would be sent to an invalidated bundle. ADR-004 would tell them the sample size is still open when Q-150 is answered and VER-113 sets it.
- Requested change: Restate these ADR references against v017, and in ADR-004 cite Q-150 as answered (5 listings a month, VER-113).

## Notes (not findings)
- RISK-124's corrected statement and treatment now match "Restore and replay", P77 and VER-106 for F-026 to F-028. I found no remaining sentence in the candidate claiming that ended holds cannot meet E20.
- The tour-point step (F-033) adds a publishing refusal. It enforces FR-008's "next to where the area appears in the tour" and adds no owner rule. A new tour clears the points, which fits FR-011.
- PQ-153 to PQ-156 and the field-day person question (PQ-152) are proposals and are not yet in the MANIFEST register. Recording them, and closing Q-151 as answered by DEC-015, is the lead's step. 05 also asks the lead to record Q-150's answer as an evidence record. The bundle has none yet, although the register holds the receipt.
- RISK-017 still needs the risk-owner's acceptance on its v017 wording before design approval (Rollout table row). Register Q-148 still asks komy to agree that RISK-017 is closed. 03-options marks that wording for the lead (requirements-014 F-058).
- The 2026-12-24 data-owner and risk-owner approvals were for v006 and have been invalidated. The keeping periods, the residual risks and PQ-155 need the owners' answers on this candidate.
- A PASS means only that no finding blocks the owners' decision. This review approves nothing and accepts no risk.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Unchanged since design-006. DEC-015 and DEC-016 conditions in the Rollout table, intake switch, VER-107 and RISK-123. |
| F-002 | 001 | fixed | Unchanged (ADR-006, P61, VER-110). |
| F-003 | 001 | fixed | Unchanged. |
| F-004 | 001 | fixed | Unchanged (432.5 h, A = P minus 411.5 h). |
| F-005 | 001 | fixed | Unchanged. RISK-102 is still residual. |
| F-006 | 001 | fixed | Unchanged. |
| F-007 | 001 | fixed | Unchanged. |
| F-008 | 001 | fixed | Unchanged. The journal-scope edges are now closed under F-030. |
| F-009 | 001 | fixed | Unchanged. |
| F-010 | 001 | fixed | Unchanged. |
| F-011 | 001 | fixed | The journal and sample-record mappings are added (PQ-155, PQ-154). Classification of the sample record is raised as F-037. |
| F-012 | 001 | fixed | Unchanged. RISK-121 remains. |
| F-013 | 001 | fixed | Unchanged. Step 5 also waits for PQ-155. |
| F-014 | 001 | fixed | The coverage table is now titled and stated against v017. The ADR leftovers are raised as F-038. |
| F-015 | 001 | fixed | Unchanged. RISK-122 remains. |
| F-016 | 001 | fixed | Unchanged. |
| F-017 | 002 | fixed | Unchanged. |
| F-018 | 002 | fixed | Unchanged. |
| F-019 | 002 | fixed | Unchanged. |
| F-020 | 002 | fixed | Unchanged. |
| F-021 | 003 | fixed | Unchanged. The fallback edge is closed under F-030 (F-026 content). |
| F-022 | 003 | fixed | Unchanged (Rollout step 5, VER-107). The same pattern for PQ-156 is raised as F-035. |
| F-023 | 004 | fixed | Unchanged. |
| F-024 | 004 | fixed | Unchanged. |
| F-025 | 004 | fixed | Unchanged. |
| F-026 | 005 | withdrawn | Withdrawn in design-006 into F-030. Its content is now fixed: a fallback case is never proved by the journal (Restore and replay, VER-106, RISK-124). |
| F-027 | 005 | withdrawn | Withdrawn in design-006 into F-030. Its content is now fixed and named as residual (RISK-124, PQ-156). The remaining gate and duplicate-guard points are raised as F-035 and F-036. |
| F-028 | 005 | withdrawn | Withdrawn in design-006 into F-030. Its content is now fixed ("Lost decisions on an ended hold's disagreement", VER-106), and RISK-124's sentence is corrected. |
| F-029 | 005 | withdrawn | Withdrawn in design-006 into F-030. Its content is now fixed: PQ-155 goes to the data-owner and is gated at Rollout step 5 and in VER-107. |
| F-030 | 006 | fixed | F-026 to F-029 are addressed as above and listed as rows in the rework table. RISK-124's statement no longer says that ended holds are not exposed to E20. |
| F-031 | 006 | fixed | Q-150 is answered and applied (Runtime flow 11, VER-113). The 03-options class matches DEC-015. The sample record is a data concept with a mapping row and PQ-154. Classification and the visit gate are raised as F-037. |
| F-032 | 006 | fixed | SPIKE-003 is DEC-016 (b), measuring is DEC-015 and DEC-016 (a), and the provider is DEC-016 (c). |
| F-033 | 006 | fixed | Each area has a tour point (media id and time) set in the size step. The size shows next to it and plays the tour from there, publishing is refused without one, and a new tour clears the points (Runtime flow 2, coverage FR-008, 05 Area measurement, ADR-004). |
| F-034 | 006 | fixed | The 04 header, coverage heading, hold flow and Runtime flow 6 cite v017. The ADRs are raised separately as F-038. |

Residual risks the owners should see at design approval (named, none accepted here): RISK-017 on its v017 wording (risk-owner), RISK-124 (risk-owner; its remainder includes the PQ-156 outcome, and its treatment relies on the duplicate guard raised in F-036), RISK-123, RISK-122, RISK-121, RISK-120, RISK-119, RISK-118, RISK-116, RISK-115, RISK-114, RISK-113, RISK-109, RISK-107, RISK-103 and RISK-102 (risk-owner). RISK-117 (cost, no ceiling) is for the sponsor. RISK-111 is withdrawn in the candidate.
