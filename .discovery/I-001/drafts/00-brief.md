# Initiative brief

> Author: business analyst. Gate 1 framing draft (2026-12-03); frozen into the
> requirements bundle later. Every statement traces to the requester's recorded
> answers (MANIFEST Q-001..Q-003 and the confirmed restated idea), a cited
> source, or an explicit `unknown` with a proposed question (PQ-NN, listed at
> the end; the lead assigns real Q- ids when recording them).

## Requester and context
- One requester, working alone on a personal project. They hold all six
  capacities (sponsor, product-owner, architect, data-owner, risk-owner,
  delivery-rep), each recorded with a receipt in MANIFEST.md on 2026-12-03.
- They have no background or contacts in healthcare or nutrition (Q-003,
  answered "none"). This matters: there is no first-hand knowledge of how
  clinics work, and no ready route to talk to clinic owners or dietitians
  (see PQ-05).
- What they already have: the name of an existing product, Menu Logistics
  (menulogistics.com), described by the requester as a hospital
  clinical-dietetics workbench plus food-service (kitchen) automation; and a
  summary written by a third-party AI tool that lists claimed benefits of that
  product and suggests the Gulf (GCC) region. That summary is treated here as
  unverified claims, not evidence (see Current state and evidence).
- What they want from this initiative: a "worth it or not" verdict
  (confirmed restated idea, 2026-12-03).

## Problem
In the requester's words (restated idea they confirmed on 2026-12-03): is a
simpler, cheaper version of a Menu Logistics-style product worth building for
small clinics, with the clinic paying for it?

Restated plainly, with the recorded answers applied:
- Who it would be for: small private nutrition clinics where a dietitian sees
  patients; the kitchen and food-service side is excluded (Q-001).
- Where: Qatar and Kenya, both from day one (Q-002).
- Who pays: the clinic (confirmed restated idea).
- What the requester needs now: enough evidence to decide go or no-go before
  anything is built.

What is not yet known, and so cannot be stated as the problem:
- what actually goes wrong for these clinics today, how often, and how anyone
  knows (unknown; pending SRC-003 and PQ-05);
- whether clinics feel the cost or complexity of existing tools as a problem
  at all (unknown; pending SRC-002 and SRC-003).
The idea is currently a solution looking for a confirmed problem. That is
normal at this stage, but the verdict depends on closing it.

## Current state and evidence
Evidence status on 2026-12-03: the `evidence/` folder is empty. Researchers are
writing four records in parallel; this framing depends on them and must be
revisited when they land.

| Topic | Expected record | Status | What this framing needs from it |
| --- | --- | --- | --- |
| What Menu Logistics actually does, and which parts are clinical-dietetics vs food-service | SRC-001 | pending | the feature set a "simpler version" would be measured against |
| Competing products already serving small or outpatient nutrition clinics, and their prices | SRC-002 | pending | whether "simpler and cheaper" is already taken |
| Demand: how many small private nutrition clinics exist in Qatar and in Kenya, what they use today, and what they pay | SRC-003 | pending | baseline for the market and the clinics' current tools |
| Data law: rules on patient health data, hosting, consent and cross-border transfer in Qatar and Kenya | SRC-004 | pending | profile triggers, constraints, and whether a human legal specialist is required |

Unverified claims from the requester-pasted third-party AI summary (source
register entry "AI summary"; confidence: low; not citable as evidence):
1. Menu Logistics reduces hospital length of stay.
2. It helps hospitals obtain reimbursements.
3. It reduces readmissions.
4. It improves registered dietitian (RD) productivity.
5. The GCC is a suitable market.

Analyst observations on these claims (to be confirmed or refuted by SRC-001
and SRC-003, not conclusions):
- Claims 1 to 3 are hospital-inpatient measures. Small outpatient nutrition
  clinics may not have stays, admissions, or the same reimbursement routes, so
  even if true for hospitals they may not carry over. Confidence: low.
- Claim 4 is the only one that obviously could apply to a small clinic, and it
  is unmeasured for that setting. Confidence: low.
- Claim 5 covers Qatar but not Kenya; the requester chose both markets
  themselves (Q-002), so the summary does not support the Kenya choice either
  way.

What happens today in a target clinic (how dietitians record assessments,
build meal plans, follow up, and bill): unknown. No source and no interview
yet (pending SRC-003; PQ-05 for first-hand conversations).

## Brownfield baseline
Not applicable: greenfield. No execution repository is recorded
(MANIFEST Repository: Execution-repository unset), and nothing exists to
inspect.

## Affected users and stakeholders
Roles only; nobody below has been consulted, and nothing here says what they
would want. Full map with interest, impact, and representation is in
`01-stakeholders.md`.

- Decision authority: the requester holds all six capacities (MANIFEST
  Capacities, 2026-12-03). No capacity is unassigned.
- Would use it: dietitians or nutritionists working in small private clinics
  in Qatar and Kenya (Q-001, Q-002). Possibly clinic front-desk or admin staff
  (unknown; PQ-08).
- Would pay for it: clinic owners or managers (confirmed restated idea).
- Data is about them: the clinics' patients (data subjects). Whether patients
  ever use the product directly is unknown (PQ-08); whether patients include
  children, making parents or guardians affected, is unknown (PQ-09).
- Could stop it or set conditions: health regulators, data-protection
  authorities, and dietitian licensing bodies in each country (names and
  powers pending SRC-004).
- Others possibly affected, not yet confirmed: whoever builds, hosts, and
  supports the product (unknown; PQ-04), payment or billing counterparties
  (unknown), health insurers if clinics bill them (pending SRC-003), and
  Menu Logistics as the reference product's owner (pending SRC-001).

## Urgency
unknown. The requester has not said why now or what waiting would cost, and
no deadline is recorded (PQ-02).

## Non-goals
Confirmed by the requester:
- Kitchen, meal production, and food-service automation (Q-001: "kitchen side
  excluded").
- Hospitals and large facilities; the target is small private nutrition
  clinics (Q-001).
- Markets other than Qatar and Kenya at launch, including the wider GCC that
  the AI summary suggested (Q-002: both Qatar and Kenya from day one).
- Charging patients directly; the clinic is the payer (confirmed restated
  idea).

Following from the recorded data handling policy (MANIFEST, 2026-12-03):
- Collecting, pasting, or storing any real patient data, payment data,
  credentials, or other personal data during discovery. Such values are
  replaced with `[REDACTED:<category>]`.

Proposed by the analyst, awaiting the sponsor's confirmation (PQ-01):
- Building, selling, or committing money to the product before the sponsor
  records the go/no-go verdict.

## GOAL-001 - Reach an evidence-based worth-it verdict
Owning-gate: 1
Statement: The requester decides, on cited evidence rather than unverified claims, whether a simpler, cheaper, clinic-paid nutrition-clinic product (clinical side only, no kitchen) is worth building for small private nutrition clinics in Qatar and Kenya.
Source: requester (confirmed restated idea 2026-12-03; Q-001, Q-002)

## OUTCOME-001 - Go/no-go recorded against the sponsor's own criteria
Owning-gate: 1
Links: GOAL-001
Metric: Whether the sponsor records a go or no-go verdict, with the reason, judged against the sponsor's own worth-it criteria (PQ-01), with each of the four evidence areas (product, competitors, demand, data law) covered by at least one cited SRC- record for each of the two launch markets where the area is market-specific.
Baseline: No verdict; no worth-it criteria stated (unknown, PQ-01); 0 evidence records on 2026-12-03 (evidence folder empty).
Target: Verdict recorded by a date the sponsor sets (unknown, PQ-02), with all four evidence areas covered for both Qatar and Kenya.
Guardrail: No real patient or other personal data enters any artifact (data handling policy, MANIFEST 2026-12-03); no unverified claim from the AI summary is used as a reason for the verdict unless an SRC- record supports it; money and time spent before the verdict stay within a limit the sponsor sets (unknown, PQ-01).

## Profile recommendation
Recommended profile: **sensitive**. The sponsor decides and records it with
`pex.sh profile`; this is a recommendation only.

Objective triggers (from the checklist in SYSTEM.md and the
stakeholder-discovery skill), with the basis for each:

| Trigger | Present? | Basis |
| --- | --- | --- |
| Regulated or customer data | yes | The product's purpose is a dietitian's clinical work about patients (Q-001), which means patient health information. Health data is commonly a specially protected category in data-protection law; the exact rules in Qatar and Kenya are pending SRC-004. Clinics' own business data is customer data. |
| Material privacy or security risk | yes | A leak of patients' health and nutrition records would harm the patients (data subjects), not only the clinic. |
| Contractual or compliance exposure | yes | Two jurisdictions from day one (Q-002), each with its own health and data rules (pending SRC-004); paid contracts with clinics (confirmed restated idea). |
| Safety impact | likely yes | A wrong nutrient calculation, missed allergy, or wrong meal plan for a patient with a medical condition could cause harm. Whether the product would give such advice is a Gate 2 scope question (PQ-07), so this is listed as likely, not certain. |
| Payments | likely yes | Clinics pay (confirmed restated idea). Whether the product itself takes payments is a Gate 3 choice; billing exposure exists either way. |
| Identity or authentication | likely yes | Clinic staff would need individual access to patient records; confirmed at Gate 2. |
| Irreversible production migration | no | Greenfield; nothing to migrate. |
| High scale or blast radius | unknown | Depends on clinic counts (pending SRC-003). |

Consequences the sponsor should hear before deciding (no recommendation to
narrow scope is made here; narrowing is the sponsor's decision):
- In this toolkit release, sensitive initiatives are fail-closed at handoff:
  discovery, requirements, and design can be completed, and a worth-it verdict
  can be reached, but authorizing the build handoff is refused
  (`sensitive_workflows=fail-closed` in `.discovery/pex.config`).
- The core trigger (patient health data) cannot be removed by narrowing scope
  without removing the product's clinical purpose.
- Sensitive design approval also needs the data owner's approval; the
  requester holds that capacity but has no field background (Q-003), which is
  why PQ-06 asks about human legal or privacy specialists.

## Proposed questions
Ranked by decision impact. Class, gate, owner, and due trigger are proposals for
the lead to record; none is answered here.

| PQ | Class | Gate | Question | Why it matters | Example answers | Answer owner | Due |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PQ-01 | blocking | 1 | What would make this "worth it" to you, and what is the most money and time you are willing to spend before deciding? | Without your own criteria, OUTCOME-001 has no target and no verdict can be judged; it also sets the spending guardrail. | "At least 30 paying clinics within 18 months"; "earn back what I spend within 2 years"; "spend no more than X before deciding"; "I mainly want to learn, profit is secondary". | sponsor | before framing (pex.sh frame) |
| PQ-02 | blocking | 1 | By when do you need the verdict, and is there anything that makes now the right time (or waiting costly)? | Sets the target date for OUTCOME-001 and the Urgency section. | "Within 1 month"; "no deadline"; "before a specific event or funding date". | sponsor | before framing (pex.sh frame) |
| PQ-03 | blocking | 1 | Profile: do you accept the recommended "sensitive" profile, knowing the build handoff is refused in this release, or do you want to discuss narrowing scope? | The profile sets review depth and decides whether this initiative can ever be handed to the building team in this release. | "Sensitive, verdict only for now"; "sensitive, and revisit when the toolkit allows handoff"; "explain narrowing options first". | sponsor | before framing (pex.sh profile) |
| PQ-04 | blocking | 2 | If the answer is "go", who would build, run, and support the product for clinics in two countries, and roughly what budget is available? | A solo requester without field or technical background affects feasibility, the cost side of the verdict, and who the operator and support stakeholders are. | "I would hire a developer"; "I would partner with a local company in each country"; "unknown, part of the verdict". | sponsor | before requirements approval |
| PQ-05 | blocking | 2 | Can you arrange short conversations with a few clinic owners or dietitians in Qatar and in Kenya before the verdict? | Without first-hand input, the current state and demand rest only on desk research, which caps confidence at low or medium and leaves the problem unconfirmed. | "Yes, I can reach some through friends"; "I can pay for introductions"; "no, desk research only and I accept lower confidence". | sponsor | before requirements approval |
| PQ-06 | blocking | 4 | Will you consult a human lawyer or privacy specialist in Qatar and in Kenya about patient health data before design approval? | The data owner and risk owner (both you) must judge legal residual risk in two countries; SRC-004 may show the law requires professional advice. Agent research informs but cannot replace that. | "Yes, both countries"; "only after a go verdict"; "decide after reading SRC-004". | data-owner | before design approval |
| PQ-07 | blocking | 2 | Which clinic tasks must the simpler product cover (for example patient assessment notes, meal-plan building with nutrient calculations, follow-up scheduling, invoicing), and should it ever give dietary advice or warnings itself? | Defines scope against SRC-001, decides the safety trigger, and is needed before any requirement can be written. | "Notes and meal plans only"; "everything except billing"; "decide after seeing SRC-001 and SRC-002". | product-owner | before requirements drafting |
| PQ-08 | blocking | 2 | Is the product used only by clinic staff, or do patients also use it themselves (for example to see their meal plan)? | Changes who the users are, what personal data is exposed, and the privacy scope. | "Staff only"; "patients can view their plan"; "not decided". | product-owner | before requirements drafting |
| PQ-09 | non-blocking | 2 | Do the target clinics see children or other patients who need a guardian to act for them? | Adds parents or guardians as affected stakeholders and may change consent rules (pending SRC-004). | "Yes, paediatric clients are common"; "adults only"; "unknown, ask clinics". | product-owner | before requirements approval |
| PQ-10 | non-blocking | 2 | Which languages must the product support in each country? | Affects scope, cost, and usability for staff and any patient-facing parts. | "English only"; "Arabic and English in Qatar, English and Swahili in Kenya"; "unknown, ask clinics". | product-owner | before requirements approval |
