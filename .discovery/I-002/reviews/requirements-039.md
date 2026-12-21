# Review - requirements pass 039

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 039
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v041
Candidate-hash: sha256:4119337e62644ed68bbf6437a966c22ec7a245d32afb5422f15408232780dafe
Inputs: .discovery/I-002/baselines/requirements/v041/, compared with v040, which pass 038 reviewed.

How I found what changed:
- I compared the per-file SHA-256 tables in the v041 and v040 MANIFEST.md files. Only artifacts/02-requirements.md differs. Every other file is byte for byte the same.
- Inside 02-requirements.md I used the twenty-eighth-pass note and its change-table row as the list of changed places: FR-023, FR-025, VER-037 and "Exceptions" ("Picture budget reached"). I have no shell to diff the file, so I could not confirm that nothing else changed.

What I read in v041:
- the twenty-sixth- to twenty-eighth-pass notes and their change-table rows;
- FR-023, FR-024 and FR-025 in full (Statement, Source, Example, Acceptance-oracle, Assumptions, Dependencies);
- "Exceptions": "Picture budget reached";
- NFR-007, RISK-020 and VER-037 in full;
- "Open questions": the opening note, the Q-220 record and PQ-217 to PQ-220.

Other inputs:
- .discovery/_toolkit/roles/independent-challenger.md;
- the project CLAUDE.md and .discovery/pex.config;
- requirements-038.md in full (it lists how every earlier finding was closed), and the verdict lines of requirements-001 to 037, plus the finding headings of requirements-028, to check how earlier passes treated low findings alone;
- the instance MANIFEST.md, read by search only: the Q-222 row, the latest event row and the Latest-handoff line. That is the recorded human answer, not a draft or author reasoning.

komy's answer, as recorded in MANIFEST.md: Q-222, "Yes, one rule", user-turn:2026-12-21/Yes, one rule (Recommended). The text komy saw, as recorded: "whenever a picture needs to be made or retried and the plan's own leftover can't cover it, for any reason, the leftover goes back to the month and the picture is paid from the month's spare picture money, if any. Any unused money always ends up back in the month. Spending still stops at KES 10,000." The row says the charging of failed requests was not shown to komy and is not part of the answer. I judged the rework against that answer and do not question the choice.

The dispatch gave no drafts and no author reasoning. I did not open drafts/, design files, task files or evidence reports outside the bundle. I have no shell, so I did not recompute the aggregate hash. The hash above is the one the dispatch gave.

Verdict: PASS
Residual-risks: none named by this pass (risk acceptance is komy's)

## Summary
The rework closes both findings from pass 038:
- **F-117:** komy's Q-222 replaces the separate Q-218 and Q-221 cases with one rule. Whenever the rest cannot cover a hold, for any reason, the rest goes back to the month at once and the picture waits for the month's free room. FR-023, FR-025, "Exceptions", the FR-023 oracle and VER-037 all carry it. Where a hold's leftover goes is written as a labelled analyst reading: back to where it was taken from. VER-037 has a partly spent remade step 2 case (KES 2 rest, KES 6 hold) and a returned-hold check.
- **F-118:** the "only way" claim is gone. FR-025 now says the one rule covers any shortfall: "a heavier picture, a charged failure or a remade step 2's spending". The charging of failed requests is recorded as an analyst assumption with a check (SPIKE-012, plus a charged-failure check in VER-037). Because the one rule covers a shortfall from any cause, the assumption no longer carries the promise.

One problem is left, and it is low. NFR-007's measure was not updated for the one rule, so a tester cannot tell whether a picture waiting for the free room counts as "refused" (F-119). It does not block komy's decision. An analyst can fix it without asking komy.

## Findings

### F-119 - [low] NFR-007's measure does not allow for a first step 2 picture that waits for the free room under Q-222
- Where: 02-requirements.md, NFR-007 Measure: "0 plans confirmed before their set-aside's release refused their first step 2 pictures for the budget, outside a pass of the budget". NFR-007 Source and Scenario cite Q-216 and Q-217 but not Q-218 or Q-222. Compare FR-025 "One rule when the rest falls short" and VER-037's heavier-picture fixture: picture 3 of a first step 2 is not started, and "with the free room made smaller than a hold, not requested".
- Problem: under Q-218 and now Q-222, a plan confirmed in time can have a first step 2 picture that is not made, because neither its rest nor the free room covers a hold. This can happen with no pass of the budget. The picture is held back for budget reasons, and if the plan is deleted first it is never made. NFR-007 says there are 0 such plans. A tester running VER-037's heavier-picture fixture with a small free room has to decide whether "refused" covers "waiting for the free room". If it does, a result FR-025 requires fails a must NFR.
- Why it matters: VER-037 verifies both FR-025 and NFR-007. When a measure contradicts the rule it guards, the tester has to invent the pass mark. Q-222 widened this case from "pictures cost more than their holds" to "any reason", so it is now more likely to come up.
- Requested change: make NFR-007's measure (and, if useful, its Scenario and Source) agree with Q-222. One way is to state that a picture waiting under the one rule for the free room is not a refusal, and to give its own measure: for example, the rest is released at once, and the picture is requested at the first counted visit when the free room covers a hold. This is wording within Q-222, so komy does not need to be asked.

## Observations (not findings)
- **Split holds are now close to unreachable.** FR-025 still says a hold is taken "from the plan's set-aside rest first and only then from the month's free room", with the leftover going back "the plan's part first". It also says a remade step 2's request fits in "what is left of the plan's set-aside amount plus the free room". Under the one rule, a rest below a hold is released before any request, so a hold seems never to be split. The go or no-go decision comes out the same either way, because the released rest joins the free room. All money ends up back in the month either way. The words "the plan's part first" could still mean either "refund the plan first" or "charge the plan first". A sentence saying that, under Q-222, a hold is never split would remove the doubt. I do not raise this as a finding, because no outcome a farmer or komy sees depends on it.
- **The recorded Q-222 question differs from the bundle's refund reading.** The MANIFEST.md Q-222 question text sends what is left of a hold "back to the month's spare money once the plan has no picture left to make, else to the plan's set-aside". FR-025 sends it "back to where it was taken from". Neither detail was in the text komy saw, and the bundle labels its version as an analyst reading. Both end with the money in the month. Like the Q-220 record, a short Q-221 and Q-222 record under "Open questions" would let a planner see which text komy answered. Alternatively, the lead could align the question row. This is record-keeping, not a requirement defect.
- **The F-118 assumption is close to tautological.** "Charged nothing, or only what the picture company actually bills" is always true. What carries weight is the next clause: the charge is recorded as the request's real cost, and the one rule covers any shortfall it causes. That is enough.
- **Still standing from earlier passes**, not re-checked here:
  - the cost of Q-220 to plan capacity has no RISK;
  - VER-037's Q-220 check is a one-time inspection;
  - NFR-006's misfiled test texts;
  - English loss verbs are not on the starter list (a Q-209 candidate);
  - VER-039 reruns only for changes "made before launch", and leaves "the event the sentence names" to the tester;
  - the MANIFEST.md Q-187 row;
  - Q-194 (reading (67) (g));
  - reading (68) is still for komy to confirm;
  - BR-011 and FR-025 cite "MANIFEST.md Decisions" rather than DEC-041 by id.
- **Risk acceptance stays komy's decision.** RISK-003, RISK-012 and RISK-020 still need his acceptance, as risk-owner, for their frozen wording ("Approval preconditions" point 5). RISK-020's wording did not change in this pass.
- **This verdict approves nothing.** PASS means that no finding blocks komy's decision. Approval is komy's, at the gate. This verdict does not reopen Q-216 to Q-222.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Not affected. |
| F-002 | 001 | fixed | Not affected. |
| F-003 | 001 | fixed | Not affected. |
| F-004 | 001 | fixed | Not affected. |
| F-005 | 001 | fixed | Not affected. |
| F-006 | 001 | fixed | Not affected. |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Not affected. Q-222 is answered, and no blocking Gate 2 question is open. |
| F-009 | 001 | fixed | Not affected. |
| F-010 | 001 | fixed | Not affected. |
| F-011 | 001 | fixed | Not affected. |
| F-012 | 001 | fixed | Not affected. |
| F-013 | 001 | fixed | Not affected. |
| F-014 | 001 | fixed | Not affected. |
| F-015 | 002 | fixed | Not affected. |
| F-016 | 002 | fixed | Not affected. |
| F-017 | 002 | fixed | Not affected. |
| F-018 | 002 | fixed | Not affected. |
| F-019 | 002 | fixed | Not affected. |
| F-020 | 002 | fixed | Not affected. |
| F-021 | 002 | fixed | Not affected. |
| F-022 | 002 | fixed | Not affected. |
| F-023 | 003 | fixed | Not affected. |
| F-024 | 003 | fixed | Not affected. |
| F-025 | 005 | fixed | Not affected. |
| F-026 | 005 | fixed | Not affected. |
| F-027 | 005 | fixed | Not affected. |
| F-028 | 005 | fixed | Not affected. |
| F-029 | 005 | fixed | Not affected. |
| F-030 | 007 | fixed | Not affected. |
| F-031 | 007 | fixed | Not affected. |
| F-032 | 007 | fixed | Not affected. |
| F-033 | 007 | fixed | Not affected. |
| F-034 | 008 | fixed | Not affected. |
| F-035 | 008 | fixed | Not affected. |
| F-036 | 008 | fixed | Not affected. |
| F-037 | 008 | fixed | Not affected. |
| F-038 | 009 | fixed | Not affected. |
| F-039 | 009 | fixed | Not affected. |
| F-040 | 009 | fixed | Not affected. |
| F-041 | 010 | fixed | Not affected. |
| F-042 | 011 | fixed | Not affected. |
| F-043 | 011 | fixed | Not affected. |
| F-044 | 011 | fixed | Not affected. |
| F-045 | 013 | fixed | Not affected. |
| F-046 | 013 | fixed | Not affected. |
| F-047 | 013 | fixed | Not affected. |
| F-048 | 013 | fixed | Not affected. |
| F-049 | 013 | fixed | Not affected. |
| F-050 | 013 | fixed | Not affected. |
| F-051 | 014 | withdrawn | Lapsed, as recorded in pass 015. |
| F-052 | 014 | withdrawn | Lapsed, as recorded in pass 015. |
| F-053 | 014 | fixed | Not affected. |
| F-054 | 015 | fixed | Not affected. |
| F-055 | 015 | fixed | Not affected. |
| F-056 | 015 | fixed | Not affected. |
| F-057 | 015 | fixed | Not affected. |
| F-058 | 015 | fixed | Not affected. |
| F-059 | 015 | fixed | Not affected. |
| F-060 | 015 | fixed | Not affected. |
| F-061 | 015 | fixed | Still fixed. Point 5 still asks komy to accept RISK-003, RISK-012 and RISK-020 again. |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. |
| F-064 | 015 | fixed | Not affected. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Not affected. |
| F-067 | 016 | fixed | Not affected. |
| F-068 | 016 | fixed | Not affected. |
| F-069 | 016 | fixed | Not affected. |
| F-070 | 016 | fixed | Not affected. |
| F-071 | 016 | fixed | Still fixed. The picture-stop rule in FR-023 and FR-025 is unchanged. |
| F-072 | 016 | fixed | Not affected. |
| F-073 | 017 | fixed | Not affected. |
| F-074 | 017 | fixed | Not affected. |
| F-075 | 017 | fixed | Not affected. |
| F-076 | 017 | fixed | Not affected. |
| F-077 | 018 | fixed | Not affected. |
| F-078 | 018 | fixed | Not affected. |
| F-079 | 019 | fixed | Not affected. |
| F-080 | 020 | fixed | Not affected. |
| F-081 | 020 | fixed | Not affected. |
| F-082 | 022 | fixed | Not affected. |
| F-083 | 023 | fixed | Not affected. |
| F-084 | 023 | fixed | Not affected. |
| F-085 | 026 | fixed | Not affected. (This is requirements-026 F-085, not design-031 F-085.) |
| F-086 | 026 | fixed | Superseded by Q-184's re-answer, as recorded in pass 029. |
| F-087 | 027 | fixed | Superseded by Q-185 and Q-201, as recorded in pass 029. |
| F-088 | 027 | fixed | Not affected. |
| F-089 | 027 | fixed | Not affected. |
| F-090 | 028 | withdrawn | Restated as F-096 in pass 029, which is fixed. |
| F-091 | 028 | withdrawn | Restated as F-095 in pass 029, which is fixed. |
| F-092 | 029 | fixed | Not affected. |
| F-093 | 029 | fixed | Not affected. |
| F-094 | 029 | fixed | Not affected. |
| F-095 | 029 | fixed | Not affected. |
| F-096 | 029 | fixed | Not affected. |
| F-097 | 030 | fixed | Not affected. No blocking Gate 2 question is open. |
| F-098 | 030 | fixed | Not affected. |
| F-099 | 030 | fixed | Not affected. |
| F-100 | 030 | fixed | Not affected. |
| F-101 | 031 | fixed | Not affected. |
| F-102 | 031 | fixed | Not affected. |
| F-103 | 031 | fixed | Not affected. |
| F-104 | 032 | fixed | Not affected. |
| F-105 | 032 | fixed | Not affected. |
| F-106 | 033 | fixed | Not affected. |
| F-107 | 033 | fixed | Not affected. |
| F-108 | 035 | fixed | Still fixed. The picture hold is defined once in FR-025. Where a hold's leftover goes is now stated (F-117). |
| F-109 | 035 | fixed | Still fixed. The Q-218 path is now part of the Q-222 one rule, and the heavier-picture fixture still checks it. |
| F-110 | 035 | fixed | Still fixed. Q-217's path is unchanged. A plan whose rest was released under Q-222 waits for a counted visit. |
| F-111 | 036 | fixed | Still fixed. "Exceptions" now carries Q-222 beside Q-216 to Q-218. |
| F-112 | 036 | fixed | Still fixed. Q-220 (a) is unchanged in FR-023, FR-025 and VER-037. |
| F-113 | 036 | fixed | Still fixed. The analyst readings for the automatic attempt now refer to the Q-222 release. |
| F-114 | 036 | fixed | Not affected. |
| F-115 | 037 | fixed | Still fixed. Q-221 (a) is now part of the Q-222 one rule, and VER-037 keeps its remade-step-2 check. |
| F-116 | 037 | fixed | Not affected. The citation of DEC-041 by id is still only an observation. |
| F-117 | 038 | fixed | (a) The partly spent rest: komy's Q-222 one rule covers a rest above 0 but below a hold. The rest goes back to the month at once and the picture waits for the free room. This is in FR-023, FR-025, "Exceptions", the FR-023 oracle and VER-037, with a KES 2 rest and KES 6 hold case. (b) The returned hold: FR-025 states, as a labelled analyst reading of Q-222, that the leftover goes back to where it was taken from. VER-037 checks both pools. The wording left over about split holds, and the different wording in the MANIFEST.md question row, are observations only. |
| F-118 | 038 | fixed | The "only way" claim is removed. FR-025 Assumptions records the charging of failed requests as an analyst assumption, not put to komy, with SPIKE-012 and a VER-037 charged-failure check. The one rule covers any shortfall that a charge causes. NFR-007's measure, which was not updated for the wider rule, is raised separately as F-119. |
