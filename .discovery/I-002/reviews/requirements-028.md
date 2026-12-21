# Review - requirements pass 028

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 028
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v029
Candidate-hash: sha256:8eea7fa145243e8878a57036c83ae48b3603c72113fb0eb796d5694b79ce664f
Inputs: .discovery/I-002/baselines/requirements/v029/ compared against v028, which pass 027 reviewed.

How I found what changed:
- I compared the per-file SHA-256 tables of the v029 and v028 MANIFEST.md files. Only artifacts/02-requirements.md differs. The brief, the stakeholder map, the decisions and all evidence files are byte for byte as in v028.
- Inside 02-requirements.md I used the seventeenth-pass note and its change-table row as the list of changed places, and I read each of them in v029.

What I read in v029:
- the sixteenth-pass note (corrected part) and the seventeenth-pass note (lines 290 to 364), and the sixteenth- and seventeenth-pass change-table rows;
- FR-003, FR-020, NFR-006, VER-003, VER-032, VER-039 (new), RISK-012;
- VER-002 Method (to see which fixtures VER-039 reuses);
- "Target process" points 5 and 6;
- "Approval preconditions" points 4 and 5;
- the LP-P5 row of "Launch preconditions";
- the "Open questions" rows Q-183 to Q-186 and PQ-187;
- readings (65) (c) to (e) and (66) in "Notes for the lead".

Other inputs:
- .discovery/_toolkit/roles/independent-challenger.md and the REVIEW template;
- the project CLAUDE.md and .discovery/pex.config;
- requirements-027.md in full;
- from .discovery/I-002/MANIFEST.md: the Latest-handoff line, the Baselines row for requirements/v029, the Questions rows Q-185 to Q-187, the Risks row for RISK-012 and the handoff row of 2026-12-12T18:44:26Z.

The dispatch gave no drafts and no author reasoning. I did not open drafts/, design files or task files. I have no shell, so I did not recompute the aggregate hash. The hash above matches the dispatch and the MANIFEST.md Baselines row for requirements/v029.
Verdict: PASS
Residual-risks: none

## Summary
All three findings from pass 027 are fixed.

F-087: komy answered Q-185, "Refuse in any sense".
- FR-003 now says ordinals are refused in Claude's text in any sense. This covers uses that state no amount or timing ("first of all", "first aid", "Kwanza, safisha banda", "huduma ya kwanza"), and expressions built on an ordinal ("eleventh-hour").
- "mara moja" stays allowed as a fixed expression that holds no ordinal.
- NFR-006 (Scenario and Measure) and VER-003 carry borderline bad texts in both languages. "At the eleventh hour" has moved to the bad side.
- The sixteenth-pass note and reading (66) (b) now agree with the node.
- The rule is now mechanical: any ordinal outside a slot fails.

F-088: the wrong claim in the sixteenth-pass note is corrected.
- Q-186 adds VER-039, a test of real Claude replies before launch, reported to komy through LP-P5.
- PQ-187 (recorded as Q-187, non-blocking) asks komy whether RISK-012's likelihood still holds.
- RISK-012's wording is unchanged, so komy's v022 acceptance still matches.

F-089: FR-020 and VER-032 now say where the flag shows on step 1.
- On step 1 the "not enough" top-line range carries neither month nor flag. Both show with the same range in the budget check, and "exactly" counts that range once.
- VER-032 adds an old step 1 money-short fixture, shown and printed.
- This is reading (66) (d), for komy to confirm.

The pass 027 observations on reading (65) (c) and the readings kept only in the preamble are dealt with. Reading (66) now holds the sixteenth- and seventeenth-pass readings.

Two low findings remain, both about VER-039, the new test. Neither blocks the human decision:
- F-090: the evidence is thinner than PQ-187's recommendation says.
- F-091: the reason categories in the report do not cover every reason FR-003 can refuse a reply for.

## Findings

### F-090 - [low] VER-039 sends each fixture once, so its refused share is a small, edge-case sample, but PQ-187's recommendation says it "will show the real share"
- Where: artifacts/02-requirements.md VER-039 (Method); PQ-187 ("Recommended: (a). The VER-039 report will show the real share before any farmer is affected"); reading (66) (e); VER-002 Method (the fixture list).
- Problem:
  - VER-039 makes one real Claude request per made-up fixture of VER-002 and VER-005, per language. The VER-002 list has about 15 fixtures. So each language and step gives roughly 15 replies.
  - Claude's replies differ from one call to the next, and VER-039 sets no repeat count.
  - The fixtures were chosen to test money arithmetic edge cases (dip, ready-to-lay gap, two-dip, no-payback and so on), not typical farmer requests.
  - PQ-187's recommended answer, and its reason for not judging RISK-012 now, rest on the report showing "the real share".
- Why it matters:
  - komy is asked to keep RISK-012 at "medium" and look again when the report is in. A share drawn from about 15 single replies of unusual farms can easily look much better or much worse than what farmers will meet. This matters most in Swahili, where Q-185 bites hardest.
  - FR-012 alert (a) (more than 1 plan in 4 withheld in a day) then remains the only check against the real rate.
- Requested change: Do one of these:
  - say in VER-039 how many replies per language and step the report rests on (for example a repeat count per fixture), and whether typical requests are included;
  - or soften PQ-187's recommendation so that it presents the report as an early indication, not the real share.
  komy can decide either at approval. This is an analyst choice, not a new question, unless the lead prefers to ask.

### F-091 - [low] VER-039's refusal reasons do not cover every reason FR-003 refuses a reply for
- Where: artifacts/02-requirements.md VER-039 (Method: "each refused reply's reason (an ordinal outside a slot, another number outside a slot, an unlisted slot, a listed word or phrase)"); FR-003 (Statement).
- Problem:
  - FR-003 also refuses replies for reasons that are not a number, a slot or a listed word, for example:
    - a structural specification;
    - a siting distance;
    - a medicine, vaccine product, dose, schedule or diagnosis;
    - a promise of profit, income or a selling price;
    - a setup-money-back claim for a "not within 3 years" case;
    - a first-reach month given as payback;
    - a profit per month dated too early.
  - VER-039 does not say whether these fall under "a listed word or phrase", or whether that list of reasons is closed.
- Why it matters:
  - A tester cannot tell how to report a reply refused for one of these reasons.
  - komy's reading of the report as evidence about Q-185 (ordinals) and DEC-033 (numbers) depends on refusals for other reasons being shown separately, not hidden in a catch-all.
- Requested change: Make VER-039's reasons cover every FR-003 refusal reason, for example by adding an "other FR-003 rule, named" category. Or say that the list is examples only and that each refused reply names the FR-003 rule it broke.

## Observations (not findings)
- **VER-039 versus LP-P5 on who stops launch.** VER-039 says "komy decides from the report whether launch goes ahead" (analyst reading, reading (66) (e)). LP-P5 asks only that komy records he has seen the report. This holds together, since the decision is komy's and the reading is put to him. The approval brief should still say plainly that seeing the report is the precondition, and that a "no go" is his separate choice.
- **Boundaries of "built on an ordinal".** Q-185 settles "second-hand", "secondly" and "kwa upande wa pili" as refused. Some edge cases stay with the check's builder at Gate 6:
  - Swahili weekday names built on numbers (Jumapili, Jumatatu, Jumanne, Jumatano);
  - "second" as a unit of time.
  These are unlikely in a poultry plan. The number reader's test set could still place one of each.
- **FR-020 Statement wording on step 1.** The clause "which carries no month and no old-figure flag, the month of that same range, and its old-figure flag ..., showing with it in the budget check" is hard to read. The oracle and VER-032 state the meaning clearly. VER-032's "the same range in the budget check carries both" reads as if the flag were always there, but "exactly ... flagged" and the old step 1 fixture make clear it shows only when old.
- **PQ-187 is already recorded** as Q-187 (non-blocking, open) in MANIFEST.md, while the document still lists it as "Proposed ... for the lead to record". This is a label lag only.
- **Earlier observations still stand:**
  - the two month-naming rules, kept apart on purpose (Gate 4 should test them apart);
  - the "Kinds" table versus FR-003's "equals the value the fixed tables give" for the farmer's own answers;
  - the stale 01-stakeholders.md glossary;
  - the pause message's fit for a harm pause;
  - readings (56) (h) and (59) (b) not marked as replaced;
  - VER-008's "(Q-173)" citation;
  - no typical-only dip fixture;
  - the withdrawn-press picture case and its fixed line.
- **This verdict approves nothing.** PASS means no finding blocks the human decision. komy decides on the exact hash, and Q-187 stays his to answer.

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
| F-008 | 001 | fixed | Still fixed. Q-185 and Q-186 are answered in MANIFEST.md and written in. Q-187 is non-blocking. |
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
| F-061 | 015 | fixed | Still fixed. No RISK wording changed in the seventeenth pass. RISK-012 matches komy's v022 acceptance. Its likelihood is put to him as Q-187. |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. |
| F-064 | 015 | fixed | Not affected. |
| F-065 | 015 | fixed | Not affected. |
| F-066 | 015 | fixed | Not affected. |
| F-067 | 016 | fixed | Not affected. |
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
| F-085 | 026 | fixed | Still fixed. Step 2 is unchanged. Step 1 placement is now explicit (F-089). |
| F-086 | 026 | fixed | Still fixed. Ordinals are numbers. The sequence sense is settled by Q-185 (F-087). |
| F-087 | 027 | fixed | komy answered Q-185, "Refuse in any sense". It is written into FR-003 (Statement, Acceptance-oracle, Source), NFR-006 (borderline bad texts per language within the existing 10; "at the eleventh hour" moved to bad) and VER-003. The sixteenth-pass note and reading (66) (b) agree with the node. |
| F-088 | 027 | fixed | The note's claim is corrected. Q-186 adds VER-039, a pre-launch test of real replies reported to komy through LP-P5 and NFR-006 Verification-method. Q-187 puts RISK-012's likelihood to komy. The size of VER-039's sample is raised separately as F-090 (low). |
| F-089 | 027 | fixed | FR-020 (Statement, Acceptance-oracle) and VER-032 say the step 1 top-line range carries neither month nor flag. Both show with the budget-check range, counted once. VER-032 adds an old step 1 fixture, shown and printed. This is reading (66) (d), for komy to confirm. |
