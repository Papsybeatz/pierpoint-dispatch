# PierPoint Dispatch — Marketplace Routing & Billing Blueprint

Wichita, KS · introduction platform (not a contractor) · flat fees only

## 1. Legal & operating guardrails
- **Role:** introduction/advertising platform. Never performs, supervises, schedules, warrants or prices work.
- **Fees:** flat monthly subscription or prepaid lead credits. **Never a percentage of the job.**
- **Money flow:** homeowner pays the pro directly. Platform never holds funds in escrow and never processes job payments.
- **Pros:** independent businesses. Self-attest license/insurance/authorization at signup; we do not verify. Store attestation with timestamp + IP.
- **Homeowners:** free to request; up to 3 pros may contact them; TCPA consent checkbox on every form.
- **Terms/Privacy:** linked in footer of every page (`terms.html`, `privacy.html`).

## 2. Data model (Airtable — see `airtable-schema.csv`)
| Table | Purpose | Key fields |
|---|---|---|
| **Orders** | One homeowner request | order_id, created_at, name, phone, email, preferred_contact, trade, message, urgency, budget, address, city, zip, source_page, status, assigned_pros, consent, consent_at, ip |
| **Pros** | Independent pro accounts | pro_id, business_name, contact_name, phone, email, trade, zips, plan, stripe_customer_id, stripe_subscription_id, credits_remaining, status, license_number, attest_license, attest_terms, attest_no_guarantee, attest_at, rating |
| **Assignments** | Order ↔ pro offers | assignment_id, order_id, pro_id, tier, offered_at, claim_deadline, claimed_at, outcome (claimed/expired/declined), lead_fee_cents, billed |
| **Plans / Subscriptions** | Billing state mirror | pro_id, plan_code, stripe_customer_id, stripe_subscription_id, status, current_period_end, cancel_at_period_end, credits_remaining |
| **Reviews** | Homeowner feedback | review_id, order_id, pro_id, rating, text, published, created_at |
| **Events** | Audit log | event_id, order_id, pro_id, actor, type, idempotency_key, payload_json, created_at |

## 3. Routing engine
**Match:** `trade == order.trade` AND `order.zip ∈ pro.zips` AND `pro.status == active` AND pro has credits (or plan with allowance) AND pro not already assigned to this order.

**Tier order:** Elite → Pro → Starter → pay-per-lead credit holders. Within a tier sort by: rating desc, last_claimed_at asc (round-robin), distance if available.

**Fan-out:** offer to top 3 at once (or 1 exclusive if an Elite pro covers the ZIP and is under capacity).
- **Claim window:** 15 minutes for emergency, 60 minutes otherwise.
- **On claim:** first claim wins (atomic update on Assignments), other offers marked `expired`; SMS homeowner "A pro has claimed your request".
- **On expiry:** next 3 pros in tier order; after 3 rounds → status `needs_manual`, notify admin.
- **Fallback:** no match → status `unmatched`, email admin; homeowner still gets a confirmation SMS.

**Status state machine (Orders):**
`new → matched → claimed → contacted → closed_won | closed_lost | expired | unmatched`

**SLA timers:** claim window (15/60 min), first-contact reminder to pro at 2 h, review request 24 h after `closed_won`, auto-close `claimed` orders after 21 days.

## 4. Notification templates
**Homeowner confirmation (SMS):**
> PierPoint Dispatch: We got your request for {trade} at {address_short}. Up to 3 local pros may contact you at {phone}. Not a contractor; you choose who to hire. Reply STOP to opt out.

**Pro lead offer (SMS):**
> New {trade} lead — {city} {zip}. {urgency}. Budget: {budget}. Claim in {minutes} min: https://pierpointdispatch.com/api/claim?t={token}

**Pro reminder (SMS, 2 h after claim):**
> Reminder: {homeowner_first} is waiting to hear from you about the {trade} job in {city}. Call {phone} today.

**Review request (SMS, 24 h after closed_won):**
> How did {business_name} do on your {trade} job? Leave a quick review: https://pierpointdispatch.com/review?o={order_id}

**Admin alert (email):** order unmatched / all rounds expired / payment failed.

## 5. Stripe billing
See `stripe-setup.json` and `stripe-setup.md` for the full catalog and CLI steps.

| Plan | Price | Includes |
|---|---|---|
| Starter | $149/mo | 2 lead credits/mo, shared routing, overage $65/lead |
| Pro | $249/mo | unlimited shared leads in trade + ZIPs, priority routing |
| Elite | $399/mo | exclusive leads in trade + ZIPs, first look |
| Credit pack | $250 / 5 leads · $450 / 10 leads | never expire, pay-per-lead |

**Flow:** `join.html` plan button → Stripe Payment Link / Checkout (subscription or one-time credits) → webhook updates `Plans/Subscriptions` and `Pros` → Billing Portal link emailed for self-serve cancel/update. **Cancel anytime**, no contracts.
**Webhook events:** `checkout.session.completed`, `customer.subscription.created/updated/deleted`, `invoice.payment_failed`, `invoice.paid`, `payment_intent.succeeded`.
**Dunning:** Stripe Smart Retries; 3 failed attempts → pro status `paused`, routing stops.
**Lead charges:** metered overage (Starter) reported as usage records; credit packs decrement `credits_remaining` on each claim.

## 6. Stack & monthly cost
Static site on Cloudflare Pages (free) · Cloudflare Worker `/api/*` (free tier) · Airtable (free/Team ~$20) · Twilio SMS (~$0.008/msg + A2P 10DLC ~$4/mo) · Resend email (free tier) · Stripe (2.9% + $0.30 per charge).
**Estimated total: $25–$60/month** at launch volume.

## 7. Go-live checklist
1. Replace `[PHONE]`, `[PHONE_TEL]`, `[STRIPE_*_LINK]` in `site/build.py`; run `python3 build.py`.
2. Buy domain, deploy `site/` to Cloudflare Pages, attach `pierpointdispatch.com`.
3. Create Airtable base from `airtable-schema.csv`.
4. Create Stripe products/prices/Payment Links per `stripe-setup.md`; paste links into `build.py` and rebuild.
5. Deploy `blueprint/serverless/` Worker with `wrangler`; set secrets (`AIRTABLE_TOKEN`, `AIRTABLE_BASE_ID`, `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_FROM`, `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`); point `INTAKE_ENDPOINT` to `https://pierpointdispatch.com/api/intake`.
6. Submit a test order; confirm Airtable row, SMS, claim link, Stripe checkout. Submit sitemap to Google Search Console + Bing.
7. Recruit first 5 pros from `providers.csv` with a free 30-day trial.
