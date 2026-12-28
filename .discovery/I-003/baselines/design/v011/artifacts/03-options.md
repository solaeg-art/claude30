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
>
> Research update (2026-12-23). RQ-001 to RQ-004 are now recorded:
> SRC-025 (RQ-001 Kenya payments, low), SRC-026 (RQ-002 measuring, low),
> SRC-027 (RQ-003 stores, toolkits, web camera, medium) and SRC-028 (RQ-004
> marketplace builders, low). Most official pages could not be opened from
> the research session, so most quotations are search-tool extracts. DEC-002,
> DEC-003 and DEC-004 now cite them; no recommendation changed, and no
> confidence was raised. DEC-001, DEC-005 and DEC-006 are already proposed
> and cannot be edited; what SRC-027 means for DEC-001 is set out under
> "Research findings against DEC-001" below for the lead to route.
>
> Direction update after Q-146 (2026-12-28). Baseline: requirements v017
> (sha256:cf8935b3bf6b96300a27f0318e071dcc9250df93bef36fcac5de1ed8d30164c1),
> approved by komy. komy dropped camera measuring (Q-146, SRC-041): every
> size is measured by tape, typed in and labelled "measured by hand", and the
> 5% rule applies to typed-in sizes (Q-149, reading R-34). SPIKE-001 is never
> run; SPIKE-003 (check-in distance) stays. Review finding F-059
> (reviews/requirements-014.md) found that DEC-010 and DEC-011 make SPIKE-001
> a condition before anything real, so the live service could never open.
> Three new records are proposed so that no decided record depends on
> SPIKE-001 or camera measuring:
> - DEC-015 (risk-owner) supersedes DEC-012, which superseded DEC-010: what
>   replaces the measuring trial in the "nothing real until" condition; also
>   the record Q-116 asked for (Q-151).
> - DEC-016 (product-owner) supersedes DEC-013, which superseded DEC-011:
>   the same check-in method, with the condition restated without SPIKE-001.
> - DEC-015 and DEC-016 re-file DEC-012 and DEC-013 with the same content
>   and options, at komy's request ("Re-file them"), because their option
>   headings contained semicolons and could not be decided.
> - DEC-014 (product-owner) supersedes DEC-001: the phone app restated
>   without camera measuring as a reason and without native measuring code.
> DEC-003, DEC-005, DEC-007, DEC-008 and DEC-009 are not affected (DEC-009
> already made SPIKE-002 alone the trigger for showing the install choice
> again). The Gate 3 text below is kept as written where it records history;
> the sections marked "Q-146" carry the current direction. Gate 4 drafts are
> not yet redone.

## Now, after Q-146, in plain words, for komy
Three choices need your decision again, because the measuring test is gone:

1. **What replaces the measuring test before anything real (DEC-015,
   risk-owner).** Recommended: nothing. Sizes are typed in by hand as you
   chose, guarded by the label, the 5% rule, the renter's check at the
   viewing and strikes. Nothing checks sizes before launch, so the risk that
   sizes are wrong or inflated (RISK-017) stays for you to accept, and the
   after-launch tape sample (Q-150) still needs numbers. Alternatives: a
   short hand-measuring check on the check-in test day, or a tape check of
   pilot listings before real fees.
2. **The check-in rule and the "nothing real until" list (DEC-016,
   product-owner).** Recommended: the same check-in method; nothing real
   until the check-in test passes and the payment company confirms in
   writing. Alternative: let the no-money pilot start before the payment
   company answers.
3. **What people install (DEC-014, product-owner).** Recommended: still the
   phone app plus web pages, without any measuring code. Alternative: a web
   app for everyone, only if the web-page test (SPIKE-002) passes first.

## In plain words, for komy (Gate 3 as first written)
Six choices need your decision before the detailed design starts. In short:

1. **What people install (DEC-001).** One phone app for Android and iPhone,
   used by both landlords and renters, plus simple web pages so a shared
   listing opens in any browser. Landlords must film and measure with the
   phone camera inside the app, which a phone app does most reliably.
2. **Build or buy the core (DEC-002).** Have the building team write the
   core (listings, holds, strikes, support desk) and buy the everyday parts
   (payments, text-message codes, video storage, live video calls, maps).
   Your hold rules are too particular for ready-made marketplace software.
   Research found one such product with timers, but not one that keeps IDs
   to two people, writes Arabic right to left, or works with a Kenyan
   payment company without extra code.
3. **Who holds the reservation money in Kenya (DEC-003).** A licensed
   payment company that collects by M-Pesa, keeps the fee, and pays the
   landlord or refunds the renter when the app tells it to. Research has not
   yet found a company that clearly does the "keeps it for about 8 days"
   part, and confirmed that Safaricom's own business service would leave
   the money in your account. Before a company is picked, it should confirm
   this in writing, and a Kenyan lawyer should check it (RISK-004).
4. **How rooms are measured (DEC-004).** Test, in real empty rooms, whether
   a phone can measure floor areas within 5% using the phone's augmented
   reality (the phone tracks its own movement and the floor while the lister
   taps the room corners). Published tests suggest about 1% error on good
   phones, but nobody has measured dim small rooms or cheap phones common in
   Kenya. If the test fails, your own rule applies: tape measurement becomes
   the normal method.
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

Amendment note (2026-12-24). Requirements v013 (approved by komy after the
Q-099 reopening) replaces v008 as the baseline. D4, D5, D6 and D11 now cite
the ids v013 added or changed, and D14 is new (CON-008). Whether the decided
direction still stands is put to komy in DEC-009.

| # | Driver | From | Why it decides between paths |
| --- | --- | --- | --- |
| D1 | Tours and street clips are filmed only inside the app, never added from a stored file, each with filming date and location; 3 to 8 minutes, up to 12 for homes with more than 4 bedrooms | BR-001, FR-005, FR-007, NFR-002, VER-005, VER-006, VER-024 | Needs firm control of the camera and of where a video comes from; separates a phone app from a web page (DEC-001) |
| D2 | Since v017 (Q-146): floor area of every room, bathroom and balcony measured by tape, typed in during registration and labelled "measured by hand"; no camera measuring; each shown size within 5% of the tape floor area (R-34, Q-149); nothing checks sizes before launch, only renters' tape checks at viewings, mismatch alerts and an after-launch sample whose size is open (Q-150); RISK-017 open, Residual: yes. (Until v015: camera measuring with a hand fallback.) | BR-010, FR-008, FR-013, NFR-005, RISK-017, VER-007, VER-012, VER-039 (Q-050, Q-060, Q-146, Q-149) | No longer decides a measuring technology or which phones are supported; decides what, if anything, checks sizes before anything real (DEC-015), and removes measuring as a reason for a phone app (DEC-014) |
| D3 | The hold is a step-by-step state flow covering every timer combination, bound by komy's outcomes, with an automated test with a controlled clock for every path; one row per hold; precedence kept | BR-008, FR-020, FR-021, FR-029, FR-031, NFR-001, CON-007, RISK-020, VER-055, VER-056 | The core logic is particular to this product; ready-made marketplace software would have to bend to it, or it to the software (DEC-002) |
| D4 | Reservation fees held by a licensed payment provider, not the app, then paid only to the landlord's own account or refunded within 3 days on the app's instruction; one monthly subscription per lister with 7 days' grace; since v013: a payment not confirmed by the provider in 10 minutes starts no hold and a later confirmation is refunded automatically (E16 (a)), a reversal during a hold ends it (E16 (b)), landlord money in E5 and E13 waits 24 hours, and the longest hold grows by the 24-hour no-show wait and any outage time | BR-007, BR-008, CON-004, FR-003, FR-021, FR-028, NFR-006, RISK-004, RISK-008, RISK-014, VER-043, VER-048 (Q-090, Q-093, Q-098, Q-103) | Decides the payment route and whether komy's business ever holds renters' money (DEC-003); the provider must confirm or fail a payment in 10 minutes, report reversals, and hold a fee for the flow's longest hold (DEC-009) |
| D5 | Timed duties: lister answers in 12 hours, check-in within 30 minutes, 5 signing days, support decisions in 24 hours, 48 hours or 3 days; since v013 also 10 minutes for payment confirmation, 24 hours for landlord money in E5 and E13, 24 hours for a check-in made without signal, and every hold deadline inside an outage moves later by the outage's length (E16 (c)); holds end within 5 minutes of the flow's moment | NFR-001, NFR-007, NFR-008, NFR-009, NFR-011, FR-021, FR-029, CON-007 (Q-090, Q-093, Q-101) | People must be told promptly on their phones, and the server's clock, not the phone's, must decide; outages must be recorded so deadlines can move (DEC-001, DEC-007) |
| D6 | Viewing presence is decided by the renter's check-in and the lister's "I'm here", each with phone location, within 30 minutes; how close counts is a Gate 3 detail; location can fail or be faked; since v013 a check-in made without signal counts only if it carries the in-person code and reaches the server within 24 hours of the check-in window closing, E5 and E7 are not final until then, and the home stays held meanwhile | FR-029, BR-008, RISK-018, VER-044 (Q-057, Q-095, Q-097, Q-100, Q-101, Q-103) | Decides how check-in is confirmed and what proof a dispute can use; the in-person code now also decides whether an offline check-in counts (DEC-006, DEC-009) |
| D7 | Sensitive data: lister IDs seen only by the approver and one named backup; exact address only after paying; deletion on komy's schedule; Kenya Data Protection Act duties to be confirmed; breach notice in 72 hours | BR-014, NFR-003, NFR-004, FR-025, FR-026, CON-002, CON-005, CON-006, RISK-006, RISK-007, RISK-013, VER-025, VER-035, VER-041 | Favours keeping IDs and personal data in stores komy controls; weighs against software that holds IDs in someone else's product (DEC-002) |
| D8 | Kenya and Qatar are two separate repositories; English and Swahili in Kenya, English and Arabic in Qatar (Arabic is written right to left); Qatar rules not yet researched | CON-001, BR-011, FR-027, RISK-010, VER-028, VER-032, VER-042 (Q-004, Q-022, Q-028) | Decides how the Qatar repository starts and how much is shared (DEC-005); the app must support both writing directions (DEC-001) |
| D9 | Renters browse without an account, share homes, and need only name and phone to reserve; renters distrust paying before viewing; 50 reservations a month by end of 2027 | BR-005, FR-012, FR-017, FR-019, OUTCOME-001, RISK-001, RISK-015, VER-011, VER-016 | Low effort for renters favours something that opens from a shared link without installing (DEC-001) |
| D10 | komy is solo, non-technical and works from an Android tablet; the building team is agent-based; who runs support and the budget are open | brief "Requester and context", CLAUDE.md, SRC-003, Q-012 | Penalises options that need many consoles, manual daily steps, or skills only a human developer has; whatever is built must be buildable and testable by agents in cloud sessions (all DECs) |
| D11 | Tours are long videos (3 to 12 minutes) uploaded from phones; since v013 (Q-095, Q-102, answering Q-029): uploads cut by a lost signal resume without refilming, 9 of 10 tours start within 5 seconds on a mid-range Android phone with about 5 megabits per second 4G, and the app is available 99.5% of each month | NFR-002, NFR-011, NFR-012, NFR-013, FR-005 | Favours resumable uploads, bought video storage and streaming, and a phone app over web pages; affects DEC-001 and DEC-007 |
| D12 | Data policy: no personal data in model context or artifacts; tests use made-up data; field trials (now the check-in trial, and any hand-measuring check under DEC-015 Option B) use real empty rooms with no people or personal belongings | MANIFEST data handling policy, SRC-004, VER-044 | Sets how the spikes are run and recorded (Spikes below) |
| D13 | Fee amounts and running budget are not set | Q-030, Q-012 | Cost can only be compared in kind (one-off, per month, per transaction), not in shillings; any bought service's prices must come from research |
| D14 | Android phones first at launch, iPhone later when komy decides (Q-096, answering PQ-85) | CON-008, VER-059 | Removes the iPhone build service and Apple membership from launch; meets DEC-001's pre-stated condition for showing that record again, so only a passing SPIKE-002 remains (DEC-001, DEC-009) |

## Paths considered
| Path | Considered? | Summary | Decision record |
| --- | --- | --- | --- |
| Do nothing | yes, and out | No app; renters keep using portals, social media and paid viewings with copied listings and pay-to-secure scams (SRC-007). Fails GOAL-001 and OUTCOME-001. Kept as each DEC's defer consequence | n/a (each DEC's Defer/status quo) |
| Process change | yes, in | Since Q-146, hand measurement by tape is the normal and only method (FR-013); whether a process check of sizes is added before anything real is DEC-015 (Options B and C). Earlier: komy's own fallback and possible normal method (Q-050, DEC-004 Option C). The support team's manual decisions (alerts, reports, disagreements) are already part of the requirements. A Kenyan specialist review before the payment route is fixed (Q-015, DEC-003) is a process step, not software. A manual "landlord pays renter back" route is out: CON-004 and FR-021 put the money with a licensed provider | DEC-003, DEC-004 |
| Reuse existing | yes, limited | No system exists for this product (greenfield, brief "Brownfield baseline"). komy's earlier Kenyan projects (I-001, I-002) offer working patterns, not code to share: a two-language catalogue with Swahili (I-001 DEC-008) and the habit of a separate deletion ledger. Their repository is for a different product and CON-001 asks for separate repositories, so it is not a starting point. Within I-003, the Qatar repository can reuse the Kenya one (DEC-005) | DEC-005 |
| Buy | yes, in for commodity parts | Payment collection, holding and payout (DEC-003); text-message codes for sign-up and tenant permission (FR-001, FR-019, FR-035); video storage and streaming for tours (D11); live video calls (FR-018); maps and travel time for the commute check (FR-015). Buying a whole rental-listing product is compared in DEC-002 and is out for the core because of D3 and D7. Buying 3D-tour capture (SRC-007 Q15 shows a vendor service at 48 to 72 hours per tour) is out: FR-005 requires the lister to film in the app | DEC-002, DEC-003 |
| Configure | yes, compared | A hosted marketplace builder configured for rentals, with custom code added for the hold flow, is DEC-002 Option B. Configuration of bought services (payment provider's marketplace settings, store listings for the app) is in under every option | DEC-002 |
| Build | yes, in for the core | The core: lister registration and approval queue, listings, guided filming and size entry by hand in the app (camera measuring dropped, Q-146), holds as a tested state flow (CON-007), strikes, support desk, data deletion schedule, guardrail report. Built by the agent-based building team | DEC-014 (was DEC-001), DEC-007, DEC-015, DEC-016 |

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
Status of RQ-001 to RQ-004 (2026-12-23):

| RQ | Record | Confidence | Stop condition | Main finding | Still unknown |
| --- | --- | --- | --- | --- | --- |
| RQ-001 | SRC-025 | low | not met (no provider page opened) | Paystack (Central Bank-authorised) collects by M-Pesa at 1.5% and pays out by transfer, but appears to settle money to the merchant; recurring billing by card only. IntaSend's wallet holds balances and moves them on instruction, but its licence is unresolved. Safaricom direct leaves the money in the business's own paybill account | any authorised provider confirmed to hold about 8 days and release or refund on instruction; where Paystack holds unsettled money; standard M-Pesa refund times; Central Bank directory contents |
| RQ-002 | SRC-026 | low | met loosely | camera-only phone augmented reality about 1% of distance; depth-sensor whole-room results from about 1 to 15 centimetres; AI from images about 4% per room at best, vendor claims unverified | dim small rooms; low-cost phones common in Kenya; share of Kenyan phones supported |
| RQ-003 | SRC-027 | medium | partly met | Google Play personal accounts need a 14-day closed test with 12 testers; Apple USD 99 a year, Google USD 25 once; iPhone builds need a Mac or a hosted build service; Google's augmented-reality toolkit is official only for native, Unity and Unreal, and for the web on Android Chrome but not iPhone; iPhone web push only from the Home Screen | Apple identity checks; Flutter augmented reality and right-to-left; testing without real phones |
| RQ-004 | SRC-028 | low | partly met | Sharetribe has timed transaction steps but no named-staff ID limit, no right-to-left, Stripe-only payments built in, US or EU hosting, partial export, about USD 199 to 259 a month live; Arcadier mostly unknown | all five points for Arcadier; firm Sharetribe facts from its own pages |

- **RQ-006 (DEC-003; timebox 2 hours, follow-up to RQ-001).** From at
  least two providers listed in the Central Bank of Kenya's directory of
  authorised payment service providers (open the directory itself), get the
  provider's own written answer (documentation page opened in full, or a
  sales reply) to: can a merchant keep a collected M-Pesa payment for up to
  about 8 days without it being settled to the merchant's own bank or M-Pesa
  account; can it then be paid to a third party's M-Pesa or bank account, or
  refunded to the payer, by an instruction sent by software, within 3 days;
  where does the money sit meanwhile (provider's trust or client account, or
  the merchant's); refund time for a standard M-Pesa payment; and can a
  monthly subscription be taken by M-Pesa. Generic queries only; any contact
  with a provider's sales team is made by komy or the lead, not with
  project or personal details in research tools. Stop: two authorised
  providers answer all five points from their own material.
- **RQ-004 re-run (optional, DEC-002).** The same question with the vendor
  pages opened in full, if the lead allows those hosts in the research
  session's network settings. Only worth doing if komy is inclined towards
  DEC-002 Option B.
- **RQ-005 (Gate 4; timebox 1 hour).** Kenya's rules on keeping personal
  data outside Kenya (the 2026 cross-border guidance note named in SRC-008
  but not read), so Gate 4 can choose where data is hosted. A Kenyan
  specialist still confirms (Q-015).

## Spikes
Each spike is timeboxed, has a result that can prove a recommendation wrong,
and follows D12: empty rooms, no people, no personal belongings, no
addresses or personal data in any record; results reported as numbers only.

Status after Q-146 (2026-12-28):
- SPIKE-001 is withdrawn and will never run (Q-146, VER-039); RQ-002's
  measuring findings (SRC-026) no longer bear on any open choice. Q-082,
  Q-083 and Q-124 no longer apply.
- SPIKE-003 stays, with the same question and pass rule (DEC-016). It no
  longer runs inside SPIKE-001's field days: timebox about 1 day for a
  throwaway location-only Android test app plus half to one field day
  (designer estimate, unverified). Who runs it must be named again, since
  Q-083 no longer applies (proposed question below).
- SPIKE-002 is unchanged and can share SPIKE-003's field day; if it passes,
  the install choice (now DEC-014) is shown again (DEC-009).
- Only under DEC-015 Option B: a hand-measuring check on the same field
  day (about half a day; at least 19 of 20 areas within 5% of a second tape
  measurement and none worse than 10%, pass line for the risk-owner to set).

The table below keeps the Gate 3 spikes as first written.

| Spike | Question (falsifiable) | Timebox | Invalidates if false |
| --- | --- | --- | --- |
| SPIKE-001 Phone-camera room measurement (= VER-039) | On each test phone, does the augmented-reality method (DEC-004 Option A) give a floor area within 5% of the tape area (tape length times tape width, main rectangle) for at least the share of areas komy sets (PQ-82), and does it say "cannot measure" rather than show a wrong number where it fails? Sample: at least 30 areas in at least 5 empty homes, including at least 5 bathrooms, 5 balconies, 5 rooms under 6 square metres and 5 dim rooms; at least 3 Android phones from different price bands, including at least one low-cost model from a brand common in Kenya such as Tecno, itel or Samsung's Galaxy A range (SRC-026; RQ-002 could not say which models support augmented reality, so the first build day checks each candidate against Google's supported-phone list), plus an iPhone if PQ-85 says iPhones at launch. The throwaway test app uses Google's native Android toolkit, the official route (SRC-027). Option B (AI from the tour video) is run on the same rooms only if DEC-004 Option C is chosen | 5 working days: 3 for the building team's throwaway test app, 2 field days by the person named in PQ-83 | DEC-004 Option A (then komy's Q-050 rule: hand measurement becomes normal); DEC-001's reason for a phone app is weakened, not removed (D1, D5 still apply) |
| SPIKE-002 Web page camera and upload | (SRC-027: recording from the live camera is supported in Chrome and in iPhone Safari from about iOS 14.5, and the file-picker "capture" hint cannot be relied on, so the test uses live recording only and checks that no stored file can enter.) On 3 typical Android phones in Chrome and one iPhone in Safari, can a web page record an 8-minute and a 12-minute tour only from the live camera (no file picker offered or accepted), stamp date and location, and finish a resumable upload on a slow connection (throttled to a weak mobile signal) without losing the recording? | 1 day | DEC-001 Option C (web app only); if it passes and SPIKE-001 fails, DEC-001 is re-presented with Option C as a serious candidate |
| SPIKE-003 Check-in location accuracy | At the entrance and inside at least 10 empty homes (combined with SPIKE-001 field days), how far is each test phone's reported location from the location recorded when the tour was filmed? Is there a distance that accepts at least 95% of genuine check-ins while rejecting a phone 500 metres away? | 0.5 day, within SPIKE-001's field days | DEC-006's rule for setting the check-in distance; if no distance separates them, DEC-006 goes back to komy with that result |

## Questions
Proposed for the lead to record and ask. Answer owner for each: komy, in the
capacity named.

Proposed after Q-146 (labels are designer-local; the lead assigns register
ids):

| Id | Question | Class | Answer owner | Why it matters |
| --- | --- | --- | --- | --- |
| PQ-152 (proposed) | Q-083 (who runs the field test in Kenya) no longer applies now the measuring test is gone. Will the person you have in Kenya still run the check-in test (SPIKE-003) and the web-page test (SPIKE-002) on one field day, with which Android phones, in which empty homes, and in which week? | blocking for SPIKE-003, so before the first real person, home or fee (DEC-016); non-blocking for design approval | delivery-rep | SPIKE-003 is in the "nothing real until" condition and needs a person holding phones in real empty homes; without one, the live service still cannot open |
| Q-151 (recorded, open; designer proposal) | Proposed handling: deciding DEC-015 answers Q-151. If komy says Q-146 was itself the Q-116 decision, DEC-015 is still needed, because DEC-010's launch condition must be replaced by a decided record (F-059); DEC-015 then records it. Ask Q-151 together with DEC-015, or close it as answered by DEC-015 | non-blocking (before design approval) | risk-owner (Q-116 was DEC-010's, risk-owner) | Avoids a second, separate answer that could contradict DEC-015 |
| Q-150 (recorded, answered at Gate 4: "5 listings a month (Recommended): the person in Kenya re-measures 5 randomly chosen live listings each month, with the landlord's agreement to the visit") | After-launch tape sample: how many listings, how often, who | needed before design approval, as DEC-015 (decided Option A) records (design-006 F-031); now answered | risk-owner; product-owner for who does it | With SPIKE-001 gone it is the only planned check of sizes apart from renters' tapes (NFR-005, VER-007, RISK-017) |
| Q-148 (recorded, open; for the lead) | Asks komy to agree RISK-017 is closed, which contradicts v017 (RISK-017 open, Residual: yes); per F-058 it should be closed as replaced, and RISK-017 put to the risk-owner for acceptance on its v017 wording | not a question for komy as worded | lead | Prevents komy being asked to close a risk the approved requirements keep open |

The table below keeps the Gate 3 questions as first written; PQ-82 and
PQ-83 (Q-082, Q-083) no longer apply after Q-146.

| Id | Question | Class | Answer owner | Why it matters |
| --- | --- | --- | --- | --- |
| PQ-82 (proposed) | For SPIKE-001: what share of test areas must the phone camera measure within 5% of the tape floor area for the camera to become the normal method? For example "all of them", "at least 19 in 20, and none worse than 10%", or "at least 9 in 10, with the rest flagged for tape" | blocking for DEC-004 (Gate 3) | risk-owner | NFR-005 says every shown area is within 5%; no phone method is likely to be perfect, so the pass line is komy's call, not the designer's. Without it, the spike has no verdict |
| PQ-83 (proposed) | Who will carry out the measuring test in Kenya (SPIKE-001, SPIKE-003): which person, with which phones, in which empty homes, and in which week? The building team can make the test app, but someone must hold the phones and the tape in real rooms | blocking for SPIKE-001 (Gate 3) | delivery-rep | VER-039 needs real rooms; komy works from a tablet and may not be in Kenya; the timebox cannot start without a person |
| PQ-84 (proposed) | Before choosing who holds the reservation money (DEC-003), will you have a Kenyan payments lawyer confirm the route (part of Q-015), or decide on the agent's recommendation now and accept that RISK-004 stays open until a lawyer confirms before launch? | blocking for DEC-003 (Gate 3) | sponsor | CON-004 and RISK-004 both say "lawyer to confirm"; a wrong route may need Central Bank authorisation (SRC-008, low) and a rebuild of the payment part |
| PQ-85 (proposed) | At launch, must the app work on iPhones as well as Android phones, or is Android first acceptable? | non-blocking (before Gate 4 approval) | product-owner | Changes test phones, store accounts and cost in DEC-001 and SPIKE-001; the recommendation builds both from one codebase either way. SRC-027 adds weight: iPhone builds need a Mac or a hosted build service, a USD 99 yearly Apple membership, and web augmented reality does not work on iPhones, while on Android Chrome it does |
| PQ-86 (proposed) | Google Play requires a new personal developer account to run a closed test with at least 12 testers for 14 days in a row before the app can go public (SRC-027). Will you publish under a personal account and find 12 testers (who?), or under an organisation account (which needs a registered business; its own checks were not researched)? | non-blocking (before Gate 5 delivery planning) | delivery-rep | Adds at least two weeks and 12 people before the first public Android release in each country's store listing; affects the delivery map, not the options |
| Q-012 (recorded, open) | Who runs and supports the service, and the monthly budget | non-blocking; needed before Gate 4 cost and operations design | sponsor | DEC-002 and DEC-003 running costs are per month or per payment |
| Q-015 (recorded, open) | Kenyan legal or privacy specialist, and when | non-blocking in the register; PQ-84 asks whether it becomes a precondition for DEC-003 | sponsor | RISK-004, RISK-005, RISK-006, CON-004, CON-006 |
| Q-029 (recorded, open) | Weak signal, tour start speed, allowed downtime | non-blocking; needed before Gate 4 capacity design | product-owner | D11; SPIKE-002 measures upload on a slow connection either way |
| Q-043 (recorded, open) | Failed or reversed payments, outages, subscription grace period | non-blocking; needed before Gate 4 hold flow (row E16) | product-owner | DEC-003's provider must report failed and reversed payments; E16 stays excluded until answered |
| Q-013 (recorded, open) | Which part of the problem AI should help with | non-blocking | product-owner | Only DEC-004 Option B uses AI; another answer would be a new DEC |
| Q-080 (recorded, open, Gate 4) | Timing corners of the hold flow | Gate 4 input, not decided here | architect / product-owner | Designed at Gate 4 under CON-007; no Gate 3 option depends on it |

## Decision records
Status at Gate 4 (2026-12-23): DEC-001, DEC-003, DEC-004, DEC-005, DEC-006
decided (Option A, A, A, A, B); DEC-002 superseded by its identical
replacement DEC-007, decided (Option A). DEC-008 (where personal data is
hosted, data-owner, using SRC-029) and DEC-009 are decided with the Gate 4
design. DEC-004 is superseded by DEC-010 and DEC-006 by DEC-011 (both
decided, Option A, Q-108): the same methods, with the trial results now
due before anything real rather than before design approval; see
04-system-design and 05-data-and-risk. The table below keeps the Gate 3
records as written.

Status after Q-146 (2026-12-28), records written and not yet proposed:

| DEC | Choice | Owner | Supersedes | Recommendation (agent's, with confidence) |
| --- | --- | --- | --- | --- |
| DEC-015 | What replaces the measuring trial in the "nothing real until" condition, now sizes are typed in by hand | risk-owner | DEC-012 (re-filed, which superseded DEC-010) | Option A: nothing replaces it; sizes rest on the requirements' controls; RISK-017 stays residual for acceptance and Q-150 is still answered before design approval. Alternatives: B, a hand-measuring check on the check-in field day; C, a tape sample of pilot listings before real fees (medium) |
| DEC-016 | How a viewing check-in is confirmed, with the condition restated without SPIKE-001 | product-owner | DEC-013 (re-filed, which superseded DEC-011) | Option A: same method; nothing real until SPIKE-003 passes, the provider confirms in writing, and the measuring part is met as DEC-015 decides. Alternative B: the no-money pilot need not wait for the provider (reverses Q-115 reading 3) (medium) |
| DEC-014 | What people install, without camera measuring as a reason | product-owner | DEC-001 | Option A: one Android-first phone app plus public web pages, with no measuring code. Alternative B: a web app for everyone, only after SPIKE-002 passes (medium) |

When the three are decided, no decided record depends on SPIKE-001 or
camera measuring: DEC-004 and DEC-006 are already superseded, DEC-010,
DEC-011 and DEC-001 are superseded by the records above, and DEC-009's
mention of DEC-004 is a statement of what was true on 2026-12-24 and
decides nothing about measuring. DEC-003, DEC-005, DEC-007 and DEC-008 do
not mention measuring.

| DEC | Choice | Owner | Recommendation (agent's, with confidence) |
| --- | --- | --- | --- |
| DEC-001 | What people install: phone app, web app, or both | product-owner | One app for Android and iPhone from one codebase, for listers and renters, plus public web pages for browsing and shared links; reserving and filming in the app (medium) |
| DEC-002 | Build or buy the marketplace core | architect | Build the core with the agent team on managed hosting; buy the commodity parts (payments, text-message codes, video, live calls, maps); SRC-028 found builders lack the ID limit, right-to-left, Kenyan payments and data-location choice (medium) |
| DEC-003 | Who holds the reservation fee in Kenya, and how it is paid out or refunded | sponsor | A Central Bank-authorised payment provider that collects by M-Pesa, holds the fee without settling it to komy, and pays out or refunds on the app's instruction; RQ-001 (SRC-025) found no provider confirmed to hold, so the provider is chosen only after written confirmation (RQ-006), and confirmed by a Kenyan lawyer before launch (low) |
| DEC-004 | How the app camera measures floor areas, and the test that decides it | risk-owner | Phone augmented reality with the lister tapping room corners, tested in SPIKE-001 against komy's pass line (PQ-82); hand measurement built in every case; SRC-026 supports A over B (about 1% against about 4% per room) but not for dim rooms or cheap phones (low) |
| DEC-005 | How the Qatar repository relates to the Kenya one | sponsor | Start Qatar as a copy of a finished Kenya release, then let each grow separately; keep country-specific parts of Kenya in clearly marked places (medium) |
| DEC-006 | How a viewing check-in is confirmed | product-owner | Phone location within a distance set from SPIKE-003, plus a short code exchanged in person and kept as extra proof for disputes; the code never changes an outcome by itself (medium) |

How the recommendations fit together after Q-146: DEC-014 Option A keeps
the phone app for live-only filming, stored check-ins, resumable uploads
and alerts, with no measuring code. DEC-015 Option A and DEC-016 Option A
together leave two items before anything real: SPIKE-003 passed and the
provider's written confirmation (RQ-006). The size risk is carried openly
as RISK-017 for the risk-owner. If SPIKE-002 passes, DEC-014 is shown again
(DEC-009).

How the recommendations fit together (as first written): DEC-001 Option A gives the app the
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
  app toolkit DEC-001 leads to. RQ-003 (SRC-027) found React Native
  documents right-to-left (applied after an app restart); Flutter's was not
  retrieved, so Gate 4's toolkit comparison must check it.
- Lister subscriptions (FR-003): Paystack and Pesapal take recurring
  payments by card only, not M-Pesa (SRC-025, low). Gate 4 must design the
  subscription payment with that in mind, or RQ-006 must find an M-Pesa
  route.
- Building iPhone apps from cloud Linux sessions needs a hosted build
  service on someone else's Macs (Expo's, per SRC-027); that is a bought
  part and a new external service for Gate 4 to list.

## Research findings against DEC-001 (proposed, not edited here)
DEC-001 is proposed and immutable. SRC-027 (medium) bears on it as follows,
for the lead to decide whether a superseding record is needed:

1. Recommendation not contradicted. SRC-027 supports DEC-001 Option A's
   main reasons: web augmented reality does not work in any iPhone browser,
   the "capture" hint cannot force live recording in a file input, and
   iPhone web push works only from a web app added to the Home Screen.
2. Assumption weakened: "one cross-platform toolkit can build Android and
   iPhone apps from one codebase" with augmented-reality measuring. Google's
   augmented-reality toolkit is official only for native Android, iOS,
   Unity and Unreal; no official support was found for the common
   cross-platform toolkits. Option A's "one codebase" would need a native
   module or a Unity part for measuring, which DEC-001's cost and risk lines
   do not state.
3. Assumption weakened: building and testing from cloud Linux sessions.
   Flutter's iPhone build needs a Mac; Expo's hosted service builds iPhone
   apps on its own Macs. Option A therefore depends on a hosted build
   service (a new external dependency) and an Apple membership (USD 99 a
   year). DEC-001 already names the real-phone testing limit.
4. Missing from cost/time: a new Google Play personal account needs a
   14-day closed test with at least 12 testers before going public, plus
   identity checks of about 3 business days (PQ-86). DEC-001 calls store
   work "small and fixed" fees; the fees are small (USD 25 once, USD 99 a
   year), but the time and testers are not.
5. Option C partly re-weighted: web augmented reality works in Chrome on
   Android (WebXR hit test). If komy answers PQ-85 "Android first", a web
   app could in principle measure on Android, which DEC-001 Option C's cons
   ("limited or absent on many phones") understate. This does not change
   the recommendation while iPhones matter, but it is a reason to re-present
   DEC-001 if PQ-85 says Android first and SPIKE-002 passes.

Designer view, not a decision: points 2 to 4 change Option A's cost and
dependencies, not its ranking. A superseding DEC-001 that cites SRC-027
would let komy decide on the stated costs; the lead decides whether to
raise one.

## Readiness for options review
- Ready to propose now: DEC-001, DEC-002, DEC-005, DEC-006.
- Ready to propose now (evidence added): DEC-002, DEC-003, DEC-004. DEC-003
  is best presented with komy's answer to PQ-84, and with RQ-006 named as
  the step before a specific provider is chosen; DEC-004 with PQ-82 and
  PQ-83 asked at the same time, since the spike cannot run without them.
- For the lead: whether DEC-001 needs a superseding record citing SRC-027
  (see "Research findings against DEC-001").
- Before Gate 4 approval, as written at Gate 3: SPIKE-001 to SPIKE-003
  done and recorded as evidence; RQ-005 and RQ-006 done; PQ-85, PQ-86,
  Q-012, Q-029 and Q-043 answered. Status at the design rework (F-001 of
  reviews/design-001.md): RQ-005 is done (SRC-029); PQ-85, Q-029 and Q-043
  are answered (Q-096, Q-095, Q-093); Q-012 lives on as Q-094 and PQ-86 is
  due before Gate 5. SPIKE-001 to SPIKE-003 and RQ-006 are not done: the
  spikes need the test app in Kenya. komy chose conditional approval
  (Q-108, SRC-039), recorded as DEC-010 (risk-owner, supersedes DEC-004)
  and DEC-011 (product-owner, supersedes DEC-006): design approval may
  proceed, and SPIKE-001 and SPIKE-003 must pass and the chosen provider
  must confirm RQ-006's points in writing before any real person, home or
  fee enters the service. 04-system-design ("Rollout", "Conditions before
  anything real") states each condition, its owner and its status.
  SPIKE-002 stays a DEC-009 check, not a condition of approval.
- After Q-146 (2026-12-28): ready to propose DEC-015, DEC-016 and DEC-014
  together, for options review and then each owner's decision; DEC-015 is
  best presented with Q-151 (handled by it) and Q-150, and DEC-016 with the
  proposed field-day question (PQ-152). RISK-017's acceptance on its v017
  wording is a separate risk-owner step. Gate 4 drafts are redone only
  after the three are decided.
