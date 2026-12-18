# Review - requirements pass 029

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 029
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v030
Candidate-hash: sha256:9567b108024d013fbeb5d6e612aa4a095f3f5431f2a3465ee597f3b255f64f00
Inputs: .discovery/I-002/baselines/requirements/v030/ compared against v029, which pass 028 reviewed.

How I found what changed:
- I compared the per-file SHA-256 tables of the v030 and v029 MANIFEST.md files. Only artifacts/02-requirements.md differs. The brief, the stakeholder map, the decisions (DEC-033 included) and all evidence files are byte for byte as in v029.
- Inside 02-requirements.md I used the eighteenth-pass note and its change-table row as the list of changed places, and read each of them in v030.

What I read in v030:
- the eighteenth-pass note and change-table row;
- FR-003 (all fields), BR-002, NFR-006, RISK-003, RISK-012, VER-002 (Method), VER-003, VER-039;
- "Kinds of number in a plan" (opening paragraph and table), "Approval preconditions" points 4 to 6, "Launch preconditions" (LP-P5);
- "Open questions": the Q-184 and Q-185 re-answer rows, the Q-198 to Q-203 rows, PQ-198 to PQ-203 and PQ-187;
- reading (67) (a) to (g) in "Notes for the lead";
- DEC-033 (decision lines only) and the brief (searched for the number rule).

Other inputs:
- .discovery/_toolkit/roles/independent-challenger.md, .claude/agents/pex-independent-challenger.md and the REVIEW template;
- the project CLAUDE.md and .discovery/_toolkit/SYSTEM.md;
- requirements-028.md in full (earlier passes through the pass 028 closure table);
- from .discovery/I-002/MANIFEST.md: the Latest-handoff line, the Questions rows Q-181 to Q-203, the Invalidations rows of 2026-12-18, and the state rows of 2026-12-12T18:48:36Z and 2026-12-18.

The dispatch gave no drafts and no author reasoning. I did not open drafts/, design files, task files or the T-067 to T-069 evidence. I have no shell, so I did not recompute the aggregate hash. The hash above matches the dispatch and the MANIFEST.md Latest-handoff line.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
komy reopened Gate 2 on 2026-12-18. He re-answered Q-184 and Q-185 and answered Q-198 to Q-203. The eighteenth pass writes these into FR-003, NFR-006, VER-003, BR-002, RISK-003, RISK-012 and "Kinds of number".

Most of the new rule is checkable, and the analyst flags the main consequence honestly: an approved time word lets an unchecked, possibly wrong timing reach the farmer. The examples are bilingual and cover both sides. RISK-003 and RISK-012 are correctly marked as needing komy's acceptance again.

Three medium findings block the decision:
- **F-092:** the Q-200 carve-out ("a sentence about vaccination, medicine or money") has no rule a check or a tester can apply. The examples given sit on both sides of a line that is never drawn.
- **F-093:** FR-003 lets an ordinal laying timing through unchecked. FR-003 also refuses text that has the hens laying beyond the tables' laying period. The two rules contradict each other.
- **F-094:** komy must accept RISK-003 again. Its treatment promises a VER-039 look at how often real replies hold ordinal timings, but VER-039 measures only refused replies.

Two low findings restate F-090 and F-091 from pass 028. Neither was addressed, and the reopen makes both more relevant.

## Findings

### F-092 - [medium] Q-200's "sentence about vaccination, medicine or money" has no rule a check or tester can apply, and its examples straddle the line
- Where: artifacts/02-requirements.md FR-003 (Statement (iii), Acceptance-oracle); NFR-006 (Scenario: bad and good ordinal-timing texts); VER-003; "Kinds of number in a plan" (opening paragraph); BR-002 (Statement). MANIFEST.md Q-200 row ("sale timings already pass under Q-184").
- Problem:
  - FR-003 (iii) withholds "an ordinal timing in a sentence about vaccination, medicine or money", even next to an approved time word.
  - PQ-198 itself says "The check reads words, not meaning". Nothing says how the check decides that a sentence is about money, or what a sentence is (the lists match within one line, but sentences can span lines).
  - The examples do not settle it:
    - "you will need new chicks in the fifth month" is withheld as money, but holds no money word;
    - "sell your broilers in the fourth week" must be shown, though a sale is where the income comes from.
  - The MANIFEST.md Q-200 row says sale timings "already pass under Q-184", and PQ-200 says the same about sale and laying timings. FR-003 does not say so.
  - Undecidable cases include:
    - "Sell the broilers in the fourth week for the best price";
    - "Buy the second bag of feed in the third week";
    - "Order new chicks in the fifth month";
    - "Uza mayai mwezi wa tano upate pesa".
- Why it matters:
  - The builder would have to invent the boundary, and the boundary is a business and safety choice. On one side, RISK-007 and RISK-016 stay unchanged (Approval preconditions point 5 relies on that). On the other, harmless timings are refused (RISK-012).
  - A tester cannot decide the oracle for any sentence that mixes a timing with a sale, a purchase or restocking.
- Requested change:
  - Say how the check recognises a vaccination, medicine or money sentence, for example a reviewed list of trigger words per language, and what counts as one sentence.
  - Say in FR-003 that sale and laying timings are not "money" for this rule, as the Q-200 record says, or put the boundary to komy if the analyst cannot draw it from his answers.
  - Add borderline bad and good texts on both sides in each language to NFR-006 and VER-003.

### F-093 - [medium] An ordinal laying timing passes unchecked under FR-003 (i), yet FR-003 also withholds text presenting the hens as laying beyond the tables' laying period
- Where: artifacts/02-requirements.md FR-003 (Statement: (i) "passes whether or not it matches the tables; the check does not compare it with the tables", and later "nor presents ... the hens as laying beyond the laying period the tables give"); PQ-200 ("Sale and laying timings are not asked again: you chose them in Q-184"); NFR-006 (Scenario); "Kinds of number" (opening paragraph: "is not compared with the tables").
- Problem:
  - The laying-period rule (review requirements-018 F-077) can only be applied by comparing the text with the tables.
  - Before this reopen it held trivially, because Claude could write no number outside a slot.
  - Now take "Your hens will keep laying until the ninetieth week" once "week" is listed, with tables of 72 to 80 weeks. The text is an ordinal laying timing, which is not about money or medicine, so (i) passes it unchecked. It also presents the hens as laying beyond the tables' laying period, so the later rule withholds it.
  - FR-003 does not say which rule wins. The NFR-006 laying bad text ("for the 3 years") holds no ordinal, so the set does not decide it either.
- Why it matters:
  - The oracle is contradictory for a whole class of replies in a flock-cycle plan.
  - Each reading has a cost:
    - If the laying rule wins, the check must compare ordinal timings with the tables after all, against (i) and "Kinds of number".
    - If (i) wins, a hen-laying claim that feeds the farmer's money expectations (RISK-016) reaches him unchecked. Point 5 says RISK-016 is unchanged because money timings stay withheld, which would then not hold.
- Requested change:
  - State which rule governs an ordinal laying timing outside a slot.
  - If the answer is not already in komy's Q-184 or Q-200 answers, put it to him.
  - Add a fixture for it in NFR-006 and VER-003, and align RISK-003 or RISK-016 with the outcome.

### F-094 - [medium] RISK-003's treatment relies on VER-039 to show how often real replies hold ordinal timings, but VER-039 measures only refused replies
- Where: artifacts/02-requirements.md RISK-003 (Treatment: "likelihood kept at 'medium' as an analyst proposal until the VER-039 report shows how often real replies hold ordinal timings"; Verification: VER-003 only); VER-039 (Method); "Approval preconditions" point 5.
- Problem:
  - VER-039 reports, per language and step, the number of replies, the share refused and each refused reply's reason.
  - An ordinal timing next to an approved time word is shown, not refused, so it never appears in that report.
  - VER-039 neither counts shown replies holding such timings nor compares those timings with the tables. RISK-003 does not list VER-039 under Verification.
- Why it matters:
  - komy must accept RISK-003 again for this wording (point 5). Its impact is high, and the wording tells him the likelihood will be looked at again with data. As written, that data will not exist.
  - Nothing before launch would tell him how often farmers will read a timing the tables did not give, or how far off such timings are. That is the very harm his Q-184 confirmation accepted.
- Requested change:
  - Either make VER-039 also report the shown replies that hold an ordinal timing, per language and step, with each one's time word and whether it matches the tables (and link VER-039 from RISK-003),
  - or remove from RISK-003 the promise of a later look based on VER-039, and state the likelihood basis that remains.

### F-095 - [low] VER-039's refusal reasons still do not cover every FR-003 reason, and now do not separate the ordinal reasons komy needs to grow his lists (restates F-091)
- Where: artifacts/02-requirements.md VER-039 (Method: "an ordinal outside a slot, another number outside a slot, an unlisted slot, a listed word or phrase"); FR-003 (Statement (i) to (iii) and the other refusal rules); RISK-012 (Treatment: "these changes lower refusals only as far as he grows those lists"); Q-203 ("komy decides from the VER-039 report").
- Problem:
  - The F-091 gap is unchanged: structural, siting, health, promise, payback and profit-start refusals have no category.
  - The reopen adds more reasons that the four categories merge into "an ordinal outside a slot":
    - an ordinal with no listed time word or phrase (which a list entry could fix);
    - an ordinal carrying an amount or count (Q-199);
    - an ordinal timing about health or money (Q-200);
    - an entry broken across a line;
    - a promise next to a safe phrase.
  - The report does not name the word or phrase that caused an ordinal refusal.
- Why it matters:
  - With no target (Q-203), launch rests on komy reading this report.
  - RISK-012 says refusals fall only as far as he adds time words and phrases. Without the unlisted words named, he cannot tell which entries would help.
- Requested change: Make VER-039's reasons cover every FR-003 refusal rule. Separate the ordinal sub-reasons of (i) to (iii), and name the unlisted time word or phrase where an entry would have let the reply through.

### F-096 - [low] PQ-187 / Q-187 rests on a superseded premise and still overstates what VER-039 shows (restates F-090)
- Where: artifacts/02-requirements.md PQ-187 (Question: "every ordinal is refused in any sense, even 'Kwanza, safisha banda' (Q-185)"; Recommended: "The VER-039 report will show the real share"); RISK-012 (Treatment: "the likelihood stays 'medium' while Q-187 is open"); VER-039 (Method). MANIFEST.md Q-187 row ("after DEC-033 and Q-185").
- Problem:
  - Q-185's "Refuse in any sense" has been replaced. The open question komy will be asked describes a rule that no longer exists.
  - The F-090 point is unaddressed. VER-039 sends each VER-002 and VER-005 fixture once, with no repeat count. Those fixtures are money edge cases, not typical requests. The recommendation still presents the result as "the real share".
- Why it matters: komy may answer Q-187 on a wrong picture of the rule, and treat a small edge-case sample as the real refusal rate. RISK-012's likelihood hangs on that answer.
- Requested change:
  - Bring PQ-187's question in line with the 2026-12-18 answers.
  - Either set in VER-039 how many replies per language and step the share rests on (and whether typical requests are included), or present the report as an early indication.
  - The lead decides whether the recorded Q-187 wording needs a fresh question row.

## Observations (not findings)
- **DEC-033 versus Q-184.** DEC-033 (in this bundle, unchanged) records the rule "no number outside a slot". Q-184 is an exception to it. Reading (67) (f) rightly leaves to the lead and architect whether a new decision record is needed. DEC-033 is in the reopen's impact set, so Gate 3 or 4 should close this explicitly rather than by silence.
- **Q-184's re-answer and the approval brief.** The record says "Recommended? not stated". Point 6 asks the brief to list answers chosen against or without a recommendation, so Q-184's re-answer belongs on that list. With it should go the plain consequence that reading (67) (a) states: an approved time word lets a wrong timing through, while "first aid" needs its own entry.
- **"Next to a time word".** FR-003 defines adjacency for list matching (spaces or tabs, one line). It does not say whether a connecting word ("mwezi wa tano", "wiki ya sita") or an adjective between ordinal and time word ("the fifth busy week") still counts as "next to". The examples cover the Swahili connectors. The gap for other forms can be closed at Gate 6 with fixtures.
- **Two timings on one page.** RISK-003's remaining treatment is the planner's own timing beside Claude's words. The requirements do not say that every place where Claude text can carry a sale or laying timing (step 1 included) also shows the tables' timing. komy accepted the confusion knowingly (Q-184). The approval brief could still say plainly that a farmer may see "fourth week" in the text and "about week 6" in the label.
- **List upkeep after approval.** The time-word and ordinal-phrase lists start empty, and each entry joins on komy's word. NFR-006 reruns "after any change to the check". The requirements could say plainly that a new list entry is such a change, and whether VER-039 reruns after launch too. Today it reruns only for changes "made before launch".
- **Q-194** (FR-024's Example) is again not done. Reading (67) (g) leaves it with the lead. It is non-blocking.
- **Earlier observations still stand:**
  - the two month-naming rules, kept apart on purpose;
  - the "Kinds" table versus "equals the value the fixed tables give" for the farmer's own answers;
  - the stale 01-stakeholders.md glossary;
  - the pause message's fit for a harm pause;
  - readings (56) (h) and (59) (b) not marked as replaced;
  - VER-008's "(Q-173)" citation;
  - no typical-only dip fixture;
  - the withdrawn-press picture case.
- **This verdict approves nothing.** komy decides on the exact hash, and the RISK-003 and RISK-012 acceptances are his.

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
| F-008 | 001 | fixed | Still fixed. Q-184, Q-185 and Q-198 to Q-203 are answered in MANIFEST.md and written in. Q-187 and Q-197 are non-blocking. |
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
| F-061 | 015 | fixed | Still fixed. Point 5 states that RISK-003 and RISK-012 changed wording and need komy's acceptance again, and that RISK-007 and RISK-016 keep theirs. F-093 questions the RISK-016 claim for laying timings. |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. |
| F-064 | 015 | fixed | Not affected. The two single money figure exceptions are unchanged. Q-200 keeps money ordinal timings withheld. |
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
| F-077 | 018 | fixed | The laying-period rule it added is still in FR-003, but now conflicts with Q-184 for ordinal laying timings. Raised as F-093. |
| F-078 | 018 | fixed | Not affected. A profit start given as an ordinal timing is a money timing, withheld under Q-200. |
| F-079 | 019 | fixed | Not affected. |
| F-080 | 020 | fixed | Not affected. |
| F-081 | 020 | fixed | Not affected. |
| F-082 | 022 | fixed | Not affected. |
| F-083 | 023 | fixed | Not affected. |
| F-084 | 023 | fixed | Not affected. |
| F-085 | 026 | fixed | Not affected. |
| F-086 | 026 | fixed | Superseded by komy's re-answer of Q-184 (2026-12-18). Ordinals that give a time next to an approved time word are no longer numbers. Written into FR-003, BR-002, "Kinds of number", NFR-006 and VER-003. |
| F-087 | 027 | fixed | Superseded by komy's re-answer of Q-185 (2026-12-18, a reviewed list) and Q-201 (step openers through the list). Written in with the same nodes. |
| F-088 | 027 | fixed | Not affected. VER-039 and Q-187 stand. Their remaining gaps are F-095 and F-096. |
| F-089 | 027 | fixed | Not affected. Q-190 confirmed reading (66) (d). |
| F-090 | 028 | withdrawn | Not fixed in v030. Withdrawn only so that it can be restated against v030 as F-096, which also covers PQ-187's superseded premise. Track it there. |
| F-091 | 028 | withdrawn | Not fixed in v030. Withdrawn only so that it can be restated against v030 as F-095, which adds the new ordinal sub-reasons. Track it there. |
