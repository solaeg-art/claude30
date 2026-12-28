# Review - design pass 006

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 006
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v008
Candidate-hash: sha256:55dd75519d477cd667145796c413f66eaf5b72f8e64350c4c09e1afc956d2575
Inputs: .discovery/I-003/baselines/design/v008 (MANIFEST.md, parent requirements v017 sha256:cf8935b3...64c1 and previous v007 as recorded). In 04-system-design.md I read in full the header, "In plain words", "Decided direction", Containers, Integrations, Deployment, Trust boundaries, Runtime flows, "Restore and replay" from the request journal to the end of the late-receipt rule, Quality targets, Capacity, Rollout, Rollback, Operational ownership, Stack selection, "Delegated to implementation", "Coverage of requirements v015", "Rework of design-001 to design-004" and "Update after Q-146". The hold flow was checked by search only, because the update table says it is unchanged from v006, which design-005 reviewed. In 05-data-and-risk.md I read the header, the data concepts table, lineage, the abuse-case size row, "Proposed questions", the RISK-111 and RISK-017 notes, RISK-122 to RISK-124 and VER-101 to VER-109. I also read adr/ADR-004.md and decisions/DEC-014.md, DEC-015.md and DEC-016.md in full, and 03-options.md lines 1 to 140, 255 to 314 and 405 to 428. Everything else in the candidate was checked by search only: SPIKE-001, ARCore, ARKit, camera, measuring, cannot measure, per-phone, DEC-010 to DEC-013, Q-116, Q-148, Q-150, Q-151, F-026 to F-029, journal, fallback, photo and tour link. From .discovery/I-003/baselines/requirements/v017/artifacts/02-requirements.md I read the node headings (the BR, FR, NFR, CON and RISK ids match the design's coverage table), FR-008, FR-013, NFR-005, RISK-017, VER-007, VER-012 and VER-039. Guidance: charter .discovery/_toolkit/roles/architecture-reviewer.md, template .discovery/_toolkit/templates/initiative/REVIEW.md, CLAUDE.md, .discovery/_toolkit/SYSTEM.md and .discovery/I-003/MANIFEST.md (Questions Q-146 to Q-151, Decisions, Risks and the 2026-12-28 invalidation). Prior reviews: reviews/design-001.md to design-005.md. I also read reviews/requirements-014.md for F-058 and F-059, which the candidate cites. The dispatch context included a memory index about standing approvals for another initiative, I-002, and a recorded owner answer, "Confirm A and A (Recommended)". I did not use the memory index. The owner answer appears in the candidate only as the decided record in DEC-015 and DEC-016. Neither approves this candidate. I have no shell, so I could not recompute the aggregate hash. The value above is the one the lead supplied, and it matches the MANIFEST row for design/v008.
Verdict: PASS
Residual-risks: none

Summary: v008 is design v006 with camera measuring taken out, as Q-146, requirements v017 and the decided records DEC-014, DEC-015 and DEC-016 (all Option A) require. The measuring module, ARCore, the measuring switch and SPIKE-001 are gone from containers, Runtime flow 2, ADR-004, Rollback, Stack selection, VER-107 and VER-108. "Conditions before anything real" now matches DEC-015 and DEC-016: SPIKE-003 and the provider's written reply, both before Rollout step 5, with nothing for measuring. RISK-017 is used only by its id, in its v017 wording, Residual: yes, and the design states that its earlier acceptance covered only the v015 wording. The design does not quietly add any size control. VER-039 can be met: I found no camera-measuring step anywhere in the candidate. No critical, high or medium finding remains. Five low findings follow. F-030 carries forward the four low findings of design-005, which v008 neither fixes nor routes. The other four are new and come from the update.

## Findings

### F-030 - [low] The four low findings of design-005 (F-026 to F-029) are still open in v008, and RISK-124 still says that ended holds are not exposed to E20
- Where: 04-system-design.md "Restore and replay" (request journal, "If the journal for the window is incomplete or unreadable, the fallback ...", "When a restore case is proved", "Lost staff decisions"); "Rework of design-001 to design-004" (ends at F-025); "Update after Q-146" ("every other part is design v006 as approved"); 05-data-and-risk.md RISK-124 Statement ("Ended holds are not exposed to E20 (F-023)") and the "Request journal line" row (kept 7 days).
- Problem: design-005 raised F-026 to F-029 against v006, did not block on them, and asked for each to be closed in the next rework or carried into the Gate 5 packet. v008 does not mention them, and the text they point at is unchanged. A fallback restore case still has nothing to count, so it can count as proved at once (F-026). A payout already carried out in the lost window can still meet an E20 refund (F-027). A staff decision lost in the window on an ended hold's disagreement can still be overridden by E20 (F-028). RISK-124's sentence "Ended holds are not exposed to E20" is still not true for this case. The journal's 7-day keeping period is still a choice the designer made, not one mapped to an FR-025 or CON-005 kind (F-029). The 2026-12-24 data-owner and risk-owner approvals that may have covered these gaps were for v006, and that approval is now invalidated.
- Why it matters: The risk-owner will be asked again to accept RISK-124 as worded, and the data-owner to confirm the keeping periods. As written, neither request shows these gaps, so an acceptance would not cover them.
- Requested change: Close F-026 to F-028 in "Restore and replay", P77 and VER-106, or name each one in RISK-124's remainder and correct its sentence about ended holds. Map the journal to an existing FR-025 or CON-005 kind, or put its 7 days to the data-owner as a question (F-029). Add a row for each finding to the rework table.

### F-031 - [low] Q-150 is "needed before design approval" in the decided DEC-015 but "non-blocking" in 03-options, and the sample record it would fill has no data mapping
- Where: decisions/DEC-015.md Option A "Downstream consequences" ("Q-150 must still be answered before design approval (it is the only planned size check)") and Record 2 "Consequences acknowledged" ("Q-150 needed before design approval"); 03-options.md Questions row Q-150 ("non-blocking under DEC-015 Options A and B"); 04-system-design.md Rollout table RISK-017 row ("Must hold before: design approval"), header ("Q-150 ... stays open; this design sets no number for it"); 05-data-and-risk.md "Proposed questions" Q-150 ("the design only provides the sample record (listing, area, tape length and width, tape photos, result)"); the data concepts and mapping tables (no sample record row).
- Problem: komy acknowledged, as risk-owner, that Q-150 is answered before design approval. 04 and 05 follow that, but 03-options still calls Q-150 non-blocking under Option A, and the register lists it as non-blocking. The sample record is the only planned size check besides renters' own tape measures. It holds tape photos taken inside real listed homes, but it is not a data concept and has no keeping period in the mapping table, which says that every kind of data is mapped.
- Why it matters: If komy is asked using the 03-options wording, design approval could go ahead with VER-007's live sample still having no size, frequency or owner. That would be against what she acknowledged in DEC-015. Real-home photos without a keeping period would repeat the F-029 pattern.
- Requested change: Make the 03-options class for Q-150 match DEC-015 (needed before design approval), and remind the lead to ask it before approval. Add the sample record to the data concepts and mapping tables, with a keeping period taken from an existing FR-025 kind, for example the 2-year mismatch-record period, or from a question to the data-owner.

### F-032 - [low] The Rollout conditions table uses the wrong DEC-016 letters
- Where: 04-system-design.md Rollout "Conditions before anything real": the SPIKE-003 row is marked "DEC-016 (a)" and the provider row "DEC-016 (c)". decisions/DEC-016.md Option A: "(a) the measuring part as DEC-015 decides it ... (b) SPIKE-003 has run in Kenya and passed ... (c) the payment provider has confirmed in writing".
- Problem: SPIKE-003 is DEC-016 condition (b), not (a). Condition (a) is the measuring part, which the table lists under DEC-015 alone.
- Why it matters: VER-107 and the live-copy intake switch record each condition as evidence against its decision. A wrong letter makes it harder to trace that every DEC-016 condition is met, and easier to argue that one is not needed.
- Requested change: Cite SPIKE-003 as DEC-016 (b). Show the measuring row as DEC-015, which is also DEC-016 (a).

### F-033 - [low] FR-008 acceptance-oracle (2), "every measured area links to where it appears in the tour", has no design element now that sizes are typed in
- Where: requirements v017 FR-008 Statement ("next to where the area appears in the tour") and Acceptance-oracle (2); 04-system-design.md Runtime flow 2 (size typed in, label and odd-shape note only), coverage row FR-008 ("one area record per room ... with the label and odd-shape note"); 05-data-and-risk.md data concepts row "Area measurement" (key relationship: listing only); ADR-004 Decision.
- Problem: The area record is related only to the listing. It has no reference to a tour or to a position in the tour, and no step in Runtime flow 2 asks the lister to mark where each area appears. Typed-in sizes are entered apart from filming, so nothing in the design creates the link that FR-008 requires.
- Why it matters: VER-007 and the renter's match check depend on a renter seeing which size belongs to which part of the tour. Without the link, the planner would have to invent the data and the lister step.
- Requested change: State how each area is linked to its place in the tour, for example a tour position chosen by the lister in the size step. Add it to the "Area measurement" concept and to the FR-008 coverage row, or record a deferral that names a question.

### F-034 - [low] 04-system-design still calls v015 the baseline in places
- Where: 04-system-design.md header ("every requirement id cited here is a node of v015"), heading "Coverage of requirements v015 (F-014)", "Hold state flow" ("against 'Hold end states' in requirements v015"), "Decided direction" and Runtime flow 6 ("v015 states"). Compare 05-data-and-risk.md header ("every requirement id cited is a v017 node").
- Problem: The parent baseline is v017. The coverage section explains the change, and I checked that v017 has the same BR, FR, NFR, CON and RISK ids. Even so, the header claim and the section titles still point at a superseded baseline.
- Why it matters: The building team's packet cites this design. A reader checking a rule against "v015" would be sent to an invalidated bundle.
- Requested change: Restate these references against v017, or add one sentence in the header that v015 references read as v017 for every node that v017 did not change.

## Notes (not findings)
- DEC-014, DEC-015 and DEC-016 are decided with receipts, and each condition they set is traced in "Decided direction" and the Rollout table. The DEC-010 and DEC-011 clauses behind F-001 and F-018 now come from DEC-015 and DEC-016, as the update table says.
- Q-151 is treated as answered by DEC-015. DEC-015's text says it is the record that Q-116 asked for, and komy decided it. The register still shows Q-151 as open. Closing it is the lead's step.
- Register Q-148 still asks komy to agree that RISK-017 is closed (requirements-014 F-058). 03-options marks it for the lead. The risk-owner needs to accept RISK-017 on its v017 wording before design approval, because the MANIFEST acceptance covers the v015 digest.
- The field-day person question (03-options PQ-152) is still a proposal and not in the register. It blocks SPIKE-003, and so Rollout step 5, but not design approval.
- A PASS means only that no finding blocks the owners' decision. This review approves nothing and accepts no risk.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Now re-routed by DEC-015 (risk-owner) and DEC-016 (product-owner), both decided Option A, which supersede DEC-010 and DEC-011. The Rollout table, the live-copy intake switch, VER-107 and RISK-123 enforce SPIKE-003 and the provider's written reply before step 5. The letter mismatch is raised as F-032. |
| F-002 | 001 | fixed | Unchanged since design-005 (ADR-006, P61, VER-110). |
| F-003 | 001 | fixed | Unchanged since design-005. |
| F-004 | 001 | fixed | Unchanged since design-005 (432.5 h, A = P minus 411.5 h). |
| F-005 | 001 | fixed | Unchanged since design-005. RISK-102 is still residual. |
| F-006 | 001 | fixed | Unchanged since design-005. |
| F-007 | 001 | fixed | Unchanged since design-005. |
| F-008 | 001 | fixed | Unchanged since design-005. The journal-scope edges are still open and are carried by F-030. |
| F-009 | 001 | fixed | Unchanged since design-005. |
| F-010 | 001 | fixed | Unchanged since design-005. |
| F-011 | 001 | fixed | Unchanged since design-005. The journal and sample-record mappings are carried by F-030 and F-031. |
| F-012 | 001 | fixed | Unchanged since design-005. RISK-121 remains. |
| F-013 | 001 | fixed | Step 5 now waits for the DEC-015 and DEC-016 conditions, including the provider's reply (Q-115), and for the lawyer's checks and Q-117. |
| F-014 | 001 | fixed | The coverage table is restated for the v017 measuring nodes. The stale v015 references are raised as F-034, and the FR-008 oracle gap as F-033. |
| F-015 | 001 | fixed | Unchanged since design-005. RISK-122 remains. |
| F-016 | 001 | fixed | Unchanged since design-005. The measuring-switch detail is removed. |
| F-017 | 002 | fixed | Unchanged since design-005. |
| F-018 | 002 | fixed | SRC-040 is still cited. The Q-115 readings are now carried by DEC-015 and DEC-016. |
| F-019 | 002 | fixed | Unchanged since design-005. |
| F-020 | 002 | fixed | Unchanged since design-005. |
| F-021 | 003 | fixed | Unchanged since design-005. The fallback edge is carried by F-030. |
| F-022 | 003 | fixed | Unchanged since design-005 (Rollout step 5, VER-107). |
| F-023 | 004 | fixed | Unchanged since design-005. |
| F-024 | 004 | fixed | Unchanged since design-005. |
| F-025 | 004 | fixed | Unchanged since design-005. |
| F-026 | 005 | withdrawn | Not fixed in v008. Withdrawn because F-030 carries it forward unchanged. |
| F-027 | 005 | withdrawn | Not fixed in v008. Withdrawn because F-030 carries it forward unchanged. |
| F-028 | 005 | withdrawn | Not fixed in v008. Withdrawn because F-030 carries it forward, together with RISK-124's sentence that ended holds are not exposed to E20. |
| F-029 | 005 | withdrawn | Not fixed in v008. Withdrawn because F-030 carries it forward unchanged. |

Residual risks the owners should see at design approval (named, none accepted here): RISK-017 on its v017 wording (risk-owner; the earlier acceptance covered only the v015 wording), RISK-124 (with the F-030 gaps unless the rework closes them), RISK-123, RISK-122, RISK-121, RISK-120, RISK-119, RISK-116, RISK-109, RISK-107, RISK-103 and RISK-102 (risk-owner). RISK-117 (cost, no ceiling) is for the sponsor. RISK-111 is withdrawn in the candidate because no measuring module exists.
