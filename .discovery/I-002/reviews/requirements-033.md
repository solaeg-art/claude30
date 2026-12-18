# Review - requirements pass 033

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 033
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v034
Candidate-hash: sha256:1bef2ba449c6110d68dfa29e8fb4eb8903e7cdb1380504586670bd03f3faec0f
Inputs: .discovery/I-002/baselines/requirements/v034/, compared with v033, which pass 032 reviewed.

How I found what changed:
- I compared the per-file SHA-256 tables of the v034 and v033 MANIFEST.md files. Only artifacts/02-requirements.md differs. The brief, the stakeholder map, the decisions and all evidence files are byte for byte as in v033.
- Inside 02-requirements.md I used the twenty-second-pass note and its change-table row as the list of changed places, and read each of them in v034.

What I read in v034:
- the twenty-first- and twenty-second-pass notes and the change-table rows;
- FR-003 (Statement, Source, Acceptance-oracle, Open-questions), NFR-006 (Scenario, Measure), VER-003;
- RISK-003 and RISK-012;
- "Approval preconditions" points 4 to 6;
- "Notes for the lead", readings (67) (f) and (g), (68) and (69).

Other inputs:
- .discovery/_toolkit/roles/independent-challenger.md and .claude/agents/pex-independent-challenger.md;
- the project CLAUDE.md and .discovery/_toolkit/SYSTEM.md;
- requirements-032.md in full, which carries the closure of every earlier finding.

The dispatch gave no drafts and no author reasoning. I did not open drafts/, design files, task files or evidence reports outside the bundle. The instance MANIFEST.md was too large to read whole, and I did not need it for this pass. I have no shell, so I did not recompute the aggregate hash. The hash above is the one the dispatch gave.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
The twenty-second pass fixes both findings from pass 032:
- **F-104:**
  - The tense forms of "lipa" are listed one by one, together with "fedha" and "-taga mpaka".
  - Point 6 (a) and FR-003 (2) now say, with a Swahili example, that each word form needs its own entry in both languages.
  - Swahili test texts were added on both sides: one that must be withheld and one that the list's stated reach lets through.
- **F-105:**
  - FR-003 (1), point 6 (c) and RISK-012 now name the refusal cost of approving a short form, with an example.
  - "no." is no longer offered.
  - VER-003 has a test text for the case.

The observations from pass 032 are also handled:
- the typo is fixed;
- the note on NFR-006 is corrected;
- reading (68) now puts the four-group gate to komy.

Two gaps remain. Both come from the analyst's new sweep and the way it is described to komy:
- **F-106 (medium):** The twenty-second-pass note and reading (69) present the first entries as swept for everyday words and forms in both languages. Yet the money group has no word for loss ("loss", "hasara") or investment ("investment", "uwekezaji"), and no common Swahili word for income ("kipato"). It also lacks the passive and applied forms of "lipa" ("utalipwa", you will be paid; "utalipia", you will pay for). Narrow word parts could catch those forms at little cost.
- **F-107 (low):** Point 5 still tells komy that only an unlisted *English* form passes. This is the framing F-104 corrected in point 6 (a).

## Findings

### F-106 - [medium] The money group is presented as swept, but it has no words for loss, investment or "kipato", and no passive or applied forms of "lipa"
- Where (artifacts/02-requirements.md):
  - FR-003 Statement, "The proposed first entries": English money and Swahili money;
  - the twenty-second-pass note ("Analyst sweep of the proposed first entries in both languages for other everyday forms and words");
  - "Notes for the lead", reading (69) ("swept in the twenty-second pass for everyday forms in both languages");
  - "Approval preconditions" point 6 (a).
- Problem:
  - **No loss words.** Neither language offers a loss word: "loss", "losses", "hasara". The planner's own fixed lines are about losing money ("You could lose money ..."), and RISK-016 is about money estimates the farmer acts on. Yet "You may make a loss until the fifth month" and "Utapata hasara hadi mwezi wa tano" pass under (i) once "month" and "mwezi" are approved. They hold no listed word and no money slot.
  - **No investment or income words.** "investment" and "uwekezaji" are missing, so "Your investment comes back in the second year" passes. The bad fixture uses "setup money", which "money" catches, but the business-plan wording does not get caught. "kipato" (income), the everyday partner of the listed "mapato", is also missing.
  - **Missing "lipa" forms.** The applied form "lipia" is listed only as "lipia", "kulipia". Its tense forms ("utalipia", "watalipia") are not listed, and neither is the passive "-lipwa" ("kulipwa", "utalipwa", "watalipwa"). "Utalipwa mwezi wa tano" (you will be paid in the fifth month) is a plain income timing, and its English twin is caught by "paid". These are the same kind of case F-104 raised for the tense forms. They are not the synonym case komy accepted in Q-208.
  - **A cheap fix exists for the "lipa" forms.** Unlike "-lip" and "-lipa", narrow word parts "-lipia" and "-lipwa" would not catch the harmless words named in point 6 (d) ("alipofika", "alipata", "walipata").
  - **The descriptions overstate the coverage.**
    - The note and reading (69) describe the list as swept "for everyday forms in both languages".
    - Point 6 (a) says that "the everyday tense forms of 'lipa' are offered one by one". That is true of the person-and-tense table, but it leaves out the passive, applied, conditional ("ukilipa") and object ("utawalipa") forms.
- Why it matters:
  - komy cannot judge Swahili word forms or check the list's coverage on a tablet. He approves entries one by one and relies on what the brief says the list covers.
  - A description of a swept list tells him that the money group, which carries the most weight here (Q-200, Q-206, RISK-016), is complete apart from rare wordings. Yet loss and income timings, the money statements farmers act on most, still pass.
  - Q-208 accepted that unlisted words pass. But that acceptance is only as informed as the description of what the list covers.
- Requested change:
  - Offer loss, investment and income entries in both languages, each with its refusal cost named. Examples: "loss", "losses", "hasara", "investment", "invest", "uwekezaji", "kipato".
  - Offer the passive and applied forms of "lipa", for example as the narrow word parts "-lipwa" and "-lipia", with their refusal cost checked and named in point 6 (d).
  - Make the sweep claim in the note, in reading (69) and in point 6 (a) say plainly which kinds of form are still not covered, for example conditional and object forms of "lipa". Then komy's Q-208 acceptance covers a reach he has been shown.
  - Add one Swahili and one English bad test text for a loss timing to the FR-003 oracle, NFR-006 and VER-003.

### F-107 - [low] Point 5 still says that only an unlisted English form passes
- Where: artifacts/02-requirements.md, "Approval preconditions" point 5: "one worded without a listed word, or in an English form not listed, passes".
- Problem:
  - The twenty-second pass corrected the English-only framing in FR-003 (2) and point 6 (a), but point 5 was not changed. It is the passage that tells komy what RISK-007 and RISK-016 now rest on, and it still names only English forms as a leak.
  - "What still passes" in FR-003 has the broader wording ("a word or form not on the list, in either language"), so the two passages disagree.
- Why it matters: komy decides on point 5 whether RISK-007 and RISK-016 should be reworded and accepted again. Point 5 understates the Swahili leak in the part of the brief that deals with risk acceptance.
- Requested change: Make point 5 say "in a form not listed, in either language", or give the same examples as "What still passes".

## Observations (not findings)
- **NFR-006 Measure, inflected trigger.** The Measure still asks for "in Swahili, a word-part entry" as the inflected-trigger minimum. Swahili now also has whole-word tense entries ("Utalipa ..."), and the Scenario already has a test text for one. The minimum can still be met, but the Measure could name either kind.
- **"-taga mpaka" and "mpaka".** These are fine as offered. "mpaka" also means "border", but the word part only matches after "-taga".
- **Still standing from earlier passes:**
  - VER-039 reruns only for changes "made before launch", while NFR-006 reruns after any list entry;
  - VER-039's "the event the sentence names" is left to the tester's judgement;
  - DEC-033 against Q-184 (reading (67) (f));
  - the stale MANIFEST.md Q-187 row (not re-read in this pass);
  - Q-194 (reading (67) (g)).
- **RISK-012 changed wording in this pass** (the short-form example). komy accepts it for the frozen wording, as do RISK-003 and RISK-012 under point 5. Rewording RISK-007 and RISK-016 is still left to the lead and komy (see F-107).
- **This verdict approves nothing.** komy decides on the exact hash. Accepting RISK-003 and RISK-012, and RISK-007 or RISK-016 if the lead puts them to him again, is his decision.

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
| F-008 | 001 | fixed | Not affected; no new question, and no blocking question is open. |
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
| F-061 | 015 | fixed | Still fixed. Point 5 lists RISK-003 and RISK-012 for acceptance again, and RISK-012's wording changed again in this pass. |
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
| F-085 | 026 | fixed | Not affected. |
| F-086 | 026 | fixed | Superseded by Q-184's re-answer, as recorded in pass 029. |
| F-087 | 027 | fixed | Superseded by Q-185 and Q-201, as recorded in pass 029. |
| F-088 | 027 | fixed | Not affected. |
| F-089 | 027 | fixed | Not affected. |
| F-090 | 028 | withdrawn | Restated as F-096 in pass 029, which is fixed. |
| F-091 | 028 | withdrawn | Restated as F-095 in pass 029, which is fixed. |
| F-092 | 029 | fixed | Not affected beyond F-106. |
| F-093 | 029 | fixed | Not affected. |
| F-094 | 029 | fixed | Not affected. |
| F-095 | 029 | fixed | Not affected. |
| F-096 | 029 | fixed | Not affected. |
| F-097 | 030 | fixed | Not affected; no blocking question is open. |
| F-098 | 030 | fixed | Not affected beyond F-106. |
| F-099 | 030 | fixed | Not affected. |
| F-100 | 030 | fixed | Not affected; point 5's English-only wording is raised as F-107. |
| F-101 | 031 | fixed | Not affected; the Swahili side is now covered by F-104's fix. |
| F-102 | 031 | fixed | Not affected. |
| F-103 | 031 | fixed | Not affected. |
| F-104 | 032 | fixed | The person-and-tense forms of "lipa" (future, present, perfect, past) are listed as whole words, with "fedha" and "-taga mpaka". FR-003 (2) and point 6 (a) and (b) say, with a Swahili example, that each form needs its own entry in both languages. "Utalipa vifaranga mwezi wa pili" is a bad test text in the oracle, NFR-006 and VER-003, and "Ukishalipa ..." is a stated-reach text in the oracle and VER-003 (NFR-006 leaves known leaks out, as the corrected note explains). The passive and applied forms, and the remaining English-only wording in point 5, are raised as F-106 and F-107. |
| F-105 | 032 | fixed | FR-003 (1) and point 6 (c) name the refusal cost of approving a short form, with the "etc." example. They say that "etc." and "n.k." close real sentences most often, and "no." is no longer offered. VER-003 holds the joined-sentences test text, and RISK-012's treatment records the cost. |
