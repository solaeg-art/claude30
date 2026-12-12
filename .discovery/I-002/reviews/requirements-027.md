# Review - requirements pass 027

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 027
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v028
Candidate-hash: sha256:df238f080bdcd383db6e4aaa898d4cf272f8d7cb906f7688ef1db5af391aba3a
Inputs: .discovery/I-002/baselines/requirements/v028/ compared against v027, which pass 026 reviewed.

How I found what changed:
- I compared the per-file SHA-256 tables of the v028 and v027 MANIFEST.md files. Only artifacts/02-requirements.md differs. The brief, the stakeholder map, the decisions and all evidence files are byte for byte as in v027.
- Inside 02-requirements.md I used the sixteenth-pass note and its change-table row as the list of changed places, and I read each of them in v028.

What I read in v028:
- the sixteenth-pass note (lines 290 to 329) and its change-table row;
- FR-003, FR-019, FR-020, NFR-006, VER-003, VER-031, VER-032, BR-002;
- FR-005 and FR-012, for context;
- RISK-012;
- "Kinds of number in a plan" (opening paragraph);
- "Approval preconditions" points 4 to 6;
- the fifteenth-pass "Open questions" table with the Q-183 and Q-184 rows;
- reading (65) in "Notes for the lead".
- I also searched v028 for "kwanza", "ordinal", "in any sense" and "(65)".

Other inputs:
- .discovery/_toolkit/roles/independent-challenger.md and the REVIEW template;
- the project CLAUDE.md;
- requirements-026.md in full;
- from .discovery/I-002/MANIFEST.md: the Latest-handoff line, the Baselines rows for requirements v027 and v028, the Questions rows Q-106 and Q-180 to Q-184, and the handoff row of 2026-12-12T18:36:09Z.

The dispatch gave no drafts and no author reasoning. I did not open drafts/, design files or task files. I have no shell, so I did not recompute the aggregate hash. The hash above matches the dispatch and the MANIFEST.md Baselines row for requirements/v028.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
Q-183 is written in faithfully:
- Step 1 keeps the Q-182 rule.
- On step 2, on screen and printed, the top-line money range carries "Last checked in [month]" and the old-figure flag.
- FR-019, FR-020 and VER-032 agree, and VER-032 has one old and one recent step 2 fixture.

Q-184 settles the main question from F-086:
- Ordinals are numbers and are refused outside a slot.
- Fixed expressions that state no amount stay allowed.
- NFR-006 and VER-003 carry bad and good texts for both.

The wording fixes from pass 026's observations are clean: BR-002, "Kinds of number", point 5 and reading (65) (d).

One medium finding blocks a PASS (F-087). FR-003 now says an ordinal is refused but a fixed expression that states no amount is allowed. It gives no test that separates the two for the commonest case: "first" or "kwanza" used to mean "first of all" or "before anything else". The sixteenth-pass note settles that case one way ("in any sense is now refused"). The node's own rule and Q-106 point the other way.

Two low findings follow:
- F-088: a claim in the note about what NFR-006 measures does not hold.
- F-089: a small remaining gap on the step 1 old-figure flag.

## Findings

### F-087 - [medium] FR-003 does not say whether "first" and "kwanza" are refused when they mean "first of all" and state no amount or timing
- Where: artifacts/02-requirements.md FR-003 (Statement: "Ordinals are numbers too ..." and "A fixed expression that states no amount ... stays allowed"; Acceptance-oracle), NFR-006 (Scenario, Measure), VER-003, the sixteenth-pass note (lines 315 to 317); MANIFEST.md Q-184 and Q-106.
- Problem:
  - FR-003 has two rules that meet in the same words:
    - ordinals are numbers and are refused outside a slot ("first", "kwanza");
    - "a fixed expression that states no amount" is not a number and is allowed. The examples are "eleventh-hour", itself built on an ordinal, and "mara moja".
  - Very common uses of ordinal words state no amount and no timing. Examples: "First, clean the house before the chicks arrive", "at first", "first aid", "Kwanza, safisha banda", "kwanza kabisa", "huduma ya kwanza" (first aid) and "mara ya kwanza" (the first time).
  - FR-003 does not say which rule wins for these.
  - The sixteenth-pass note says "A Swahili sentence holding 'kwanza' in any sense is now refused". That is a reading in the preamble, not in the node. It also sits badly with the node's own test: by "states no amount", "eleventh-hour" is allowed although it is an ordinal idiom.
  - Q-184 as recorded lists "first" and "kwanza" as ordinals and keeps idioms allowed "per Q-106". It does not say which side the sequence sense falls on.
  - The NFR-006 examples cover only clear timing ordinals as bad and "mara moja" or "eleventh hour" as good. No borderline text is placed on either side.
- Why it matters:
  - A person checking FR-003's oracle, or building the NFR-006 set, cannot tell whether "Kwanza, safisha banda" must be withheld or shown. The building team would have to make that business decision, and the reader built for TASK-021 may already have made it one way.
  - If the sequence sense is refused, step-by-step roadmap text in Swahili is likely to be withheld often, and the farmer sees "busy" (RISK-012).
  - If it is allowed, the check must judge the sense of a word, which is not a mechanical rule. A wrong timing written as "kwanza" could then pass (RISK-003).
  - NFR-006's 100 percent and 10 percent targets can be met with either reading, because neither kind of borderline text has to be in the set.
- Requested change:
  - Say in FR-003 whether ordinal words that state no amount and no timing are refused or allowed. If they are allowed, also say how the check tells them apart, for example by a closed list of allowed expressions in both languages that joins the fixed-wording list. Ask komy if Q-184 does not already decide this, and record his answer.
  - Make the sixteenth-pass note agree with the node.
  - Put at least one such borderline text per language in NFR-006's set and Measure on the side komy chooses, and add it to VER-003.

### F-088 - [low] The note says NFR-006's good-text share measures the cost of refusing every "kwanza", but the good texts exclude ordinals by design
- Where: artifacts/02-requirements.md, sixteenth-pass note ("The NFR-006 good-text share measures this, and RISK-012 keeps its wording"); NFR-006 Measure; RISK-012 Treatment; FR-012.
- Problem:
  - NFR-006's good texts are written to carry no number outside a slot. So they contain no ordinal outside a slot, and the share of good texts withheld cannot rise because Claude tends to write "kwanza".
  - What the new rule changes is how often Claude's real replies hold an ordinal. Before launch nothing measures that.
  - After launch, only FR-012 alert (a) does: more than 1 plan in 4 withheld in a day, by which time farmers have already seen "busy".
  - The note uses the claim to justify leaving RISK-012's wording, and with it komy's earlier acceptance, unchanged.
- Why it matters: komy is told the risk is measured when it is only detected after farmers are affected. The decision not to restate RISK-012 rests on that claim.
- Requested change:
  - Correct the claim.
  - Then either add a measurable pre-launch check of how often the planner's real Claude replies are withheld, in both languages, or say plainly that only FR-012 detects it after launch.
  - Put to komy whether RISK-012's likelihood still stands after DEC-033 and Q-184.

### F-089 - [low] On step 1, whether the old-figure flag sits on the top-line range or only on the budget-check range is not said
- Where: artifacts/02-requirements.md FR-020 (Statement, Acceptance-oracle: "exactly the ranges older than 6 whole months are flagged"), VER-032 (Method).
- Problem:
  - On step 1 the "not enough" top-line money range carries no month, and its month shows with the same range in the budget check.
  - FR-020 still says every range older than 6 whole months is flagged, and both oracles say "exactly" those ranges.
  - For step 1 it is not said whether the top-line range carries the flag itself or whether the budget-check range's flag covers it.
  - Step 2 is now explicit. Q-183's answer, "Step 1 stays as now", does not decide this either, because step 1 never said it.
- Why it matters: A tester cannot decide VER-032 for an old step 1 money-short fixture. Showing a flag with no month would also be odd for the farmer.
- Requested change: State, in FR-020 and VER-032, where the flag shows on step 1 for an old top-line range, and add the case to the step 1 check.

## Observations (not findings)
- **Reading (65) (c) is out of date.** It still lists BR-002 among "Nodes left unchanged on purpose", but the sixteenth pass changed BR-002's Statement.
- **The sixteenth-pass readings are only in the preamble.** "Approval preconditions" point 6 sends the readings in "Notes for the lead" to komy. The sixteenth pass adds three readings there is no new numbered reading for:
  - printed step 1 keeps step 1's rule, and "in print" means the printed step 2 plan;
  - "kwanza in any sense" is refused (see F-087);
  - "at least one of each kind per language" is an analyst proposal.
  These could be missed in the approval brief.
- **"Strong warnings" money line and the step 2 range.** The FR-019 fixed money line, "These costs are for the birds you asked for. Your money does not cover them.", has no figure, so Q-183 does not touch it. This is consistent.
- **Earlier observations still stand:**
  - the two month-naming rules, now stated on purpose (Gate 4 should test them apart);
  - the "Kinds" table versus FR-003's "equals the value the fixed tables give" for the farmer's own answers;
  - the stale 01-stakeholders.md glossary;
  - the pause message's fit for a harm pause;
  - readings (56) (h) and (59) (b) not marked as replaced;
  - VER-008's "(Q-173)" citation;
  - no typical-only dip fixture;
  - the withdrawn-press picture case and its fixed line.
- **This verdict approves nothing.** komy decides on the exact hash.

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
| F-006 | 001 | fixed | Still fixed. The step 2 "Last checked in [month]" wording and fixed lines stay on the Q-070 list. |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Still fixed. Q-183 and Q-184 are answered in MANIFEST.md and written in. F-087 may need a further question. |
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
| F-061 | 015 | fixed | Still fixed. Point 5 now states correctly that komy accepted RISK-006 and RISK-020 for their v025 wording and that no RISK changed. F-088 asks whether RISK-012's likelihood still stands. |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. |
| F-064 | 015 | fixed | Still fixed. FR-003 keeps the two single money figures as slot values. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Not affected. |
| F-067 | 016 | fixed | Still fixed. "About X more" money stays one two-ended range, now with its month on step 2. |
| F-068 | 016 | fixed | Not affected. |
| F-069 | 016 | fixed | Not affected. |
| F-070 | 016 | fixed | Not affected. |
| F-071 | 016 | fixed | Not affected. |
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
| F-085 | 026 | fixed | Q-183 written into FR-019, FR-020 and VER-032. On step 2, on screen and printed, the top-line range carries its month and the old-figure flag, with one old and one recent step 2 fixture. Step 1 keeps Q-182. The remaining step 1 flag placement is raised separately as F-089 (low). |
| F-086 | 026 | fixed | Q-184 written into FR-003, NFR-006 and VER-003. Ordinals are numbers, refused outside a slot unless the planner wrote them. Fixed expressions such as "mara moja" and "eleventh-hour" stay allowed (Q-106), with bad and good texts in both languages. Where the line falls between the two for sequence uses of "first" or "kwanza" is raised separately as F-087. |
