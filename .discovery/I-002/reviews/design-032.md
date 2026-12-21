# Review - design pass 032

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 032
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v033
Candidate-hash: sha256:5643d9e15edc3d0ea3137ded45f6dd153414af53fa04934339bda43164f2efac
Inputs: .discovery/I-002/baselines/design/v033/ (MANIFEST.md in full; adr/ADR-022.md and adr/ADR-020.md in full; 04-system-design.md lines 1-45, 466-545, 685-880, 1120-1132, 1210-1229, 1290-1349, 1641, 1690-1714, 2084-2089 and 2370-2395, plus searches for "pass 033", "F-085", "F-086", "current rate", "re-sizing" and "Q-220"; 05-data-and-risk.md lines 1-12, RISK-217, RISK-228 and VER-216 in full). To find which artifacts changed I compared the v033 manifest fingerprints with the v032 MANIFEST.md only; I read nothing else from v032. Approved requirements v041 (cited by the v033 manifest): MANIFEST.md, 02-requirements.md lines 530-617 (pass notes 24 to 28), FR-025 in full and VER-037 in full. Also .discovery/_toolkit/roles/architecture-reviewer.md; CLAUDE.md; .discovery/I-002/reviews/design-031.md in full, used for its findings and closure table. The Candidate-hash comes from the lead's dispatch; I had no shell and could not recompute it. The v033 manifest gives Previous v032 sha256:34cc2be1..., which matches design-031's Candidate-hash, and Parent-requirements v041 sha256:4119337e....
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. RISK-217 and RISK-228 (pass-034 wording) still await komy's decision as risk-owner.

## Summary for the lead

**What v033 is.** Against v032, only `04-system-design.md`, `05-data-and-risk.md` and `adr/ADR-022.md` changed; every other artifact, DEC-046 included, is byte-identical. The parent requirements move from v035 to v041, which carry komy's answers Q-216 (A) to Q-222 into FR-025, FR-023, NFR-007 and VER-037. The candidate folds two designer passes (033: rework for F-085 and F-086; 034: carry v041) into one frozen version.

**What is right.**
- **F-085 is fixed, and the human decisions sit where they belong.** The picture hold is now defined as a ceiling: SPIKE-012's highest measured cost plus 10 per cent, confirmed by komy (Q-219), together with the per-plan limit (Q-220). It is one fixed amount that changes only by a money-settings change. Settle defines the excess path (rest, then free room, then a recorded and alerted overrun). It also covers a missing `usage` (estimated at the hold, alerted), a missing `model` (recorded as "none", alerts as a change) and heavier pictures under an unchanged `model` ("picture cost above most-cost"). How far the month may go over budget was not decided by the designer. It went back to komy as Q-216 and through a requirements reopen, and the design now applies his answer (A) without adding a tolerance.
- **The money rules match FR-025 v041 point by point.** Hold from the rest first, then free room. What is left goes back where it came from. The one rule for a short rest (released at once, "did not fit", retried from free room at counted visits) matches VER-037's heavier-picture fixture. The over-budget stop and the automatic remake with no visit (Q-217) also match, as do the charged-failure assumption and the remade step 2 path.
- **F-086 is fixed.** VER-216 (8) and (9) cover every connector rule design-031 listed and the F-085 rules. The stand-in returns settable `model` and `usage` (ADR-022 (3)). RISK-228 names (8) and (9).
- **Risks are honestly restated.** RISK-217 no longer claims "the budget is never passed". It names the overrun, the stop, the delayed pictures and the billed-failure assumption. RISK-228 names heavier pictures under an unchanged `model` value.

**What needs another pass (3 new findings, all low).**
- **F-087:** ADR-020 is byte-identical and still states the older admission rule ("both within the set-aside's rest"), with no "over budget" refusal and no automatic remake. It contradicts 04 "Money rules" and FR-025 v041.
- **F-088:** flow 17 and the "Money settings" contract row were not carried forward. They still fix picture set-asides at "KES 20" and leave out the picture hold, the per-plan limit and `complexity`, although 04 and ADR-022 call changes to them money-settings changes.
- **F-089:** the hold is in dollars, converted at komy's current rate, while the per-plan limit is in KES. Q-220's "3 holds always fit" therefore holds only at the rate of confirmation. A later rate rise breaks it silently.

**Observations (not defects):**
- One frozen candidate carries two designer pass labels (033 and 034). Each header says what each one changed, so this is traceable. Only "pass 034" text is current where the two differ ("effective most-cost" is explicitly dropped).
- Before SPIKE-012 the setting holds USD 0.043 (gpt-image-2's most-cost without the 10 per cent margin, which 04 gives as about USD 0.046). Because it is used only by test copies and the stand-in, this is harmless. The release that makes the first real sending carries komy's confirmed values (04 lines 785-787). No startup refusal (TB-9) guards this, though. The lead may want the release checklist to name it.
- design-030's optional VER-003 observation is still not taken up. It remains optional.

**Items for the lead, not design defects.** Before design approval:
- komy answers Q-197.
- komy, as risk-owner, accepts RISK-012 and RISK-003 in their pass-031 wording.
- komy approves the two drawing lines.
- komy, as risk-owner, decides on RISK-217 and RISK-228 in their pass-034 wording. That reading should follow the F-089 fix, which may change what RISK-217 promises about rate rises.
- Before the first real sending, komy confirms the picture hold and the per-plan limit (Q-219, Q-220).

This review approves nothing and accepts no risk.

## Findings

### F-087 - ADR-020 still states the pre-v041 picture admission rules (low; coupling and boundaries, requirement coverage)

**What it says.** ADR-020 is byte-identical in v033.
- Its (3) refuses a picture "if its most-cost does not fit the set-aside's rest" and says a "stopped" or "paused" retry runs "both within the set-aside's rest (FR-023)".
- Its refusal list has "stopped", "paused" and "did not fit" only.
- Its (2) has the loop's minute check mark pictures wanted only for a lost "wanted" write.

**What now governs.** FR-025 v041 and 04 "Money rules" (lines 805-852) and the failure-table row at line 1224 say three things ADR-020 does not:
- A hold may be taken from the month's free room under the one rule (Q-222), and for a remade step 2.
- A fourth refusal, "over budget", keeps the plan's rest (Q-216 (A)).
- The loop's minute check remakes "over budget" pictures with no visit once room returns (Q-217 (A)).

04 line 788 maps ADR-020's word "most-cost" to the hold, but it does not override ADR-020's "within the set-aside's rest". ADR-020 is the contract for the picture loop. A builder who follows it would implement retries that never use free room and no automatic recovery. VER-037 and VER-216 (9) would then fail late.

**To resolve:** amend ADR-020 (2) and (3), or add a pass note that defers to 04 "Money rules" for admission, so that the two texts agree. The note should cover the free-room hold under Q-222, the "over budget" reason with the rest kept, the automatic attempt from the minute check, and where an unused hold goes back.

### F-088 - Flow 17 and the "Money settings" contract were not carried forward to the hold and the per-plan limit (low; operability, reversibility)

**What it says.**
- Flow 17 (04 lines 1126-1132) triggers the re-sizing step for a change of "the picture model, size, quality or price" and says "picture set-asides stay at KES 20 (the decided per-plan limit)".
- The "Money settings" contract row (line 542) lists the picture model alias and SPIKE-012 version, `complexity`, size, quality and "per-picture price". It names neither the picture hold nor the per-plan picture limit.

**Where it conflicts.**
- 04 line 783 says "a raised limit is a money-settings change", and line 790 says the hold changes only by one.
- ADR-022 (1) and the OpenAI request row say a `complexity` change is a money-settings change that reruns SPIKE-012.
- VER-037 (v041) checks "by inspection of the money settings" that the per-plan limit is at least 3 times the hold.

So neither the contract nor flow 17 makes these values part of the fingerprinted settings. Nothing says what happens to open picture set-asides and holds when komy confirms a new hold or a raised limit. (The one rule would cover a short rest, but the text should say so.)

**To resolve:**
- Add the picture hold and the per-plan picture limit to the "Money settings" contract.
- Add them and `complexity` to flow 17's triggers.
- Restate flow 17's picture sentence. For example: open set-asides keep their amount, new set-asides take the confirmed limit, and a rest that is left short falls under the one rule (Q-222).

### F-089 - The hold is converted at the current rate, so Q-220's "3 holds always fit" lasts only until komy's rate rises (low; data/money, requirement coverage)

**What it says.** 04 lines 771-772 and 788-789 hold each picture's most-cost in dollars and convert it at komy's current rate when the hold is taken. The per-plan limit is in KES. komy sets the rate on his planner page at run time (line 474), not by a money-settings release.

**Where it conflicts.** FR-025 v041 (Q-220 (a)) says komy confirms the limit "raised if needed so that 3 picture holds always fit in it". VER-037 checks the limit against the hold by inspection, but the hold is in USD and the limit in KES, at no stated rate. The design itself names the break point: about KES 155 a dollar at the pre-SPIKE figures (line 1327; RISK-217). Above it, every confirmed plan's third picture becomes "did not fit" and waits for free room at a later visit. Nothing tells komy at the moment he enters such a rate. RISK-217 lists the rate rise as a cause but treats it only through the one rule.

**To resolve (one way, not prescriptive):**
- State the rate at which the Q-220 check is made.
- Have a rate change that makes 3 holds exceed the per-plan limit warn or alert komy on his planner page and prompt the Q-220 re-confirmation. Alternatively, record the confirmed hold in KES.
- Restate RISK-217 to match.

If the design means "always" to be read as "at the rate of confirmation", that reading changes a requirement. It belongs to komy as sponsor, not to the design.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v033. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v033. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v033. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v033. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v033. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v033. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v033. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v033. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v033. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v033. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v033. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v033. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v033. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v033. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v033. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v033. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v033. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v033. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v033. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v033. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v033. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v033. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v033. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v033. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v033. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v033. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v033. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v033. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v033. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v033. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v033. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v033. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v033. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v033. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v033. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v033. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v033. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-031; not reopened by v033. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-031; not reopened by v033. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-031; not reopened by v033. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 byte-identical in v033. Not reopened. |
| F-054 | 010 | fixed | ADR-021 byte-identical in v033. Not reopened. |
| F-055 | 010 | fixed | ADR-017 byte-identical in v033. Not reopened. |
| F-056 | 010 | fixed | ADR-019 byte-identical in v033; the pot sizing in 04 "Capacity" is unchanged in substance (pass 034 adds the hold margin, not a new sizing). The pause message still names no end date. Not reopened. |
| F-057 | 010 | fixed | ADR-020 (2) byte-identical in v033; the "wanted" write order is untouched (F-087 concerns admission, not this order). Not reopened. |
| F-058 | 010 | fixed | ADR-022 (2) unchanged in substance in v033; the new stand-in `model` and `usage` values and the alerts carry no plan data. Not reopened. |
| F-059 | 010 | fixed | ADR-021 byte-identical in v033. Not reopened. |
| F-060 | 010 | fixed | ADR-020 (5), (6) byte-identical in v033. Not reopened. |
| F-061 | 010 | fixed | ADR-020 (1) byte-identical in v033. Not reopened. |
| F-062 | 010 | fixed | ADR-023 byte-identical in v033. Not reopened. |
| F-063 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v033; the 7-day release rules in 04 are unchanged. Not reopened. |
| F-064 | 011 | fixed | ADR-019 and ADR-020 byte-identical in v033; the failure-table admission row keeps the at-once refusals and adds "over budget". Not reopened. |
| F-065 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v033. Not reopened. |
| F-066 | 011 | fixed | ADR-021 byte-identical in v033. Not reopened. |
| F-067 | 011 | fixed | ADR-020 (1) byte-identical in v033. Not reopened. |
| F-068 | 011 | fixed | ADR-014 byte-identical in v033. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 byte-identical in v033. Not reopened. |
| F-070 | 012 | fixed | ADR-019 byte-identical in v033. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 byte-identical in v033. Not reopened. |
| F-072 | 016 | fixed | ADR-004 byte-identical in v033. Not reopened. |
| F-073 | 018 | fixed | ADR-011 byte-identical in v033. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 byte-identical in v033. Not reopened. |
| F-075 | 022 | fixed | ADR-018 byte-identical in v033; 04 "Rollback" is not in the pass-033 or pass-034 change lists. Not reopened. |
| F-076 | 024 | fixed | ADR-004 byte-identical in v033. Not reopened. |
| F-077 | 024 | fixed | ADR-004 byte-identical in v033. Not reopened. |
| F-078 | 024 | fixed | ADR-004 byte-identical in v033. Not reopened. |
| F-079 | 025 | fixed | ADR-004 byte-identical in v033. Not reopened. |
| F-080 | 026 | fixed | ADR-004 byte-identical in v033. Not reopened. |
| F-081 | 027 | fixed | ADR-004 byte-identical in v033. Not reopened. |
| F-082 | 028 | fixed | ADR-004 byte-identical in v033. Not reopened. |
| F-083 | 028 | fixed | ADR-004 byte-identical in v033; the RISK-003 and RISK-012 rows are outside the pass-033 and pass-034 change lists. Not reopened. |
| F-084 | 029 | fixed | ADR-004 byte-identical in v033. Not reopened. |
| F-085 | 031 | fixed | 04 "Picture pot" (lines 774-821, 838-847, 864-876), the failure table (lines 1222, 1224), ADR-022 (4) and its consequences, RISK-217 and RISK-228 cover all four points: the hold as a fixed, komy-confirmed ceiling (Q-219, Q-220), the excess path and recorded, alerted overrun, missing `usage` and missing `model`, and the cost-above-most-cost alert under an unchanged `model`. How far the budget may be passed was put to komy as Q-216 and settled by his answer (A) through requirements v041, not decided in the design. The rate-related gap left over is raised separately as F-089. |
| F-086 | 031 | fixed | VER-216 (8) and (9) check `complexity` at the money-settings value, no `safety_identifier` or `user` field, `model` and `usage` recorded with nothing added, settle from `usage`, the SPIKE-012 version comparison and once-only alerts, and every F-085 rule as carried to v041. The stand-in returns settable `model` and `usage` (ADR-022 (3)), and RISK-228 cites (8) and (9). |
