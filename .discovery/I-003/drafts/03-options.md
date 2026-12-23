# Options analysis

> Author: system designer. Gate 3 for I-003, written from the approved
> requirements baseline v008
> (sha256:cecdf368f2512a59c90fccc81b0f3a488960f946b382772482a122eaa8046a78)
> and the evidence in `evidence/`. No DEC is decided yet. Decision drivers
> come first, technologies second. Each material choice is a
> `decisions/DEC-NNN.md` record; the lead proposes it with `pex.sh propose`,
> after which it is append-only (a revision is a new DEC naming the one it
> supersedes).
>
> Evidence note. The baseline's outside evidence is thin for technology:
> SRC-007 (platforms and scams, low) and SRC-008 (Kenyan law, low). Where an
> option relies on general technical knowledge, it is labelled "designer
> background knowledge, unverified and NOT evidence", and a bounded research
> question (RQ-) below is listed for the researcher. No such statement may be
> relied on at Gate 4 until it is cited as an SRC- record.

## In plain words, for komy
Six choices need your decision before the detailed design starts. In short:

1. **What people install (DEC-001).** One phone app for Android and iPhone,
   used by both landlords and renters, plus simple web pages so a shared
   listing opens in any browser. Landlords must film and measure with the
   phone camera inside the app, which a phone app does most reliably.
2. **Build or buy the core (DEC-002).** Have the building team write the
   core (listings, holds, strikes, support desk) and buy the everyday parts
   (payments, text-message codes, video storage, live video calls, maps).
   Your hold rules are too particular for ready-made marketplace software.
3. **Who holds the reservation money in Kenya (DEC-003).** A licensed
   payment company that collects by M-Pesa, keeps the fee, and pays the
   landlord or refunds the renter when the app tells it to. This must be
   checked by a Kenyan lawyer (RISK-004) and by a short research task before
   you commit.
4. **How rooms are measured (DEC-004).** Test, in real empty rooms, whether
   a phone can measure floor areas within 5% using the phone's augmented
   reality (the phone tracks its own movement and the floor while the lister
   taps the room corners). If the test fails, your own rule applies: tape
   measurement becomes the normal method.
5. **How the Qatar repository starts (DEC-005).** Copy the Kenya repository
   at a finished release, then let each grow on its own, so Qatar's still
   unknown rules never disturb Kenya.
6. **How a viewing check-in is proven (DEC-006).** Phone location, plus a
   short code the two people exchange when they meet, kept as extra proof
   for disputes. It does not change who gets the money in any situation.

Every recommendation is the agent's, with its confidence. The choice is
yours, and "none of these" is a valid answer.

## Decision drivers
Each driver names the requirement ids it comes from and why it separates the
paths. No technology is named here.

| # | Driver | From | Why it decides between paths |
| --- | --- | --- | --- |
| D1 | Tours and street clips are filmed only inside the app, never added from a stored file, each with filming date and location; 3 to 8 minutes, up to 12 for homes with more than 4 bedrooms | BR-001, FR-005, FR-007, NFR-002, VER-005, VER-006, VER-024 | Needs firm control of the camera and of where a video comes from; separates a phone app from a web page (DEC-001) |
| D2 | Floor area of every room, bathroom and balcony taken by the app camera, within 5% of the tape floor area; hand measurement labelled "measured by hand" where the phone cannot; hand measurement becomes normal if the Gate 3 test fails | BR-010, FR-008, FR-013, NFR-005, RISK-017, VER-007, VER-012, VER-039 (Q-048, Q-050, Q-060) | Decides the measuring method and which phones can be supported; the method may require a phone app (DEC-004, DEC-001) |
| D3 | The hold is a step-by-step state flow covering every timer combination, bound by komy's outcomes, with an automated test with a controlled clock for every path; one row per hold; precedence kept | BR-008, FR-020, FR-021, FR-029, FR-031, NFR-001, CON-007, RISK-020, VER-055, VER-056 | The core logic is particular to this product; ready-made marketplace software would have to bend to it, or it to the software (DEC-002) |
| D4 | Reservation fees held by a licensed payment provider, not the app, then paid only to the landlord's own account or refunded within 3 days on the app's instruction; one monthly subscription per lister | BR-007, BR-008, CON-004, FR-003, FR-021, FR-028, NFR-006, RISK-004, RISK-008, RISK-014, VER-043, VER-048 | Decides the payment route and whether komy's business ever holds renters' money (DEC-003) |
| D5 | Timed duties: lister answers in 12 hours, check-in within 30 minutes, 5 signing days, support decisions in 24 hours, 48 hours or 3 days; holds end within 5 minutes of the flow's moment | NFR-001, NFR-007, NFR-008, NFR-009, FR-029, CON-007 | People must be told promptly on their phones, and the server's clock, not the phone's, must decide (DEC-001, DEC-002) |
| D6 | Viewing presence is decided by the renter's check-in and the lister's "I'm here", each with phone location, within 30 minutes; how close counts is a Gate 3 detail; location can fail or be faked | FR-029, RISK-018, VER-044 (Q-057) | Decides how check-in is confirmed and what proof a dispute can use (DEC-006) |
| D7 | Sensitive data: lister IDs seen only by the approver and one named backup; exact address only after paying; deletion on komy's schedule; Kenya Data Protection Act duties to be confirmed; breach notice in 72 hours | BR-014, NFR-003, NFR-004, FR-025, FR-026, CON-002, CON-005, CON-006, RISK-006, RISK-007, RISK-013, VER-025, VER-035, VER-041 | Favours keeping IDs and personal data in stores komy controls; weighs against software that holds IDs in someone else's product (DEC-002) |
| D8 | Kenya and Qatar are two separate repositories; English and Swahili in Kenya, English and Arabic in Qatar (Arabic is written right to left); Qatar rules not yet researched | CON-001, BR-011, FR-027, RISK-010, VER-028, VER-032, VER-042 (Q-004, Q-022, Q-028) | Decides how the Qatar repository starts and how much is shared (DEC-005); the app must support both writing directions (DEC-001) |
| D9 | Renters browse without an account, share homes, and need only name and phone to reserve; renters distrust paying before viewing; 50 reservations a month by end of 2027 | BR-005, FR-012, FR-017, FR-019, OUTCOME-001, RISK-001, RISK-015, VER-011, VER-016 | Low effort for renters favours something that opens from a shared link without installing (DEC-001) |
| D10 | komy is solo, non-technical and works from an Android tablet; the building team is agent-based; who runs support and the budget are open | brief "Requester and context", CLAUDE.md, SRC-003, Q-012 | Penalises options that need many consoles, manual daily steps, or skills only a human developer has; whatever is built must be buildable and testable by agents in cloud sessions (all DECs) |
| D11 | Weak mobile signal is an open question; tours are long videos (3 to 12 minutes) uploaded from phones | Q-029, NFR-002, FR-005 | Favours resumable uploads and bought video storage; affects DEC-001 and DEC-002 |
| D12 | Data policy: no personal data in model context or artifacts; tests use made-up data; the measurement test uses real rooms with no people or personal belongings | MANIFEST data handling policy, SRC-004, VER-039 | Sets how the spikes are run and recorded (Spikes below) |
| D13 | Fee amounts and running budget are not set | Q-030, Q-012 | Cost can only be compared in kind (one-off, per month, per transaction), not in shillings; any bought service's prices must come from research |

## Paths considered
| Path | Considered? | Summary | Decision record |
| --- | --- | --- | --- |
| Do nothing | yes, and out | No app; renters keep using portals, social media and paid viewings with copied listings and pay-to-secure scams (SRC-007). Fails GOAL-001 and OUTCOME-001. Kept as each DEC's defer consequence | n/a (each DEC's Defer/status quo) |
| Process change | yes, partly in | Hand measurement by tape is komy's own fallback and possible normal method (Q-050, DEC-004 Option C). The support team's manual decisions (alerts, reports, disagreements) are already part of the requirements. A Kenyan specialist review before the payment route is fixed (Q-015, DEC-003) is a process step, not software. A manual "landlord pays renter back" route is out: CON-004 and FR-021 put the money with a licensed provider | DEC-003, DEC-004 |
| Reuse existing | yes, limited | No system exists for this product (greenfield, brief "Brownfield baseline"). komy's earlier Kenyan projects (I-001, I-002) offer working patterns, not code to share: a two-language catalogue with Swahili (I-001 DEC-008) and the habit of a separate deletion ledger. Their repository is for a different product and CON-001 asks for separate repositories, so it is not a starting point. Within I-003, the Qatar repository can reuse the Kenya one (DEC-005) | DEC-005 |
| Buy | yes, in for commodity parts | Payment collection, holding and payout (DEC-003); text-message codes for sign-up and tenant permission (FR-001, FR-019, FR-035); video storage and streaming for tours (D11); live video calls (FR-018); maps and travel time for the commute check (FR-015). Buying a whole rental-listing product is compared in DEC-002 and is out for the core because of D3 and D7. Buying 3D-tour capture (SRC-007 Q15 shows a vendor service at 48 to 72 hours per tour) is out: FR-005 requires the lister to film in the app | DEC-002, DEC-003 |
| Configure | yes, compared | A hosted marketplace builder configured for rentals, with custom code added for the hold flow, is DEC-002 Option B. Configuration of bought services (payment provider's marketplace settings, store listings for the app) is in under every option | DEC-002 |
| Build | yes, in for the core | The core: lister registration and approval queue, listings, guided filming and measuring in the app, holds as a tested state flow (CON-007), strikes, support desk, data deletion schedule, guardrail report. Built by the agent-based building team | DEC-001, DEC-002, DEC-004, DEC-006 |

Also considered and out, with the reason:
- A team check of every home before the first renter: komy chose renter
  checks and no team check (Q-019); changing it is a requirements reopen.
- AI used for something other than measurement (Q-013, still open): no
  requirement needs it; if komy answers Q-013 with a use, it becomes a new
  DEC. DEC-004 Option B is the only AI use compared here.
- Holding fees in komy's own bank account: contradicts CON-004 and raises
  RISK-004 directly; not viable within the baseline.

## Research questions (for the researcher, if the lead dispatches them)
Each is bounded, timeboxed and uses generic queries only (no owner, project or
personal details; Anthropic tools only, per the data handling policy).

- **RQ-001 (DEC-003; timebox 2 hours).** Which providers authorised by the
  Central Bank of Kenya can (a) collect a payment by M-Pesa, (b) keep it
  for up to about 8 days (3-day hold plus extensions plus 5 signing days)
  without paying it out, (c) then pay it to a third party's M-Pesa or bank
  account or refund the payer, on an instruction sent by software, and
  (d) take a monthly subscription? For each: where the money sits while
  held (provider's own regulated or trust account, or the merchant's
  account), published fees, refund and payout times, what a sole owner
  must provide to open an account, and whether a third-party payout needs
  the payee to register. Also: when a business uses Safaricom's own
  business paybill and payout services directly, whose account holds the
  money between collection and payout. Stop: at least two providers
  described from their own pages, plus the Safaricom answer.
- **RQ-002 (DEC-004, SPIKE-001; timebox 1.5 hours).** Published accuracy
  of phone augmented-reality measuring (Android and iPhone, with and
  without depth sensors) for wall lengths of 1 to 6 metres, in dim and small
  rooms; which Android phones support it, and what share of phones sold in
  Kenya do. Also published accuracy of floor-area estimates made from a
  walkthrough video by AI. Stop: at least two independent measurements or
  vendor specifications per method.
- **RQ-003 (DEC-001; timebox 2 hours).** For a solo owner: what it takes
  to publish and keep an app in the Google Play and Apple stores (accounts,
  fees, review times, identity checks, policies on location and camera use);
  which cross-platform app toolkits support in-app-only video recording,
  augmented-reality measuring, location and push notifications, and can be
  built and tested from a cloud Linux session; and whether a web page on
  Android Chrome and iPhone Safari can record video only from the live
  camera, read location, measure with augmented reality, and send
  notifications. Stop: official documentation for each point.
- **RQ-004 (DEC-002; timebox 1.5 hours).** Hosted marketplace builders
  for rentals: can they run a custom hold flow with its own timers, keep
  ID documents visible to only two staff, support Swahili and Arabic (right
  to left), work with a Kenyan payment provider, choose where data is
  hosted, and export all data on exit; what they cost per month. Stop: two
  products described from their own documentation.
- **RQ-005 (Gate 4; timebox 1 hour).** Kenya's rules on keeping personal
  data outside Kenya (the 2026 cross-border guidance note named in SRC-008
  but not read), so Gate 4 can choose where data is hosted. A Kenyan
  specialist still confirms (Q-015).

## Spikes
Each spike is timeboxed, has a result that can prove a recommendation wrong,
and follows D12: empty rooms, no people, no personal belongings, no
addresses or personal data in any record; results reported as numbers only.

| Spike | Question (falsifiable) | Timebox | Invalidates if false |
| --- | --- | --- | --- |
| SPIKE-001 Phone-camera room measurement (= VER-039) | On each test phone, does the augmented-reality method (DEC-004 Option A) give a floor area within 5% of the tape area (tape length times tape width, main rectangle) for at least the share of areas komy sets (PQ-82), and does it say "cannot measure" rather than show a wrong number where it fails? Sample: at least 30 areas in at least 5 empty homes, including at least 5 bathrooms, 5 balconies, 5 rooms under 6 square metres and 5 dim rooms; at least 3 Android phones from different price bands chosen from RQ-002 (plus an iPhone if PQ-85 says iPhones at launch). Option B (AI from the tour video) is run on the same rooms only if DEC-004 Option C is chosen | 5 working days: 3 for the building team's throwaway test app, 2 field days by the person named in PQ-83 | DEC-004 Option A (then komy's Q-050 rule: hand measurement becomes normal); DEC-001's reason for a phone app is weakened, not removed (D1, D5 still apply) |
| SPIKE-002 Web page camera and upload | On 3 typical Android phones in Chrome and one iPhone in Safari, can a web page record an 8-minute and a 12-minute tour only from the live camera (no file picker offered or accepted), stamp date and location, and finish a resumable upload on a slow connection (throttled to a weak mobile signal) without losing the recording? | 1 day | DEC-001 Option C (web app only); if it passes and SPIKE-001 fails, DEC-001 is re-presented with Option C as a serious candidate |
| SPIKE-003 Check-in location accuracy | At the entrance and inside at least 10 empty homes (combined with SPIKE-001 field days), how far is each test phone's reported location from the location recorded when the tour was filmed? Is there a distance that accepts at least 95% of genuine check-ins while rejecting a phone 500 metres away? | 0.5 day, within SPIKE-001's field days | DEC-006's rule for setting the check-in distance; if no distance separates them, DEC-006 goes back to komy with that result |

## Questions
Proposed for the lead to record and ask. Answer owner for each: komy, in the
capacity named.

| Id | Question | Class | Answer owner | Why it matters |
| --- | --- | --- | --- | --- |
| PQ-82 (proposed) | For SPIKE-001: what share of test areas must the phone camera measure within 5% of the tape floor area for the camera to become the normal method? For example "all of them", "at least 19 in 20, and none worse than 10%", or "at least 9 in 10, with the rest flagged for tape" | blocking for DEC-004 (Gate 3) | risk-owner | NFR-005 says every shown area is within 5%; no phone method is likely to be perfect, so the pass line is komy's call, not the designer's. Without it, the spike has no verdict |
| PQ-83 (proposed) | Who will carry out the measuring test in Kenya (SPIKE-001, SPIKE-003): which person, with which phones, in which empty homes, and in which week? The building team can make the test app, but someone must hold the phones and the tape in real rooms | blocking for SPIKE-001 (Gate 3) | delivery-rep | VER-039 needs real rooms; komy works from a tablet and may not be in Kenya; the timebox cannot start without a person |
| PQ-84 (proposed) | Before choosing who holds the reservation money (DEC-003), will you have a Kenyan payments lawyer confirm the route (part of Q-015), or decide on the agent's recommendation now and accept that RISK-004 stays open until a lawyer confirms before launch? | blocking for DEC-003 (Gate 3) | sponsor | CON-004 and RISK-004 both say "lawyer to confirm"; a wrong route may need Central Bank authorisation (SRC-008, low) and a rebuild of the payment part |
| PQ-85 (proposed) | At launch, must the app work on iPhones as well as Android phones, or is Android first acceptable? | non-blocking (before Gate 4 approval) | product-owner | Changes test phones, store accounts and cost in DEC-001 and SPIKE-001; the recommendation builds both from one codebase either way |
| Q-012 (recorded, open) | Who runs and supports the service, and the monthly budget | non-blocking; needed before Gate 4 cost and operations design | sponsor | DEC-002 and DEC-003 running costs are per month or per payment |
| Q-015 (recorded, open) | Kenyan legal or privacy specialist, and when | non-blocking in the register; PQ-84 asks whether it becomes a precondition for DEC-003 | sponsor | RISK-004, RISK-005, RISK-006, CON-004, CON-006 |
| Q-029 (recorded, open) | Weak signal, tour start speed, allowed downtime | non-blocking; needed before Gate 4 capacity design | product-owner | D11; SPIKE-002 measures upload on a slow connection either way |
| Q-043 (recorded, open) | Failed or reversed payments, outages, subscription grace period | non-blocking; needed before Gate 4 hold flow (row E16) | product-owner | DEC-003's provider must report failed and reversed payments; E16 stays excluded until answered |
| Q-013 (recorded, open) | Which part of the problem AI should help with | non-blocking | product-owner | Only DEC-004 Option B uses AI; another answer would be a new DEC |
| Q-080 (recorded, open, Gate 4) | Timing corners of the hold flow | Gate 4 input, not decided here | architect / product-owner | Designed at Gate 4 under CON-007; no Gate 3 option depends on it |

## Decision records
| DEC | Choice | Owner | Recommendation (agent's, with confidence) |
| --- | --- | --- | --- |
| DEC-001 | What people install: phone app, web app, or both | product-owner | One app for Android and iPhone from one codebase, for listers and renters, plus public web pages for browsing and shared links; reserving and filming in the app (medium) |
| DEC-002 | Build or buy the marketplace core | architect | Build the core with the agent team on managed hosting; buy the commodity parts (payments, text-message codes, video, live calls, maps) (medium) |
| DEC-003 | Who holds the reservation fee in Kenya, and how it is paid out or refunded | sponsor | A Central Bank-authorised payment provider that collects by M-Pesa, holds the fee in its own regulated account and pays out or refunds on the app's instruction; chosen only after RQ-001, and confirmed by a Kenyan lawyer before launch (low) |
| DEC-004 | How the app camera measures floor areas, and the test that decides it | risk-owner | Phone augmented reality with the lister tapping room corners, tested in SPIKE-001 against komy's pass line (PQ-82); hand measurement built in every case (low) |
| DEC-005 | How the Qatar repository relates to the Kenya one | sponsor | Start Qatar as a copy of a finished Kenya release, then let each grow separately; keep country-specific parts of Kenya in clearly marked places (medium) |
| DEC-006 | How a viewing check-in is confirmed | product-owner | Phone location within a distance set from SPIKE-003, plus a short code exchanged in person and kept as extra proof for disputes; the code never changes an outcome by itself (medium) |

How the recommendations fit together: DEC-001 Option A gives the app the
camera, augmented-reality and location access that DEC-004 Option A and
DEC-006 need. If SPIKE-001 fails, DEC-004 falls back to komy's hand
measurement rule, and DEC-001 is re-checked against SPIKE-002 (a web-only
app becomes more attractive). DEC-002 Option A keeps the hold flow
(CON-007) in code the building team writes and tests path by path; the
payment provider of DEC-003 is one of the bought parts and is reached
through one narrow connection, so a provider change later touches one
place. DEC-005 copies whatever DEC-001 to DEC-004 produce in Kenya.

## Notes for Gate 4 (no decision needed now)
- The hold state flow (CON-007, VER-056) and the ten timing corners
  (Q-080) are designed at Gate 4; every DEC here leaves that flow on the
  server, decided by the server's clock (D5).
- Where data is hosted (Kenya Data Protection Act, CON-002, RQ-005), the
  database, and how ID documents are kept so only two people can open them
  (NFR-003) are Gate 4 choices, compared there against alternatives with
  exit cost.
- Qatar's payment route waits for RN-05 (RISK-010); DEC-003 covers Kenya
  only. DEC-005 records that Qatar's payment part is expected to differ.
- Right-to-left layout for Arabic (FR-027) must be supported by whatever
  app toolkit DEC-001 leads to; checked in RQ-003.

## Readiness for options review
- Ready to propose now: DEC-001, DEC-002, DEC-005, DEC-006.
- Ready to propose now, but best presented after the named input: DEC-003
  after RQ-001 and komy's answer to PQ-84; DEC-004 with PQ-82 and PQ-83
  asked at the same time, since the spike cannot run without them.
- Before Gate 4 approval: SPIKE-001 to SPIKE-003 done and recorded as
  evidence; RQ-001 to RQ-005 done; PQ-85, Q-012, Q-029 and Q-043 answered.
