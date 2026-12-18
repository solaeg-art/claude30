# Review - requirements pass 030

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 030
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v031
Candidate-hash: sha256:f7d99ecc63a6eb33c12dae0452352594f50eae3e5d23214d4cc71248df599919
Inputs: .discovery/I-002/baselines/requirements/v031/, compared with v030, which pass 029 reviewed.

How I found what changed:
- I compared the per-file SHA-256 tables of the v031 and v030 MANIFEST.md files. Only artifacts/02-requirements.md differs. The brief, the stakeholder map, the decisions and all evidence files are byte for byte as in v030.
- Inside 02-requirements.md I used the nineteenth-pass note and its change-table row as the list of changed places, and read each of them in v031.

What I read in v031:
- the nineteenth-pass note and change-table row;
- FR-003 (all fields), NFR-006 (Scenario, Measure, Verification-method), VER-003, VER-039, RISK-003, RISK-007, RISK-012, RISK-016;
- "Kinds of number in a plan" (opening paragraph and table), "Approval preconditions" points 4 to 6, LP-P5;
- "Open questions": PQ-187, PQ-202 to PQ-205, and the Q-184 rows of the answered tables;
- reading (67) in "Notes for the lead".

Other inputs:
- .discovery/_toolkit/roles/independent-challenger.md, .claude/agents/pex-independent-challenger.md and the REVIEW template;
- the project CLAUDE.md and .discovery/_toolkit/SYSTEM.md;
- requirements-029.md in full, which includes the closure of every earlier finding;
- from .discovery/I-002/MANIFEST.md: the Latest-handoff line, the Questions rows Q-200 to Q-205, and the state rows of 2026-12-18T12:10:08Z and 12:18:22Z.

The dispatch gave no drafts and no author reasoning. The lead's Latest-handoff line ("komy's answers Q-204 and Q-205 written in") is a project record. I checked it against the candidate and did not take it as fact (see F-097). I did not open drafts/, design files, task files or evidence reports outside the bundle. I have no shell, so I did not recompute the aggregate hash. The hash above matches the dispatch and the MANIFEST.md Latest-handoff line.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
The nineteenth pass deals with all five findings of pass 029:
- the Q-200 boundary is now a trigger-word rule a tester can apply;
- laying-end timings are withheld;
- VER-039 counts shown ordinal timings against the tables, gives every refusal reason, and is presented honestly as an early indication;
- PQ-187 is brought up to date.

F-092 to F-096 are closed. The new trigger-word mechanism opens three gaps of its own, and the candidate is out of step with the recorded answers:
- **F-097 (medium):** the candidate still says PQ-204 and PQ-205 are pending, and approval precondition 4 says "Not met". MANIFEST.md records both as answered (Q-204, Q-205). komy would be asked to approve text that says its own approval precondition is not met.
- **F-098 (medium):** the trigger and laying-end list has no matching rule and no starting state. The candidate's own Swahili fixture ("kutaga hadi") is not matched by its own example entry ("taga hadi") under the whole-word rule the other lists use. If the list starts empty like its siblings, approving "week" lets "Vaccinate the chicks in the second week" through.
- **F-099 (medium):** a money slot in the sentence is not a trigger. "Sell the broilers in the fourth week for the best price" is withheld, but "Sell your eggs in the fifth month at [egg-price slot]" is shown, although it reads as the stronger money timing.
- **F-100 (low):** money and laying-end timings phrased without a listed word pass. The candidate still says health and money timings "stay withheld" and that RISK-007 and RISK-016 are unchanged, and it does not say which rule governs an unlisted laying-end phrasing.

## Findings

### F-097 - [medium] The candidate still treats PQ-204 and PQ-205 as pending and approval precondition 4 as "Not met", while MANIFEST.md records Q-204 and Q-205 as answered
- Where: artifacts/02-requirements.md:
  - "Approval preconditions" point 4 ("**Not met in the nineteenth pass:** PQ-204 and PQ-205 ... must be recorded and answered by komy");
  - point 5 ("provided PQ-204 and PQ-205 are answered as recommended");
  - FR-003 (Statement, "pending PQ-204, blocking; written as recommended" and "pending PQ-205"; Source, "PQ-204, PQ-205, pending"; Open-questions);
  - "Kinds of number in a plan" (opening paragraph, "PQ-204, PQ-205 pending");
  - RISK-003 (Treatment, "if PQ-204 and PQ-205 are answered as recommended");
  - "Open questions" ("Proposed in the nineteenth pass (open ...)").
  
  MANIFEST.md Questions rows Q-204 and Q-205 (answered, "Word list you approve (Recommended)" and "Block it (Recommended)", receipts user-turn:2026-12-18). MANIFEST.md Latest-handoff ("komy's answers Q-204 and Q-205 written in").
- Problem:
  - The answers match the recommendations, so the rules in the text are right.
  - The bundle komy would approve still says:
    - a precondition for asking him is not met;
    - two blocking questions are open;
    - two risk claims are conditional.
  - FR-003's Source cites no receipt for the trigger-word rule or the laying-end rule.
  - The handoff line says the answers are written in. The frozen text does not show that.
- Why it matters:
  - Approval preconditions are what the lead must show true before asking komy. As frozen, point 4 says they are not.
  - Without receipts, the two new safety rules do not trace to a human decision, against non-negotiable 6.
  - A later reader cannot tell whether komy chose these rules or the analyst did.
- Requested change:
  - Record Q-204 and Q-205 as answered, with their receipts, in point 4, FR-003 (Statement, Source, Open-questions), "Kinds of number", RISK-003 and point 5.
  - Move PQ-204 and PQ-205 to the answered tables.
  - Make point 5's RISK-007 and RISK-016 statement unconditional, or say what it still depends on (see F-100).

### F-098 - [medium] The trigger and laying-end word list has no matching rule and no starting state, and the candidate's own Swahili fixture does not match its own example entry
- Where: artifacts/02-requirements.md FR-003:
  - Statement: the trigger list in three groups; the laying-end words "from the same reviewed list"; the one-line, whole-word rule given only for lists "that let words through"; "The time-word list and the ordinal-phrase list start empty";
  - Acceptance-oracle.
  
  NFR-006 Scenario ("Kuku wataendelea kutaga hadi wiki ya tisini"). VER-003. Reading (67) (a).
- Problem:
  - **Matching rule.** FR-003 says how the lists that let words through are matched: whole words, within one line. It says nothing for the trigger list, which withholds words. So it is unstated whether an entry matches:
    - a whole word only, or part of a word;
    - regardless of upper and lower case;
    - other word forms.
  - **The rule changes the candidate's own fixtures.**
    - The laying-end example entry is "taga hadi". The bad text that must be withheld reads "kutaga hadi". Swahili verbs carry prefixes, so "taga" is not a whole word there, and a whole-word match lets the fixture through.
    - The same happens with "chanja" against "wachanje" or "kuchanja", and "lipa" against "kulipa".
    - A part-of-word match has the opposite problem. It finds "KES" inside "takes", "makes" and "cakes", and "pay" inside "repay", which withholds harmless timings ("It takes until the fifth week"; RISK-012).
  - **Starting state.** The time-word and ordinal-phrase lists start empty, and each entry joins only on komy's word (reading (67) (a)). Nothing says whether the trigger list:
    - also starts empty;
    - starts with the example words already approved;
    - must be approved before any time word takes effect.
    
    If it starts empty like its siblings, approving "week" alone lets "Vaccinate the chicks in the second week" and "Uza mayai mwezi wa tano upate pesa" through. This list fails open, unlike the others.
  - **Sentence breaks.** A sentence ends at a line break. A trigger phrase split across a line ("Order new" / "chicks in the fifth month") therefore leaves the ordinal in a sentence with no trigger.
- Why it matters:
  - The builder would choose the matching rule and the order of approvals. Each choice moves the line between RISK-007 or RISK-016 (leaks) and RISK-012 (refusals).
  - Q-204 left the entries to komy, not the mechanism.
  - A tester cannot decide the oracle for the Swahili laying-end fixture, or for any inflected trigger.
- Requested change:
  - State how a trigger or laying-end entry matches: whole word or part of a word, case, and how Swahili word forms are covered (for example a part-of-word rule for Swahili stems, or one entry per form).
  - Make the Swahili examples and fixtures consistent with that rule.
  - State the list's starting state, and that no time-word entry takes effect while the trigger list lacks approved health and money entries in that language, or put the order to komy.
  - Add bad and good texts for inflected forms and for a trigger split across a line break in NFR-006 and VER-003.

### F-099 - [medium] A money slot in the sentence does not count as a trigger, so an ordinal timing next to a filled price passes while the same timing next to the word "price" is withheld
- Where: artifacts/02-requirements.md FR-003 (Statement: a sentence "is about vaccination, medicine or money when it holds a word or phrase from a reviewed trigger list"; Acceptance-oracle); NFR-006 (Scenario); VER-003. MANIFEST.md Q-200 ("do vaccination, medicine and money timings given by an ordinal stay refused? ... Yes, keep blocked").
- Problem:
  - Claude refers to every figure by a named slot, which the planner fills with money values.
  - Take "Sell your eggs in the fifth month at [egg-price range slot]" or "In the fifth month you will need [restock-cost slot]". Neither sentence holds a listed word, so under (i) it is shown once "month" is approved.
  - The farmer then reads a money timing, for example "Sell your eggs in the fifth month at about KES 12 to 15 each", that the tables did not set.
  - Meanwhile "Sell the broilers in the fourth week for the best price" is withheld because it says "price".
  - The restock case matters most. The tables' restock line names its own month X (Q-163), and Claude's ordinal can contradict it next to the same money figure.
- Why it matters:
  - Q-200 keeps money timings withheld, and point 5 relies on that to say RISK-016 is unchanged.
  - The rule as written withholds the weaker form and shows the stronger one.
  - The check knows which slots are money slots, so this is not a "the check reads words, not meaning" limit.
- Requested change:
  - Say whether a sentence holding a money slot (or a named set of slots: money, restock, payback) counts as a money sentence for Q-200.
  - If komy's answers do not settle it, put it to him.
  - Add a fixture on each side in both languages.

### F-100 - [low] Money and laying-end timings phrased without a listed word pass, but the candidate still says they "stay withheld" and does not say which rule governs an unlisted laying-end phrasing
- Where: artifacts/02-requirements.md:
  - "Approval preconditions" point 5 ("RISK-007 and RISK-016 do not change, because health and money timings stay withheld (Q-200)");
  - RISK-003 (Treatment, "so RISK-007 and RISK-016 are unchanged");
  - FR-003 Statement ("the rule below on hens laying beyond the tables' laying period stays as it is", and the later "nor presents ... the hens as laying beyond the laying period the tables give").
- Problem:
  - With a word list, a health, money or laying-end timing is withheld only when its sentence holds a listed word. These pass under (i):
    - "In the fifth month the eggs will cover your feed bill";
    - "Your hens give eggs right up to the ninetieth week";
    - a Swahili form not on the list.
  - For the laying case, FR-003 still lists the laying-period rule among what the check "confirms". It also says the check does not compare timings with the tables. So the F-093 question (which rule wins) survives for any laying-end phrasing not on the list.
  - Point 5 and RISK-003 present RISK-007 and RISK-016 as unchanged with no mention of this leak.
- Why it matters:
  - komy accepts RISK-003 again and keeps his v022 acceptances of RISK-007 and RISK-016 on the strength of "stay withheld". He should know that this holds only as far as the list reaches.
  - A tester given "Your hens give eggs right up to the ninetieth week" still cannot tell whether it is shown or withheld.
- Requested change:
  - State in FR-003 that an ordinal timing whose sentence holds no listed trigger or laying-end word passes under (i), and that the laying-period rule applies to ordinal timings only through the laying-end words.
  - Say plainly in RISK-003 (or RISK-007 and RISK-016) and point 5 that the withholding reaches as far as the list does.
  - The lead decides whether that wording change means RISK-007 or RISK-016 need komy's acceptance again.

## Observations (not findings)
- **The "new flock" trigger also catches laying-start and arrival timings for the next flock** ("Your new flock starts laying in the fifth month", "The new chicks arrive in the first week"). This follows from PQ-204 (a) and is komy's choice. It is a source of refusals (RISK-012) worth naming in the approval brief.
- **Splitting sentences at full stops** breaks "e.g." and similar abbreviations into two sentences. That can separate a trigger from its ordinal. It can be closed at Gate 6 with a fixture, or folded into F-098.
- **VER-039 reruns only for changes "made before launch"**, while NFR-006 now reruns after any list entry before and after launch. As the earlier observation said, the requirements could say whether the VER-039 report is repeated after launch when lists grow.
- **VER-039's "the event the sentence names"** (sale, first eggs, arrival) is a judgement made by the tester. This suits a report for komy. It should not become a pass mark without a rule.
- **Still standing from earlier passes:**
  - DEC-033 against Q-184 (reading (67) (f), for the lead and the architect);
  - the stale MANIFEST.md Q-187 row (the lead decides on a fresh row);
  - Q-194;
  - the other observations listed in pass 029.
- **This verdict approves nothing.** komy decides on the exact hash, and the acceptance of RISK-003 and RISK-012 (and of any risk F-100 changes) is his.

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
| F-008 | 001 | fixed | Still fixed in substance: Q-204 and Q-205 are answered in MANIFEST.md. The candidate's text does not yet say so (F-097). |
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
| F-061 | 015 | fixed | Still fixed. Point 5 lists RISK-003 and RISK-012 for acceptance again. F-100 questions the "unchanged" claim for RISK-007 and RISK-016. |
| F-062 | 015 | fixed | Not affected. |
| F-063 | 015 | fixed | Not affected. |
| F-064 | 015 | fixed | Not affected. The two single-money-figure exceptions are unchanged. |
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
| F-077 | 018 | fixed | The laying-period rule holds for listed laying-end words (Q-205). Its reach for unlisted phrasings is raised as F-100. |
| F-078 | 018 | fixed | Not affected. |
| F-079 | 019 | fixed | Not affected. |
| F-080 | 020 | fixed | Not affected. |
| F-081 | 020 | fixed | Not affected. |
| F-082 | 022 | fixed | Not affected. |
| F-083 | 023 | fixed | Not affected. |
| F-084 | 023 | fixed | Not affected. |
| F-085 | 026 | fixed | Not affected. |
| F-086 | 026 | fixed | Superseded by Q-184's re-answer, as recorded in pass 029. |
| F-087 | 027 | fixed | Superseded by Q-185 and Q-201, as recorded in pass 029. |
| F-088 | 027 | fixed | Not affected. |
| F-089 | 027 | fixed | Not affected. |
| F-090 | 028 | withdrawn | Restated as F-096 in pass 029, which is now fixed. |
| F-091 | 028 | withdrawn | Restated as F-095 in pass 029, which is now fixed. |
| F-092 | 029 | fixed | FR-003 now defines a sentence and a reviewed trigger list in three groups, says sale, laying-start and buying timings with no trigger pass, and adds borderline texts on both sides in both languages (NFR-006, VER-003). The new list's own gaps are raised as F-098 and F-099. |
| F-093 | 029 | fixed | Ordinal laying-end timings are withheld by laying-end words with no comparison to the tables, and there are fixtures in both languages (FR-003, NFR-006, VER-003, RISK-003). The remaining gap for unlisted phrasings is F-100. |
| F-094 | 029 | fixed | VER-039 counts shown replies with an ordinal timing, names the time word and says whether it matches the tables. RISK-003 lists VER-039 and promises only that. |
| F-095 | 029 | fixed | VER-039 has a category for each FR-003 rule, ordinal sub-reasons (a) to (d), and names the unlisted word next to each ordinal refused under (a). |
| F-096 | 029 | fixed | PQ-187 is reworded to the 2026-12-18 rule. VER-039, RISK-012 and PQ-187 present the report as an early indication from one reply per fixture, language and step, chosen as money edge cases. The MANIFEST.md Q-187 row is left to the lead (observation). |
