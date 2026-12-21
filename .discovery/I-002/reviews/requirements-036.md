# Review - requirements pass 036

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 036
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v038
Candidate-hash: sha256:9047789910fb329e49e5342df3aaf595c7fcffda7e0c35341e4ec160080d1f10
Inputs: .discovery/I-002/baselines/requirements/v038/, compared with v037, which pass 035 reviewed.

How I found what changed:
- I compared the per-file SHA-256 tables in the v038 and v037 MANIFEST.md files. artifacts/02-requirements.md differs, and artifacts/decisions/DEC-045.md is new. Every other file is byte for byte the same.
- Inside 02-requirements.md I used the twenty-fifth-pass note and its change-table row as the list of changed places: FR-023, FR-025, NFR-007, VER-037, RISK-020, "Approval preconditions" point 5, and "Open questions" (PQ-217 to PQ-219). I have no shell to diff the file, so I could not confirm that nothing else changed.

What I read in v038:
- the twenty-fourth- and twenty-fifth-pass notes, and the change-table rows for the twenty-fourth and twenty-fifth passes;
- FR-023 and FR-025 in full;
- NFR-007, VER-035, VER-037 and RISK-020 in full;
- "Approval preconditions" point 5 (the twenty-fifth-pass part);
- "Open questions": PQ-217 to PQ-219 and the note above them;
- BR-011 in full, and "Exceptions", "Picture budget reached". I read these because they state the same picture-budget rule and are not in the change list;
- every line that uses "most cost", to see which uses are about pictures;
- DEC-045 in full.

Other inputs:
- .discovery/_toolkit/roles/independent-challenger.md;
- the project CLAUDE.md and .discovery/pex.config;
- requirements-035.md and requirements-034.md in full. Pass 035 carries the closure of every earlier finding;
- rows of the instance MANIFEST.md found by search: Q-216 to Q-219, and the event rows for this rework. The file is too large to read whole.

komy's answers, as recorded in MANIFEST.md:
- Q-217 (A), "Retry later (Recommended)";
- Q-218 (A), "Use month's spare (Recommended)";
- Q-219, "I confirm it".

All three are dated 2026-12-21. I judged the rework against them and do not question the choices.

The dispatch gave no drafts and no author reasoning. I did not open drafts/, design files, task files, or evidence reports outside the bundle. I have no shell, so I did not recompute the aggregate hash. The hash above is the one the dispatch gave.

Verdict: CHANGES_REQUESTED
Residual-risks: none named by this pass (risk acceptance is komy's)

## Summary
The rework closes the three findings of pass 035 where they were raised:
- **F-108:** "the picture hold" is defined once. FR-025 says how it is set and who confirms it (Q-219), and says that a picture's real cost may be higher than its hold. It also says where the excess is charged. FR-023, FR-025, their oracles, NFR-007 and VER-037 use the term.
- **F-109:** a plan whose remaining set-aside no longer covers a hold has that money released, and its missing picture is retried from the month's free room (Q-218). VER-037 has a fixture for this case, and the FR-023 oracle has a matching line.
- **F-110:** FR-023 lists the over-budget state among the times no picture is requested. It also says what the farmer sees, when his pictures come, and how a remade step 2 behaves in that state (Q-217).

All three observations from pass 035 are also handled:
- RISK-020 is reworded, and point 5 now asks for komy's acceptance again;
- the twenty-fourth pass now has a prose note;
- DEC-045 is in the bundle.

Two medium gaps remain, and a planner would have to invent the rule for each:
- **F-111:** BR-011 and the "Picture budget reached" exception still state the old rule. They promise that every farmer who confirms in time gets his pictures within the budget, and they still describe the per-plan amount as the most a plan's pictures may cost. Both statements are now untrue.
- **F-112:** nothing ties the per-plan picture limit to 3 picture holds. If the hold confirmed after SPIKE-012 is more than a third of the limit, a plan's third picture can never start. The Q-218 release applies only when pictures cost more than their holds, so here the leftover money stays held and the farmer is promised a retry that never happens.

There are also two low findings:
- **F-113:** what happens to a blocked picture when Q-217's automatic retry meets Q-218 or fails;
- **F-114:** one sentence in the new VER-037 fixture contradicts the rest of it.

## Findings

### F-111 - medium - BR-011 and "Exceptions" still promise what FR-025 no longer guarantees
- **Where:**
  - 02-requirements.md BR-011 Statement: "a new step 1 plan starts only if the picture budget can also cover the most that plan's pictures may cost ... so every farmer who confirms before his set-aside is released can get his pictures within the budget"; "the most one plan's pictures may cost is set at the design stage". Also BR-011's Example and Acceptance-oracle.
  - "Exceptions", "Picture budget reached": "set aside the most its pictures may cost"; "Farmers who confirm within 7 days of their plan's start still get their pictures from the amount set aside"; "a pause caused by pictures already made lasts until the month changes".
  - FR-025 Rationale: "farmers who confirm within 7 days still get their pictures".
- **Problem:** since Q-216 to Q-218, three things have changed:
  - the per-plan limit is no longer the most a plan's pictures may cost, because excess can fall on the free room or pass the budget;
  - a farmer who confirmed in time can have his pictures stopped while the month is over its budget, and they are made later, not within the budget at the time (Q-217);
  - a plan whose pictures cost more than their holds can lose its leftover money and have its missing picture depend on the free room (Q-218).

  BR-011 is the business rule FR-025 refines. "Exceptions" is the list a planner reads for exception paths. Neither was in the change list. Both still state the old guarantee without any of these three exceptions. Neither mentions the over-budget state or the heavier-picture path. Pass 035's F-108 asked for the new term "wherever pictures are concerned", and these places were missed.
- **Why it matters:** the business rule and the exception list now contradict the requirement they govern. Someone who reads BR-011's "within the budget" promise or the exception list will plan the wrong behaviour. The approved wording of the parent rule would also no longer match what komy chose in Q-216.
- **Requested change:** bring BR-011 (Statement, and Example or oracle if affected) and "Exceptions", "Picture budget reached", into line with FR-025:
  - the per-plan limit is what is set aside, not the most pictures may cost;
  - the budget may be passed only by pictures already running;
  - confirmed farmers' pictures can be delayed by the over-budget state (Q-217);
  - add the heavier-picture path (Q-218).

  Make FR-025's Rationale match too. Also list these places in the change table.

### F-112 - medium - The per-plan picture limit is not tied to 3 picture holds
- **Where:** 02-requirements.md FR-025 Statement ("The picture hold": set from SPIKE-012 plus 10 per cent, confirmed by komy after SPIKE-012; "The monthly picture budget and the per-plan limit are set at the design stage"; Q-218 path "when the rest no longer covers a hold because the plan's pictures cost more than their holds"); FR-023 Statement (retry "while the rest ... covers its picture hold"); PQ-219 "Why it matters" ("a larger hold ... lets each plan's money pay for fewer pictures"); FR-025 Dependencies.
- **Problem:** the hold and the per-plan limit are set separately. The hold comes from SPIKE-012's measured cost plus 10 per cent. The limit is set at design. No rule says the limit must cover at least 3 holds, or what happens when it does not. PQ-219's own text expects that a larger hold lets a plan pay for fewer pictures.

  Example: limit KES 25, hold KES 10. Pictures 1 and 2 cost KES 8 each, below their holds, so KES 9 is left. Picture 3's hold does not fit, so it never starts. The Q-218 release applies only "because the plan's pictures cost more than their holds", which is not the case here. So the KES 9 stays held until the plan is deleted. Step 2 shows the "could not be made now" line, which promises a retry that cannot happen. This is the same stuck state that F-109 found, reached by a different cause.
- **Why it matters:** BR-011 and FR-023 promise up to 3 pictures. Whether a plan can really get 3 depends on two numbers that nothing relates. A planner would have to decide whether to raise the limit, cap the hold, release the leftover, or show fewer pictures. Each of these is a business or money decision for komy.
- **Requested change:** state the relationship between the two numbers. One way is to say the per-plan limit is at least 3 picture holds, and is re-confirmed by komy when the hold is confirmed. The other is to say what happens when the remaining set-aside cannot cover a hold for any reason, not only heavier pictures, for example by widening the Q-218 rule. Add a fixture, or extend VER-037, to match.

### F-113 - low - What happens to a picture blocked by the over-budget state is not stated when Q-218 applies or the automatic attempt fails
- **Where:** 02-requirements.md FR-025 "Over the budget" ("his pictures are made automatically once room returns or the next month begins ..., paid from his plan's set-aside rest, which is kept for them"); FR-025 and FR-023 Q-218 path (retry "from the month's free room ... at the times FR-023 allows a retry", that is, at counted visits); FR-023 "While the month is over its picture budget"; NFR-007 Measure (Q-217 clause); MANIFEST.md Q-217 row.
- **Problem:** Q-217's path is automatic and is paid from the plan's kept money. Q-218's path runs at counted visits and is paid from the free room. Two cases are not covered:
  - **A plan already on the Q-218 path:** its money was released, and then the month goes over its budget. FR-025 says the blocked pictures are paid from a rest "kept for them", but this plan has none. It is unclear whether the picture is now made automatically when room returns, or only at a counted visit.
  - **The automatic attempt fails:** for example, the company is down when room returns. It is unclear whether the picture falls back to the failed-picture retry at counted visits, or is tried again automatically.

  Also, the option shown to komy reads "retried once the month is back under budget". "Made automatically, with no visit needed" comes from the answer column the lead wrote in MANIFEST.md. It is a fair reading, but it is the only picture retry that needs no visit. Neither FR-023 nor FR-025 marks it as an analyst reading.
- **Why it matters:** these are small but real exception paths. Each needs a choice about the farmer's experience and about which money pays.
- **Requested change:**
  - state how a Q-218 plan behaves in the over-budget state, and what happens when the automatic attempt fails;
  - mark "no visit needed" as an analyst reading of Q-217 (A), or cite where komy saw it.

### F-114 - low - The heavier-picture fixture says picture 3 "fails" but also that it is never requested
- **Where:** 02-requirements.md VER-037, "the heavier-picture fixture" ("requests made one after another ... pictures 1 and 2 are made and cost KES 14 each, picture 3 fails ... no request for picture 3 is made from that rest").
- **Problem:** with requests made one after another, picture 3's KES 10 hold cannot fit in the KES 2 left. So under FR-025 its request never starts, and there is nothing to fail. If "fails" means the picture stand-in is set to fail picture 3, that contradicts "no request ... is made". A tester cannot tell whether the stand-in should receive a third call.
- **Why it matters:** in a fixture, a contradiction becomes a test that either always passes or always fails, depending on how it is read.
- **Requested change:** say that picture 3 is not started because its hold does not fit, or change the setup so that picture 3 is requested and fails before the rest drops below a hold. Keep the expected results as they are.

## Observations (not findings)
- **Pass 035's observations are handled.** RISK-020 now names the over-budget pass and the stop of in-time farmers' pictures. Point 5 asks komy to accept it again. The twenty-fourth-pass note exists. DEC-045 is in the bundle. The requirements still cite DEC-033 in many places. That is harmless, because DEC-045 reissues the same Option A and names DEC-033 as superseded.
- **PQ-217's recommended text differs from the written answer.** PQ-217 (kept for the record) recommends a retry "at his next visit ... just like a picture that failed". The written-in answer is an automatic retry. The note above the PQs says the lead reworded the options. See F-113 on how the reading is labelled.
- **Ordering of automatic retries.** When room returns, blocked plans whose money was kept do not compete for room. That money is already counted, so all of them can start. If F-113 is answered so that Q-218 plans also retry automatically, those plans would compete for the free room, and an order may then be needed.
- **Still standing from earlier passes:**
  - in NFR-006's Scenario, two test texts are filed under the wrong kind;
  - English loss verbs are not on the starter list (a Q-209 candidate);
  - VER-039 reruns only for changes "made before launch";
  - VER-039's "the event the sentence names" is left to the tester's judgement;
  - the MANIFEST.md Q-187 row (not re-read);
  - Q-194 (reading (67) (g)), still open;
  - reading (68) is still for komy to confirm.
- **Risk acceptance stays komy's decision.** RISK-003, RISK-012 and now RISK-020 have changed wording since komy accepted them. He needs to accept them again, as risk-owner, for the frozen wording (point 5).
- **This verdict approves nothing.** It does not reopen Q-216 to Q-219. It asks only that their consequences be written in the places a planner reads.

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
| F-008 | 001 | fixed | Not affected. Q-217 and Q-218 are answered, and no blocking Gate 2 question is open. |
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
| F-061 | 015 | fixed | Still fixed. RISK-020 changed wording, and point 5 says komy must accept it again, alongside RISK-003 and RISK-012. |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. |
| F-064 | 015 | fixed | Not affected. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Not affected. |
| F-067 | 016 | fixed | Not affected. |
| F-068 | 016 | fixed | Not affected. |
| F-069 | 016 | fixed | Not affected. |
| F-070 | 016 | fixed | Not affected. |
| F-071 | 016 | fixed | Still fixed. The picture-stop rule in FR-023 and FR-025 is unchanged next to the new over-budget and hold text. |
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
| F-082 | 022 | fixed | Still fixed. A Confirm during a harm pause keeps its set-aside, as before (FR-025 and the VER-037 7-day fixture are unchanged in that part). |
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
| F-108 | 035 | fixed | In every place F-108 named, "the picture hold" is now defined once in FR-025 and used. Its amount is set from SPIKE-012 plus 10 per cent and confirmed by komy (Q-219). The candidate says a picture's real cost may be higher, and says where the excess is charged. Claude's "most cost" is unchanged. The places F-108 did not name (BR-011, "Exceptions") are raised as F-111. |
| F-109 | 035 | fixed | Q-218 (A) is written into FR-023 and FR-025: the leftover is released at once, and the missing picture is retried from the free room at counted visits. The FR-023 oracle has a matching line, and VER-037 has the heavier-picture fixture. The same stuck state reached by a different cause is raised as F-112, and a wording slip in the fixture as F-114. |
| F-110 | 035 | fixed | FR-023 lists the over-budget state among the times no picture is requested. It states what step 2 shows and when pictures are made (Q-217 (A)), and handles a remade step 2 as the no-room case. This is mirrored in FR-023's oracle, FR-025's oracle, NFR-007 and VER-037. Remaining edge cases are raised as F-113. |
