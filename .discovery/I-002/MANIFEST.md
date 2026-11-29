# I-002 - Farm planner for Kenyan poultry farmers (split from I-001)

> The single status and handoff surface for this initiative.
> **Only `scripts/pex/pex.sh` writes this file.** Roles request transitions and
> supply evidence; the lead runs the script; the script checks preconditions
> before it writes. The Claude adapter's guard hook denies direct edits.
> `scripts/pex/pex.sh status I-002` prints a summary.

## Status
Initiative: I-002
Title: Farm planner for Kenyan poultry farmers (split from I-001)
Created: 2026-11-27T18:55:14Z
Status: requirements-rework
Current-owner: business-analyst
Blocked-from-status: none
Blocked-from-owner: none
Blocked-on: none
Latest-handoff: reviews/requirements-001.md CHANGES_REQUESTED (14 findings) → next: business-analyst

## Profile
Profile: sensitive
Profile-triggers: safety,customer-data,compliance,security-privacy
Profile-rationale: Analyst recommendation accepted by the sponsor: people may build from the plans (safety); farmers' details go to an AI service and may be kept (customer-data, security-privacy); the warning's legal standing and Kenyan building rules (compliance). sensitive_workflows=fail-closed: handoff authorization is refused until the project enables sensitive work; the sponsor was told this.
Profile-receipt: komy | user-turn:2026-11-27/Sensitive. Yes; Q-025 none, Q-026 there will be videos in english and swahili
Framing-receipt: komy | Yes (problem worth planning further) | user-turn:2026-11-27/Sensitive. Yes; Q-025 none, Q-026 there will be videos in english and swahili

## Data handling policy
Allowed-providers: anthropic
Prohibited-content: secrets,credentials,personal-data,payment-data,confidential-marked
Redaction-rule: replace prohibited values with [REDACTED:<category>] before they reach model context or any artifact
Compliance-frameworks: none
Policy-receipt: komy | user-turn:2026-11-27/Q-023 b, Q-024 yes, Q-025 yes, I-002 same defaults
Policy-config-digest: sha256:70a1e411db96cd0912988eca4ddba1a4a3ce7e0ae677c6eb0efdeec98b0e5c76

## Repository
Execution-repository: https://github.com/solaeg-art/kenya-poultry
Base-sha: caa931d839459d1e98657627053669b0752766c0
Agent-toolkit-version: v1.0.2
Agent-toolkit-commit: 2db06e7f2ed25721f86de3aa95561f166d9c67c8

## Capacities
| Capacity | Human | Basis | Wording | Receipt |
| --- | --- | --- | --- | --- |
| sponsor | komy | Solo owner of the platform; confirmed holding all six capacities for I-002 as for I-001 after each was explained for I-001 | for this I-002 too, as for I-001 confirmed | user-turn:2026-11-27/1. i upload the videos, youtube also there will be written lesson in the academy. yes 2. yes ; for this I-002 too, as for I-001 confirmed; q-019 100 page visits |
| product-owner | komy | Solo owner of the platform; confirmed holding all six capacities for I-002 as for I-001 after each was explained for I-001 | for this I-002 too, as for I-001 confirmed | user-turn:2026-11-27/1. i upload the videos, youtube also there will be written lesson in the academy. yes 2. yes ; for this I-002 too, as for I-001 confirmed; q-019 100 page visits |
| architect | komy | Solo owner of the platform; confirmed holding all six capacities for I-002 as for I-001 after each was explained for I-001 | for this I-002 too, as for I-001 confirmed | user-turn:2026-11-27/1. i upload the videos, youtube also there will be written lesson in the academy. yes 2. yes ; for this I-002 too, as for I-001 confirmed; q-019 100 page visits |
| data-owner | komy | Solo owner of the platform; confirmed holding all six capacities for I-002 as for I-001 after each was explained for I-001 | for this I-002 too, as for I-001 confirmed | user-turn:2026-11-27/1. i upload the videos, youtube also there will be written lesson in the academy. yes 2. yes ; for this I-002 too, as for I-001 confirmed; q-019 100 page visits |
| risk-owner | komy | Solo owner of the platform; confirmed holding all six capacities for I-002 as for I-001 after each was explained for I-001 | for this I-002 too, as for I-001 confirmed | user-turn:2026-11-27/1. i upload the videos, youtube also there will be written lesson in the academy. yes 2. yes ; for this I-002 too, as for I-001 confirmed; q-019 100 page visits |
| delivery-rep | komy | Solo owner of the platform; confirmed holding all six capacities for I-002 as for I-001 after each was explained for I-001 | for this I-002 too, as for I-001 confirmed | user-turn:2026-11-27/1. i upload the videos, youtube also there will be written lesson in the academy. yes 2. yes ; for this I-002 too, as for I-001 confirmed; q-019 100 page visits |

## Specialist consultations
| Area | Required-by | Human specialist | Receipt |
| --- | --- | --- | --- |

## Baselines
Current-requirements: none
Current-design: none
Current-delivery: none
Current-handoff: none

| Key | Type | Version | Hash | State |
| --- | --- | --- | --- | --- |
| requirements/v001 | requirements | v001 | sha256:66cfad04148d921084a67ead857b6412785e14f4623c994140396f718d345be9 | candidate |

## Approvals
| Key | Hash | Human | Capacities | Date | Wording | Receipt | Consequences |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Questions
| ID | Class | Gate | Question | Answer-owner | Resolution-owner | Due | State | Answer | Receipt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Q-001 | blocking | 2 | What does the planner produce: a preliminary plan only, or something certified for construction? And after the farmer confirms the preliminary plan, what is the final design? | product-owner | lead | Gate 2 | answered | preliminary then once confirmed by the farmer a final design / 3. Fuller and add warning message we are not responsible for any failures in the implementation | komy; user-turn:2026-11-27/3. Fuller and add warning message we are not responsible for any failures in the implementation |
| Q-002 | blocking | 2 | Who supplies and checks the plan rules (house dimensions, bird densities, ventilation, water needs), and does that need a qualified specialist? | product-owner | lead | Gate 2 | answered | all suggestions: a qualified livestock officer or vet in Kenya writes or checks the fixed rules once (bird densities, house sizes, feed and water), and komy approves them | komy; user-turn:2026-11-28/Q-063 suggestion, I-002 all suggestions |
| Q-003 | blocking | 2 | Are farmers' inputs and plans kept? If so, for how long, and how does a farmer come back to confirm the preliminary plan and get the final design? | data-owner | lead | Gate 2 | answered | yes (all suggestions, via Q-010): inputs and plans are kept only to let the farmer return by a private link, with no name or phone number, and are deleted after 30 days | komy; user-turn:2026-11-28/a, yes I-002 too |
| Q-004 | blocking | 2 | What exact warning wording appears on plans, does a legal reviewer check it, and which Kenyan building, environment or livestock rules apply? | risk-owner | lead | Gate 2 | answered | all suggestions: the warning reads, in English and Swahili: 'This is a preliminary guide, not a construction or veterinary plan. Have it checked by a qualified fundi, engineer and vet before building. We are not responsible for how it is built or used.' A Kenyan lawyer checks it once before launch. | komy; user-turn:2026-11-28/Q-063 suggestion, I-002 all suggestions |
| Q-005 | blocking | 2 | What does the fuller final design add (for example bill of materials, costs and their price source, printable drawings), and which inputs and goals are collected from the farmer? | product-owner | lead | Gate 2 | answered | all suggestions: the final design adds a printable layout drawing with sizes, a list of materials, and the full step-by-step roadmap; no prices | komy; user-turn:2026-11-28/Q-064 suggestions, I-002 all suggestions |
| Q-006 | blocking | 2 | Which birds does the planner cover: layers only, or broilers and kienyeji (improved indigenous) too? | product-owner | lead | Gate 2 | answered | all suggestions: layers only at first; broilers and kienyeji may be added later | komy; user-turn:2026-11-28/Q-063 suggestion, I-002 all suggestions |
| Q-007 | blocking | 2 | May farmers' inputs be sent to an outside (possibly overseas) AI service, and does the project rule 'allowed providers: anthropic' also bind the planner's own AI? | data-owner | lead | Gate 2 | answered | yes (all suggestions): farmers' details may go to an outside AI, Anthropic's Claude only; send no name or phone number, and only the county, not the exact location | komy; user-turn:2026-11-28/a, yes I-002 too |
| Q-008 | blocking | 2 | What may the AI decide by itself, and what must come from fixed, checked rules (for example bird densities, dimensions, quantities)? | product-owner | lead | Gate 2 | answered | yes (all suggestions): fixed, checked rules set the numbers (birds per square metre, house size, feed and water amounts); the AI only explains them and writes the plan and roadmap around them | komy; user-turn:2026-11-28/a, yes I-002 too |
| Q-009 | blocking | 2 | Do plans cover structural parts (roof trusses, columns, foundations), or only layout and sizes? | risk-owner | lead | Gate 2 | answered | yes (all suggestions): layout and sizes only, plus a clear note to have the structure designed and checked by a qualified fundi or engineer | komy; user-turn:2026-11-28/a, yes I-002 too |
| Q-010 | blocking | 2 | How does a farmer come back to confirm the preliminary plan without signing in, and may the planner ask for identifying details (name, phone, email)? | data-owner | lead | Gate 2 | answered | yes (all suggestions): each farmer gets a private link; no name or phone number asked; the plan is deleted after 30 days | komy; user-turn:2026-11-28/a, yes I-002 too |
| Q-011 | blocking | 2 | Does the SMS tips rule (no medicines, vaccines, doses or diagnoses) also bind the AI roadmap? | product-owner | lead | Gate 2 | answered | all suggestions: yes, the AI roadmap follows the SMS tips rule: no medicine names, vaccine doses or diagnoses; it may say 'plan your vaccinations with a vet' | komy; user-turn:2026-11-28/Q-063 suggestion, I-002 all suggestions |
| Q-012 | blocking | 2 | Who pays the AI's running costs, and what spending or usage limit applies? | sponsor | lead | Gate 2 | answered | komy pays the AI cost, capped at KES 25,000 a month (raised at read-back from the earlier KES 5,000); when the cap is reached the planner pauses until next month and shows a polite message. Earlier answer: yes (all suggestions): komy pays, capped at KES 5,000 a month; when the cap is reached the planner pauses until next month and shows a polite message | komy; user-turn:2026-11-29/Q-012 i will pay up to KES 25000, Q-032 if you can think of additional info to ask would be better, rest of questions are confirmed |
| Q-013 | blocking | 2 | What will be measured to show success, from what baseline, to what target, by when? | sponsor | lead | Gate 2 | answered | all suggestions: success = 20 final designs a month within 3 months of launch | komy; user-turn:2026-11-28/Q-064 suggestions, I-002 all suggestions |
| Q-014 | non-blocking | 2 | What do farmers ask komy about farm design today? | product-owner | lead | Gate 2 | open | — | none |
| Q-015 | non-blocking | 2 | Which languages for the planner: English and Swahili? | product-owner | lead | Gate 2 | answered | The planner is in English and Swahili throughout (read back as group 3 and confirmed: "group 3 confirmed") | komy; user-turn:2026-11-29/1 A, 2 a, group 3 confirmed |
| Q-016 | non-blocking | 2 | Does a Kenyan legal reviewer check the warning and the data handling? | risk-owner | lead | Gate 2 | answered | The Kenyan lawyer checks the warning, the notice and the data handling (read back as group 1 and confirmed: "group 1 confirmed") | komy; user-turn:2026-11-29/"group 1 confirmed" |
| Q-017 | non-blocking | 2 | May the planner go public before the platform's launch preconditions are met? | product-owner | lead | Gate 2 | open | — | none |
| Q-018 | non-blocking | 1 | Is there a deadline? | sponsor | lead | Gate 1 | open | — | none |
| Q-019 | blocking | 2 | Does the planner live inside the main platform as a tab (like the blog and academy, I-001), or apart? | sponsor | lead | Gate 2 | answered | all suggestions: the planner lives inside the main platform as a tab, like the blog and academy (I-001); one website, the same sign-in and backups | komy; user-turn:2026-11-28/Q-063 suggestion, I-002 all suggestions |
| Q-020 | blocking | 2 | What does the farmer see when the AI service is down, or when its text fails the safety check? | product-owner | lead | Gate 2 | answered | all suggestions: if the AI is down or its text fails the safety check, the farmer sees a polite message ('The planner is busy, please try again later'); nothing that failed the check is shown | komy; user-turn:2026-11-28/Q-064 suggestions, I-002 all suggestions |
| Q-021 | blocking | 2 | Is a free-text 'other inputs' box allowed, and how are names and phone numbers kept out of it? | data-owner | lead | Gate 2 | answered | all suggestions: no free-text box; only fixed choices and numbers, so no names or phone numbers can slip in | komy; user-turn:2026-11-28/Q-064 suggestions, I-002 all suggestions |
| Q-022 | blocking | 2 | When do the 30 days before deletion start (first plan, last visit, or final design)? | data-owner | lead | Gate 2 | answered | all suggestions: the 30 days before deletion start from the farmer's last visit to the plan | komy; user-turn:2026-11-28/Q-064 suggestions, I-002 all suggestions |
| Q-023 | blocking | 2 | May komy see farmers' plans, or only counts of them? | data-owner | lead | Gate 2 | answered | all suggestions: komy sees only counts and totals (for example plans this month, final designs), never an individual farmer's plan | komy; user-turn:2026-11-28/all suggestions (I-002 Q-023, Q-031, Q-032) |
| Q-024 | non-blocking | 2 | When the monthly cap is reached, can farmers who already have a preliminary plan still confirm and get their final design? | sponsor | lead | Gate 2 | open | — | none |
| Q-025 | non-blocking | 2 | How long may a farmer wait for a plan to appear? | product-owner | lead | Gate 2 | open | — | none |
| Q-026 | non-blocking | 2 | If a farmer loses the private link, do they simply start again? | product-owner | lead | Gate 2 | open | — | none |
| Q-027 | non-blocking | 2 | Must the farmer tick a box to accept the warning before seeing a plan? | risk-owner | lead | Gate 2 | open | — | none |
| Q-028 | non-blocking | 2 | Is there a limit of plans per day (per device or overall)? | sponsor | lead | Gate 2 | open | — | none |
| Q-029 | blocking | 2 | How does a farmer who is not signed in reach the planner tab (for example a link on the public front page), and which signed-in roles see the tab? | product-owner | lead | Gate 2 | answered | all suggestions: the public front page gets a 'Farm planner' link for everyone; the tab appears for every signed-in role | komy; user-turn:2026-11-28/Q-064 suggestions, I-002 all suggestions |
| Q-030 | non-blocking | 2 | Must the vet or livestock officer re-check later changes to the planner's fixed rules? | product-owner | lead | Gate 2 | open | — | none |
| Q-031 | blocking | 2 | Who works out and checks the materials quantities in the final design (the vet or livestock officer checks only densities, sizes, feed and water)? | product-owner | lead | Gate 2 | answered | all suggestions: a qualified fundi or quantity surveyor checks the rules behind the materials quantities once, and komy approves them; until then the materials list says 'approximate; confirm with your fundi' | komy; user-turn:2026-11-28/all suggestions (I-002 Q-023, Q-031, Q-032) |
| Q-032 | blocking | 2 | Since plans show no prices, how does the farmer's budget shape the plan, and which other fixed choices does the form ask? | product-owner | lead | Gate 2 | answered | all suggestions: the farmer picks a budget band (under KES 200,000; KES 200,000-500,000; over KES 500,000) and the plan suggests a matching flock size without listing prices; the form asks only fixed choices: land size, county, budget band, target number of layers, water source (piped, borehole, rain tank, none), power (mains, solar, none) | komy; user-turn:2026-11-28/all suggestions (I-002 Q-023, Q-031, Q-032) |
| Q-033 | non-blocking | 2 | Who checks the table that turns a budget band into a suggested flock size? | product-owner | lead | Gate 2 | answered | The fundi or quantity surveyor checks the budget-to-birds table; until then plans say 'approximate; check costs locally' (read back as group 2 and confirmed: "group 2 confirmed") | komy; user-turn:2026-11-29/1. I approve delivery v001 sha256:d03d8e8a, order A. The plan is doable, 2. group 2 confirmed, 3. Q-075 a, Q-074 public at once" reminder no |
| Q-034 | non-blocking | 2 | For I-002, do these points confirmed for the combined idea in I-001 still hold: the planner is free for farmers; any farmer in Kenya may use it without signing in; it is an add-on, so group-buying pages, SMS texts and rules stay as they are apart from the front-page 'Farm planner' link and the signed-in tab; and existing tests stay unchanged unless the final packet allows a change? | sponsor | lead | before Gate 2 approval (read-back) | answered | For I-002: the planner is free; any farmer in Kenya may use it without signing in; group buying stays as it is apart from the front-page 'Farm planner' link and the signed-in tab; existing tests stay unchanged unless the final packet allows a change (read back as group 4 and confirmed: "group 4 confirmed") | komy; user-turn:2026-11-29/I approve handoff v002 sha256:ba9b1fd4, group 4 confirmed |
| Q-035 | non-blocking | 2 | The roadmap follows the SMS tips rule (Q-011). The full rule is: general husbandry only, no medicine, vaccine product, dose or diagnosis, and health problems referred to a registered vet or para-professional. Q-011's wording left out 'vaccine product' and the referral. Should the roadmap follow the full rule? | product-owner | lead | before Gate 2 approval (read-back) | answered | The plan's advice follows the full health-tips rule: general husbandry only, no medicine, vaccine product, dose or diagnosis, and health problems referred to a registered vet or para-professional (read back as group 3 and confirmed: "group 3 confirmed") | komy; user-turn:2026-11-29/1 A, 2 a, group 3 confirmed |
| Q-036 | blocking | 2 | Should planner answers be treated like other farmer information under the privacy rules (notice, lawful basis, rights requests, a written lawyer-checked exception to the Kenya-only rule for Claude), or not as personal information, or should Claude receive only worked-out numbers? | data-owner | lead | before Gate 2 approval | answered | Planner answers are treated like other farmer information under the privacy rules: notice, rights, lawful basis, and a written exception for Claude being outside Kenya, checked by a lawyer (read back as group 1 and confirmed: "group 1 confirmed") | komy; user-turn:2026-11-29/"group 1 confirmed" |
| Q-037 | blocking | 2 | Whose contact does the notice before submit give: the platform's existing privacy contact, a planner support contact, or only a link to the full privacy notice readable without sign-in? | data-owner | lead | before Gate 2 approval | answered | The notice shows the platform's existing privacy contact (read back as group 1 and confirmed: "group 1 confirmed") | komy; user-turn:2026-11-29/"group 1 confirmed" |
| Q-038 | blocking | 2 | What is the keeping limit for backups, logs and the AI provider's copy of planner data, and is a one-day deletion lag (at most 31 days) allowed? | data-owner | lead | before Gate 2 approval | answered | Everything a farmer enters is gone within 31 days at most; backups age out on their own and the notice says how long; server logs never keep his link or answers; Claude is used with its shortest keeping setting, and the notice says so (read back as group 1 and confirmed: "group 1 confirmed") | komy; user-turn:2026-11-29/"group 1 confirmed" |
| Q-039 | blocking | 2 | What does the preliminary plan contain, and which house type (deep litter only, farmer's choice of deep litter or cages, or numbers only)? | product-owner | lead | before Gate 2 approval | answered | Preliminary plan: one house with its size and number of birds; feed store, water point, manure shed and clean-entry point on a sketch with sizes; feed and water amounts; an outline of the step-by-step plan; deep litter only at first (read back as group 2 and confirmed: "group 2 confirmed") | komy; user-turn:2026-11-29/1. I approve delivery v001 sha256:d03d8e8a, order A. The plan is doable, 2. group 2 confirmed, 3. Q-075 a, Q-074 public at once" reminder no |
| Q-040 | blocking | 2 | Who checks ventilation sizes and roadmap timings, or are they left out? | product-owner | lead | before Gate 2 approval | answered | The vet or livestock officer checks ventilation sizes and step-by-step timings (read back as group 2 and confirmed: "group 2 confirmed") | komy; user-turn:2026-11-29/1. I approve delivery v001 sha256:d03d8e8a, order A. The plan is doable, 2. group 2 confirmed, 3. Q-075 a, Q-074 public at once" reminder no |
| Q-041 | blocking | 2 | How strict is the AI text-check test (size of bad and good test sets, allowed share of good texts stopped), when is komy alerted about withheld plans, and are payment and messaging-app words stopped? | risk-owner | lead | before Gate 2 approval | answered | AI text check tested on 50 bad and 50 good sample texts per language; every bad text stopped; at most 1 good text in 10 stopped by mistake; komy alerted if more than 1 plan in 4 is stopped in a day; words like M-Pesa and WhatsApp stopped (read back as group 3 and confirmed: "group 3 confirmed") | komy; user-turn:2026-11-29/1 A, 2 a, group 3 confirmed |
| Q-042 | blocking | 2 | Who writes the Swahili warning, and does the lawyer check both languages? | risk-owner | lead | before Gate 2 approval | answered | A professional translator writes the Swahili warning; the lawyer checks both languages; komy approves (read back as group 3 and confirmed: "group 3 confirmed") | komy; user-turn:2026-11-29/1 A, 2 a, group 3 confirmed |
| Q-043 | blocking | 2 | Should plans deal with siting distances and county approval, or leave them out with a fixed note to check with the county? | risk-owner | lead | before Gate 2 approval | open | — | none |
| Q-044 | blocking | 2 | May the lead read back the earlier 'all suggestions' answers one at a time (in groups of up to five) before Gate 2 approval? | sponsor | lead | before Gate 2 approval | open | — | none |
| Q-045 | blocking | 2 | How does the farmer give his land size: square metres, length and width (metres or feet), or acres of the whole farm? | product-owner | lead | before Gate 2 approval | answered | The farmer gives his land size as length and width, in metres or feet (he picks) (read back as group 2 and confirmed: "group 2 confirmed") | komy; user-turn:2026-11-29/1. I approve delivery v001 sha256:d03d8e8a, order A. The plan is doable, 2. group 2 confirmed, 3. Q-075 a, Q-074 public at once" reminder no |
| Q-046 | blocking | 2 | What happens when the farmer asks for more layers than fit, or picks water or power 'none'? | product-owner | lead | before Gate 2 approval | answered | Too many layers: plan for the most that fit and say why; water none: add the water storage needed and say a source must be ready first; power none: plan without anything that needs power (read back as group 2 and confirmed: "group 2 confirmed") | komy; user-turn:2026-11-29/1. I approve delivery v001 sha256:d03d8e8a, order A. The plan is doable, 2. group 2 confirmed, 3. Q-075 a, Q-074 public at once" reminder no |
| Q-047 | blocking | 2 | Should wrong-plan reports be counted, and what does a report of harm to people or birds trigger? | risk-owner | lead | before Gate 2 approval | answered | Wrong-plan reports counted each month; any report of harm to people or birds pauses new plans until the rule checker has looked (read back as group 3 and confirmed: "group 3 confirmed") | komy; user-turn:2026-11-29/1 A, 2 a, group 3 confirmed |
| Q-048 | non-blocking | 2 | May komy open a plan link that the farmer chooses to send him for support? | data-owner | lead | before Gate 2 approval | answered | komy may open a farmer's plan link only when the farmer chooses to send it for help; no copy kept (read back as group 1 and confirmed: "group 1 confirmed") | komy; user-turn:2026-11-29/"group 1 confirmed" |
| Q-049 | non-blocking | 2 | Should the planner stop before the monthly cap could be passed, and does komy set the exchange rate by hand? | sponsor | lead | before Gate 2 approval | answered | A plan starts only if it cannot push the month's spending past the KES 25,000 cap (amount from Q-012, raised at read-back); komy sets the exchange rate by hand and checks it against the bill. Earlier answer: the same rule with the KES 5,000 cap, confirmed in group 4 | komy; user-turn:2026-11-29/Q-012 i will pay up to KES 25000, Q-032 if you can think of additional info to ask would be better, rest of questions are confirmed |
| Q-050 | blocking | 2 | When do the vet or livestock officer, the fundi or quantity surveyor and the Kenyan lawyer do their checks: before launch, or before the planning approvals? | sponsor | lead | before Gate 2 approval | answered | The vet or livestock officer, the fundi or quantity surveyor and the lawyer do their checks before launch, not before the planning approvals (read back as group 4 and confirmed: "group 4 confirmed") | komy; user-turn:2026-11-29/I approve handoff v002 sha256:ba9b1fd4, group 4 confirmed |
| Q-051 | non-blocking | 2 | Read-back group A (Q-044): confirm Q-003 private link, no name or phone, deleted after 30 days; Q-007 Anthropic's Claude only, told the county only; Q-008 checked rules set every number, the AI only explains; Q-009 layout and sizes only, no structural design, note to have the structure designed and checked by a qualified fundi or engineer; Q-010 farmer returns by his private link, working until 30 days after his last visit | product-owner | lead | before Gate 2 approval | answered | group A confirmed: Q-003, Q-007, Q-008, Q-009 and Q-010 stand as read back | komy; user-turn:2026-11-29/group A confirmed |
| Q-052 | non-blocking | 2 | Read-back group B (Q-044): confirm Q-002 a livestock officer or vet writes or checks the plan rules once, komy approves; Q-004 the warning 'not responsible for any failures in the implementation' in English and Swahili, a Kenyan lawyer checks it once before launch; Q-006 layers only at first; Q-011 the step-by-step plan follows the SMS tips rule, may say 'plan your vaccinations with a vet', never names medicines or doses; Q-019 the planner is a menu tab inside the main platform, one website, same sign-in and backups | product-owner | lead | before Gate 2 approval | answered | group B confirmed: Q-002, Q-004, Q-006, Q-011 and Q-019 stand as read back | komy; user-turn:2026-11-29/group B confirmed |
| Q-053 | non-blocking | 2 | Read-back group C (Q-044): confirm Q-005 the final design adds a printable layout drawing with sizes, a materials list and the full step-by-step plan, no prices; Q-013 target 20 final designs a month within 3 months of launch; Q-020 when no plan can be produced, a polite 'The planner is busy, please try again later' and nothing that failed the check shown; Q-021 no free-text box, fixed choices and numbers only; Q-022 a plan is deleted 30 days after the farmer's last visit | product-owner | lead | before Gate 2 approval | answered | group C confirmed: Q-005, Q-013, Q-020, Q-021 and Q-022 stand as read back | komy; user-turn:2026-11-29/group C confirmed |
| Q-054 | non-blocking | 2 | Read-back group D (Q-044): confirm Q-023 komy sees only counts and totals, never an individual plan; Q-029 'Farm planner' link on the public front page for everyone and a menu tab for every signed-in role; Q-031 a qualified fundi or quantity surveyor checks the materials-quantity rules once, komy approves, until then 'approximate; confirm with your fundi' | product-owner | lead | before Gate 2 approval | answered | rest of questions are confirmed: Q-023, Q-029 and Q-031 stand as read back (Q-012 changed to KES 25,000; Q-032 to be widened, see next question) | komy; user-turn:2026-11-29/Q-012 i will pay up to KES 25000, Q-032 if you can think of additional info to ask would be better, rest of questions are confirmed |
| Q-055 | blocking | 2 | Q-032 follow-up: komy asked for additional useful inputs on the planner form ('if you can think of additional info to ask would be better'). Which extra fixed-choice inputs, if any, should the form ask, within Q-021 (no free text) and Q-036 (privacy rules)? | product-owner | lead | before Gate 2 approval | open | — | none |
| Q-056 | blocking | 2 | May website and server logs keep a planner visitor's internet address, and for how long; and may a backup keep a copy of planner data past 31 days? | data-owner | lead | before Gate 2 approval | open | — | none |
| Q-057 | non-blocking | 2 | Confirm at approval: the full English warning wording; whether the translator also writes the Swahili notice; that step numbers and the farmer's repeated answers need no checker; whether existing plan links keep working during a harm pause; that the 'approximate' labels go once the checks are done | product-owner | lead | at Gate 2 approval | open | — | none |

## Assumptions
| ID | Assumption | Validation-owner | State |
| --- | --- | --- | --- |

## Decisions
| ID | Owning-gate | Owner | State | Proposal-hash | Superseded-by |
| --- | --- | --- | --- | --- | --- |

## Risks
| ID | Acceptance-owner | State | Human | Wording | Receipt | Risk-digest |
| --- | --- | --- | --- | --- | --- | --- |

## Coverage
Coverage: not computed

## Invalidations
| When | From-gate | Impact | Invalidated | Reason | Human | Receipt |
| --- | --- | --- | --- | --- | --- | --- |

## Execution handoff receipts
| When | Key | Hash | Event | Detail |
| --- | --- | --- | --- | --- |

## Transition log
| When | From | To | Owner | Evidence |
| --- | --- | --- | --- | --- |
| 2026-11-27T21:55:54Z | intake | discovery | business-analyst | Owner un-parked I-002 ('2. yes'; user-turn:2026-11-27/1. i upload the videos, youtube also there will be written lesson in the academy. yes 2. yes ; for this I-002 too, as for I-001 confirmed; q-019 100 page visits). Idea in the owner's words (user-turn:2026-11-27/what i need to do about the design of the poultry is to have a AI service): an AI service where the farmer adds the info he has (size of the area he needs to build on, money and other inputs) and the system prepares a design and plan for him to start, including the full roadmap by AI; preliminary plan first, fuller final design once the farmer confirms, with the not-responsible warning (Q-001). |
| 2026-11-29T04:41:19Z | discovery | requirements-review | independent-challenger | requirements v001 frozen sha256:66cfad04148d921084a67ead857b6412785e14f4623c994140396f718d345be9; evidence SRC-001..021 verified |
| 2026-11-29T04:45:34Z | requirements-review | requirements-rework | business-analyst | reviews/requirements-001.md CHANGES_REQUESTED (14 findings) |
