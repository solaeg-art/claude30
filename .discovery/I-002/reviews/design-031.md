# Review - design pass 031

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: design
Pass: 031
Reviewer-role: architecture-reviewer
Fresh-context: yes
Candidate: baselines/design/v032
Candidate-hash: sha256:34cc2be1c5c25acb75d593363ce351c404324f294b354296394505b7edfe0760
Inputs: .discovery/I-002/baselines/design/v032/ (MANIFEST.md in full; decisions/DEC-046.md, decisions/DEC-035.md, adr/ADR-022.md and adr/ADR-020.md in full; 04-system-design.md lines 1-40, 515-530, 680-797, 1225-1294, 1548-1552 and 2225-2249, plus searches for "pass 032", "DEC-046", "RISK-228", "flare", "complexity", "most-cost" and "SPIKE-012"; 05-data-and-risk.md lines 1-5, 580-705 and the VER-216 row). To find which artifacts changed, I compared the v032 manifest fingerprints with the v031 MANIFEST.md, as design-030 did with v030. I read nothing else from v031. Approved requirements v035 02-requirements.md, FR-023 and FR-025 rows only. Also .discovery/_toolkit/roles/architecture-reviewer.md; CLAUDE.md; .discovery/pex.config; .discovery/I-002/reviews/design-030.md in full, used for its closure table and observations. The Candidate-hash comes from the lead's dispatch. I had no shell, so I could not recompute it. The v032 manifest gives its parent requirements as v035 sha256:9b298bf9... (unchanged), and its previous version as v031 sha256:80182081..., which matches design-030's Candidate-hash.
Verdict: CHANGES_REQUESTED
Residual-risks: none accepted by this review. RISK-228 is new and has no acceptance yet.

## Summary for the lead

**What v032 is.** The manifest fingerprints show these changes from v031:
- `04-system-design.md`, `05-data-and-risk.md` and `adr/ADR-022.md` changed.
- `decisions/DEC-035.md` gains Record 3 ("superseded by DEC-046").
- `decisions/DEC-046.md` is new.

Every other artifact is byte-identical, and the parent requirements are still v035. The trigger is outside the design: OpenAI switches gpt-image-2 off on 2027-02-10 (SRC-067). komy chose gpt-image-2.6-flare (DEC-046 Record 2), `complexity` medium (Q-214) and one sunburst comparison picture in SPIKE-012 (Q-215).

**What is right.**
- **The decision record is honest.**
  - DEC-046 changes only the model. It keeps the company (DEC-035 Record 2) and every other request rule.
  - DEC-046 says plainly that the 2.6 models are an alias only, with no dated version that could be fixed.
  - It also says per-picture tokens are unmeasured, and how far token use can rise before three pictures no longer fit KES 20 (about 1,650).
- **Recorded human decisions, not designer choices.** DEC-046 proposed `complexity` low. komy answered medium (Q-214), and ADR-022 and 04 use medium with the receipt cited. The sunburst picture is placed as comparison only (04 line 1551), and switching models needs komy's decision.
- **Privacy stays as it was.**
  - `safety_identifier` is never sent, for the right reasons: the byte-identical rule, CON-003 and FR-024's ceiling.
  - If OpenAI ever requires that field, ADR-022 (1) sends the question back to requirements. Neither the design nor the build may decide it.
  - The recorded `model` and `usage` values are OpenAI's own values only, with no plan field added.
- **The swap risk is named.** RISK-228 states what the alias exposes farmers to between a silent model swap and komy's decision. It is marked Residual: yes with a risk-owner. The readiness text (04 lines 2243-2247) asks komy to decide on it.
- **The changes are consistent.** The model alias, `complexity` and the version are in the "Money settings" contract (04 line 528). The new alert kind is in "Alerts" (04 line 526). The OpenAI request row (04 line 522) matches ADR-022 (1).

**What needs another pass (2 new findings).**
- **F-085 (medium):** the picture "most-cost" is no longer a ceiling, and nothing says what happens when a picture costs more than its hold. As a result, the claim that "the budget is never passed" (RISK-217, RISK-228) is no longer backed by any rule.
- **F-086 (low):** the new connector rules and RISK-228's treatment have no verification. RISK-228 cites VER-216, which did not change in this pass.

**Observations (not defects):**
- design-030's optional observation (add "Every week I check the drinkers." to VER-003) was not taken up. ADR-004 is byte-identical. This is still optional.
- DEC-046 Record 2 is decided in komy's architect capacity, while DEC-035 was product-owner. That fits, because only the model changes and the company is not reopened. ADR-022 says so.
- 04 line 1284 keeps "about 33 seconds each (SRC-066, gpt-image-2)" for the timing. It notes that flare's time is measured by SPIKE-012, which is enough for now.

**Items for the lead, not design defects.** Before design approval:
- komy answers Q-197.
- komy, as risk-owner, accepts RISK-012 and RISK-003 in their pass-031 wording.
- komy approves the two drawing lines, as design-030 listed.
- New: komy, as risk-owner, decides on RISK-228. Its treatment should be reread after F-085 is fixed, because the fix changes what the treatment promises.

This review approves nothing and accepts no risk.

## Findings

### F-085 - The picture most-cost is no longer a ceiling, and settle has no rule for a cost above the hold (medium; failure semantics, data/money)

**What the rules assume.**
- FR-025 (v035) lets a picture request start only if its "most cost" fits in the rest of the set-aside.
- The design applies that rule in ADR-020 (3) and 04 "Picture pot" (lines 767-771). It takes a hold at most-cost, then "settle records the actual cost and returns the rest of the hold to the set-aside".
- That only works if the actual cost can never be more than the most-cost. Under gpt-image-2 the cost was fixed by size and quality (DEC-035 Option A: "the most a plan can cost is known in advance"), so it held.

**Why pass 032 breaks that assumption.**
- 04 "Capacity" (lines 1237-1241) still works out the most-cost (USD 0.043, KES 5.6) from gpt-image-2's measured 1,372 tokens. It also says flare's tokens are unmeasured.
- DEC-046 point 2 and RISK-228 say token use can change behind the alias without notice.
- `complexity` medium was not the designer's proposed value, and no evidence says what it does to token use.
- ADR-022 (4) and RISK-228 now settle "the real cost from `usage`, never an assumed one".

So the money settings' most-cost is a guess. The real figure being settled can be bigger than the hold. The design does not define:
1. **What picture most-cost means** for a model whose tokens per picture are not fixed. It could be SPIKE-012's average, its highest value, or the highest value plus a stated margin. And what does the money setting hold before SPIKE-012 has run?
2. **What settle does when the `usage` cost is more than the hold.** The design does not say whether the set-aside's rest goes below zero, whether the extra is taken from free room, or whether the recorded month cost can pass the KES 10,000 budget, and if so by how much and who is told. The three pictures of a plan take their holds at the same time (ADR-020 (1)). So if each uses 2,000 tokens, 3 x about KES 7.8 = about KES 23 is settled against a KES 20 set-aside, and no rule covers it.
3. **What happens to an answer that carries a picture but no `usage` (or no `model`) field.** "Unknown cost" (04 line 790) covers only "no answer".
4. **Whether heavier pictures under an unchanged `model` value raise any alert.** The only new alert is a change in the `model` value. A cost above most-cost under the same value, for example because medium `complexity` varies by prompt, is never surfaced.

**Why it matters.**
- RISK-217's treatment ("each picture is checked ... so the budget is never passed") and RISK-228's statement ("heavier pictures that no longer fit the KES 20 set-aside (2 pictures and the failed-picture line)") are not backed by these rules.
- Admission uses the stored most-cost. Heavier pictures are therefore still admitted, and they overspend. They are not turned away as "did not fit".
- The OpenAI project limit (about KES 12,500) is the only remaining stop. FR-025's rationale ("picture spending stays within its budget") is a sponsor commitment (DEC-041).

**To resolve (one way, not prescriptive):**
- State that the picture most-cost in the money settings is a ceiling, derived from a stated rule such as SPIKE-012's highest measured image output tokens plus a stated margin. Name the value used before SPIKE-012.
- Define settle when the actual cost is more than the hold, and when `usage` is missing. For example: record the actual cost, take the excess from the set-aside's rest and then from free room, and alert komy with a new kind such as "picture cost above most-cost", which also triggers the SPIKE-012 re-check that a model change triggers.
- Restate RISK-217 and RISK-228 to match.
- Whether any overrun of the monthly budget is tolerable, and how much, is the sponsor's choice under DEC-041. The design should raise that as a question, not decide it.

### F-086 - The pass-032 connector rules and RISK-228's treatment have no verification (low; operability, requirement coverage)

**What is missing.**
- RISK-228 gives "Verification: VER-216". But the 05 header says only RISK-228 and the header changed, and the VER-216 row is unchanged.
- VER-216 (5) checks the allowed fields and "no `user` field". Nothing checks the rules ADR-022 (1) and (4) add in this pass:
  - every request carries `complexity` at the money-settings value and has no `safety_identifier` field;
  - the answer's `model` and `usage` are recorded with the job's outcome, and nothing else is added;
  - settle uses the `usage` figure;
  - the first production answer is compared with the version SPIKE-012 recorded;
  - a different `model` value raises "picture model version changed" once, naming only the old and new values, while pictures go on;
  - whatever F-085 decides for a cost above the hold, or a missing `usage`.
- The picture stand-in must return `model` and `usage` values for such tests to run.

**To resolve:** extend VER-216, or add a VER row linked from RISK-228 and ADR-022, with these cases, so the tester can check the treatment komy is asked to accept.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v032. |
| F-002 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v032. |
| F-003 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v032. |
| F-004 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v032. |
| F-005 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v032. |
| F-006 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v032. |
| F-007 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v032. |
| F-008 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v032. |
| F-009 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v032. |
| F-010 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v032. |
| F-011 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v032. |
| F-012 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v032. |
| F-013 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v032. |
| F-014 | 001 | fixed | Closed in pass 002, as design-021 records; not reopened by v032. |
| F-015 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-016 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-017 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-018 | 002 | withdrawn | Superseded by F-023 to F-026, which are fixed. |
| F-019 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v032. |
| F-020 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v032. |
| F-021 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v032. |
| F-022 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v032. |
| F-023 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v032. |
| F-024 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v032. |
| F-025 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v032. |
| F-026 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v032. |
| F-027 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v032. |
| F-028 | 003, 004 | fixed | Closed in passes 004 and 005, as design-021 records; not reopened by v032. |
| F-029 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-030 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-031 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-032 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-033 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-034 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-035 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-036 | 005, 006 | withdrawn | Superseded by F-042 to F-046, which are fixed. |
| F-037 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v032. |
| F-038 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v032. |
| F-039 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v032. |
| F-040 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v032. |
| F-041 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v032. |
| F-042 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v032. |
| F-043 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v032. |
| F-044 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v032. |
| F-045 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v032. |
| F-046 | 007 | fixed | Closed in pass 008, as design-021 records; not reopened by v032. |
| F-047 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v032. |
| F-048 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v032. |
| F-049 | 008 | fixed | Closed in pass 009, as design-021 records; not reopened by v032. |
| F-050 | 009 | withdrawn | As closed in design-010 to design-030; not reopened by v032. |
| F-051 | 009 | withdrawn | As closed in design-010 to design-030; not reopened by v032. |
| F-052 | 009 | withdrawn | As closed in design-010 to design-030; not reopened by v032. |
| F-053 | 010 | fixed | ADR-014 and ADR-021 byte-identical in v032. Not reopened. |
| F-054 | 010 | fixed | ADR-021 byte-identical in v032. Not reopened. |
| F-055 | 010 | fixed | ADR-017 byte-identical in v032. Not reopened. |
| F-056 | 010 | fixed | ADR-019 byte-identical in v032; the pot arithmetic in 04 "Capacity" is unchanged in substance (F-085 concerns the per-picture most-cost, not the pot sizing). Not reopened. |
| F-057 | 010 | fixed | ADR-020 byte-identical in v032. Not reopened. |
| F-058 | 010 | fixed | ADR-022 (2) unchanged in substance in pass 032; `complexity` carries no plan data and `safety_identifier` is not sent, so the byte-identical rule holds. Not reopened. |
| F-059 | 010 | fixed | ADR-021 byte-identical in v032. Not reopened. |
| F-060 | 010 | fixed | ADR-020 byte-identical in v032. Not reopened. |
| F-061 | 010 | fixed | ADR-020 byte-identical in v032. Not reopened. |
| F-062 | 010 | fixed | ADR-023 byte-identical in v032. Not reopened. |
| F-063 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v032. Not reopened. |
| F-064 | 011 | fixed | ADR-019 and ADR-020 byte-identical in v032. Not reopened. |
| F-065 | 011 | fixed | ADR-007 and ADR-019 byte-identical in v032. Not reopened. |
| F-066 | 011 | fixed | ADR-021 byte-identical in v032. Not reopened. |
| F-067 | 011 | fixed | ADR-020 byte-identical in v032. Not reopened. |
| F-068 | 011 | fixed | ADR-014 byte-identical in v032; 04 changed only for the pass-032 model change. Not reopened. |
| F-069 | 012 | fixed | ADR-007 and ADR-012 byte-identical in v032. Not reopened. |
| F-070 | 012 | fixed | ADR-019 byte-identical in v032. Not reopened. |
| F-071 | 013 | fixed | ADR-007 and ADR-012 byte-identical in v032. Not reopened. |
| F-072 | 016 | fixed | ADR-004 byte-identical in v032. Not reopened. |
| F-073 | 018 | fixed | ADR-011 byte-identical in v032. Not reopened. |
| F-074 | 019 | fixed | ADR-011 and ADR-003 byte-identical in v032. Not reopened. |
| F-075 | 022 | fixed | ADR-018 byte-identical in v032; 04 "Rollback" not in the pass-032 change list. Not reopened. |
| F-076 | 024 | fixed | ADR-004 byte-identical in v032. Not reopened. |
| F-077 | 024 | fixed | ADR-004 byte-identical in v032. Not reopened. |
| F-078 | 024 | fixed | ADR-004 byte-identical in v032. Not reopened. |
| F-079 | 025 | fixed | ADR-004 byte-identical in v032. Not reopened. |
| F-080 | 026 | fixed | ADR-004 byte-identical in v032. Not reopened. |
| F-081 | 027 | fixed | ADR-004 byte-identical in v032. Not reopened. |
| F-082 | 028 | fixed | ADR-004 byte-identical in v032. Not reopened. |
| F-083 | 028 | fixed | ADR-004 byte-identical in v032; the RISK-003 and RISK-012 rows are outside the pass-032 change list. Not reopened. |
| F-084 | 029 | fixed | ADR-004 byte-identical in v032. Not reopened. |
