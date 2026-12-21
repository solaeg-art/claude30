# Review - requirements pass 037

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 037
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v039
Candidate-hash: sha256:dd12d15cb8541f2e93cbc38c5ccd65e325c9076d9fca2cc3b54f37549d7e60e3
Inputs: .discovery/I-002/baselines/requirements/v039/, compared with v038, which pass 036 reviewed.

How I found what changed:
- I compared the per-file SHA-256 tables in the v039 and v038 MANIFEST.md files. Only artifacts/02-requirements.md differs. Every other file is byte for byte the same.
- Inside 02-requirements.md I used the twenty-sixth-pass note and its change-table row as the list of changed places: BR-011, FR-023, FR-025, VER-037, "Exceptions" ("Picture budget reached") and "Open questions" (PQ-220). I have no shell to diff the file, so I could not confirm that nothing else changed.

What I read in v039:
- the twenty-fifth- and twenty-sixth-pass notes and the change-table rows for the twenty-fourth to twenty-sixth passes;
- BR-011, FR-023, FR-024, FR-025 and FR-026 in full;
- NFR-007, VER-035 and VER-037 in full;
- "Exceptions", "Picture budget reached";
- "Open questions": the opening note and PQ-220 (I also looked at PQ-218's option text where it mentions a remade step 2);
- every place that says "KES 20" or describes how the per-plan limit is set.

Other inputs:
- .discovery/_toolkit/roles/independent-challenger.md;
- the project CLAUDE.md and .discovery/pex.config;
- requirements-036.md in full. That pass lists how every earlier finding was closed;
- the instance MANIFEST.md, which is too large to read whole. I found the Q-220 row and the latest event row by search.

komy's answer, as recorded in MANIFEST.md: Q-220 (a), "Re-confirm KES 20 (Recommended)", user-turn:2026-12-21. I judged the rework against that answer and do not question the choice.

The dispatch gave no drafts and no author reasoning. I did not open drafts/, design files, task files, or evidence reports outside the bundle. I have no shell, so I did not recompute the aggregate hash. The hash above is the one the dispatch gave.

Verdict: CHANGES_REQUESTED
Residual-risks: none named by this pass (risk acceptance is komy's)

## Summary
The rework closes all four findings from pass 036:
- **F-111:** BR-011, "Picture budget reached" and FR-025's Rationale now describe the per-plan limit as the amount set aside. They also carry Q-216 to Q-218: the budget may be passed only by pictures already running, pictures are made later while the budget is passed, and there is the heavier-picture path.
- **F-112:** Q-220 (a) is written into FR-025 and FR-023. VER-037 checks by inspection that the confirmed limit is at least 3 picture holds.
- **F-113:** "with no visit needed" is now marked as an analyst reading. A failed automatic attempt becomes a failed picture retried at counted visits. A plan on the Q-218 path gets no automatic attempt. VER-037 tests both.
- **F-114:** the heavier-picture fixture now says that picture 3 is not started.

The new Q-220 text adds a claim that is not true, and that claim hides an open exception path (F-115, medium). There is also one low finding about where the KES 20 figure comes from (F-116).

## Findings

### F-115 - medium - The "only way the rest falls short" claim is false for a remade step 2, and its failed picture has no retry rule
- **Where:**
  - 02-requirements.md, FR-023 Statement: "the per-plan limit always covers 3 picture holds (Q-220), so this is the only way the rest falls short".
  - FR-025 Statement: "the rest of a set-aside can then fall short of a hold only when the plan's pictures cost more than their holds (Q-218)".
  - The rules this conflicts with:
    - FR-025: "What is not used is released when step 2 is shown with all its pictures".
    - FR-025 and FR-023: a remade step 2's request is paid from "what is left of the plan's set-aside amount plus the free room".
    - FR-023, "A failed picture": retried "while the rest of the plan's picture set-aside amount covers its picture hold".
  - VER-035 Method, the same retry condition.
- **Problem:** once a first step 2 has been shown with all 3 pictures, the plan's rest is released, so it is 0. If house details change, the remade step 2's new pictures are paid from the rest (0) plus the free room. Suppose one of those new pictures fails:
  - the failed-picture retry needs the rest to cover a hold, and it never can;
  - the Q-218 path applies only "because the plan's pictures cost more than their holds", which is not the case here.

  So the farmer sees "The pictures could not be made now", which promises a retry, but no retry rule applies. The same gap arises when a remade step 2 follows a first step 2 whose rest was partly spent. This is the stuck promise that F-112 found, reached by a third route. The new sentences in FR-023 and FR-025 claim this route does not exist.
- **Why it matters:** a planner reading FR-023 is told that no case other than Q-218 exists. When the case comes up, he has to decide alone:
  - whether a remade step 2's missing picture is retried at all;
  - if it is, which money pays for it (the free room, as in Q-218, or something set aside for the remade step 2);
  - what line the farmer sees.

  The first two are money and farmer-experience choices for komy. Q-218's option text ("paid from the month's free picture room ... as a remade step 2") suggests an answer, but it does not decide one.
- **Requested change:**
  - remove or correct the "only way" claim in FR-023 and FR-025;
  - state what happens to a failed picture of a remade step 2: whether it is retried, from which money, at which visits, and what line is shown. If this goes beyond what Q-144, Q-218 and Q-220 cover, ask komy rather than mark it as an analyst reading;
  - add the case to the FR-023 oracle and to VER-035 or VER-037.

### F-116 - low - The KES 20 per-plan limit has no source in the bundle, and other places still say the limit is set at design
- **Where:**
  - 02-requirements.md, FR-025 Statement: "he also confirms the KES 20 per-plan picture limit again";
  - the twenty-sixth-pass note ("re-confirms the KES 20 per-plan limit");
  - the places that still describe the limit as not yet set:
    - BR-011 Statement ("the per-plan picture limit is set at the design stage with komy confirming") and Dependencies;
    - FR-025's last sentence ("The monthly picture budget and the per-plan limit are set at the design stage, the limit with komy confirming");
    - FR-025 Dependencies ("the budget, limit and picture hold set at Gate 3 or 4");
  - PQ-220, kept for the record.
- **Problem:** KES 20 appears in the requirements for the first time, inside a sentence about re-confirming it. No requirement, decision or Q row in the bundle says when it was set or by whom. Other statements still say the limit is to be set at design. PQ-220 as kept in the file never mentions KES 20. Yet the question komy answered (the MANIFEST.md Q-220 row and the option "Re-confirm KES 20") did. So the file's record of the question does not match what komy saw.
- **Why it matters:** this is a money figure with no traceable source, which the charter asks to challenge. A planner cannot tell whether KES 20 is a requirement now or a design-stage value that may change, or whether the BR-011 and FR-025 "set at design" sentences still apply.
- **Requested change:**
  - cite where the KES 20 limit was set (the decision or Q-id and its receipt), or describe it as the current design-stage value;
  - make BR-011 and FR-025's closing sentence and Dependencies agree with it;
  - note in PQ-220's record that the option komy saw named KES 20.

## Observations (not findings)
- **Q-220's cost to plan capacity.** Raising the limit means fewer plans fit in the month's picture budget. FR-025 states this. No RISK covers it, and RISK-020 was not reworded. This seems acceptable because komy chose it knowingly, but the lead may want to tell komy when the hold and the limit are confirmed after SPIKE-012.
- **The VER-037 Q-220 check is a one-time inspection of the settings.** Nothing says what happens if komy later lowers the limit or a re-measure raises the hold. Q-220's wording ("always fit") implies the two numbers are re-checked together. This could be made explicit at design.
- **Still standing from earlier passes**, not re-checked here:
  - in NFR-006's Scenario, two test texts are filed under the wrong kind;
  - English loss verbs are not on the starter list (a Q-209 candidate);
  - VER-039 reruns only for changes "made before launch";
  - VER-039's "the event the sentence names" is left to the tester's judgement;
  - the MANIFEST.md Q-187 row;
  - Q-194 (reading (67) (g));
  - reading (68) is still for komy to confirm.
- **Risk acceptance stays komy's decision.** RISK-003, RISK-012 and RISK-020 still need his acceptance, as risk-owner, for their frozen wording ("Approval preconditions" point 5).
- **This verdict approves nothing**, and it does not reopen Q-216 to Q-220.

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
| F-008 | 001 | fixed | Not affected. Q-220 is answered, and no blocking Gate 2 question is open. |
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
| F-082 | 022 | fixed | Still fixed. A Confirm during a harm pause keeps its set-aside, as before. |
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
| F-108 | 035 | fixed | Still fixed. The picture hold is defined once in FR-025 and used throughout. |
| F-109 | 035 | fixed | Still fixed. The Q-218 path is unchanged. Its "only way" companion sentence is raised as F-115. |
| F-110 | 035 | fixed | Still fixed. The over-budget state in FR-023 and FR-025 is unchanged apart from the F-113 additions. |
| F-111 | 036 | fixed | BR-011 Statement, "Picture budget reached" and FR-025 Rationale now call the per-plan limit the amount set aside, and they carry Q-216 to Q-218. BR-011's Example uses made-up figures and still holds. The change table lists these places. |
| F-112 | 036 | fixed | Q-220 (a) is written into FR-025 and FR-023: the limit is re-confirmed with the hold and raised so that 3 holds fit. VER-037 inspects the settings for this. The false claim that came with it is raised as F-115, and the unsourced KES 20 figure as F-116. |
| F-113 | 036 | fixed | "No visit needed" is marked as an analyst reading of komy's option wording. A failed automatic attempt becomes a counted-visit retry. A Q-218 plan gets no automatic attempt and waits for a counted visit with free room. All of this is in FR-023, FR-025 and VER-037. |
| F-114 | 036 | fixed | The heavier-picture fixture now says picture 3 is not started because its hold does not fit. The expected results are unchanged. |
