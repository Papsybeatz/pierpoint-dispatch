# PierPoint Dispatch — Start Here

Brand: **PierPoint Dispatch** · Wichita home services introduction platform · domain `pierpointdispatch.com`

## What's in this package
| Path | What it is |
|---|---|
| `site/` | Deployable static website — 49 HTML pages (foundation guides, cost guides, suburb pages, `services.html` umbrella hub, `request.html`, `join.html`, `terms.html`, `privacy.html`), site-wide intake form, `build.py`, `content.py`, `providers.csv`, sitemap/robots/llms.txt |
| `blueprint/marketplace-blueprint.md` | Routing engine, data model, SMS/email templates, Stripe billing, go-live checklist |
| `blueprint/airtable-schema.csv/.json` | 6 tables, 159 fields |
| `blueprint/stripe-setup.md/.json` | Products, prices, Payment Links, webhook events |
| `blueprint/n8n-workflow.json` + `n8n-stripe-workflow.json` | No-code alternative to the Worker |
| `blueprint/serverless/` | Cloudflare Worker (`intake.js`) + `wrangler.toml` |
| `blueprint/sample-order.json` | Example intake payload |

## 6-step deploy
1. Replace placeholders in `site/build.py`: `PHONE`, `PHONE_TEL`, three `STRIPE_*_LINK`. Run `python3 build.py`.
2. Deploy `site/` to Cloudflare Pages or Netlify; attach `pierpointdispatch.com`.
3. Create Airtable base from `blueprint/airtable-schema.csv`.
4. Deploy `blueprint/serverless/` with Wrangler; set secrets (`AIRTABLE_TOKEN`, `AIRTABLE_BASE_ID`, `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_FROM`, `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`).
5. Create Stripe products/Payment Links per `blueprint/stripe-setup.md`; paste links into `build.py`; rebuild.
6. Submit a test order end-to-end; then submit `sitemap.xml` to Google Search Console + Bing.

## Automated vs manual
- **Automated:** intake → Airtable order → pro matching → SMS offer with claim link → claim → Stripe subscription/credit billing → webhook status sync.
- **Manual at launch:** recruiting the first 5 pros, answering calls, handling unmatched orders.

## Legal posture
Introduction/advertising platform only. Flat fees, never a % of the job. No escrow, no job payments. Pros self-attest license/insurance; terms and privacy pages on every page.
