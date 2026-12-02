# Review - requirements pass 006

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 006
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v006
Candidate-hash: sha256:6661835ac6f99c5a4c8344f7e1c8b6668041827d299ab9ae1b96447275654d0d
Inputs: .discovery/I-002/baselines/requirements/v006/ (MANIFEST.md; artifacts/02-requirements.md read in full; artifacts/00-brief.md conflict 15, affected users, non-goals, profile recommendation, Gate 1 questions and assumptions; artifacts/01-stakeholders.md searched for stale "shortest" wording; artifacts/decisions/DEC-001.md read in full; artifacts/evidence/SRC-037, SRC-038 and SRC-040 read in full); .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/discovery-flow.md (human interaction protocol, Gate 2 and Gate 3 steps); .discovery/_toolkit/templates/initiative/REVIEW.md; project CLAUDE.md; .discovery/I-002/MANIFEST.md (read only for question states and answers, approvals, decisions, baselines and the Invalidations row, as the dispatch names it); prior reviews .discovery/I-002/reviews/requirements-001.md to requirements-005.md (passes 004 and 005 read in full; their closure tables carry the F-001 to F-024 history). The drafts/ directory was not opened or used. The dispatch contained no drafts or author reasoning; the MANIFEST "Latest-handoff" line ("F-025..F-029 addressed") was treated as a claim to check, not as evidence. This reviewer has no shell and did not recompute the aggregate hash; it is taken from the dispatch, MANIFEST.md and the bundle manifest.
Verdict: PASS
Residual-risks: none

## Summary
The rework closes all five pass-005 findings, and the fixes rest on owner
answers, not on wording alone.

- **F-025.** komy answered Q-065 a (SRC-040). The candidate now says what
  "shortest keeping setting" means. Production uses exactly one of two
  arrangements: (1a) Anthropic's standard 30-day keeping, or (1b) zero
  retention that Anthropic has granted to komy in writing. Launch does not
  wait for (1b). LP-P7 (b) records which one applies, any application,
  and Anthropic's reply. VER-019 and VER-028 pass only for one of those
  two. The notice must not say "shortest".
- **F-026.** FR-012 adds alert (b), a 1-in-4 daily share of plans not
  made because Anthropic refused or did not answer, and alert (c), an
  immediate alert on a spend-limit, tier-cap, key or account refusal.
  Both are marked as analyst proposals for komy to settle at approval.
  The 3-hour offset between Anthropic's month and East Africa Time is
  stated in target process step 10 and in the BR-006 and FR-008
  dependencies.
- **F-027.** Q-066 "safeguards no": Enterprise Frontier Safeguards is
  never used. A new row in "Where planner data may sit" says that no
  komy-owned store holds planner data for Anthropic, and LP-P7 (b)(iii)
  and VER-019 check this.
- **F-028.** komy confirmed the exact notice sentence (Q-066, SRC-040).
  The candidate now states the earlier basis accurately: komy chose only
  the label "option A".
- **F-029.** Item (7) of "Anthropic's copy, stated once" says plainly
  that the frozen DEC-001 is out of date. It must be replaced before
  Gate 3 puts it to komy.

The stale "Open: Q-014 to Q-018" in the brief, noted in passes 004 and
005, is also fixed.

On a fresh read of the whole requirements file, I found no new
contradiction, no rule left for Gate 3 that a human must first decide, no
missing owner and no non-goal that conflicts with a requirement. MANIFEST
records every blocking question as answered. The open questions (Q-014,
Q-018, Q-024 to Q-028, Q-030, Q-062 to Q-064) are non-blocking, and each
has a default or a fail-closed guard. Q-064 is guarded this way:
production moves to zero retention only once Q-064's sentence is
approved and checked. No finding blocks komy's decision.

A PASS does not approve anything. komy, as product-owner, decides whether
to approve this exact hash. The observations below are for the lead's
approval brief and for Gate 3. They are not findings.

## Findings
None new in this pass.

## Observations (not findings)
- **How standard keeping (1a) is shown may need a different record.**
  LP-P7 (b)(i), VER-019 and VER-028 identify (1a) by the production
  workspace's Console setting "Standard data retention (30-day
  retention)". SRC-037 item 4 says that an admin switches this setting
  per workspace in a **ZDR organization**. The support article it quotes
  says the switch "is only available to organizations on the Claude API
  that use zero data retention". So an ordinary account, which is the
  default launch path under Q-065 a, may not show the setting at all.
  The check fails closed, so the planner would stay shut, but VER-028
  could then fail for a reason that has nothing to do with the business
  rule. The lead or Gate 3 should settle what record shows (1a) for an
  ordinary organization, for example the accepted terms version and the
  absence of any ZDR grant. This is a question about evidence. komy's
  rule is already clear.
- **FR-012 alert (c): two refusal forms have no evidence behind them.**
  SRC-038 documents only two refusal forms: the spend-limit refusal
  (HTTP 400, message starting "You have reached your specified ... API
  usage limits") and the tier-cap refusal (HTTP 429,
  `enforced_spend_limit_reached`). The oracle also names
  "key-not-accepted" and "account-suspended" forms, and says the alert
  fires "on no other answer". The design should name those two forms
  from Anthropic's error documentation, so the tester does not have to
  guess what the stand-in returns.
- **"What it receives" in the confirmed notice sentence.** Anthropic
  keeps "inputs and outputs" (SRC-037, lines quoting the support article
  and "Retention regardless of arrangement"). The reply, the plan text,
  is generated by Anthropic, not received. The lawyer (LP-P4) and komy's
  truth check (LP-P7 b v) should consider whether the sentence covers
  replies. FR-011 fixes the sentence word for word. If either check
  wants it changed, komy has to confirm the new wording, and LP-P7 stays
  unmet until he does. The approval brief could say this in one line.
- **Carried over: "not retained by default".** SRC-037 still does not
  reconcile the API documentation's "not retained by default" with the
  30-day "Standard data retention". If ordinary traffic is in fact not
  kept, the notice overstates Anthropic's keeping. That is the safe
  direction, but it is still a truth question. LP-P7 (b)(v), the
  comparison with Anthropic's live pages on the date of the check, is
  the right safeguard.
- **Points for the approval brief** (the candidate's "Notes for the lead"
  already lists them):
  - FR-012 triggers (b) and (c) are analyst proposals;
  - moving to zero retention requires the sentence Q-064 settles,
    translated and checked by the lawyer;
  - komy owns LP-P7 (b) and the lawyer owns LP-P7 (c);
  - "signed" is read as "accepted in writing";
  - RISK-015 is new, and it goes to the risk-owner, like RISK-001 to
    RISK-014.
- **Q-064 due date.** komy may now apply for zero retention at any time.
  The candidate's proposal is to make Q-064 due "before DEC-001 or
  before production moves to zero retention, whichever comes first".
  That is sensible. Changing the due date is a lead action.
- **Sixth review pass.** discovery-flow asks the lead to stop at a third
  pass and ask whether the problem is the framing. Passes 005 and 006
  were caused by new evidence (SRC-037, SRC-038), not by unclear
  wording, and this pass finds nothing new. MANIFEST still does not show
  that the framing question was asked.
- **MANIFEST housekeeping (script or lead).** "Current-requirements"
  still reads v004, which is invalidated. The Coverage line still
  describes v004. DEC-001 is still "proposed" with "Superseded-by: none",
  so it must be superseded before Gate 3 presents it (F-029).
- **Lead actions still open from earlier passes:**
  - the "Specialist consultations" table is empty for LP-P1 to LP-P5;
  - the Profile, Framing and Policy receipts quote what look like I-001
    numbers;
  - the receipts on Q-033, Q-034, Q-039, Q-040, Q-045, Q-046 and Q-050
    quote turns that include another initiative's approvals;
  - LP-P6 needs a record quoting LP-2, LP-3 and LP-7 to LP-10 before
    VER-028 can pass.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Still fixed in v006. BR-007 and FR-011 keep the notice before submit, the lawful basis, the platform's privacy contact (Q-037) and the lawyer-checked exception for Claude outside Kenya (Q-036). The notice now also carries komy's confirmed sentence about Anthropic (Q-066), and the lawyer checks it (LP-P4, LP-P7). |
| F-002 | 001 | fixed | Still fixed. "Where planner data may sit" names every place with its limit. It now also has a row for komy-owned stores held for Anthropic (none, Q-066), which closes the gap F-027 raised. |
| F-003 | 001 | fixed | Not affected by the rework. FR-002 and FR-005 still state the Q-039 contents: deep litter only, no cages. |
| F-004 | 001 | fixed | Not affected. "Kinds of number in a plan" still lists every kind with its checker. |
| F-005 | 001 | fixed | Not affected. NFR-006 still sets the measured test set (Q-041), and FR-012 alert (a) keeps the 1-in-4 withheld-plan alert. |
| F-006 | 001 | fixed | Not affected. Q-015 and Q-042 are reflected in BR-001, LP-P3, LP-P4 and VER-017. |
| F-007 | 001 | fixed | Not affected. BR-008, RISK-011 and VER-026 carry Q-043. |
| F-008 | 001 | fixed | The read-back is recorded as Q-051 to Q-054. Approval preconditions 1 to 7 are marked met. Precondition 7 records Q-065 and Q-066 (SRC-040), and MANIFEST matches. |
| F-009 | 001 | fixed | Not affected. The units (Q-045), the ranges from the checked rules and FR-015 (Q-046) are unchanged. |
| F-010 | 001 | fixed | Not affected. The harm and quality guardrails (FR-012, FR-014) remain. A-001 and A-002 are recorded. |
| F-011 | 001 | fixed | Not affected. FR-013 and VER-022 remain. A-003 is validated. |
| F-012 | 001 | fixed | BR-006, FR-008 and NFR-005 keep the KES 25,000 cap, the "cannot pass the cap" rule, the exchange rate set by hand and East Africa Time. Anthropic's spend limit is still only a possible second stop, and its refusals now alert komy (FR-012 c). |
| F-013 | 001 | fixed | The two senses of 30 and 31 days are still stated once and used consistently. The 31-day sense covers the platform only. |
| F-014 | 001 | fixed | LP-P1 to LP-P5 still name the specialists, and CON-002's coverage is stated correctly. Recording them in MANIFEST is still a lead action (see observations). |
| F-015 | 002 | fixed | The Q-058 b limit is unchanged for the platform, limited to the platform by Q-061 as re-answered (SRC-039). BR-005, FR-006, FR-011 and the status note agree. |
| F-016 | 002 | fixed | BR-009, LP-P6, LP-P7 and VER-028 remain. LP-P7 now has a checkable part (b) (F-025): which arrangement production uses, the application record, no EFS, and the notice sentence matching the arrangement. |
| F-017 | 002 | fixed | Not affected. Q-059 a still applies: every expert check before launch, "approximate" labels on test copies only. |
| F-018 | 002 | fixed | Not affected. "Last visit, stated once" rests on Q-060 a (SRC-035) and is carried by FR-004, BR-005, FR-006, NFR-003 and VER-004. |
| F-019 | 002 | fixed | Not affected. FR-003, NFR-006 and VER-003 still cover numbers in words and in mixed forms, in both languages. |
| F-020 | 002 | fixed | Equipment counts remain a listed kind, with the vet as checker. The candidate now cites komy's confirmation at the v004 approval. |
| F-021 | 002 | fixed | The BR-005 example still matches its oracle and NFR-003, and says "no copy of it exists anywhere in the platform". |
| F-022 | 002 | fixed | Not affected. SRC-032 to SRC-034 are cited as evidence records, with their working-tree caveat. |
| F-023 | 003 | fixed | Not affected. Q-060 is treated as answered (SRC-035), and approval precondition 5 is met. |
| F-024 | 003 | fixed | The "does not include Anthropic's copy" branch from pass 005 stands. v006 adds what that branch needed: komy's confirmed sentence about Anthropic (Q-066), and the meaning of the keeping arrangement (Q-065 a). BR-005, FR-006, FR-011, RISK-010, RISK-015, VER-019, VER-020 and VER-028 are aligned. |
| F-025 | 005 | fixed | komy was re-asked because the evidence had changed (Q-065, citing Q-038), and answered a (SRC-040). The meaning is now stated in "Anthropic's copy, stated once" item (1): exactly one of standard 30-day keeping or zero retention granted in writing, launch not waiting for zero retention, and a refusal leaving production on standard keeping. MANIFEST updates Q-038. LP-P7 (b)(i) and (ii) record the arrangement, any application and Anthropic's reply. VER-019 and VER-028 pass only for one of the two arrangements. FR-011 and VER-020 forbid "shortest" in the notice and tie the sentence to the recorded arrangement. How standard keeping is shown for an ordinary account is an observation, not a reopening. |
| F-026 | 005 | fixed | FR-012 adds alert (b), a daily 1-in-4 share of plans not made because Anthropic refused or did not answer, and alert (c), an immediate alert on a spend-limit, tier-cap, key or account refusal. Both are marked as analyst proposals for komy to settle at approval, and RISK-012 carries the gap if he drops them. The exceptions section, target process step 10, the BR-006 and FR-008 dependencies, RISK-012 and VER-021 are aligned. The 3-hour UTC offset is stated wherever the second stop is described. |
| F-027 | 005 | fixed | komy answered Q-066 "safeguards no" (SRC-040). "Anthropic's copy, stated once" item (6) and a new row in "Where planner data may sit" state that no komy-owned store holds planner data for Anthropic, and that any arrangement needing one would need a new data-owner answer. LP-P7 (b)(iii), FR-006, RISK-010 and VER-019 check this. |
| F-028 | 005 | fixed | Item (2) now says that komy first chose only the label "option A" (SRC-039). It cites his later confirmation of the exact wording (Q-066, SRC-040, receipt "Q-066 wording confirmed"). FR-011 cites SRC-040 for the wording. SRC-040 notes that the conversation text itself is not stored. That is the same standard as every other receipt in this initiative. |
| F-029 | 005 | fixed | This follows the second alternative in the requested change. Item (7) of "Anthropic's copy, stated once" says plainly, inside the candidate, that DEC-001 was written on the withdrawn Q-061 answer, predates Q-065 and Q-066, and must be replaced before Gate 3 puts it to komy. Superseding it in MANIFEST stays a lead action (see observations). |
