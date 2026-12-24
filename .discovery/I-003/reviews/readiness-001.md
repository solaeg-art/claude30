# Review - readiness pass 001

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 001
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v001
Candidate-hash: sha256:b73e8afeb9f807b477151a5547c9204cfd6a35e4e9abfd11563fcdcf734a2958
Inputs: .discovery/I-003/baselines/handoff/v001 (07-execution-handoff.md, decisions DEC-005, DEC-010, DEC-011, MANIFEST.md); approved parents requirements v015, design v006 (03-options, 05-data-and-risk, ADR-004, ADR-006), delivery v001 (06-delivery-map); .discovery/I-003/MANIFEST.md (questions, risks, approvals); charter .discovery/_toolkit/roles/independent-challenger.md; template REVIEW.md; CLAUDE.md; read-only look at /home/user/kenya-rentals/.git (HEAD, refs, shallow). No earlier readiness review exists. Background text copied into the dispatch from the coordinator session was not used.
Verdict: NOT READY
Residual-risks: none

Checks that passed: repository, target branch main and Base-sha are present and the local clone's HEAD, refs/heads/main and refs/remotes/origin/main all read 3daa11d6b61ddcdbb0d0b2710a980313233c5462; blocking questions list is empty and the accepted uncertainties are non-blocking for building (Q-119 gates only TASK-004); each task has 4 to 6 criteria and traces to SLICE-001, requirements and VER ids; DEC-010, DEC-011, ADR-004, ADR-006, CON-008, NFR-005, D12, Q-082, Q-115, Q-116 and Q-124 (answered in MANIFEST, receipt user-turn:2026-12-24/Yes to both) are carried; out-of-scope is explicit; no source files or estimates are prescribed; linked residual risks RISK-017, RISK-018, RISK-104, RISK-111, RISK-123 are accepted in MANIFEST by komy as risk-owner; the AC arithmetic checks (9.69 m², +4.2%, 29/30, 27/30 = 90.0%, 28/30 = 93.3%, 38th of 40).

## Findings

### F-001 - [high] TASK-001 AC2 depends on recorded AR sessions that the packet's own data rule forbids and that the building team has no way to obtain
- Where: 07-execution-handoff.md, TASK-001 AC2 (Fixtures, Environment); Packet "Build-test-constraints"; Task order
- Problem: AC2 needs "a recorded AR session of a 3.00 m by 4.00 m rectangle" and "a recorded session with tracking lost". A recorded ARCore session is a camera video of a real room plus sensor data. Build-test-constraints say "no ... photos or videos anywhere: code, tests, fixtures, evidence, results", and TASK-001 AC4 counts zero image or video files. The packet also does not say who records these sessions. The building team cannot hold a phone, and Task order says TASK-001 does not wait for Q-119, the person in Kenya. It also does not say whether such recordings can be replayed on the emulator image it names.
- Why it matters: the planner cannot write the TASK-001 test plan without either breaking a stated data rule or inventing a fixture source and a dependency on the Kenya person. Both are decisions this packet must make, the first for the data-owner. S6 would stop execution on day one.
- Requested change: settle what fixture AC2 uses. Either use a source with no camera video of a real place (for example the emulator's virtual AR scene, or synthetic plane and pose input at the module boundary), stating its known size; or allow recorded sessions under an explicit data-owner reading of D12, saying who records them, where and when. Then correct Task order and Build-test-constraints to match.

### F-002 - [medium] TASK-001 AC2's oracle never compares the measured area with the known 12.00 m²
- Where: TASK-001 AC2, Tolerance column
- Problem: the fixture is "of known size (12.00 m²)" but the tolerance is only "the shown area equals the module's output". A module that returns 9.00 m² for that session passes.
- Why it matters: the only automated accuracy check before the field days cannot catch a wrong area. A defect would then be found only in Kenya, wasting the field days that the one-phone check is meant to protect.
- Requested change: give a tolerance against the known size, or state plainly that accuracy is judged only in the field and that AC2 checks display and "cannot measure" behaviour only.

### F-003 - [medium] A delegated choice in TASK-002 changes what SPIKE-003 measures
- Where: TASK-002 Delegated-choices ("whether each phone records its own reference or one phone records it for all"); ADR-006 Decision; 03-options SPIKE-003
- Problem: in the service, the lister's phone records the filming place and a different phone (the renter's) checks in, measured against it (ADR-006). SPIKE-003 asks how far "each test phone's reported location" is from "the location recorded when the tour was filmed". If each phone records its own reference, the trial measures one device's repeat error, not the error between devices. That would bias the at-the-home distance D small, and more genuine check-ins would be rejected later.
- Why it matters: this is a choice about method and validity that feeds DEC-011 (1) (b) and the distance used in SLICE-004. It is not a choice about how to implement something, so execution should not make it.
- Requested change: fix in the packet how the reference is recorded so that it matches ADR-006 (for example one phone as "lister", readings from the others, or both arrangements reported), and get the architect or product-owner to confirm it if this is a reading of DEC-011.

### F-004 - [medium] The SPIKE-003 report rules do not say which readings count towards D
- Where: TASK-003 AC5; TASK-004 AC1 and AC3; DEC-011 (1) (b)
- Problem: the packet does not say: whether readings with mock flag "true" (the one-phone check takes one on purpose) are left out; whether D and the 95% are worked out over all phones together or per phone (Q-124 settles "each phone on its own" for SPIKE-001 only); or whether readings with a poor reported accuracy are kept. C-PASS also includes away readings at 480 m, although the procedure requires at least 500 m, and the packet does not say how such readings are treated.
- Why it matters: each of these changes D or the SPIKE-003 verdict. The report author would have to choose, and Q-124 shows these readings belong to the owner.
- Requested change: state the inclusion rules for the D calculation and the away check. Where the rule is a business reading (for example per phone or pooled), record komy's answer the way Q-124 was recorded, and add a fixture that tests it.

### F-005 - [medium] How long coordinates are kept goes beyond the delivery wording and has no exception path, yet the packet itself declares it "not a new risk"
- Where: TASK-002 Outcome, In-scope and AC3; "Approvals and residual-risk acceptance" closing paragraph; delivery v001 SLICE-001 Includes
- Problem: delivery v001 says records never hold "coordinates kept after the distance is worked out". The packet keeps the reference coordinate until "finish home" and checks for deletion only after that tap (AC3). No criterion checks that a reading's own coordinate is dropped once its distance is computed. Nothing deals with "finish home" never being tapped, the app crashing, the phone being lost or wiped before finishing, or an export made while a home is unfinished. The packet's author concludes that this is "not a new risk" without a data-owner receipt, in a sensitive profile where property details count as sensitive.
- Why it matters: a lost or unfinished trial phone would hold the location of a real home. That is the exact slip TASK-002's own rationale names, and execution cannot accept or define the treatment.
- Requested change: bring the behaviour in line with the delivery wording, or have the data-owner confirm the reading. Add the exception handling (for example automatic deletion after a time limit, and export refusing or leaving out unfinished homes) with criteria. If any exposure remains, name it as a RISK with its acceptance owner.

### F-006 - [medium] The ARCore install state and the location-faking app conflict with "no Google account or Play store"
- Where: TASK-001 AC1 and Permissions-and-dependencies; TASK-003 AC1; TASK-004 AC1 and Permissions-and-dependencies; stop condition S5
- Problem: ARCore (Google Play Services for AR) usually has to be installed or updated, and a location-faking app installed, through the Play store. That normally needs a Google account on the trial phone. AC1 knows only "yes" or "no", but the phone's own check can also report "supported, not installed", "too old" or "unknown". The packet does not say how those states are shown and recorded, or whether a Google account on a trial phone is allowed (S5 stops on any account not listed).
- Why it matters: the planner would have to invent how these states map to "yes" or "no", and the field instructions could not tell the person in Kenya how to get ARCore onto a phone. A supported phone could be recorded as "AR not supported" and fail SPIKE-001 for the wrong reason.
- Requested change: state how each support state is shown and recorded and what the person does about it, and say whether a Google account (or another install route) is allowed on the trial phones for ARCore and the faking app.

### F-007 - [low] The pass-line boundaries and rounding are not stated
- Where: TASK-001 AC3; TASK-003 AC3 and AC4
- Problem: the packet turns "at least 19 of 20" into "at least 95%" for samples of 30 or more without citing an owner reading. It does not say whether exactly 5.0% counts as within 5%, or whether exactly 10.0% counts as worse than 10%. It also does not say whether an area is classed by its unrounded difference or by the value rounded to 1 decimal (5.04% shows as 5.0%).
- Why it matters: these points can flip one area, and with 30 areas per phone one area decides PASS or FAIL.
- Requested change: state whether each boundary counts as inside or outside, and which value (rounded or unrounded) is compared. Add a boundary fixture, and cite the owner's reading for the 95% share or record one.

### F-008 - [low] The direct-to-main, no-pull-request rule has no receipt
- Where: Packet "Clean-tree-policy"
- Problem: "komy's instruction" that work lands directly on main with no pull request is cited without a receipt in the packet or in MANIFEST.
- Why it matters: it waives a review step of the execution workflow, so the owner's wording should be traceable.
- Requested change: cite the receipt, or record it through the lead.

### F-009 - [low] The repository history claim is made from a shallow clone
- Where: "Repository and base", History row
- Problem: /home/user/kenya-rentals/.git/shallow lists 3daa11d6b61ddcdbb0d0b2710a980313233c5462 as the shallow boundary, so `git log --all` would show one commit whatever the real history is.
- Why it matters: it does not change the Base-sha, which is correct, but the evidence overstates what was checked.
- Requested change: correct the note, or confirm the history from the remote.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
