# Review - design pass 033

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 033
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v034
Candidate-hash: sha256:14320eaf445f8d93f8e387d46a1f9c1994b04c3b39e7071495b27c427ed2cb8d
Inputs: .discovery/I-002/baselines/design/v034/ (MANIFEST.md in full; adr/ADR-020.md and adr/ADR-019.md in full; 04-system-design.md lines 1-60, 540-547, 765-898, 1040-1164, 1215-1254 and 2105-2121, plus searches for "pass 035", "F-087" to "F-089", "Picture pot", "Money settings", "over budget", "did not fit", "for good", "never pay" and most-cost/rate wording; 05-data-and-risk.md lines 1-12, 350-369, RISK-217 in full, and VER-210, VER-216 and VER-220 in full; adr/ADR-022.md searched for rate and dollar wording). To find what changed I compared the v034 manifest fingerprints with the v033 MANIFEST.md only and read nothing else from v033. Approved requirements v041 (cited by the v034 manifest): 02-requirements.md FR-025 in full (lines 2799-2813), plus searches for "picture hold", "Q-219" and "Q-220". Also .discovery/_toolkit/roles/architecture-reviewer.md, CLAUDE.md, and .discovery/I-002/reviews/design-032.md in full, used for its findings and closure table. The Candidate-hash comes from the lead's dispatch. I had no shell and could not recompute it. The v034 manifest gives Previous v033 sha256:5643d9e1..., which matches design-032's Candidate-hash, and Parent-requirements v041 sha256:4119337e....
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. RISK-217 (pass-035 wording) and RISK-228 still await komy's decision as risk-owner.

## Summary for the lead

**What v034 is.** Compared with v033, only `04-system-design.md`, `05-data-and-risk.md` and `adr/ADR-020.md` changed. Every other artifact is byte-identical. The parent requirements are still v041. This is designer pass 035, the rework after design-032 (F-087 to F-089).

**What is right.**
- **F-087 is fixed.** ADR-020 (3) now has a pass-035 note saying that 04 "Money rules" governs admission. The note names:
  - the KES hold
  - the "over budget" refusal, with the plan's rest kept
  - the minute check's automatic attempt with no visit, and what happens when that attempt fails
  - the one rule (Q-222), including retries of "stopped" and "paused" pictures from free room
  - the remade step 2's hold, taken from the rest first and then from free room
  - where unused money goes back at settle, and the excess path
- **F-088 is fixed.** The "Money settings" row now lists the picture hold and the per-plan limit in KES, with the 3-holds check. Flow 17's triggers now add `complexity`, the hold and the limit. Its picture sentence now says what happens to open set-asides, new set-asides, holds already taken and a short rest.
- **F-089 is fixed, and no requirement is quietly reread.** komy confirms the hold in KES: the dollar figure at his rate on the day, rounded up. This keeps FR-025's "set from SPIKE-012's highest cost plus 10 per cent, confirmed by komy". Because both figures are in KES, Q-220's "3 holds always fit" holds literally. The re-sizing step refuses settings in which 3 holds exceed the limit. A rate entry that makes the hold fall below cost warns komy on his page, alerts him and asks him to confirm again. Flow 10, the alerts row, RISK-217 and VER-216 (9) were updated to match.

**What needs another pass (3 new findings: 1 medium, 2 low).**
- **F-090 (medium):** ADR-019 is the picture-pot contract, and it still states the pre-v041 rules that 04 has replaced:
  - the most-cost is converted at komy's current rate, so a rate change changes it
  - a rest that cannot pay a retry is released and its picture is "did not fit" for good
  - a failed request with no picture records nothing
  - there is no "over budget" refusal and no free-room hold

  VER-220 (4) tests the "for good" rule, while VER-216 (9) and requirements VER-037 test the opposite (Q-222). A builder cannot pass both.
- **F-091 (low):** flow 11 and the picture-state list in 04 still give three refusal reasons and "retried only at a counted visit". They leave out "over budget", the minute check's automatic attempt and the free-room retry.
- **F-092 (low):** these texts still assume that a rate rise blocks the third picture at admission, which the KES hold no longer does:
  - VER-216 (3)
  - VER-210
  - the 05 failure-mode row "Rate or price rise past KES 20 for 3 pictures"

  VER-210 also does not cover flow 17's new picture rules.

**Observations (not defects):**
- The design-032 note on the pre-SPIKE value still stands. The re-sizing step now refuses settings in which 3 holds exceed the limit. Nothing stops a production release that still carries the pre-SPIKE USD 0.043 or KES 6 hold rather than komy's confirmed value. The release checklist should name it.
- RISK-217's Statement still leads with "above about KES 155 a dollar ... the third picture no longer fits" and gives the pass-035 change only in brackets. It is accurate but hard to read. komy should read the Treatment, which is current, when he decides on it.
- design-030's optional VER-003 observation remains optional and not taken up.

**Items for the lead, not design defects.** Before design approval:
- komy answers Q-197.
- komy, as risk-owner, accepts RISK-012 and RISK-003 in their pass-031 wording.
- komy approves the two drawing lines.
- komy, as risk-owner, decides on RISK-217 (pass-035 wording) and RISK-228.

Before the first real sending, komy confirms the KES picture hold and the per-plan limit (Q-219, Q-220).

This review approves nothing and accepts no risk.

## Findings

### F-090 - ADR-019 and VER-220 (4) still state the pot rules that Q-222, Q-216 and pass 035 replaced (medium; coupling and boundaries, requirement coverage, verification)

**What it says.** ADR-019 is byte-identical to earlier candidates. It is the picture-pot contract (Governing-decision DEC-041), and ADR-020 (1) to (3) and 04 "Picture pot" cite it.
- (5) "converts the picture's most-cost from dollars at komy's current rate" at each admission. It admits only within the set-aside's rest, or the rest plus free room for a remade step 2. Settle records "the most-cost if no answer came, nothing if an error came with no picture".
- (6) "A rest that can never pay a retry": when no missing picture's most-cost "at the current rate" fits the rest at a counted visit, the rest is released and the pictures are "marked failed 'did not fit' for good, with no later retry". The same paragraph ends: "A rate change ... changes the next most-cost, so a picture may no longer fit (RISK-217)."
- Consequences: farmers get their pictures "unless the rate or price has risen past the KES 20".
- ADR-019 has no "over budget" refusal and no hold from free room for first pictures or retries. Unlike ADR-020, it has no pass note that defers to 04.

VER-220 (4) ("a picture rest that can never pay a retry") requires that, after a raised rate, the plan's rest be released and "that picture is not retried later".

**What now governs.**
- FR-025 v041 (Q-222): whenever the rest cannot cover a hold, it goes to the month and the picture is retried at counted visits from free room when the free room covers a hold. 04 "One rule" says the same, and VER-216 (9) tests it ("requested at the next counted visit with its hold from free room").
- FR-025 assumption: a charged failure is recorded and settled. 04 "Unknown cost" applies this.
- Q-216 (A) and Q-217 (A): the "over budget" refusal and the automatic attempt.
- Pass 035 (F-089): the hold is a fixed KES amount that a rate change does not move (04 lines 777-778 and 799-811).

04 line 794 maps the word "most-cost" in "this design or ADR-020" to the hold. It does not override ADR-019's "at komy's current rate", its "for good" release or its settle rule. VER-220 (4) and VER-216 (9) now expect opposite outcomes for the same situation. The builder would have to choose which test to fail, and this is the decision Q-222 gave to komy.

design-032 checked ADR-020 and ADR-022 and missed this. It is raised now because pass 035 adds a third conflict: the KES hold against (5)'s current-rate conversion.

**To resolve:**
- Amend ADR-019 (5), (6) and its Consequences, or give it a pass note that defers to 04 "Money rules" as ADR-020's does. The note should cover the KES hold, unmoved by a rate change; the one rule in place of "for good"; the free-room hold; "over budget"; and the charged-failure settle.
- Restate VER-220 (4) to match VER-216 (9) and VER-037: the rest is released, and the picture is retried later from free room when free room covers a hold.

### F-091 - Flow 11 and the picture-state list leave out "over budget" and the automatic attempt (low; failure semantics, coupling and boundaries)

**What it says.**
- Flow 11 (04 lines 1066-1092) lists the refusal reasons as "stopped", "paused" or "did not fit". Its minute check marks wanted only the pictures of plans with a set-aside and no picture rows. It says "A failed picture is retried only at a counted visit".
- The picture state (lines 1224-1229) lists the failure reasons without "over budget". It says "wanted" is set "only by a step 2 admission, a counted visit's retry or a remade step 2 with changed house details". That leaves out the minute check, both for a lost "wanted" write (ADR-020 (2), already the case before this pass) and for "over budget" pictures (Q-217).

**Where it conflicts.** 04 "Over the budget: stop all" (lines 824-840), the failure-table admission row (line 1249), ADR-020's pass-035 note and VER-216 (9) all have:
- the fourth reason, "over budget"
- the minute check making "over budget" pictures with no visit
- free-room retries under Q-222

Flow 11 and the state list are where a builder looks for the loop's steps and the allowed state changes. As written, they forbid the automatic path that FR-025 (Q-217 (A)) requires.

**To resolve:** add "over budget" to flow 11's reasons and to the state's reason list. Add the minute check's automatic attempt to flow 11, and the minute check (both cases) to the list of what sets "wanted". Restate "retried only at a counted visit" to cover the automatic attempt, or point to 04 "Money rules".

### F-092 - Verification and failure-mode texts still assume a rate rise blocks the third picture at admission (low; verification, operability)

**What it says.**
- VER-216 (3): "a raised made-up rate makes the third picture not fit: two pictures stored, the third 'did not fit', no request made."
- VER-210: on "a picture price or size change ... the new most-cost is used at the next picture admission, a picture that no longer fits is counted 'did not fit'".
- 05 failure mode (line 362): "Rate or price rise past KES 20 for 3 pictures". Its detection is the "did not fit" count only, and its recovery is "komy raises the per-plan limit by a release".

**Where it conflicts.** Since pass 035 the hold is a fixed KES amount. A rate rise changes no admission. It only makes real costs higher than the hold at settle, and the excess path then takes them from the rest and then from free room. With 3 calls admitted at once, all 3 holds usually fit, so VER-216 (3) no longer describes a path the design takes. Whether it can happen at all depends on timing. A price, size or quality change also no longer moves the hold by itself (04 lines 795-797). Only komy's confirmed money-settings change does that, and flow 17 is the place where it lands.

VER-210 does not check flow 17's new picture rules:
- open set-asides keep their amount
- new set-asides take the confirmed limit
- holds already taken settle as before
- a short rest falls under Q-222

The failure-mode row does not name the new "picture hold below cost at this rate" alert, the planner-page warning or the re-confirmation.

**To resolve:**
- Restate VER-216 (3) as the pass-035 path: a raised rate with the KES hold unchanged gives real costs above the hold, the excess is taken from the rest and then free room, and the warning and alert follow. If a "did not fit" case is still wanted, say how the test orders the admissions.
- Restate VER-210's picture part to test flow 17's rules.
- Update the 05 failure-mode row: detection by the new alert and warning, recovery by komy's re-confirmation (Q-219, Q-220).

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v034. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v034. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v034. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v034. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v034. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v034. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v034. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v034. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v034. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v034. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v034. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v034. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v034. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v034. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v034. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v034. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v034. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v034. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v034. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v034. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v034. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v034. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v034. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v034. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v034. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v034. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v034. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v034. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v034. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v034. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v034. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v034. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v034. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v034. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v034. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v034. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v034. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-032; not reopened by v034. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-032; not reopened by v034. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-032; not reopened by v034. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 byte-identical in v034. Not reopened. |
| F-054 | 010 | fixed | ADR-021 byte-identical in v034. Not reopened. |
| F-055 | 010 | fixed | ADR-017 byte-identical in v034. Not reopened. |
| F-056 | 010 | fixed | ADR-019's pot sizing and the dateless pause message are unchanged. F-090 concerns ADR-019 (5) and (6) admission and release rules, not the sizing. Not reopened. |
| F-057 | 010 | fixed | ADR-020 (2)'s "wanted" write order is byte-identical. Pass 035 only adds a note to (3). Not reopened. |
| F-058 | 010 | fixed | ADR-022 byte-identical in v034. Not reopened. |
| F-059 | 010 | fixed | ADR-021 byte-identical in v034. Not reopened. |
| F-060 | 010 | fixed | ADR-020 (5) and (6) byte-identical in v034. Not reopened. |
| F-061 | 010 | fixed | ADR-020 (1) byte-identical in v034. Not reopened. |
| F-062 | 010 | fixed | ADR-023 byte-identical in v034. Not reopened. |
| F-063 | 011 | fixed | ADR-007 and ADR-019 (3) byte-identical; the 7-day release rules in 04 are unchanged. Not reopened. |
| F-064 | 011 | fixed | The at-once refusals stay in ADR-019 (5), ADR-020 (3) and the failure-table row. F-091 asks only that flow 11 add "over budget". Not reopened. |
| F-065 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v034. Not reopened. |
| F-066 | 011 | fixed | ADR-021 byte-identical in v034. Not reopened. |
| F-067 | 011 | fixed | ADR-020 (1) byte-identical in v034. Not reopened. |
| F-068 | 011 | fixed | ADR-014 byte-identical in v034. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 byte-identical in v034. Not reopened. |
| F-070 | 012 | fixed | ADR-019 (7) byte-identical in v034. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 byte-identical in v034. Not reopened. |
| F-072 | 016 | fixed | ADR-004 byte-identical in v034. Not reopened. |
| F-073 | 018 | fixed | ADR-011 byte-identical in v034. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 byte-identical in v034. Not reopened. |
| F-075 | 022 | fixed | ADR-018 byte-identical in v034. 04 "Rollback" is not in the pass-035 change list. Not reopened. |
| F-076 | 024 | fixed | ADR-004 byte-identical in v034. Not reopened. |
| F-077 | 024 | fixed | ADR-004 byte-identical in v034. Not reopened. |
| F-078 | 024 | fixed | ADR-004 byte-identical in v034. Not reopened. |
| F-079 | 025 | fixed | ADR-004 byte-identical in v034. Not reopened. |
| F-080 | 026 | fixed | ADR-004 byte-identical in v034. Not reopened. |
| F-081 | 027 | fixed | ADR-004 byte-identical in v034. Not reopened. |
| F-082 | 028 | fixed | ADR-004 byte-identical in v034. Not reopened. |
| F-083 | 028 | fixed | ADR-004 byte-identical. The RISK-003 and RISK-012 rows are outside the pass-035 change list. Not reopened. |
| F-084 | 029 | fixed | ADR-004 byte-identical in v034. Not reopened. |
| F-085 | 031 | fixed | As closed in design-032. Pass 035 keeps the excess, overrun, missing-`usage` and missing-`model` rules (04 lines 812-823, 882-894, failure-table line 1247). The hold's unit change is covered under F-089. |
| F-086 | 031 | fixed | As closed in design-032. VER-216 (8) is unchanged, and (9) gains the pass-035 rate-warning and 3-holds refusal cases. |
| F-087 | 032 | fixed | ADR-020 (3)'s pass-035 note says 04 "Money rules" governs admission. It names every point design-032 asked for: the KES hold; "over budget" with the rest kept; the minute check's automatic attempt and its failure path; the Q-222 free-room hold, also for "stopped" and "paused" retries; the remade step 2's hold from rest then free room; and the plan's part going back first at settle, with the excess and recorded pass. The same gap in ADR-019 and flow 11 is raised separately as F-090 and F-091. |
| F-088 | 032 | fixed | The "Money settings" row (04 line 547) now lists the KES picture hold and the per-plan limit, with the 3-holds check. Flow 17 (lines 1146-1157) adds `complexity`, the hold and the limit as triggers. It states the open and new set-aside rules, the settle of holds already taken and the Q-222 path for a short rest. VER-210 not yet testing these is part of F-092. |
| F-089 | 032 | fixed | The hold is confirmed and held in KES (04 lines 776-778 and 799-811), so Q-220's check is made on two KES figures and holds at any rate. The re-sizing step refuses settings in which 3 holds exceed the limit. A below-cost rate warns komy on his page and alerts him (alerts row; flow 10). RISK-217 and VER-216 (9) were updated. This keeps FR-025's definition of the hold, so no requirement is reread. ADR-019 (5) and (6) still convert the hold at the current rate; that leftover is raised as F-090. |
