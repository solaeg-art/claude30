# I-001 Validation report: AI virtual staging for Kenyan agents

Date: 2026-12-05. Status: research report requested by the owner ("report first").
This is NOT an approved baseline. Nothing here is decided; every choice below is a
recommendation for the owner. Evidence: `evidence/SRC-001..004.md`.

**Important limits.** This session's network blocked trustmrr.com,
refinedlistings.com, vendor pricing pages, Kenya Law, ODPC and EARB. Most figures come
from search-result extracts, not direct page reads. Treat exact prices as "check before
relying".

## 0. Source model check (Refined Listings on TrustMRR)

| Claim | What we found | Confidence |
| --- | --- | --- |
| $1.7K MRR | Not seen directly. Search extract: **12 active subscriptions**, Stripe-verified, rank #341. 12 subs is consistent with ~$1.7K MRR (~$140/sub). | low |
| $283K total | Not confirmed. Founder narrative: **>$800K lifetime, mostly from an earlier agency (done-for-you) business**; switched to software in Oct 2025; ~$140K from the software in <9 months. | low |
| "Proven model" | A "4.2x" figure suggests it may be **listed for sale** (seller incentive to look good). $283K total vs $1.7K MRR = ~166 months of current MRR: most money came from one-off/agency work, not subscriptions. | low (inference) |

**Transfer to Kenya:** what is proven is that *US agents pay ~$140/month or per-photo for a done-for-you service*. That does not transfer directly: Kenyan willingness to pay is likely 5-10x lower, and the market is far smaller.

## 1. Demand check

| Search keywords (untested hypotheses, no volume data available) |
| --- |
| virtual staging Kenya · home staging Nairobi · 3D render apartment Kenya · interior design Nairobi · real estate photography Nairobi |

| Where agents gather (Kenya) | Note |
| --- | --- |
| Kenya Professional Realtors Association (KPRA) | Events, member directory (kprakenya.co.ke) |
| Facebook / WhatsApp property groups (Nairobi rentals & sales) | Widely used; specific agent-only groups not confirmed |
| LinkedIn Kenyan real-estate network + BuyRentKenya agent base | BuyRentKenya is #1 portal, ~375K visits/mo (Semrush, Jan 2026) |

Market size signals: ~3,000 registered agents (EARB, 2023) or ~706 individuals + 60 firms licensed (Gazette, Mar 2026); "nearly half" of firms unregulated. Physical staging is growing; off-plan sales already rely on renders. **No Kenyan virtual-staging company found.** No data on how many listings are empty.

**Evidence that would prove demand:** at least 5 agents/property managers paying via M-Pesa in 14 days, and at least 2 buying a second time.

## 2. Competition

| Tool | Type | Price (USD, reported) | Common complaints |
| --- | --- | --- | --- |
| Virtual Staging AI | AI, monthly | ~$13-39/mo (~$0.75/photo) | Charged after cancel, surprise annual renewal, credits don't roll over |
| Collov AI | AI, monthly | ~$16-19 entry, $79 premium | Hard to cancel, poor output on some rooms, can't lock room shape |
| REimagineHome | AI, credits | $14-99/mo (conflicting) | Too few reviews |
| Apply Design | AI per photo | $7-10.50/photo | none found |
| BoxBrownie | Human editors | ~$24-30/photo, ~48h | Slow, costly |
| Styldod / roOomy | Human/designer | $16-23 / $49-69 per photo | Unrealistic furniture, add-on fees |
| ChatGPT / Gemini | Free general AI | Free (2 images/day caps) or ~$20/mo | Changes windows, views, floors; adds random objects |
| Kenyan local | Photographers, 3D visualisers | Shoots KES 5-15K; human staging KES 3-8K/room; 360° tours KES 35-50K | No dedicated virtual-staging firm |

Gaps to exploit: honest pay-per-use billing (no subscription traps), structure kept exactly, Kenyan interior styles, M-Pesa, KES pricing.

## 3. MVP scope

**One core feature:** upload a photo of an empty room, pick room type and style, and get back a staged photo that keeps walls, windows and floors unchanged, with a "Virtually staged" label.

| # | Screen |
| --- | --- |
| 1 | Sign in with phone number (one-time code) |
| 2 | Upload photo + choose room type and style (incl. "Nairobi modern") |
| 3 | Result: before/after slider, regenerate, download (labelled) |
| 4 | Buy photo credits (M-Pesa) |
| 5 | My photos (history and downloads) |

**Leave out of v1:** native Android/iOS app, auto-renewing subscriptions, furniture removal/decluttering, video/360°, team accounts, portal integrations, custom furniture catalogue, Swahili UI.

**Suggested stack (AI-coded, via the building team):** web app (works on phones) on Vercel free tier; Supabase for login, storage and database; image editing through an API (e.g. FLUX Kontext on fal.ai ~$0.04/image or Gemini image ~$0.04/image; pick after a quality test); Paystack for M-Pesa and card payments (1.5% M-Pesa, no registered business needed to start).

**Build plan (only after the 14-day test passes):**

| Day | Work |
| --- | --- |
| 1 | Quality test: 20 real empty-room photos through 2-3 AI models; pick the one that keeps structure |
| 2 | App skeleton, phone login, database |
| 3 | Upload + room/style choice |
| 4 | AI generation, labelled output, storage |
| 5 | Results screen with before/after and regenerate |
| 6 | Credits and Paystack M-Pesa payment |
| 7 | History screen, downloads |
| 8 | Privacy notice, terms, photo-rights checkbox, "Virtually staged" label rules |
| 9 | Testing on cheap Android phones and slow networks |
| 10 | Launch to the agents who paid in the test |

Budget sketch (USD): domain ~$15, hosting $0 (free tiers), AI usage ~$30-60, transport/printing for field visits ~$100, legal check / data-office registration: unknown, ask a lawyer. Comfortably under $500 if the legal cost stays small.

## 4. Money (1 USD ≈ KES 130, CBK 24 Nov 2026)

| Plan | Price | Note |
| --- | --- | --- |
| Free try | 2 photos, watermarked | Shows quality |
| Pay as you go | KES 300 per photo (~$2.30) | 10-25x cheaper than local human staging |
| Agent bundle | KES 1,500 for 10 photos (~$11.50) | Valid 60 days (avoid "credits expire" complaint) |
| Agency bundle | KES 4,500 for 40 photos (~$35) | For agencies and property managers |

Cost per delivered photo, assuming ~3 tries: about KES 15-25 in AI cost plus a 1.5% fee, so the margin is healthy.

**Paywall:** a free try, then **prepaid bundles**, not an auto-renewing subscription. Paystack can't auto-charge M-Pesa monthly (cards only), and few Kenyan agents pay by card. Send a renewal reminder by SMS or WhatsApp instead. No lifetime deal.

**Payment methods:** M-Pesa through Paystack (easiest for a solo founder: national ID plus a bank or mobile-money account); cards through Paystack; manual M-Pesa till/paybill during the test. Direct M-Pesa API (Daraja) needs a registered business and a KRA PIN, so do that later.

## 5. 14-day validation test: done-for-you pre-sales (no app built)

| Days | Action |
| --- | --- |
| 1-2 | Make 10 before/after samples from photos you own or have permission to use (existing AI tool, ~$20). One-page landing + WhatsApp number. |
| 3-12 | Field visits to agencies and property managers (Kilimani, Kileleshwa, Westlands, Ruaka, Syokimau), plus posts in KPRA and Facebook/WhatsApp groups. Offer: 2 free staged photos of a current empty listing, then the KES 1,500 bundle. Deliver within 24h by WhatsApp. |
| 13-14 | Count results and call every user ("did it help? would you pay again?"). |

| Metric | Pass | Fail |
| --- | --- | --- |
| Agents/managers spoken to | ≥ 40 | < 25 (channel doesn't work) |
| Accept the free sample | ≥ 15 | < 8 |
| **Pay KES 1,500+ via M-Pesa** | **≥ 5** | **≤ 1** |
| Photos accepted without "you changed the room" complaints | ≥ 80% | < 60% |
| Buy again within 14 days | ≥ 2 | 0 |

2-4 payers is unclear: adjust price, segment (developers, short-let hosts) or offer, then rerun for 7 days.

## 6. Risks

| Risk | What it means | How to reduce it |
| --- | --- | --- |
| Misleading advertising | Consumer Protection Act 2012 s.12 bans misleading representations. Staged photos that hide defects or change the room could breach it; the press already reports "rogue agents" faking photos with AI. | Always label "Virtually staged", keep the original next to it, never remove damage or change walls, windows or views; put this in the terms. |
| Listing portal rules | BuyRentKenya can suspend users who mislead; its photo rules weren't visible. | Check the portal rules; label every image. |
| Data protection (Data Protection Act 2019) | Photos can show faces, documents, addresses. Property management is on the list that must register with the data office (ODPC) even when small; whether a staging tool must is **unclear**. | Get a short lawyer or ODPC answer before launch; write a privacy notice; ask users not to upload people or documents. |
| Sending photos abroad to an AI provider | The Act's s.48-49 and the July 2026 ODPC AI guidance expect a lawful basis and a written processing agreement with offshore AI vendors. | Use paid API tiers with data-processing terms that don't train on your data; mention the transfer in the privacy notice. |
| Photo rights | Agents may upload photos they don't own. | Rights checkbox at upload. |
| App stores | A Google Play app selling digital credits would usually have to use Google Play billing (fees). | Web app first; no store app in v1. |
| WhatsApp | Selling digital services over WhatsApp messages is allowed with opt-in; its shop and payment features aren't. | Use WhatsApp only to talk and deliver; take payment by M-Pesa. |
| Not verified | The Estate Agents Act text, portal photo rules, and the ODPC AI note being final | Ask a Kenyan lawyer (one short consult). |

## 7. Verdict

**PIVOT (light): 5.5 / 10.**

- For it: real gap (no local competitor), very low cost per photo, agents already pay for photos and physical staging, cheap to test.
- Against it: the source model is small and unverified (12 subscriptions, mostly agency revenue, possibly for sale); Kenya's agent market is small (~700-3,000 licensed); low prices; free ChatGPT and Gemini as substitutes; M-Pesa can't auto-renew.
- The pivot: start as a **done-for-you staging service over WhatsApp, paid per photo or bundle by M-Pesa**, sold face to face to agents, property managers and developers. Build the app only once people pay. Later, look at short-let hosts and the rest of East Africa (not researched yet).

**Riskiest assumption to test first:** that Kenyan agents will **pay** (KES 1,500+) for staged photos instead of using free AI tools or nothing.

Open question Q-001 (does the owner already have agent contacts?) is still unanswered.
