# Review - requirements pass 010

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 010
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v010
Candidate-hash: sha256:a79961cb00601763db58f22f30b6b7a79aff39219304d2265d0234feb39a9ed0
Inputs: .discovery/I-002/baselines/requirements/v010/. I read the status note and the "stated once" sections of artifacts/02-requirements.md, the exception "A plan is wrong and the farmer complains", FR-008 to FR-018 in full, RISK-001 and RISK-002, VER-024 to VER-030, "Answered since review pass 008", "Answered since review pass 009" and "Notes for the lead". I also read artifacts/evidence/SRC-050.md in full, the OUTCOME-001 node of artifacts/00-brief.md, the "Wrong-plan report" glossary row of artifacts/01-stakeholders.md, the DEC-008 lines that name "Open my plan", and the candidate's own MANIFEST.md. I compared that file's per-file hashes with v009's. Only 00-brief.md, 01-stakeholders.md and 02-requirements.md changed, and DEC-008 and SRC-050 were added. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/discovery-flow.md (Gate 2 and "Independent review rules"); .discovery/_toolkit/templates/initiative/REVIEW.md; the project CLAUDE.md; and requirements-009.md in full. For F-001 to F-037 I relied on pass 009's closure table, which carries forward passes 001 to 008. I checked those items only where v010 changed the text. As the dispatch directed, I read .discovery/I-002/MANIFEST.md for question states, approvals, decisions and the Invalidations rows. I did not open drafts/. The dispatch held no drafts and no author reasoning. I treated "Latest-handoff" as a claim to check. I have no shell, so I did not recompute the aggregate hash. The hash above comes from the dispatch and MANIFEST.md.
Verdict: CHANGES_REQUESTED
Residual-risks: none

## Summary
The three pass-009 findings are fixed:

- **F-038.** komy answered Q-079 a. If the rule checker finds a rule or
  table wrong, the pause lasts until a corrected version is re-checked and
  approved under FR-017. komy records what the checker found with the
  resume. The planner refuses the resume while a rule recorded as wrong has
  no approved newer version. This is carried in FR-014 (statement, example,
  oracle (9)), VER-024 (rule-found-wrong case), RISK-002, the exception
  text, the glossary row and OUTCOME-001. The refusal mechanism is marked
  as an analyst reading.
- **F-039.** Only an opening that counts as a visit under "Last visit,
  stated once" starts a remake. komy's help opening and link previews never
  do. A visit while a remake is running starts no second request. Attempts
  are bounded: at most one per visit and at most 3 per plan in a Kenya day.
  The bound is marked as an analyst proposal. All of this is in FR-014
  oracle (8) and VER-024.
- **F-040.** The case of a remade final design that does not fit is marked
  as an analyst reading of Q-074 A with Q-078 c in FR-008 and FR-014.
  RISK-002 names Q-078 c. The glossary row is updated. The full list of
  Q-077, Q-078 and Q-079 readings is in the approval-brief bullet of "Notes
  for the lead".

Every new Q-079, SRC-050 and DEC-008 reference sits in a node within a
recorded impact set (FR-014, VER-024, RISK-002 and OUTCOME-001, the last
from the 16:38:51Z Gate 1 row) or in prose sections. I found no edit
outside the impact sets. Q-080 "carry on" records komy's framing answer,
which the ninth-pass observation asked for.

One new finding remains:

- **F-041 (medium).** Q-079 a creates a recorded state, "this rule was
  found wrong". The candidate protects only the few results held in flight.
  It says nothing about plans already shown to farmers that used the wrong
  rule. Those plans remain readable, unchanged and unmarked through the
  farmers' links after the resume. A preliminary plan built on the wrong
  rule may also be followed by a final design with different numbers and
  no explanation. This gap is not stated as a decision, as an analyst
  reading or in RISK-002.

The requested change can land in FR-014, VER-024 and RISK-002. All three
are in recorded impact sets. It needs one answer from komy as risk-owner,
or, if he prefers to leave things as they are, an explicit residual in
RISK-002 for him to accept at design approval. It does not need a new
reopen.

## Findings

### F-041 - [medium] Plans already shown on a rule later found wrong stay readable, unmarked, after the corrected rule is in use
- Where: `artifacts/02-requirements.md` FR-014 Statement ("During the pause
  existing private links keep working: a farmer can still open and read
  his existing preliminary plan or final design"; "If the rule checker
  finds a checked rule or table wrong, the pause lasts until a corrected
  version ... has been re-checked and approved"; the Q-078 c remake text,
  which covers held results only), Acceptance-oracle (3), (8) and (9);
  VER-024; RISK-002 Statement ("in every plan that uses it") and Treatment;
  the exception "A plan is wrong and the farmer complains"; `00-brief.md`
  OUTCOME-001 Guardrail. Evidence: SRC-047 (Q-076 a: "farmers can still
  open and read their existing plans", an answer about the pause), SRC-049
  (Q-078 c, held results), SRC-050 (Q-079 a).
- Problem: after Q-079 a, the planner holds a dated record that a named
  rule or table version was found wrong after a harm report. FR-014 also
  records with each result the rule versions it used. The candidate uses
  these two records only for results that were held in flight. For
  everything else it is silent:
  - A preliminary plan or final design that was **shown** before the harm
    report and used the wrong version stays readable through its link,
    during the pause and after the resume. It is not marked, remade or
    explained, until 30 days after the farmer's last visit. Every reading
    extends that clock.
  - A farmer with a shown preliminary plan on the wrong version who
    confirms after the resume gets a final design under the corrected
    version. Its sizes or bird numbers may differ from the preliminary plan
    he has, and nothing tells him why. This is the pass-008 "rule versions"
    observation, now in the case where the older version is known to have
    harmed people or birds.
  - Q-076 a decided that existing plans stay readable **during** the pause.
    No owner answer decides what those plans show **once a rule is
    recorded as wrong**. RISK-002 says a wrong rule harms birds "in every
    plan that uses it", but its treatment covers only new and held plans.
- Why it matters: this is the harm path of a safety-profile initiative,
  and farmers build from these plans. With no name or phone kept (BR-005),
  the plan page is the only way to reach these farmers. The candidate
  already has the data needed to reach them (versions used per result,
  versions recorded as wrong). Q-078 c and Q-079 a protect the handful of
  in-flight results. They leave out the much larger group of farmers who
  already hold the harmful numbers, so the protection komy chose is
  narrower than he may assume. The risk-owner would review RISK-002
  without seeing this group. The builder would either invent a behaviour
  or ship none.
- Requested change: put the case to komy as risk-owner. When a rule or
  table version is recorded as found wrong, what does a farmer see on
  opening a plan, preliminary or final, that used it? Examples are a fixed
  notice on the plan, remaking it at the next visit as under Q-078 c, or
  no change. Also say whether a final design made under the corrected
  version tells the farmer that his preliminary plan's numbers changed.
  Carry the answer in FR-014 (statement and oracle), VER-024 and RISK-002's
  treatment. If komy chooses no change, say so in FR-014 and name it as
  part of RISK-002's residual, so the risk-owner accepts it knowingly at
  design approval.

## Observations (not findings)
- **Remakes and FR-012's counts.** FR-012 counts "plans requested" and
  "plans withheld" per day for alerts (a) and (b). The candidate does not
  say whether remake attempts (up to 3 per plan per Kenya day) count in
  those shares. Counting them or not changes when komy is alerted after a
  resume. FR-012 is outside the current impact sets. A design note or one
  line in the approval brief would settle it.
- **DEC-008 as a dependency of FR-014.** FR-014 now names a decided Gate 3
  record ("the press of 'Open my plan'") as an example and as a
  dependency. The requirement itself rests on "Last visit, stated once",
  so the reference is illustrative. If DEC-008 is ever superseded, FR-014's
  wording would need a check.
- **Gate 1 reopen.** The 16:38:51Z row reopened from Gate 1 and sent the
  status back to discovery. SRC-050 notes that komy's "2 yes" has no
  Questions row and that his understanding of that consequence is not
  shown. Whether the Gate 1 framing receipt needs refreshing after a Gate 1
  reopen is a pex.sh or lead matter. Q-080 "carry on" may serve.
- **FR-018 cross-reference** (from pass 009): still not edited, as "Notes
  for the lead" explains. FR-014 defines remakes as outside FR-018, which
  is enough for a builder who reads both nodes.
- **MANIFEST housekeeping (script or lead), still open:**
  Current-requirements reads v006, and the Coverage line describes v006.
  The Specialist consultations table is empty. The id reuse in older
  receipts is still there.
- A PASS on a later pass will still not approve anything. komy, as
  product-owner, decides on the exact hash.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Not affected. FR-011 is unchanged from v009 (no new reference in it), with the notice, lawful basis, rights, privacy contact and komy's Q-066 sentence. |
| F-002 | 001 | fixed | Not affected. "Where planner data may sit" is unchanged. Held results removed at the resume and rule-version records stay in the planner's own records under the same limit. |
| F-003 | 001 | fixed | Not affected. FR-002 and FR-005 keep the Q-039 contents, deep litter only. |
| F-004 | 001 | fixed | Not affected. "Kinds of number in a plan" still lists every kind with its checker. FR-014 now uses those checkers for the rule-found-wrong case. |
| F-005 | 001 | fixed | Not affected. FR-012 alert (a) and NFR-006 are unchanged. |
| F-006 | 001 | fixed | Not affected. Q-015 and Q-042 remain carried. The pause and confirm messages are in the Q-070 two-language list. |
| F-007 | 001 | fixed | Not affected. BR-008, RISK-011 and VER-026 carry Q-043. |
| F-008 | 001 | fixed | Not affected. No blocking question is open. Q-079 and Q-080 are answered (MANIFEST.md Questions rows). F-041 asks for one more owner answer or a named residual. |
| F-009 | 001 | fixed | Not affected. The units, the ranges from the checked rules and FR-015 are unchanged. |
| F-010 | 001 | fixed | Still fixed and extended. Q-079 a now keeps the pause until a rule found wrong is corrected, re-checked and approved. The gap for plans already shown on that rule is raised as F-041. |
| F-011 | 001 | fixed | Not affected. FR-013 and VER-022 remain, and A-003 is validated. |
| F-012 | 001 | fixed | Not affected. The KES 25,000 cap, the hand-set rate and East Africa Time remain. Remake attempts stay under FR-008's exact-cap check (FR-014, FR-008 oracle (11)). |
| F-013 | 001 | fixed | Not affected. The 30-day and 31-day senses are still used consistently. |
| F-014 | 001 | fixed | Not affected. LP-P1 to LP-P5 name the specialists. Recording them in MANIFEST is still a lead action. |
| F-015 | 002 | fixed | Not affected. The Q-058 b limit applies to the platform only, under Q-061 as re-answered. |
| F-016 | 002 | fixed | Not affected. LP-P7 keeps the Q-067 record set in (b)(i), VER-019 and VER-028. |
| F-017 | 002 | fixed | Not affected. Q-059 a holds at launch. FR-017 now also gates the resume after a rule is found wrong (Q-079 a). |
| F-018 | 002 | fixed | Not affected. "Last visit, stated once" rests on Q-060 a, and FR-014 now uses the same definition to decide which openings start a remake (F-039). |
| F-019 | 002 | fixed | Not affected. FR-003, NFR-006 and VER-003 still cover numbers in words and mixed forms. Remakes pass the same check. |
| F-020 | 002 | fixed | Not affected. Equipment counts stay with the vet, and FR-017 (a) gives their later changes to the vet. |
| F-021 | 002 | fixed | Not affected. The BR-005 example still matches its oracle. |
| F-022 | 002 | fixed | Not affected. SRC-032 to SRC-034 are cited with their working-tree caveat. |
| F-023 | 003 | fixed | Not affected. Q-060 is answered, and approval precondition 5 is met. |
| F-024 | 003 | fixed | Not affected. The platform-only 31-day promise stands, with Q-065 a, Q-066 and Q-064 a carried. |
| F-025 | 005 | fixed | Not affected. Production uses exactly one of standard 30-day keeping (Q-067 record set) or zero retention granted in writing. |
| F-026 | 005 | fixed | Not affected. FR-012 (c) still alerts on every refusal that is not a listed short failure. |
| F-027 | 005 | fixed | Not affected. Item (6), LP-P7 (b)(iii) and VER-019 remain. |
| F-028 | 005 | fixed | Not affected. Item (2) still states the basis accurately and records Q-064 a. |
| F-029 | 005 | fixed | Not affected. Item (7) says DEC-001 is superseded by DEC-011, matching MANIFEST. |
| F-030 | 007 | fixed | Not affected. Q-024 as settled by Q-074 A remains. The remade-final-design-does-not-fit trade-off is now marked for komy (F-040). |
| F-031 | 007 | fixed | Not affected. Q-030 and Q-075 are carried by BR-002, FR-017, VER-029, RISK-002 and RISK-008, and Q-028, Q-069, Q-073 and Q-070 by FR-018, VER-030 and RISK-006. |
| F-032 | 007 | fixed | Still fixed. The status note and "Open questions" match MANIFEST, including Q-079 a and Q-080 "carry on". |
| F-033 | 007 | fixed | Not affected. FR-012 (c), its oracle, VER-021 and RISK-012 keep the rule for unlisted refusals, marked as an analyst proposal. |
| F-034 | 008 | fixed | Not affected. A preliminary start with no shown plan releases its unused hold and its whole set-aside amount. FR-008 and FR-014 keep a held plan and a failed remake outside this case, which is consistent. |
| F-035 | 008 | fixed | Not affected. Rate-change re-valuation and the cap-wins rule remain consistent in FR-008 oracles (1), (3) and (9), NFR-005 and VER-008. They also apply to held results (FR-014). |
| F-036 | 008 | fixed | Not affected. FR-018 and RISK-006 keep the shared-address and failed-start rules. FR-014 keeps remakes outside FR-018. |
| F-037 | 008 | fixed | Not affected. FR-011's statement and oracle keep their v006 wording, and its Open-questions edit sits in the 15:52:32Z impact set. |
| F-038 | 009 | fixed | Q-079 a (SRC-050): if a rule or table is found wrong, the pause holds until a corrected version carries FR-017's dated re-check and komy's approval. The planner refuses an earlier resume (analyst reading of how this is enforced, listed for the approval brief). Held results built on the wrong version are then always remade. Carried in FR-014 (statement, example, oracle (9)), VER-024, RISK-002, the exception text, the glossary row and OUTCOME-001. |
| F-039 | 009 | fixed | Only a visit under "Last visit, stated once" starts a remake. komy's help opening and link previews never do. A visit during a running remake starts no second request. The next attempt comes at the next visit, with at most one per visit and 3 per plan per Kenya day (analyst proposal). Carried in FR-014 statement and oracle (8) and VER-024, and listed for the approval brief. |
| F-040 | 009 | fixed | The remade-final-design-does-not-fit case is marked as an analyst reading of Q-074 A with Q-078 c in FR-008 (statement, open questions) and FR-014. RISK-002 names Q-078 c. The glossary row cites Q-078 c and Q-079 a. The approval-brief bullet in "Notes for the lead" lists every Q-077, Q-078 and Q-079 reading, including the remake's cost. |
