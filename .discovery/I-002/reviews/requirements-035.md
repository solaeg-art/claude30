# Review - requirements pass 035

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 035
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v037
Candidate-hash: sha256:3d3b02669598783fa0fd2cf0e3023f83b2e0f085e3b46914ce2ed9b2688e6954
Inputs: .discovery/I-002/baselines/requirements/v037/, compared with v035, which pass 034 reviewed (v036 was frozen and replaced within a minute and had no review pass).

How I found what changed:
- I compared the per-file SHA-256 tables in the v037 and v035 MANIFEST.md files. Two files differ: artifacts/02-requirements.md and artifacts/decisions/DEC-033.md. The brief, the stakeholder map, the other decisions and all evidence files are byte for byte the same.
- DEC-033 differs only by a new "Record 3": superseded by DEC-045 on 2026-12-18 (the same Option A, reissued for requirements v035).
- Inside 02-requirements.md I used the change-table row "Changed in the twenty-fourth pass" as the list of changed places: FR-025, NFR-007, VER-037. There is no twenty-fourth-pass prose note and no "everything else is v035 word for word" line, and I have no shell to diff the file, so I could not confirm that nothing else changed.

What I read in v037:
- the twenty-second- and twenty-third-pass notes and the change-table rows for the twenty-first to twenty-fourth passes;
- FR-025 in full (Statement, Source, Rationale, Example, Acceptance-oracle);
- NFR-007 in full and VER-037 in full;
- FR-023 in full, because FR-025's new rule stops pictures that FR-023 governs;
- RISK-020 in full;
- the "most cost" passages for Claude (FR-008 Example, VER-008 and VER-024 fixtures) to see how the term is defined;
- the uses of "alert" (FR-012), to check that "alerts komy" has an existing meaning.

Other inputs:
- .discovery/_toolkit/roles/independent-challenger.md;
- the project CLAUDE.md and .discovery/pex.config;
- requirements-034.md in full, which carries the closure of every earlier finding;
- rows of the instance MANIFEST.md found by search: Q-216, Q-214, Q-215, the RISK-020 and RISK-217 acceptance rows, the DEC-033 and DEC-045 rows, and the event rows of 2026-12-21 (the Gate 3 reopen for the model deprecation, design-031 F-085, and this Gate 2 reopen). The file is too large to read whole.

Q-216 is answered by komy as sponsor: "(A) Stop all pictures until back under budget" (user-turn:2026-12-21/Change my answer). I judged the change against that answer. I do not question the choice. Q-209 still applies to the word lists, which this pass does not touch.

The dispatch gave no drafts and no author reasoning. I did not open drafts/, design files, task files or evidence reports outside the bundle. I have no shell, so I did not recompute the aggregate hash. The hash above is the one the dispatch gave.
Verdict: CHANGES_REQUESTED
Residual-risks: none named by this pass (risk acceptance is komy's)

## Summary
The wording fix carries Q-216 (A) correctly in the three places it names. FR-025's "Over the budget" paragraph, NFR-007's Measure and VER-037's new fixture agree with each other and with Q-216:
- the budget may be passed only by the real cost of pictures already running, above what was held for them;
- from then on no picture request of any kind starts, and new plans get the pause message;
- this lasts until the total is back within the budget or the month changes;
- every pass is recorded and alerts komy.

"No numeric tolerance" is consistent with Q-216, which set none. The pause message stays true in this new state.

But the fix stops at the place where the budget is passed. It does not follow the same cause, a picture that costs more than its hold, into the rules that depend on a picture's cost. Three gaps remain. A planner would have to invent the rule for each:
- **F-108:** the start rules in FR-025 and FR-023 still depend on a picture's "most cost". The model now has no fixed cost, so that amount is no longer a maximum, and the new "hold" is never defined.
- **F-109:** nothing says what happens to a plan whose own pictures cost more than its holds. The rest of its set-aside can become too small for its next picture, but it is never released, and the fixed line promises a retry that cannot happen.
- **F-110:** FR-023 was not updated. Its list of times when no picture is requested leaves out the new over-budget state. It also does not say what a confirmed farmer sees then, or when his pictures are tried again.

## Findings

### F-108 - medium - A picture's "most cost" is no longer a maximum, and "hold" is undefined
- **Where:** 02-requirements.md FR-025 Statement ("starts only if its most cost fits in what is left of the plan's set-aside amount"; "Over the budget": "above what was held for them") and Acceptance-oracle; FR-023 Statement and Acceptance-oracle ("covers its most cost"); NFR-007 Measure; VER-037 ("costs above their holds").
- **Problem:** Q-216 and design-031 F-085 rest on the fact that gpt-image-2.6-flare has no fixed cost per picture, so a picture can cost more than the amount held for it. FR-025 now uses two terms for that amount. The start rule still says "most cost", which reads as the most a picture can cost. The pass rule says "what was held for them", and the change table says "holds". "Most cost" for Claude has a real meaning: a token cap bounds it, and the most-costs are design figures (FR-008). The candidate never says what a picture's hold or "most cost" now is, or who sets it. It also never says that a picture's real cost may now be higher.
- **Why it matters:** the size of the per-picture hold decides how often the budget is passed and how much a confirmed plan's set-aside can pay for. A planner would have to decide whether the hold is the per-plan limit divided by 3, a design figure, or something komy confirms. FR-025 also contradicts itself: a request starts only if its "most cost" fits, yet the same requirement says it may cost more.
- **Requested change:** define the per-picture hold once. Say where its amount is set, for example at design with komy confirming, as for the per-plan limit. Say that a picture's real cost may be higher. Then use that one term wherever pictures are concerned: FR-023, FR-025, their oracles, NFR-007 and VER-037. Claude's "most cost" stays as it is.

### F-109 - medium - Nothing says what happens to a plan whose own pictures cost more than their holds
- **Where:** 02-requirements.md FR-025 Statement (release rules; "starts only if its most cost fits in what is left of the plan's set-aside amount"); FR-023 Statement ("A failed picture" retry "while the rest of the plan's picture set-aside amount covers its most cost"); NFR-007; VER-037.
- **Problem:** the new text covers only the month total passing the budget. It does not cover a single plan's pictures costing more than their holds while the month still has room. Example: a KES 30 set-aside and a hold of 10 per picture. If the first two pictures cost 14 each, KES 2 is left, so the third picture never starts. The candidate does not say:
  - how much of the set-aside a picture uses when it costs more than its hold: its hold, its real cost, or the excess drawn from the month's free room;
  - what the farmer sees. Under FR-023 he gets "The pictures could not be made now; use the measured drawing." That promises a retry at each visit, but the retry can never start;
  - whether the KES 2 left over is released. Under the release rules it is released only when step 2 shows all its pictures (never, here) or the plan is deleted (up to about 31 days later). Until then it counts against the month's room.
- **Why it matters:** this case was not possible before Q-216. Now it can happen to any plan, with no misuse involved. Stuck set-asides add up across plans and can pause new plans. The farmer is also told something that is not true. A planner would have to invent the bookkeeping and the farmer's message.
- **Requested change:** state how a picture's real cost above its hold is charged, to the plan's set-aside or to the month's free room. State what happens when the rest of a plan's set-aside can no longer cover a hold: whether it is released, what the farmer sees, and whether the missing picture is ever tried again. Add a fixture for this case to VER-037, with the FR-023 oracle line to match.

### F-110 - medium - FR-023 does not carry the new over-budget state, so the confirmed farmer's path is not stated
- **Where:** 02-requirements.md FR-023 Statement (the list after "No picture request is made for ..."; "A failed picture"; "A remade step 2"), its Acceptance-oracle and Example; FR-025 Statement ("so they are made even while new plans are paused, except while the month is over its picture budget (below)").
- **Problem:** FR-025 now says that over the budget "no picture request of any kind starts (a confirmed plan's first pictures, a retry of a missing picture, a remade step 2's pictures)". FR-023 governs those requests and was not changed, so it does not list this state among the times no request is made. Neither requirement says what the farmer sees:
  - a farmer who confirmed in time and whose first pictures are blocked: is step 2 shown at once without pictures and with the fixed line, or does it wait?
  - when are his pictures tried again: at his next counted visit once the total is back within the budget, as for a failed picture, or never, as for a late confirmer with no room?
  - a remade step 2 in this state: are the old pictures removed and none requested, as in the "no room" case?

  Of all these, NFR-007 measures only that no request starts.
- **Why it matters:** this is the exception path of the farmer who was promised pictures (NFR-007: "plans confirmed before their set-aside's release ... still get their pictures"). The candidate leaves two readings that are both plausible but differ. Under the "failed picture" reading, he gets his pictures after the over-budget state ends. Under the "late confirmation" reading, he never gets them. Which one applies is a product decision. A planner should not have to make it.
- **Requested change:** in FR-023, add the over-budget state to the times no request is made. State what step 2 shows and whether and when the blocked pictures are tried again. Say how a remade step 2 behaves in this state. Mirror this in FR-023's oracle and in VER-035 or VER-037. If the answer is not already implied by Q-216 (A), ask komy.

## Observations (not findings)
- **RISK-020 does not describe what Q-216 (A) adds.** RISK-020's wording, which komy accepted for v025, says the picture budget stops new plans and that a late confirmer may get no pictures. Under Q-216 (A) it can now also:
  - stop the pictures of farmers who confirmed in time;
  - pass the budget by an amount that is not bounded.

  The change row says that RISK-217, a design risk, "is not in this file and is not changed here". komy chose Q-216 (A) knowing the budget could be tipped over. So I do not raise this as a finding. But the requirements' own risk for FR-025 no longer names everything FR-025 can do. The lead may want to ask komy whether to reword RISK-020 and accept it again, and to add it to "Approval preconditions" point 5.
- **No prose note for the twenty-fourth pass.** Only the change-table row records it. Earlier passes each had a note ending "Everything else is vNNN word for word". Without one, I could not confirm that FR-025, NFR-007 and VER-037 are the only changes.
- **DEC-033 is now marked superseded by DEC-045, which is not in the bundle.** The requirements still cite DEC-033 in about 30 places. DEC-045 chose the same Option A, so no rule changes. But the bundle points readers to a record that says it is superseded, and the record that supersedes it is not in the bundle. The lead may want to bring DEC-045 into the bundle, or add a one-line note, at the next rework.
- **Still standing from earlier passes:**
  - in pass 034's NFR-006 Scenario, two test texts are grouped under the wrong kind;
  - English loss verbs are not on the list ("lose" and its forms; a Q-209 candidate);
  - VER-039 reruns only for changes "made before launch";
  - VER-039's "the event the sentence names" is left to the tester's judgement;
  - DEC-033 against Q-184 (reading (67) (f));
  - the MANIFEST.md Q-187 row (not re-read in this pass);
  - Q-194 (reading (67) (g); still open in MANIFEST.md, "next requirements reopen"). This reopen did not carry it.
  - Reading (68) is still for komy to confirm.
- **Risk acceptance stays komy's decision.** RISK-003 and RISK-012 changed in passes 22 and 23. komy needs to accept them again, as risk-owner, for the frozen wording (point 5).
- **This verdict approves nothing.** It does not reopen Q-216. It asks only that the consequences of komy's answer be written down where the planner will look.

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
| F-008 | 001 | fixed | Not affected. Q-216 is answered, and no blocking question for Gate 2 is open. |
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
| F-061 | 015 | fixed | Still fixed. No risk changed wording in this pass. Point 5 still lists RISK-003 and RISK-012 for komy to accept again. See the RISK-020 observation. |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. |
| F-064 | 015 | fixed | Not affected. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Not affected. |
| F-067 | 016 | fixed | Not affected. |
| F-068 | 016 | fixed | Not affected. |
| F-069 | 016 | fixed | Not affected. |
| F-070 | 016 | fixed | Not affected. |
| F-071 | 016 | fixed | Still fixed. The picture-stop rule in FR-025, FR-023 and VER-037 is unchanged next to the new "Over the budget" paragraph. |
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
| F-082 | 022 | fixed | Still fixed. A Confirm during a harm pause keeps its set-aside, as before (FR-025, VER-037 7-day fixture unchanged). |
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
