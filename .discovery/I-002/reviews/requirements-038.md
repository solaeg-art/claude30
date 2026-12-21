# Review - requirements pass 038

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 038
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v040
Candidate-hash: sha256:46894d45b90378e63dfbec3a7b7e8f3862d8fabe959e31e21b179e199f0af738
Inputs: .discovery/I-002/baselines/requirements/v040/, compared with v039, which pass 037 reviewed.

How I found what changed:
- I compared the per-file SHA-256 tables in the v040 and v039 MANIFEST.md files. Only artifacts/02-requirements.md differs. Every other file is byte for byte the same.
- Inside 02-requirements.md I used the twenty-seventh-pass note and its change-table row as the list of changed places: BR-011, FR-023, FR-025, VER-037 and the Q-220 record in "Open questions". I have no shell to diff the file, so I could not confirm that nothing else changed.

What I read in v040:
- the twenty-sixth- and twenty-seventh-pass notes and the change-table rows for the twenty-sixth and twenty-seventh passes;
- BR-011, FR-023, FR-024 and FR-025 in full;
- VER-035 and VER-037 in full;
- "Open questions": the opening note, the Q-220 record and PQ-220;
- every place that says "KES 20".

Other inputs:
- .discovery/_toolkit/roles/independent-challenger.md;
- the project CLAUDE.md (I did not need to open .discovery/pex.config this pass);
- requirements-037.md in full. That pass lists how every earlier finding was closed;
- the instance MANIFEST.md, which is too large to read whole. I found the Q-220 and Q-221 rows, the DEC-040 and DEC-041 rows and the latest event row by search;
- **outside the bundle, disclosed:** to check the source that F-116's fix names ("MANIFEST.md Decisions", Gate 3, 2026-12-11), I searched the instance decisions/ folder for "KES 20" and read the decision lines of decisions/DEC-041.md. These are recorded decisions, not drafts or author reasoning. I used them only to close F-116.

komy's answer, as recorded in MANIFEST.md: Q-221 (a), "Retry the failed remade-page picture from the month's spare (free) picture money, if any; the 'could not be made now' line stays true", user-turn:2026-12-21/Retry from spare (Recommended). I judged the rework against that answer and do not question the choice.

The dispatch gave no drafts and no author reasoning. I did not open drafts/, design files, task files, or evidence reports outside the bundle. I have no shell, so I did not recompute the aggregate hash. The hash above is the one the dispatch gave.

Verdict: CHANGES_REQUESTED
Residual-risks: none named by this pass (risk acceptance is komy's)

## Summary
The rework closes both findings from pass 037:
- **F-115:** Q-221 (a) is written into FR-023, FR-025, the FR-023 oracle and VER-037. The "only way" claim is narrowed to a first step 2.
- **F-116:** KES 20 and KES 10,000 are named as the present values komy confirmed as sponsor at Gate 3 on 2026-12-11. BR-011, FR-025 and their Dependencies agree. The Q-220 record notes the option text komy saw, and that text matches the MANIFEST.md Q-220 row.

One problem remains in the same area. The new Q-221 rule covers a rest that was "spent or released". It does not say what happens when a rest is only partly spent, or where a hold drawn from the free room goes back to when its picture fails (F-117, medium). The narrowed "only way" claim also rests on an unstated assumption that a failed picture request costs nothing (F-118, low).

## Findings

### F-117 - medium - A remade step 2's retry has no rule when the rest is partly spent, and a returned hold's pool is not stated
- **Where:**
  - 02-requirements.md, FR-023 Statement: "A failed new picture of a remade step 2, when the plan's rest was spent or released, is likewise tried again ... from the month's free room";
  - the same Statement, "A failed picture": retried "while the rest of the plan's picture set-aside amount covers its picture hold";
  - FR-025 Statement: "When the real cost is recorded, what is left of the hold goes back to the plan's set-aside", and "A picture request for a remade step 2 ... starts only if its picture hold fits in what is left of the plan's set-aside amount plus the free room";
  - the FR-023 oracle ("whose plan has no rest left") and VER-037's Q-221 fixture (first step 2 with all 3 pictures, so the rest is 0).
- **Problem:** two ordinary cases fall between these rules.
  - **(a) A partly spent rest.** Take a KES 20 limit and a KES 6 hold. On the first step 2, pictures 1 and 2 cost KES 6 each and picture 3 fails, so KES 8 is kept for the retry. The house details then change. The new pictures are paid from the rest plus the free room, so the rest can drop to, say, KES 2. Then one new picture fails. The rest was neither "spent" nor "released". It does not cover a hold, and the cause is not "pictures cost more than their holds" (Q-218). Three readings fit the text: retry from the rest only (never possible, so the "could not be made now" promise is stuck again), from the free room only (the KES 2 stays held until deletion), or from the rest plus the free room (as for the remade step 2's first requests).
  - **(b) Where a returned hold goes.** FR-025 sends what is left of any hold "back to the plan's set-aside". When a hold taken from the free room is for a picture that fails, it is not clear whether it goes back to the plan's set-aside or to the free room. This covers the Q-218 and Q-221 paths and a remade step 2 request funded from both pools. If it goes back to the plan, then in VER-037's own Q-221 fixture the plan has a rest of one hold after the failure. The general "from the rest" retry would then apply, not the Q-221 "from the free room" rule, and the plan would hold that money until deletion. If it goes to the free room, the Q-221 wording holds. The fixture's expected result depends on a rule the text does not give.
- **Why it matters:** the planner has to choose which pool pays a retry and where a refund goes. Each choice changes whether the farmer's promised retry can ever happen, and how much picture money stays held. This is the stuck-promise problem that F-112 and F-115 closed for other routes.
- **Requested change:**
  - state where what is left of a hold goes when that hold was taken wholly or partly from the free room;
  - state which pool a remade step 2's retry uses when its rest is above 0 but below a hold, and whether that rest is released at once (as on the Q-218 path);
  - add a partly spent remade-step-2 case to the FR-023 oracle and VER-037.

  An analyst reading should do if it stays within Q-144, Q-218 and Q-221 (for example, a remade step 2's retries use the same pool as its first requests, the rest plus the free room). Ask komy only if it does not.

### F-118 - low - The narrowed "only way" claim assumes a failed picture request costs nothing
- **Where:** FR-025 Statement: "for a first step 2 the rest of a set-aside can then fall short of a hold only when the plan's pictures cost more than their holds (Q-218)". FR-025 records "the cost of each picture request", and FR-023's failed picture includes "a picture not made".
- **Problem:** the claim holds only if a request that fails is charged nothing, or less than its hold. Nothing in the bundle says whether the picture company charges for refused, timed-out or unusable pictures. Suppose a failed attempt is charged. With a limit of exactly 3 holds, a first step 2 with one charged failure leaves a rest smaller than a hold. The pictures did not cost more than their holds, so the Q-218 path does not apply, and the retry that the "could not be made now" line promises can never start.
- **Why it matters:** this is a hidden assumption stated as fact. If it is wrong, the planner meets the stuck promise with no rule to follow.
- **Requested change:** do one of these:
  - record the assumption (failed requests cost nothing) and name the check that confirms it, such as SPIKE-012 or the design's company comparison;
  - or say what happens when a first step 2's rest falls short of a hold for any other reason. If that goes beyond Q-218 and Q-221, this is close to PQ-220 option (b), so ask komy.

## Observations (not findings)
- **F-116's citation names no decision id.** The bundle says "MANIFEST.md Decisions", Gate 3, 2026-12-11. The matching record is DEC-041 (Option C, KES 10,000 a month, KES 20 a plan; receipt user-turn:2026-12-11/DEC-041: C: KES 10,000 (Recommended)). It supersedes DEC-040, and DEC-020 set KES 20 first. Naming DEC-041 and its receipt in BR-011 and FR-025 would let a planner trace the figure without searching. I do not raise this as a finding because the date, role and gate point to one live record.
- **Still standing from pass 037**, not re-checked here:
  - the cost of Q-220 to plan capacity has no RISK;
  - VER-037's Q-220 check is a one-time inspection;
  - NFR-006's misfiled test texts;
  - English loss verbs are not on the starter list (a Q-209 candidate);
  - VER-039 reruns only for changes "made before launch", and leaves "the event the sentence names" to the tester;
  - the MANIFEST.md Q-187 row;
  - Q-194 (reading (67) (g));
  - reading (68) is still for komy to confirm.
- **Risk acceptance stays komy's decision.** RISK-003, RISK-012 and RISK-020 still need his acceptance, as risk-owner, for their frozen wording ("Approval preconditions" point 5).
- **This verdict approves nothing**, and it does not reopen Q-216 to Q-221.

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
| F-008 | 001 | fixed | Not affected. Q-221 is answered, and no blocking Gate 2 question is open. |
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
| F-108 | 035 | fixed | Still fixed. The picture hold is defined once in FR-025. Where a hold's leftover goes when it came from the free room is raised as F-117. |
| F-109 | 035 | fixed | Still fixed. The Q-218 path is unchanged. |
| F-110 | 035 | fixed | Not affected. |
| F-111 | 036 | fixed | Still fixed. BR-011 keeps the set-aside wording and Q-216 to Q-218. |
| F-112 | 036 | fixed | Still fixed. Q-220 (a) is unchanged in FR-025, FR-023 and VER-037. |
| F-113 | 036 | fixed | Not affected. |
| F-114 | 036 | fixed | Not affected. |
| F-115 | 037 | fixed | Q-221 (a) is in FR-023, FR-025, the FR-023 oracle and VER-037. The "only way" claim is narrowed to a first step 2. The partly spent rest and the returned-hold pool are raised as F-117. The narrowed claim's assumption about failed requests is raised as F-118. |
| F-116 | 037 | fixed | BR-011 and FR-025, with their Dependencies, name KES 20 and KES 10,000 as present values komy confirmed as sponsor at Gate 3 on 2026-12-11, still confirmed again with the hold. The Q-220 record quotes the option komy saw, and the MANIFEST.md Q-220 row matches it. The source exists as DEC-041 (checked outside the bundle, disclosed above). Naming the decision id is left as an observation. |
