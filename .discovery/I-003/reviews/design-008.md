# Review - design pass 008

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 008
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v011
Candidate-hash: sha256:47ea5c1f26a05cd702e294f3c3645c1d436dafa7d29ed801d6124fe05b18ffbc
Inputs: .discovery/I-003/baselines/design/v011 (MANIFEST.md: parent requirements v017 sha256:cf8935b3...64c1, previous v010). In 04-system-design.md I read in full the header (lines 1 to 77), "In plain words" and "Decided direction" (lines 78 to 185), Runtime flow 11 (lines 430 to 474), "Restore and replay" from "Replay starts from the phone" to the end of "Reconciliation" (lines 1200 to 1338), Rollout (conditions table and steps 1 to 7), "Delegated to implementation" with the "Not delegated" paragraph, path P77, and the rework rows F-026 to F-038 and the Q-152 to Q-155 row. In 05-data-and-risk.md I read in full the data concepts table, "Classification, purpose and access", the start of the retention table, the failure-mode rows near the size row, "Proposed questions" (PQ-117 to the field-day person), RISK-123's treatment, RISK-124 and VER-101 to VER-113. I read adr/ADR-003.md and adr/ADR-004.md in full. Everything else was checked by search only: "under review", v015 and v017 across the candidate, F-035 to F-038, Q-150 to Q-156, PQ-15x in 03-options, ways a size is corrected or versioned, and ADR-002, ADR-006, ADR-007, ADR-008 and ADR-009 for their requirements citations. From requirements v017 02-requirements.md I checked by search R-34, FR-013's statement ("typed in while the home is registered") and the FR-032 contract-version oracle. Guidance: charter .discovery/_toolkit/roles/architecture-reviewer.md, CLAUDE.md, .discovery/_toolkit/SYSTEM.md and .discovery/I-003/MANIFEST.md (whole file: Questions to Q-156, Decisions, Risks, Invalidations, Transition log to the v011 freeze). Prior reviews: reviews/design-007.md and design-006.md in full. Together their closure tables close design-001 to design-005 by number. The dispatch context included a memory index about standing approvals for another initiative (I-002) and recorded owner answers ("Send back to fix (Recommended)", and Q-152 to Q-155). I did not use the memory index. The owner answers appear in the MANIFEST register and transition log, and I used them only to check that the candidate applies them. None of them approves this candidate. I have no shell, so I could not recompute the aggregate hash. The value above is the one the lead supplied, and it matches the MANIFEST row for design/v011.
Verdict: PASS
Residual-risks: none

Summary: v011 fixes all four design-007 findings and applies komy's answers Q-152 to Q-155 faithfully. The design now builds option B of Q-155 ("The payment stands"), so no designer default replaces an owner-decided refund, and F-035's gate is no longer needed. The server records each payout or refund the reconciliation finds and never instructs a second money movement for that fee. The provider key is only a second guard, in 04, ADR-003, P77, VER-106 and RISK-124 (F-036). RISK-124's statement and remainder now match what the design builds, including the Q-155 case. The size sample record has a classification and reader row and a 2-year keeping period (Q-153), and VER-113 tests both (F-037). ADR-003, ADR-004 and ADR-007 cite v017, and ADR-004 cites Q-150 as answered (F-038). No critical, high or medium finding remains. The three new low findings come from applying Q-152 and from the ADR clean-up. None blocks the owners' decision.

## Findings

### F-039 - [low] PQ-157 (register Q-156) is due "before the first tape-sample visit", but the design applies option A until it is answered, and nothing ties the monthly draw to a rollout step
- Where: 05-data-and-risk.md "Proposed questions" PQ-157 ("non-blocking for design approval; before the first sample visit ... Until answered, (A) applies"); MANIFEST Q-156 (Due: "before the first tape-sample visit", open); 04-system-design.md Runtime flow 11 ("On the first day of each month the server draws 5 live listings", "How long a listing may stay 'under review' ... is not set"); "Not delegated (need komy)"; Rollout steps 5 and 6 and VER-107 (no sample condition); VER-113 (no start condition).
- Problem: The question names a gate, but the design does two things that do not fit it. It runs the draw from whenever the live copy has live listings, and it fills the answer with option A until komy answers. Option A is the designer's recommendation and the closest reading of Q-152 ("until the lister corrects it"). Even so, applying it "until answered" is a default chosen for the owner, and nothing stops the first visit before Q-156 is answered. The design also does not say whether the draw starts in the no-money pilot (step 5) or only at launch (step 6). The flow is titled "After-launch", but the draw has no condition.
- Why it matters: This is the design-001 F-022 and design-007 F-035 pattern again: a stated question gate that nothing enforces. Under A, a listing whose lister never corrects the size stays paused with no limit while the subscription runs. komy has not chosen that yet.
- Requested change: Tie the first draw to a named rollout step, and either make it wait for komy's answer to Q-156 (in VER-113 or next to that step) or drop the "until answered" default and state the gate only. Also say which step starts the draw (pilot or live).

### F-040 - [low] A size corrected after a sample finding can change the size a renter with a running hold paid on, and the design does not say which size that renter's mismatch check uses
- Where: 04-system-design.md Runtime flow 11 ("the corrected size is typed in ... a hold already running is not changed"); VER-113 ("changes no running hold, fee or strike"); 05-data-and-risk.md data concept "Area measurement" (no version, no link to a reservation) against "Contract version" ("version shown at payment"); requirements v017 FR-013 ("typed in while the home is registered"), FR-022 and R-34 (the 5% test at a viewing compares the tape with the shown size), FR-032 oracle (3) (the contract version shown at payment is stored with the reservation).
- Problem: Before Q-152, sizes were set only at registration. Q-152 adds a second path: correcting the size on a live listing, which may have a hold running. The design keeps the running hold's state and fee unchanged. It does not say whether that renter's viewing and any mismatch alert compare the tape with the size shown at payment or with the corrected size. Areas have no version and no record of what was shown at payment, unlike the contract.
- Why it matters: If the corrected size replaces the old one, a renter who paid on an inflated size could lose the E10 refund that R-34 gives them, and support would have no stored record of what they were shown. The planner would have to decide this rule.
- Requested change: State which size a running hold's mismatch check uses. Paying on the shown size fits FR-032's pattern and Q-152's "a hold already running is not changed". Store what the reservation was shown, or keep the earlier size values with their times, and add the case to VER-113 or a hold path.

### F-041 - [low] ADR-002, ADR-006, ADR-008 and ADR-009 still cite requirements v015
- Where: adr/ADR-002.md Context ("bound by the outcomes in 'Hold end states' of requirements v015"; "v015 adds komy's answers Q-109 to Q-114") and Decision ("then the v015 table order"; "written into v015 rule 3 and FR-021"; "a hold past it has no v015 row"); adr/ADR-006.md Context ("Requirements v015 (FR-029, rule 9, R-32, Q-101, Q-103) set") and Decision ("v015 rule 3 (i), (ii)"); adr/ADR-008.md Context ("Requirements v015 set 99.5% availability"); adr/ADR-009.md Context ("Requirements v015 set 9 of 10 tours"). Compare the 04 header ("every requirement id cited here is a node of v017") and the F-038 rework row.
- Problem: design-007 F-038 listed only ADR-003, ADR-004 and ADR-007, and those are fixed. The same stale citation is in four more ADRs. Some mentions are history ("v015 adds"), but ADR-002's precedence rule and ADR-006's hold rule point at v015 as the binding source. The cited rules are unchanged in v017, so the meaning is the same.
- Why it matters: ADR-002 is the hold flow's contractual record. A planner checking its precedence order would be sent to an invalidated bundle.
- Requested change: Restate the binding references in these four ADRs against v017, and keep "v015 added" only where it is history. Alternatively, add one line to each ADR saying that its v015 references read as v017.

## Notes (not findings)
- Q-155 asked about the case after 48 hours without re-entry. The design closes the case on a found payout at reopening. The money result is the same as option B, and the hold has already ended with that payout, so I read this as applying B, not as a new decision. Support's step of recording "which row paid and its strikes" has no stated time limit. As far as I can see, the v017 rows that pay the landlord carry no landlord strike, so this is a recording step only.
- Q-152's answer says "the landlord corrects the size", but the design asks "the lister". When an agent or caretaker listed, they own the listing content (Q-059), so this is consistent. komy may want to know.
- The listing has one "under review" state for two causes: an open mismatch alert and a sample finding. Rejecting an alert returns the listing "to the state it paused", so the two causes compose in the usual order. The planner should keep them as separate flags so that one cannot clear the other.
- The 03-options proposal id PQ-152 (field-day person) is not register Q-152 (tape-sample finding). The register shifted the numbers by one (Q-152 to Q-156 are PQ-153 to PQ-157). The 05 text avoids the clash by not numbering the field-day question.
- RISK-017 on its v017 wording, RISK-124 as now worded, and the keeping periods (including Q-153 and Q-154, which komy has answered) still need the owners' own steps on this candidate. The 2026-12-24 approvals were for v006 and are invalidated. Register Q-148 and Q-151 are still open, and closing them is the lead's step.
- A PASS means only that no finding blocks the owners' decision. This review approves nothing and accepts no risk.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Unchanged since design-007. DEC-015 and DEC-016 conditions in the Rollout table, intake switch, VER-107 and RISK-123. |
| F-002 | 001 | fixed | Unchanged (ADR-006, P61, VER-110). |
| F-003 | 001 | fixed | Unchanged. |
| F-004 | 001 | fixed | Unchanged (432.5 h, A = P minus 411.5 h). |
| F-005 | 001 | fixed | Unchanged. RISK-102 is still residual. |
| F-006 | 001 | fixed | Unchanged. |
| F-007 | 001 | fixed | Unchanged. |
| F-008 | 001 | fixed | Unchanged. |
| F-009 | 001 | fixed | Unchanged. |
| F-010 | 001 | fixed | Unchanged. |
| F-011 | 001 | fixed | The journal (7 days, Q-154) and the sample record (2 years, Q-153, with a classification row) are now mapped. |
| F-012 | 001 | fixed | Unchanged. RISK-121 remains. |
| F-013 | 001 | fixed | Unchanged (Rollout step 5, VER-107). |
| F-014 | 001 | fixed | Unchanged. The remaining ADR citations are raised as F-041. |
| F-015 | 001 | fixed | Unchanged. RISK-122 remains. |
| F-016 | 001 | fixed | Unchanged. |
| F-017 | 002 | fixed | Unchanged. |
| F-018 | 002 | fixed | Unchanged. |
| F-019 | 002 | fixed | Unchanged. |
| F-020 | 002 | fixed | Unchanged. |
| F-021 | 003 | fixed | Unchanged. |
| F-022 | 003 | fixed | Unchanged (Rollout step 5, VER-107). The same pattern for Q-156 is raised as F-039. |
| F-023 | 004 | fixed | Unchanged. |
| F-024 | 004 | fixed | Unchanged. |
| F-025 | 004 | fixed | Unchanged. |
| F-026 | 005 | withdrawn | Withdrawn in design-006 into F-030. Its content stays fixed (fallback case never proved by the journal; VER-106, RISK-124). |
| F-027 | 005 | withdrawn | Withdrawn in design-006 into F-030. Its content is now settled by komy's Q-155 (option B), applied in "Money already moved in the lost window", P77, VER-106 and RISK-124. |
| F-028 | 005 | withdrawn | Withdrawn in design-006 into F-030. Its content stays fixed ("Lost decisions on an ended hold's disagreement", VER-106, RISK-124). |
| F-029 | 005 | withdrawn | Withdrawn in design-006 into F-030. Its content is settled by komy's Q-154 (7 days), applied in "Request journal", the mapping row and VER-107. |
| F-030 | 006 | fixed | Unchanged since design-007. |
| F-031 | 006 | fixed | Unchanged since design-007. Classification is now added (F-037). |
| F-032 | 006 | fixed | Unchanged. |
| F-033 | 006 | fixed | Unchanged (tour point per area, ADR-004). |
| F-034 | 006 | fixed | Unchanged. The four remaining ADRs are raised as F-041. |
| F-035 | 007 | fixed | komy answered Q-155 with option B, and the design now builds B, so no default replaces an owner-decided refund. No step 6 gate is needed. RISK-124 names the no-refund remainder. |
| F-036 | 007 | fixed | Before reopening, the server records every payout or refund it finds and never instructs a second money movement for that fee. The provider key is only a second guard (04, ADR-003 Decision, P77, VER-106, where the stand-in receives no refund instruction, and RISK-124). |
| F-037 | 007 | fixed | Classification row added (personal; the size sample account for its drawn listings, support for a listing under review, komy for the report; views logged; never public). Keeping is 2 years (Q-153), tested in VER-113. The new open question Q-156 is raised separately as F-039. |
| F-038 | 007 | fixed | ADR-003, ADR-004 and ADR-007 cite v017, and ADR-004 cites Q-150 as answered (VER-113) and Q-152. The same issue in ADR-002, ADR-006, ADR-008 and ADR-009 is raised as F-041. |

Residual risks the owners should see at design approval (named, none accepted here): RISK-017 on its v017 wording (risk-owner), RISK-124 as now worded, including the Q-155 no-refund case (risk-owner), RISK-123, RISK-122, RISK-121, RISK-120, RISK-119, RISK-118, RISK-116, RISK-115, RISK-114, RISK-113, RISK-109, RISK-107, RISK-103 and RISK-102 (risk-owner). RISK-117 (cost, no ceiling) is for the sponsor. RISK-111 is withdrawn in the candidate.
