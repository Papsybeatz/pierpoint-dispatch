# Stripe setup — PierPoint Dispatch

All IDs below are placeholders. Use **test mode first**, then repeat in live mode.

## 1. Products and prices (Dashboard → Product catalog)
| Product | Price | Type |
|---|---|---|
| PierPoint Dispatch — Starter | $149.00 USD / month | Recurring |
| PierPoint Dispatch — Pro | $249.00 USD / month | Recurring |
| PierPoint Dispatch — Elite | $399.00 USD / month | Recurring |
| Lead credits — 5 | $250.00 USD | One-time |
| Lead credits — 10 | $450.00 USD | One-time |
| Starter overage lead (metered) | $65.00 USD / unit | Recurring metered (optional) |

## 2. Payment Links (Dashboard → Payment links)
Create one link per product, collect business name + phone + email + ZIP codes, and enable **customer portal** for subscription management.
Paste the 3 subscription links into `site/build.py` as `STRIPE_STARTER_LINK`, `STRIPE_PRO_LINK`, `STRIPE_ELITE_LINK`, then rerun `python3 build.py`.

## 3. Webhook
Endpoint: `https://pierpointdispatch.com/api/stripe-webhook`
Events: `checkout.session.completed`, `customer.subscription.created`, `customer.subscription.updated`, `customer.subscription.deleted`, `invoice.payment_failed`, `invoice.paid`, `payment_intent.succeeded`.
Copy the signing secret into the Worker secret `STRIPE_WEBHOOK_SECRET`.

## 4. Billing portal
Settings → Billing → Customer portal: allow cancel at period end, update payment method, view invoices. Send the portal link in the welcome email.

## 5. Test checklist
- [ ] Test card `4242 4242 4242 4242` completes Starter checkout.
- [ ] Webhook writes `Plans/Subscriptions` row and sets pro status active.
- [ ] Cancel in portal → `customer.subscription.deleted` → pro paused.
- [ ] Failed payment `4000 0000 0000 0341` → dunning email, pro paused after 3 failures.
- [ ] Credit pack purchase increments `credits_remaining` by 5 / 10.
