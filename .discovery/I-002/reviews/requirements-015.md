# Review - requirements pass 015

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: requirements
Pass: 015
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/requirements/v016
Candidate-hash: sha256:febb0653b976a6b754f16cdb66d86b51c5144419b55f4b48839ce50a6d9a35ac
Inputs: .discovery/I-002/baselines/requirements/v016/. I read its MANIFEST.md, all of 00-brief.md and 02-requirements.md, and 01-stakeholders.md lines 1 to 149 (stakeholder map, decision rights, glossary and the start of the source register). I read the evidence files SRC-061 and SRC-063 in full. Other inputs: .discovery/_toolkit/roles/independent-challenger.md; the project CLAUDE.md; requirements-014.md in full. For F-001 to F-050 I relied on the closure tables of passes 012 to 014. I rechecked them only where v016 changed the text they concern. From .discovery/I-002/MANIFEST.md I read the Status section, the Baselines rows, the Approvals rows, the Questions rows Q-006, Q-030 and Q-111 to Q-146, the Assumptions, Decisions and Risks tables, and the Invalidations rows (latest: 2026-12-11T07:57:47Z). The dispatch includes the lead's summary of what changed and where to look. I used it only to find places to check. I did not rely on it. I did not open drafts/ or any author working notes. I have no shell, so I did not recompute the aggregate hash. The hash above is the MANIFEST.md Baselines row for requirements/v016 and the dispatch's hash. They match.
Verdict: CHANGES_REQUESTED
Residual-risks: none named here; see F-061 for the risks that need the risk-owner's acceptance

## Summary
This is a major rework after komy reopened Gate 1. In general it follows his
recorded answers (Q-006 re-answered, Q-030 and Q-075 re-answered, Q-115 to
Q-146):
- FR-009 now names only missing or unreadable answers. FR-001's oracle
  proves that very small and very large sizes and budgets are accepted.
- The two steps, the three-way rent, lease and build comparison, mixed
  bird types in separate houses, the drawing to build from and the AI
  pictures marked for illustration only are all written in.
- The picture budget copies the Claude cap's rules. The privacy line for
  the picture company is plain about its unknown keeping.
- The answers against the recommendation (Q-120, Q-121, Q-123, Q-125,
  Q-126, Q-131, Q-135, Q-136, Q-138) are recorded in the brief with risks
  that are not softened.
- The analyst's readings, notably LP-P8 for production and where "some
  fit" ends, are listed for komy's approval brief, not decided quietly.

One high finding blocks. The candidate makes profit ranges the farmer may
borrow on, but never says how a derived money range is built. So nothing
requires it to show the bad case or a possible loss, which the evidence
says is common (F-054).

Nine medium findings follow:
- which end of the cost range decides whether the money "fits" (F-055);
- a "first-year" profit that leaves out the setup cost (F-056);
- no rule for choosing between conflicting or low-confidence sources
  (F-057);
- pictures that the farmer's phone might load straight from the picture
  company (F-058);
- an LP-P8 that a negative legal view would still satisfy (F-059);
- bird numbers with no limit and "one house per type" for large flocks
  (F-060);
- a change record that calls changed risks "unchanged", while the old
  acceptances in MANIFEST.md cover their earlier wording (F-061);
- the unchecked farmer-reading assumptions behind two high-impact risk
  treatments (F-062).

Four low findings cover wording and stale text (F-063 to F-066).

Earlier findings: F-051 and F-052 lapse with the range and land lines, which
are now removed. F-053 is fixed. F-001 to F-050 stay closed. See the closure
table.

## Findings

### F-054 - high - Derived money ranges have no defined rule, so the bad case and a possible loss need not appear
- **Where:** `02-requirements.md` "Kinds of number in a plan", row "Setup
  cost, running cost per month, ... income and profit ranges, rent versus
  lease versus build ranges" ("worked from the price and performance
  tables"); FR-002 (c); FR-005 (c); FR-020; FR-021; BR-010; VER-002,
  VER-005, VER-032, VER-033.
- **Problem:** Every money figure must be "a range ... worked out from the
  fixed tables". The candidate never says how the low and high ends of the
  inputs (prices, laying rate, deaths, weeks to market, batches a year)
  combine into the low and high ends of a cost, income or profit range. It
  does not require the evidence's bad case to sit inside the range. It does
  not say how a range that goes below zero is shown. The evidence is plain:
  - per broiler placed, from about Sh34 lost to Sh112 gained;
  - 100 hens about break-even at 65 per cent lay;
  - improved kienyeji on bought feed from about Sh100 lost to Sh100 gained.

  The researcher advises showing "bad / typical / good" (SRC-061 analysis 9
  and its table). The glossary entry "Profit estimate" repeats that advice,
  but no requirement carries it. A design that pairs low costs with high
  income, or typical performance only, would meet every oracle and never
  show a loss.

  The "no number without a source" rule (FR-020, FR-021) is stated for
  single figures only. It does not say whether a profit for the "rent a
  ready-built house" way may be shown when the rent has no source.

  The oracles ("every number equals the table outputs") cannot be checked
  for derived ranges, because the outputs are not defined anywhere.
- **Why it matters:** The profit range is the figure farmers, families and
  lenders act on (RISK-016, brief conflict 20). komy chose estimates
  without a qualified checker on the strength of honest ranges and a
  warning. A range that hides the loss side defeats that choice, and no
  later check is required to find it.
- **Requested change:** State the rule for derived money ranges, or put
  options to komy:
  - the low end of profit uses the least favourable end of every input,
    including the evidence's bad-case performance, and the high end uses
    the most favourable; or
  - show separate bad, typical and good cases.

  Also:
  - Require a range that reaches below zero to say in words that a loss
    is possible.
  - Say that a derived figure depending on a value with no source shows
    no number.
  - Add fixtures with a loss case to VER-002, VER-005, VER-032 and
    VER-033.

### F-055 - medium - It is not defined which end of the money range decides whether the money "fits"
- **Where:** "How much fits" (cases 1 to 3 and the case-2 to case-3
  boundary); FR-002 (b) and its example; FR-015; FR-019; BR-013; VER-025,
  VER-031.
- **Problem:** The money the plan needs is a range. Cases 1, 2 and 3, and
  the "largest share at which the land and the money both fit", need one
  threshold, but none is given. FR-002's example treats a budget that
  covers only the low end as all-fit: the plan is for all 300 layers, plus
  "up to about KES ... more". By that reading the money "fits" at the most
  optimistic cost. FR-015's cut and FR-019's "does not cover even the
  smallest such house" could equally be judged at the high end. The
  oracles in FR-015, FR-019, VER-025 and VER-031 give different results
  depending on the choice.
- **Why it matters:** This is safety and honesty, not wording. Judged at
  the low end, the planner tells a farmer his money is enough when at
  typical prices it is not. Judged at the high end, more farmers get cut
  plans. komy should choose.
- **Requested change:** Put the threshold to komy as a question: low end,
  typical value, high end, or a separate "may not be enough" state between
  the low and high ends. Give a recommendation. Then align FR-002's example,
  FR-015, FR-019 and the fixtures with the answer.

### F-056 - medium - The "first-year total" leaves out the setup cost, but is shown as profit
- **Where:** FR-005 (c) (analyst reading of "first-year total"); "Notes for
  the lead", Q-141 to Q-146 readings (D); FR-002 (c); BR-010; VER-002,
  VER-005.
- **Problem:** Q-143's answer is "profit per month once birds produce plus
  a first-year total". It does not say what the total covers. The reading
  (D) is income less running costs over 12 months, "with the setup cost
  shown beside it, not subtracted". So a plan can show a positive
  "first-year profit" while the farmer has not earned back the money he
  spent on building and equipment. SRC-061 notes for layers that "the
  rearing cost still has to be recovered first". No figure tells the
  farmer when, if ever, his setup money comes back. (D) is listed for
  komy, which is good. But neither the requirements nor the oracles
  require the label to say that setup is not subtracted.
- **Why it matters:** A farmer who borrows to build reads "first-year
  profit" as what he has after a year. This is the misreading PA-04 and
  RISK-016 describe.
- **Requested change:** In the approval brief, offer komy the alternatives
  next to (D): a first-year result after setup, or a range for the months
  needed to earn back setup. Whatever he chooses, require the shown label
  to state plainly what is and is not subtracted. VER-005 should check the
  label.

### F-057 - medium - Any single published source can set a value, with no record of its confidence and no rule when sources conflict
- **Where:** FR-017; BR-002; "Kinds of number in a plan", column "Source
  and approval now"; VER-016; LP-P9; `01-stakeholders.md` glossary
  "Published source".
- **Problem:** A table value needs only "a recorded published source" and
  the month it was last checked. The evidence holds sources that disagree
  on welfare-critical values:
  - layers: about 5 per square metre (Kenyan sources) against FAO's 3;
  - broilers: 10 to 12 per square metre against 12 to 14;
  - brooding heat: one jiko per 10 chicks against a seller's one per about
    300;
  - kienyeji laying: 150 to 280 eggs, from promotional sources.

  All of SRC-061 is search excerpts only ("treat them as close to
  verbatim, not proven exact"). Breeders, chick and feed sellers and
  calculators have an interest in optimistic figures (SRC-061 and SRC-063,
  "Conflicts and incentives"). The glossary says each source is "recorded
  by the researcher with its date and confidence", but FR-017's record and
  VER-016 do not ask for confidence. Nothing says what happens when
  sources disagree. komy approves every version by himself, and the vet
  arrives up to 3 months after launch.
- **Why it matters:** The estimate line tells the farmer the numbers come
  from published sources. It does not tell him that a density or warmth
  value came from a seller's claim. Density and warmth are where birds die
  (RISK-002, RISK-013).
- **Requested change:**
  - Require each value's record to carry the source's confidence and
    whether the full page was read.
  - Where recorded sources disagree, either let the range span them (money
    and performance), or use the welfare-safe value for density, warmth
    and ventilation, unless komy records a different choice with a reason.
  - Say whether a value whose only source is a search excerpt or a seller's
    claim may be used for those welfare-critical kinds.
  - Have VER-016 check all of this.

### F-058 - medium - Nothing stops the farmer's phone from loading pictures straight from the picture company
- **Where:** FR-023 ("kept with the plan and deleted with it"); FR-024;
  BR-012; FR-011; "Where planner data may sit"; VER-035, VER-036.
- **Problem:** FR-024 and VER-036 check only what the planner sends in a
  picture request. Many picture services answer with a link to an image
  held on their own servers. If a planner page shows that link directly,
  every farmer's browser contacts the picture company. It sends his
  internet address and, in many browsers, the page address, which here is
  his private link. Q-126 says "never ... the private link", and FR-024
  adds "never ... the internet address". "Kept with the plan" does not rule
  out keeping only the company's link. The same applies to any other
  outside address on a planner page.
- **Why it matters:** This would leak the two things komy excluded, to a
  company whose keeping is unknown (RISK-017). The leak cannot be seen in
  the request log that VER-036 inspects.
- **Requested change:** State that the planner fetches each picture itself
  and serves it from the platform. State that no planner page makes the
  farmer's browser contact the picture company, or any outside AI service.
  Add a check of the pages' outbound browser requests to VER-035 or VER-036.

### F-059 - medium - LP-P8 and FR-026 are met by any recorded legal view, and komy's date has no outer limit
- **Where:** LP-P8; FR-026; BR-012; BR-009; RISK-017; "The picture
  company's copy".
- **Problem:** The test copy and production start sending real details to
  the picture company once komy's formal acceptance and "the Kenyan
  lawyer's view" are recorded. Nothing says what the view must conclude,
  or what happens if the lawyer says the sending is unlawful before a
  contract or safeguards exist. The platform's own component check already
  fails such a component (SRC-032). A negative view, once recorded,
  satisfies LP-P8 word for word. The Q-136 date for the full privacy steps
  is "set at the design stage", with no upper bound and no consequence if
  it is missed. This is the same gap PQ-147 raises for the later checkers.
- **Why it matters:** komy decided to go public first knowing the risk.
  That choice did not include going ahead against legal advice, and that
  case should be decided before it arises, not by default.
- **Requested change:** Put two short questions to komy, each with options
  and a recommendation:
  - What happens if the lawyer's view is against sending before the
    company's terms exist? For example: no pictures until fixed; send
    without the county; go ahead and record a further acceptance.
  - What happens if his date passes without the terms, exception and
    accepted terms in place?

  Write the answers into LP-P8, FR-026 and RISK-017.

### F-060 - medium - Bird numbers have no upper limit without a recorded answer, and "one house per type" does not fit large flocks
- **Where:** FR-001 (number of birds "a typed whole number"); FR-009 (c);
  "Notes for the lead" analyst reading (13); BR-014; FR-022; VER-034;
  FR-019.
- **Problem:** Q-115 freed length, width and budget. v014 also limited
  layers to 20 to 5,000 (pass 014). v016 accepts any whole number above
  zero for each type and does not say that a bird-number limit was
  removed, or on whose answer. Reading (13) mentions only "greater than
  zero".

  Under FR-019, a request for 200,000 broilers gets a full drawn plan and
  up to 3 paid pictures.

  BR-014, FR-022's oracle and VER-034 require exactly "one house or walled
  section per type". The evidence puts naturally ventilated houses at no
  more than about 8 m wide (SRC-063, FAO), so 5,000 layers at 5 per square
  metre would need one house about 125 m long. The candidate does not say
  whether a type may get several houses, or what the plan does above the
  largest house the tables allow.
- **Why it matters:** The planner would draw houses no fundi should build.
  The picture budget pays for plans of any size. The building team would
  have to decide both points.
- **Requested change:** Ask komy whether bird numbers have an upper limit,
  or what advice is given above some size, and whether a type may have
  more than one house. Then align BR-014, FR-022 and VER-034 and add a
  large-flock fixture.

### F-061 - medium - The change record calls changed items "unchanged", and old risk acceptances still stand under their earlier wording
- **Where:** "Changes in this rework", rows "Changed ... RISK-002, RISK-005,
  RISK-008, RISK-009, RISK-013" and "Unchanged"; "Approval preconditions"
  point 5; "Notes for the lead", "Risk acceptance"; MANIFEST.md Risks.
- **Problem:** The "Unchanged ... still hold as approved in v014" row lists
  items whose text v016 changes:
  - FR-006 (drawings, pictures, the picture company's copy);
  - FR-012 and FR-013 (pictures, FR-025 counts);
  - FR-018 (pictures, picture budget);
  - NFR-003 (pictures);
  - CON-002 (permit cost lines), CON-004 (FR-026), CON-006 (pictures);
  - RISK-001 (named parts), RISK-004 (money estimates), RISK-006 (picture
    budget), RISK-007 (vaccination cost range), RISK-010 (drawings and
    pictures), RISK-015 (exact budget).

  MANIFEST.md shows RISK-001 to RISK-015 accepted on 2026-12-01 (RISK-014
  again on 2026-12-07), under their earlier wording. Several treatments are
  now weaker: RISK-002, RISK-008 and RISK-013 lost the pre-launch vet and
  fundi checks. Point 5 names only RISK-002 and RISK-016 to RISK-019 for
  formal acceptance. It leaves out the new RISK-020 and the changed,
  already-accepted RISK-001, 004, 005, 007, 008, 009, 013 and 015. The
  notes say "RISK-016 to RISK-020", so the candidate is not consistent
  with itself.
- **Why it matters:** A later gate, or a quick reading of MANIFEST.md, can
  take the 2026-12-01 acceptances to cover risks whose likelihood or
  treatment has changed. Acceptance is komy's, and he should see exactly
  which acceptances lapse.
- **Requested change:**
  - Correct the change table.
  - State in the candidate and the approval brief that earlier acceptances
    do not carry over to risks whose statement or treatment changed.
  - List every risk that needs the risk-owner's acceptance, RISK-020
    included.

### F-062 - medium - The two farmer-reading assumptions behind RISK-016 and RISK-019 are unrecorded and unchecked; "strong warnings" is an unflagged reading
- **Where:** BR-010, BR-013, FR-019 and FR-020 ("Assumptions: PA-04 /
  PA-06"); `00-brief.md` "Assumptions"; RISK-016, RISK-019; MANIFEST.md
  Assumptions (only A-001 to A-003); FR-019 ("The strong warnings komy
  chose are this top line, the warning and the money warning").
- **Problem:** Two treatments rest on proposed assumptions:
  - RISK-016 (impact high) on PA-04: farmers read ranges marked "estimate
    only" as estimates.
  - RISK-019 (impact high) on PA-06: farmers do not build or borrow on a
    plan headed "not enough".

  Neither assumption is recorded in MANIFEST.md, and neither has a VER or
  a launch precondition. The "short read-through with a few farmers before
  launch" named as the check is required nowhere.

  Q-120 asked for "strong warnings". FR-019 settles them as the top line
  plus the two warnings every plan carries anyway. That reading is the
  analyst's, and "Notes for the lead" does not list it for komy. On a
  far-too-small plan, the drawing and the profit range carry nothing that
  says they assume land or money the farmer does not have.
- **Why it matters:** These are the only treatments for two high-impact
  risks that komy accepted against the recommendation. If the assumptions
  fail, nothing in the plan notices.
- **Requested change:**
  - Have the lead record PA-04 and PA-06.
  - Ask komy whether the read-through is a launch precondition, or whether
    he accepts the assumptions unchecked.
  - Add the "strong warnings" reading to the approval brief, and offer a
    fixed line on the drawing and the money section of an FR-019 plan.

### F-063 - low - "About X more" land is an area, which can mislead when one side is the limit
- **Where:** "How much fits" ("for land, an area in the farmer's unit");
  FR-002 (a); FR-015 example; FR-019; "Kinds of number", row "About X
  more for land" (marked "decided (Q-138)").
- **Problem:**
  - Q-138 gives the wording "about X more". It does not say X is an area,
    so this is an analyst reading, yet it is marked decided and is not in
    the notes for komy.
  - The space check judges land on its longer and shorter sides. When the
    shorter side is too narrow, more area along the length does not help,
    but the line would still name an area.
  - FR-015's example (200 more layers needing "about 40 square metres
    more" at 5 per square metre) is house floor area, not land with its
    other places.
- **Requested change:** Define X for land as land area including the other
  places. When a side is the limit, name the side needed instead of, or as
  well as, the area. Fix the example and list the reading for komy.

### F-064 - low - FR-003 forbids every single money figure, including two the candidate allows
- **Where:** FR-003 ("including every money figure, which must also appear
  only as a range"); "How much fits" ("up to about KES [high end] more");
  FR-002 example; "Kinds of number", row "The farmer's own answers repeated
  back, including his typed budget"; NFR-006.
- **Problem:** Read literally, the check withholds text that repeats the
  typed budget, or that says "up to about KES N more". Both are single
  money figures, and the candidate allows both. A literal check blocks good
  plans. A loose one lets a single exact price through.
- **Requested change:** List exactly which single money figures may appear:
  the repeated budget, and "up to about KES N more" read as 0 to N. Add
  both to NFR-006's good texts and add a single exact price to its bad
  texts.

### F-065 - low - The drawing's plot is undefined when the land is far too small
- **Where:** FR-019; FR-022 ("labelled drawing of the plot and the
  houses"); VER-034.
- **Problem:** Under FR-019 the houses are drawn for the birds asked, and
  they do not fit the farmer's land. The candidate does not say whether
  the drawing shows his plot with the houses overflowing it, the land
  needed, or the houses alone. "Every size equals the table outputs"
  cannot decide this.
- **Requested change:** State which. Require the drawing to mark the land
  the farmer said he has, so the drawing itself shows the shortfall.

### F-066 - low - Stale text in the brief and stakeholder map, and incomplete records of answers against the recommendation
- **Where:**
  - `00-brief.md` header (lines 15 to 17) and "Limits of this rework"
    (lines 812 to 815);
  - `01-stakeholders.md` glossary rows "Launch precondition", "Approximate
    label" and "Brooding corner", and decision-rights row "risk-owner";
  - `00-brief.md` "Where komy chose differently from the recommendation".
- **Problem:**
  - The brief still says `02-requirements.md` is "NOT yet reworked" and
    that "where this brief and they disagree, this brief records komy's
    newer answers". Both are now false. Q-141 to Q-146 refine the brief,
    for example Q-142's cut against the brief's "full plan when far too
    small".
  - The glossary says the picture company's steps are "not a launch
    precondition" and lists "LP-P1 to LP-P7 (to be reworked)". Both
    contradict LP-P8.
  - The glossary says the materials label is "likely replaced by the money
    warning". Q-145 keeps it for farmers.
  - The glossary says brooding comes "from the vet's rules".
  - The brief's table of answers against the recommendation leaves out
    Q-146, chosen over the recommended 6 months.
  - The risk-owner row lists only Q-120, Q-131, Q-135, Q-136 and Q-138 as
    chosen against or without a recommendation. It omits Q-121, Q-123,
    Q-125, Q-126 and Q-146.
  - Neither file says whether a recommendation existed for Q-006, Q-030,
    Q-075 (re-answered) or Q-117. Their MANIFEST.md labels carry no
    "(Recommended)". Q-030 and Q-075 are the largest safety change in this
    rework.
- **Requested change:** Make a wording-only update to both files.
  Otherwise, have the approval brief state that `02-requirements.md`
  governs where they differ. List every answer chosen against or without a
  recommendation, with its risk, including the recommendation status of
  Q-006, Q-030, Q-075 and Q-117.

## Observations (not findings)
- **Step 1 money assumes which way?** FR-002's budget check and rough
  profit read as building on the farmer's own land. The three ways appear
  only in step 2. Gate 4 should say so on the step 1 page.
- **PQ-147** is well formed and non-blocking. F-059 asks for the same kind
  of question about komy's privacy date.
- **The LP-P8 reading for production** is stricter than "go public first"
  read alone, but it follows Q-140 and the lawyer's pre-launch data check
  (Q-016, Q-118). It is correctly listed for komy.
- **Decisions and older evidence** (DEC-001, 003, 011, 015 and 016; SRC-001
  to SRC-051) are carried as before. I did not re-read them.
- **This verdict approves nothing.** komy decides on the exact hash, as
  product-owner and, for the risks in F-061, as risk-owner.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
| F-001 | 001 | fixed | Still fixed. FR-011 keeps every earlier notice item and adds the picture-company line. |
| F-002 | 001 | fixed | Not affected. An FR-009 refusal stores no answers. |
| F-003 | 001 | fixed | Still fixed. Deep litter only, for every type and mix (BR-014). |
| F-004 | 001 | fixed | Not affected. |
| F-005 | 001 | fixed | Not affected. |
| F-006 | 001 | fixed | Still fixed. Every new fixed line (top line, illustration-only, failed-picture, old-range flag, no-figure line) is in English and Swahili and joins the Q-070 list. |
| F-007 | 001 | fixed | Not affected. |
| F-008 | 001 | fixed | Still fixed. MANIFEST.md shows no open blocking question. Q-115 to Q-146 are answered, and PQ-147 is non-blocking. |
| F-009 | 001 | fixed | Still fixed. "Other birds" cannot be asked for, and the field offers only the three types. |
| F-010 | 001 | fixed | Not affected. |
| F-011 | 001 | fixed | Not affected. |
| F-012 | 001 | fixed | Still fixed. FR-009 refusals make no AI or picture request. |
| F-013 | 001 | fixed | Not affected. |
| F-014 | 001 | fixed | Still fixed. Specialists are recorded as before launch (translator, lawyer) and later (vet, fundi), and recording them is a lead action. |
| F-015 | 002 | fixed | Not affected. |
| F-016 | 002 | fixed | Not affected. |
| F-017 | 002 | fixed | Still fixed in form: every number comes from versioned tables (FR-017). How good those numbers are is now F-054 and F-057. |
| F-018 | 002 | fixed | Not affected. "Last visit" is unchanged. |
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
| F-030 | 007 | fixed | Still fixed. FR-008 keeps the approved cap rules for Claude only. |
| F-031 | 007 | fixed | Still fixed. FR-018 is unchanged in its rules. |
| F-032 | 007 | fixed | Still fixed within 02-requirements.md. The brief's stale lines are F-066. |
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
| F-045 | 013 | fixed | The land-size line it concerned is removed under Q-115. Nothing is refused for size, and FR-001 and VER-009 test that. No regression. |
| F-046 | 013 | fixed | The budget line for a raised band is removed with the bands (Q-115). An old band value is named under FR-009 (d), fixture (9). |
| F-047 | 013 | fixed | The glossary row "Budget band" is now marked retired by Q-115 and keeps its history. |
| F-048 | 013 | fixed | VER-001 now checks there is no budget band and checks the Q-141 choices. |
| F-049 | 013 | fixed | Not reopened. The oracle cases now run (1) to (10) without a gap. |
| F-050 | 013 | fixed | The mixed old-budget case is now FR-009 fixture (9) and (10)'s pattern. The general wording is no longer used for the farmer's answers. |
| F-051 | 014 | withdrawn | Lapsed. The shown lower limits for length and width no longer exist (Q-115, FR-001 oracle). |
| F-052 | 014 | withdrawn | Lapsed. Clause (a)'s label-based range check is removed. The space check judges the longer and shorter sides ("How much fits", FR-002 (a)). |
| F-053 | 014 | fixed | The candidate cites Q-111 to Q-114 with the PQ-to-Q mapping ("Open questions" preamble; FR-009 Source) and no longer asks PQ-115. |
