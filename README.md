# PierPoint Dispatch API

Express service for a home-services lead marketplace. Data lives in Airtable.

    npm install
    npm test     # runs against an in-memory Airtable and Twilio
    npm start

## Environment variables

| Name | Required | Notes |
|---|---|---|
| `PORT` | set by Railway | Defaults to 3000 locally |
| `SITE_DOMAIN` | no | Host used in claim links. Default `pierpointdispatch.com`; it must point at this service |
| `AIRTABLE_TOKEN` | yes | Needs `data.records:read` and `data.records:write` on the base |
| `AIRTABLE_BASE_ID` | yes | `app...` |
| `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_FROM` | for SMS | If any is missing, SMS is skipped with a warning |
| `STRIPE_WEBHOOK_SECRET` | for Stripe | `whsec_...`; without it the webhook returns 503 |
| `STRIPE_SECRET_KEY` | no | Not used: signature verification needs only the webhook secret |
| `AIRTABLE_API_URL`, `TWILIO_API_URL` | no | Override API hosts, for testing |

## Airtable schema

Field names and select values follow `blueprint/airtable-schema.csv` (`.json` is used by the tests).

- Form labels are converted to schema values: `service` to `trade`, `urgency`, `preferred_contact`, `consent` to `consent_tcpa`, `message` to `problem_description`.
- `budget_range` is set for `Under $1,000`, `$25,000+` or a schema value. Other site labels span two options, so they are appended to `problem_description`.
- `Orders.status` gets `unmatched` when no pro matches. The schema does not list it, so Airtable adds the option on first use. Add it yourself if your token may not create options.
- `order_id`, `created_at` and the other IDs must be writable fields, not autonumber or formula fields.

## Website

`site/vercel.json` forwards `/api/*` on the Vercel site to the Railway service. Change the URL there if the service's domain changes.

## Routes

```bash
BASE=http://localhost:3000

curl $BASE/api/health

curl -X POST $BASE/api/intake -H 'Content-Type: application/json' -d @blueprint/sample-order.json

# GET shows a page with a Claim button and changes nothing; POST claims.
curl "$BASE/api/claim?t=TOKEN"
curl -X POST "$BASE/api/claim?t=TOKEN"

# A valid signature is needed; use the Stripe CLI to send a real test event:
stripe listen --forward-to $BASE/api/stripe-webhook
stripe trigger checkout.session.completed
# Unsigned requests are rejected with 400:
curl -X POST $BASE/api/stripe-webhook -H 'Content-Type: application/json' -d '{}'
```

Stripe events to subscribe to: `checkout.session.completed`, `customer.subscription.created`, `customer.subscription.updated`, `customer.subscription.deleted`, `invoice.payment_failed`.

## Known limits

- `/api/intake` allows 10 requests per visitor per 15 minutes (100 per connecting address, since website traffic arrives through Vercel) and 3 orders per phone number per hour (429 beyond that). Counts are held in memory.
- Claiming does not decrement `lead_credits_remaining`.
- The double-claim guard and rate limits are per process; run one replica.
