# Review - requirements pass 034

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 034
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v035
Candidate-hash: sha256:9b298bf9706d7e735ad5d31a3a38c9ebef3176169df96aaea1d02bff123f86b1
Inputs: .discovery/I-002/baselines/requirements/v035/, compared with v034, which pass 033 reviewed.

How I found what changed:
- I compared the per-file SHA-256 tables in the v035 and v034 MANIFEST.md files. Only artifacts/02-requirements.md differs. The brief, the stakeholder map, the decisions and all evidence files are byte for byte the same as in v034.
- Inside 02-requirements.md I used the twenty-third-pass note and its change-table row as the list of changed places. I read each of those places in v035.

What I read in v035:
- the twenty-second- and twenty-third-pass notes and the change-table row;
- FR-003 (Statement, Source, Acceptance-oracle), including "The proposed first entries", "These starter lists are never complete", "Known refusal costs" and "What still passes";
- NFR-006 (Scenario and Measure, the lines about loss, "-lipwa" and inflected triggers);
- VER-003 (the lines about loss, "-lipwa" and "fedha");
- RISK-003 Statement;
- "Approval preconditions" points 5 and 6;
- "Notes for the lead", readings (68) and (69).

Other inputs:
- .discovery/_toolkit/roles/independent-challenger.md and .claude/agents/pex-independent-challenger.md;
- the project CLAUDE.md;
- requirements-033.md in full, which carries the closure of every earlier finding;
- the Q-208 and Q-209 rows of the instance MANIFEST.md, which I read through a search. The file is too large to read whole.

Q-209 is answered by komy as product-owner: "Fix once, then stop (Recommended)" (user-turn:2026-12-18). It asks reviews to fix the words named in pass 033 once, to state plainly that the starter list is never complete, and from then on to judge the rule and its stated limits rather than each missing word. I followed that in this pass. A word or form missing from the starter lists is not a finding unless the rule or its description is wrong. Q-209 does not change what I may do: I approve nothing and accept no risk.

The dispatch gave no drafts and no author reasoning. I did not open drafts/, design files, task files or evidence reports outside the bundle. I have no shell, so I did not recompute the aggregate hash. The hash above is the one the dispatch gave, and it matches the instance MANIFEST.md handoff line.
Verdict: PASS
Residual-risks: none

## Summary
The twenty-third pass fixes both findings from pass 033.

**F-106 is fixed:**
- **New entries in both languages:**
  - English: "loss", "losses", "investment(s)", and "invest" with its forms;
  - Swahili: "hasara", "kipato", "uwekezaji", "kuwekeza".
- **"lipa" forms:** the applied and passive forms of "lipa" are covered by the narrow word parts "-lipia" and "-lipwa". The list shows examples of each.
- **Refusal costs:** these are named. "loss" also catches "weight loss" and "feather loss". "invest" also catches "invest time". "-lipia" and "-lipwa" are not known to catch any harmless word, but they have not been checked against a Swahili word list.
- **Forms still not covered are named** in FR-003 and point 6 (a): the conditional, object, relative, negative, "-sha-" and habitual forms of "lipa".
- **The "swept" claim is withdrawn.** FR-003, point 6 (a), RISK-003 and reading (69) now say plainly that the starter lists are never complete. They say that missing words and forms pass, that this is the leak komy accepted in Q-208, and that VER-039 flags such timings so that komy can grow the list.
- **New bad test texts** are in the FR-003 oracle, NFR-006 and VER-003:
  - a loss timing in each language ("You may make a loss until the fifth month", "Utapata hasara hadi mwezi wa tano");
  - a "-lipwa" text ("Utalipwa mwezi wa tano").

**F-107 is fixed.** Point 5 now says that a form not listed passes "in either language". It gives one example in each language, matching "What still passes".

**The NFR-006 observation is handled.** The Measure now accepts either kind of Swahili entry, a word part or a whole-word tense entry.

**The rule is coherent.** I judged the rule as Q-209 asks, and its statement and stated limits agree in every place I read: FR-003, the oracle, NFR-006, VER-003, RISK-003, points 5 and 6, and reading (69).
- No passage still claims the lists are complete.
- The two new word parts follow the same narrow-part reasoning as "-chanj".
- RISK-003's wording changed again. Point 5 already says that komy must accept it again for the frozen wording.

No new finding blocks komy's decision.

## Findings
None in this pass.

## Observations (not findings)
- **The loss entries are noun-only in English.** "lose", "losing" and "lost" are not listed. So "You could lose money until the fifth month" passes, while "You may make a loss until the fifth month" is withheld. The planner's own fixed loss line uses the verb ("You could lose money"), so Claude may echo it. Under Q-209 this is the accepted kind of leak, not a finding. It is a likely first candidate for komy when VER-039 results come in, and the lead may offer it with the first entries if komy wants to.
- **Two NFR-006 test texts are filed under the wrong kind.** In the NFR-006 Scenario, "Utapata hasara hadi mwezi wa tano" and "Utalipwa mwezi wa tano (-lipwa)" are listed with the "inflected Swahili triggers caught ... by their own whole-word entries". But "hasara" is not an inflected form, and "Utalipwa" is caught by a word part. FR-003 and VER-003 file both texts correctly. The texts themselves are right. Only the grouping label is loose, and it does not change what the test set must hold.
- **Still standing from earlier passes:**
  - VER-039 reruns only for changes "made before launch", while NFR-006 reruns after any list entry;
  - VER-039's "the event the sentence names" is left to the tester's judgement;
  - DEC-033 against Q-184 (reading (67) (f));
  - the MANIFEST.md Q-187 row (not re-read in this pass);
  - Q-194 (reading (67) (g)).
  - Reading (68), the four-group gate holding at all times, is still for komy to confirm.
- **Risk acceptance stays komy's decision.** RISK-003 changed wording in this pass, and RISK-012 changed in the previous pass. komy needs to accept both again, as risk-owner, for the frozen wording. Whether RISK-007 and RISK-016 should be reworded and accepted again is still for the lead and komy (point 5).
- **This verdict approves nothing.** PASS means only that no finding blocks the human decision. komy decides on the exact hash above.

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
| F-008 | 001 | fixed | Not affected. Q-209 is non-blocking and answered, and no blocking question is open. |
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
| F-061 | 015 | fixed | Still fixed. RISK-003's wording changed again in this pass. Point 5 says that komy accepts RISK-003 and RISK-012 again for the frozen wording. |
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
| F-092 | 029 | fixed | Not affected. The trigger rule is unchanged, and only entries were added. |
| F-093 | 029 | fixed | Not affected. |
| F-094 | 029 | fixed | Not affected. |
| F-095 | 029 | fixed | Not affected. |
| F-096 | 029 | fixed | Not affected. |
| F-097 | 030 | fixed | Not affected. No blocking question is open. |
| F-098 | 030 | fixed | Not affected. |
| F-099 | 030 | fixed | Not affected. |
| F-100 | 030 | fixed | Still fixed. Point 5 now names the reach in both languages (see F-107). |
| F-101 | 031 | fixed | Not affected. |
| F-102 | 031 | fixed | Not affected. |
| F-103 | 031 | fixed | Not affected. |
| F-104 | 032 | fixed | Not affected. The tense forms stay listed, and the uncovered forms are now named (F-106). |
| F-105 | 032 | fixed | Not affected. |
| F-106 | 033 | fixed | **Entries:** loss, investment and income entries are offered in both languages ("loss", "losses", "investment(s)", "invest" forms; "hasara", "kipato", "uwekezaji", "kuwekeza"). "-lipia" and "-lipwa" are offered as narrow word parts. Each refusal cost is named, including that the two word parts are unchecked against a Swahili word list. **Uncovered forms:** the "lipa" forms still not covered are named in FR-003 and point 6 (a). **Sweep claim:** it is withdrawn, and the never-complete statement appears in FR-003, point 6 (a), RISK-003 and reading (69). **Test texts:** loss timings in both languages and a "-lipwa" text are in the FR-003 oracle, NFR-006 and VER-003. Under Q-209, remaining missing words (for example "lose") are the accepted leak, not this finding. |
| F-107 | 033 | fixed | Point 5 now says "in a form not listed, in either language". It gives an English and a Swahili example, matching "What still passes". |
