# Initiative brief

> Author: business analyst. Gate 1 framing draft (2026-12-03, reworked the
> same day after the sponsor answered Q-004..Q-007 and recorded the profile);
> frozen into the requirements bundle later. Every statement traces to the
> requester's recorded answers (MANIFEST Q-001..Q-007, the confirmed restated
> idea, and the recorded profile), a cited
> SRC- record, or an explicit `unknown` with a proposed question (PQ-NN, listed
> at the end; the lead assigns real Q- ids when recording them). Researcher
> analysis inside SRC- records is quoted as analysis, not as fact.

## Requester and context
- One requester, working alone on a personal project. They hold all six
  capacities (sponsor, product-owner, architect, data-owner, risk-owner,
  delivery-rep), each recorded with a receipt in MANIFEST.md on 2026-12-03.
- They have no background or contacts in healthcare or nutrition (Q-003,
  answered "none"). There is no first-hand knowledge of how clinics work, and
  the sponsor cannot arrange conversations with clinic owners or dietitians
  before the verdict; they accept lower confidence from desk research (Q-007).
- Why they are doing it: "mainly learning". The most money they will spend
  before deciding is USD 1,000 (Q-004). There is no deadline (Q-006).
- What they brought: the name of an existing product, Menu Logistics
  (menulogistics.com), described as a hospital clinical-dietetics workbench
  plus food-service automation; and a summary written by a third-party AI
  tool listing claimed benefits and suggesting the Gulf (GCC). That summary is
  treated as unverified claims; SRC-001 checked them (see below).
- What they want from this initiative: a "worth it or not" verdict
  (confirmed restated idea, 2026-12-03).

## Problem
Original idea, in the requester's words (restated idea they confirmed on
2026-12-03): is a simpler, cheaper version of a Menu Logistics-style product
worth building for small clinics, with the clinic paying for it?

Reframed with the recorded answers applied:
- For: small private nutrition clinics where a dietitian sees patients;
  kitchen and food-service side excluded (Q-001).
- Where: Qatar and Kenya, both from day one (Q-002).
- Who pays: the clinic (confirmed restated idea).
- The angle: local language, local foods and local payments, not price
  (Q-005). This replaces "simpler and cheaper"; SRC-002 (medium) had found
  existing tools already at about USD 19 to 69 a month and that "price alone
  is unlikely to be the gap".
- Why: mainly learning (Q-004).
- Needed: a go or no-go verdict reached from desk research, spending at most
  USD 1,000 before deciding (Q-004), with no deadline (Q-006) and no clinic
  conversations (Q-007).

Problem statement for the sponsor to confirm: is a clinic-paid tool for small
private nutrition clinics in Qatar and Kenya, set apart by local language,
local foods and local payments rather than price, worth building? The sponsor
wants mainly to learn, will spend at most USD 1,000 before deciding, has no
deadline, and accepts the lower confidence of desk research without talking
to clinics.

What is not yet known, so cannot be stated as the problem:
- what actually goes wrong for these clinics today, how often, and how anyone
  knows. No source measures it, and no clinic will be asked before the
  verdict (Q-007; SRC-002 says whether clinics feel any gap "is not shown by
  this evidence");
- whether clinics want the local combination. SRC-002 found no product that
  combines dietitian workflows, Arabic or Swahili, local food databases and
  local payments (M-Pesa in Kenya), but states that clinic demand for it is
  not shown. With no clinic conversations, this stays at desk-research
  confidence (Q-007);
- which languages, foods and payment methods count as "local" in each
  country (languages: PQ-10; foods and payments: PQ-11).
The local gap is a gap in what is offered, not yet a confirmed problem that
clinics feel.

## Current state and evidence
Four researcher records exist as of 2026-12-03. All four researchers could not
open primary pages directly (network limits) and worked from search-result
excerpts, which caps confidence.

| Area | Record | Confidence | What it supports for framing |
| --- | --- | --- | --- |
| Reference product | SRC-001 | low | Menu Logistics is a dietitian-facing clinical documentation tool built on the Nutrition Care Process, with separate meal-ordering and kitchen modules. Every audience signal points to acute-care hospitals. No evidence found that it serves outpatient or small clinics (unknown, not "no"). No public price found. |
| Competitors | SRC-002 | medium | Global dietitian tools (Nutrium, Practice Better, Healthie, Carepatron and others) cover notes, meal plans, booking, messaging and client apps at about USD 19 to 155 a month. None of the three leaders shows Arabic or Swahili; no product found combines dietitian workflows, Arabic or Swahili, local food databases, and local payments (M-Pesa in Kenya). Whether clinics want that combination is not shown. |
| Demand | SRC-003 | low | Licensing is clear: Qatar MOPH licenses dietitians and diet centres; Kenya KNDI registers nutritionists and dietitians. Kenya has roughly 10,000 to 15,500 registered professionals (conflicting counts). Qatar dietitian count: unknown. No count of private nutrition clinics in either country. Strong diet-related demand drivers (Qatar adult diabetes 24.6%, IDF 2024). Clinic counts and revenue ceilings in SRC-003 are the researcher's assumptions, not findings, and the researcher calls both ceilings "small". |
| Data and health law | SRC-004 | medium | Qatar: health data is a special category needing a permit to process, with fines reported up to QAR 5 million; an MOPH directive requires health data to be hosted inside Qatar (whether it binds private nutrition clinics is unconfirmed). Kenya: health data is sensitive; clinics and very likely the software provider must register with the ODPC; health facilities must use a Digital Health Agency-certified solution connected to the national exchange, which the researcher calls "the largest effort item found". A human lawyer is needed in each country. |

The requester-pasted AI summary's claims, as checked by SRC-001:
1. Reduced length of stay: vendor statement only, phrased as a goal; no study of the software found. Unverified.
2. More reimbursement: found only in vendor-affiliated posts; mainly a hospital coding mechanism unlikely to carry over to outpatient clinics in Qatar or Kenya (researcher analysis, not researched further). Unverified.
3. Fewer readmissions: vendor statement only. Unverified.
4. Dietitian productivity: a 2019 vendor white paper says "up to 25%", with no method shown. Unverified.
5. GCC suitability: SRC-001 found an unnamed "Middle East" deployment claim; no named client or country. Says nothing about Kenya.
None of these claims may be used as a reason for the verdict unless a later
source supports it (OUTCOME-001 guardrail).

What happens today inside a target clinic (how dietitians record
assessments, build meal plans, follow up, and bill): unknown. SRC-002 lists
what clinics could use, not what they do use; SRC-003 found no survey of
clinic software spending in either country. No clinic will be asked before
the verdict (Q-007), so this stays unknown at framing.

Evidence that bears on a recorded answer: SRC-004 suggests two separate
deployments (Qatar in-country hosting; Kenya certification and national
exchange), which affects the cost of the "both from day one" choice (Q-002).
The analyst does not reopen Q-002; the lead may offer the sponsor the option
to reopen it.

## Brownfield baseline
Not applicable: greenfield. No execution repository is recorded
(MANIFEST Repository: Execution-repository unset), and nothing exists to
inspect.

## Affected users and stakeholders
Roles only; nobody below has been consulted, and nothing here says what they
would want. Full map is in `01-stakeholders.md`.

- Decision authority: the requester holds all six capacities (MANIFEST
  Capacities, 2026-12-03). No capacity is unassigned.
- Would use it: dietitians or nutritionists in small private clinics in Qatar
  and Kenya (Q-001, Q-002); possibly front-desk staff (SRC-003 assumes 1 to 3
  dietitians "sometimes with a front-desk person"; unmeasured; PQ-08).
- Would pay: clinic owners or managers (confirmed restated idea).
- Data is about them: the clinics' patients (data subjects). Whether patients
  use the product directly is unknown (PQ-08); competitors all offer client
  apps (SRC-002). Children's data is a special category in Qatar (SRC-004);
  whether target clinics see children is unknown (PQ-09).
- Could stop it or set conditions (SRC-003, SRC-004): Qatar MOPH (practitioner
  and facility licensing, hosting directive); Qatar's personal-data permit
  authority (name conflicts across sources); Kenya ODPC; Kenya Digital Health
  Agency; KNDI; Kenya Pharmacy and Poisons Board if the software counts as a
  medical device.
- Others possibly affected: whoever builds, hosts, and supports the product
  (unknown; PQ-04); payment counterparties (SRC-002 notes card-payment limits
  in both countries and M-Pesa in Kenya); Kenya's SHA, named in SRC-004 for
  provider systems; Menu Logistics as the reference product's owner (SRC-001).

## Urgency
Low: no deadline (Q-006). Asked whether anything makes now the right time or
waiting costly, the sponsor answered "no deadline" and named no reason. The
purpose is mainly learning (Q-004). One external date is noted for context only:
SRC-004 reports (weak signal) that Kenyan private health facilities were
expected to move to certified systems around September to October 2026.

## Non-goals
Confirmed by the requester:
- Kitchen, meal production, and food-service automation (Q-001: "kitchen side
  excluded").
- Hospitals and large facilities; the target is small private nutrition
  clinics (Q-001).
- Markets other than Qatar and Kenya at launch, including the wider GCC that
  the AI summary suggested (Q-002).
- Charging patients directly; the clinic is the payer (confirmed restated
  idea).

Following from the recorded data handling policy (MANIFEST, 2026-12-03):
- Collecting, pasting, or storing any real patient data, payment data,
  credentials, or other personal data during discovery. Such values are
  replaced with `[REDACTED:<category>]`.

Following from the sponsor's answers (Q-004, Q-005, Q-007):
- Spending more than USD 1,000 before the verdict (Q-004).
- Competing mainly on price (Q-005: "not price").
- Conversations with clinic owners or dietitians before the verdict: the
  sponsor cannot arrange them and accepts lower confidence (Q-007).

Proposed by the analyst, awaiting the sponsor's confirmation when the framing
is confirmed:
- Building, selling, or committing money to the product beyond the USD 1,000
  pre-verdict limit before the sponsor records the go/no-go verdict.

## GOAL-001 - Reach an evidence-based worth-it verdict
Owning-gate: 1
Statement: The requester decides, on cited desk-research evidence rather than unverified claims, whether a clinic-paid nutrition-clinic product (clinical side only, no kitchen), set apart by local language, local foods and local payments rather than price, is worth building for small private nutrition clinics in Qatar and Kenya; the requester's purpose is mainly learning.
Source: requester (confirmed restated idea 2026-12-03; Q-001, Q-002, Q-004, Q-005, Q-007)

## OUTCOME-001 - Go/no-go recorded against the sponsor's own criteria
Owning-gate: 1
Links: GOAL-001
Metric: Whether the sponsor records a go or no-go verdict, with the reason, judged against the sponsor's stated purpose, "mainly learning" (Q-004), with each evidence area (reference product, competitors, demand, data law) covered by a cited SRC- record for both Qatar and Kenya, at desk-research confidence, which the sponsor accepts (Q-007).
Baseline: On 2026-12-03 no verdict; worth-it purpose stated as mainly learning, with no revenue or profit threshold given (Q-004); four records exist, SRC-001 low, SRC-002 medium, SRC-003 low, SRC-004 medium; Qatar dietitian count, clinic counts in both countries, what clinics use and pay today, and whether clinics want the local angle (Q-005) are unknown (SRC-002, SRC-003).
Target: Verdict recorded with no deadline (Q-006), with all four evidence areas covered for both countries from desk research (Q-007), and total money spent before the verdict at or under USD 1,000 (Q-004).
Guardrail: Money spent before the verdict never exceeds USD 1,000 (Q-004); no real patient or other personal data enters any artifact (data handling policy, MANIFEST 2026-12-03); no unverified claim from the AI summary is a reason for the verdict unless an SRC- record supports it; low-confidence findings are labelled as such in the verdict, never presented as clinic-confirmed (analyst proposal following Q-007, for the sponsor to confirm with the framing).

## Profile
Recorded profile: **sensitive**, decided by the sponsor (MANIFEST Profile,
triggers regulated-data, customer-data, compliance, security-privacy; receipt
user-turn:2026-12-03 "5: sensitive then yes"). The table below is the
evidence the analyst offered for that decision.

| Trigger | Present? | Basis |
| --- | --- | --- |
| Regulated or customer data | yes | The product records a dietitian's clinical work about patients (Q-001). SRC-004: health data is "special nature" data needing a processing permit in Qatar and "sensitive personal data" in Kenya. |
| Contractual or compliance exposure | yes | Two jurisdictions from day one (Q-002). SRC-004: Qatar permit and in-country hosting directive; Kenya ODPC registration and likely Digital Health Agency certification; fines reported up to QAR 5 million. |
| Material privacy or security risk | yes | A leak of patients' health records harms the patients, not only the clinic; regulators can fine (SRC-004). |
| Safety impact | likely yes | A wrong nutrient calculation, missed allergy, or wrong plan for a patient with a medical condition could cause harm. SRC-004 notes medical-device status could change if the product adds automated diet prescriptions. Depends on scope (PQ-07). |
| Payments | likely yes | Clinics pay (confirmed restated idea); SRC-002 notes card-payment limits and M-Pesa use. Whether the product takes payments is a Gate 3 choice. |
| Identity or authentication | likely yes | Clinic staff need individual access to patient records; confirmed at Gate 2. |
| Irreversible production migration | no | Greenfield. |
| High scale or blast radius | unknown | Clinic counts unknown (SRC-003); the researcher's assumed ranges are small. |

Consequences of the sensitive profile (narrowing scope is the sponsor's
decision; none is recommended here):
- In this toolkit release, sensitive initiatives are fail-closed at handoff:
  discovery, requirements, design, and the worth-it verdict can all be
  completed, but authorizing the build handoff is refused
  (`sensitive_workflows=fail-closed`, `.discovery/pex.config`).
- The core trigger (patient health data) cannot be removed by narrowing scope
  without removing the product's clinical purpose.
- Sensitive design approval also needs the data owner, who is the requester.
  SRC-004 states a human lawyer is needed in each country (PQ-06); the lead
  decides whether to record that with `pex.sh specialist require`.

## Proposed questions
Ranked by decision impact. Class, gate, owner, and due trigger are proposals
for the lead to record. PQ-01, PQ-02, PQ-03 and PQ-05 are resolved by the
sponsor's recorded answers (State column); the others stay open. Example
answers that mention asking clinics are not available before the verdict
(Q-007).

| PQ | State | Class | Gate | Question | Why it matters | Example answers | Answer owner | Due |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PQ-01 | resolved as Q-004: "mainly learning, max USD 1,000 spent before deciding" | blocking | 1 | What would make this "worth it" to you, how sure do the facts need to be, and what is the most money and time you will spend before deciding? | Without your criteria OUTCOME-001 has no target, no verdict can be judged, and there is no spending guardrail. SRC-003's rough revenue ranges are small, so the threshold decides a lot. | "At least USD 50,000 a year within 3 years"; "cover my costs within 2 years"; "spend at most a set amount before deciding"; "medium confidence is enough"; "mainly to learn". | sponsor | before framing (pex.sh frame) |
| PQ-02 | resolved as Q-005: "local language, local foods and local payments, not price" | blocking | 1 | Existing tools already cost about USD 19 to 69 a month (SRC-002). Is "cheaper and simpler" still the idea, or is the real angle something else, such as Arabic or Swahili, local foods, or local payments like M-Pesa? | Decides what problem the verdict is about; the original framing may not hold. | "Still cheaper"; "local language and foods"; "local payments"; "I don't know, help me test which matters to clinics". | sponsor | before framing (pex.sh frame) |
| PQ-03 | resolved as Q-006: "no deadline" | blocking | 1 | By when do you need the verdict, and does anything make now the right time or waiting costly? | Sets OUTCOME-001's date and the Urgency section. | "Within 1 month"; "no deadline"; "before a funding date". | sponsor | before framing (pex.sh frame) |
| PQ-04 | open | blocking | 2 | If "go", who would build, host, and support the product in two countries, and roughly what budget is available? SRC-004 suggests a separate setup per country plus local legal advice. | Feasibility and the cost side of the verdict; names the operator and support stakeholders. The USD 1,000 in Q-004 is the pre-verdict limit, not a build budget. | "I would hire a developer"; "partner with a local firm in each country"; "unknown, part of the verdict". | sponsor | before requirements approval |
| PQ-05 | resolved as Q-007: "no, cannot arrange clinic conversations, accepts lower confidence from desk research" | blocking | 2 | Can you arrange short conversations with a few clinic owners or dietitians in Qatar and in Kenya before the verdict? | No source shows what clinics use, pay, or struggle with today (SRC-002, SRC-003); desk research alone keeps demand at low confidence. | "Yes, through friends"; "I can pay for introductions"; "no, accept lower confidence". | sponsor | before requirements approval |
| PQ-06 | open | blocking | 2 | Will you consult a human lawyer in Qatar and in Kenya on the points SRC-004 lists (Qatar permit and hosting; Kenya certification, hosting, and registration) before the verdict, or only after a "go"? | SRC-004 says a lawyer is needed in each country; Kenya certification may be the largest cost and could change the verdict. You hold data-owner and risk-owner. Any legal fees before the verdict count against the USD 1,000 limit (Q-004). | "Before the verdict"; "only after go"; "only for Kenya first". | data-owner | before requirements approval |
| PQ-07 | open | blocking | 2 | Which clinic tasks must the product cover (assessment notes, meal plans with nutrient calculations, follow-ups, booking, invoicing), and should it ever give dietary advice or warnings itself? | Sets scope against SRC-001 and SRC-002, decides the safety trigger, and may decide medical-device status (SRC-004). | "Notes and meal plans only"; "everything competitors offer"; "decide after a clinic conversation". | product-owner | before requirements drafting |
| PQ-08 | open | blocking | 2 | Staff only, or do patients also use it (for example to see their meal plan)? | Changes users, exposed personal data, and privacy scope; all leading competitors offer client apps (SRC-002). | "Staff only"; "patients can view plans"; "not decided". | product-owner | before requirements drafting |
| PQ-09 | open | non-blocking | 2 | Do target clinics see children or other patients who need a guardian? | Children's data is a special category in Qatar (SRC-004); adds guardians as stakeholders. | "Yes, often"; "adults only"; "unknown, ask clinics". | product-owner | before requirements approval |
| PQ-10 | open | non-blocking | 2 | Which languages must the product support in each country? | SRC-002 found no leader with Arabic or Swahili; affects scope and cost. Local language is part of the chosen angle (Q-005). | "English only"; "Arabic and English in Qatar, English and Swahili in Kenya"; "ask clinics". | product-owner | before requirements approval |
| PQ-11 | open (new) | non-blocking | 2 | Which local foods and which local payment methods must the product handle in each country? | Local foods and local payments are part of the chosen angle (Q-005); SRC-002 names local food databases and M-Pesa in Kenya, but nothing yet defines what "local" covers in Qatar or beyond M-Pesa. | "Kenyan and Qatari staple foods; M-Pesa only"; "M-Pesa in Kenya, cards in Qatar"; "decide from desk research". | product-owner | before requirements approval |
