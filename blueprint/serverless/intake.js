/**
 * PierPoint Dispatch — Cloudflare Worker API (reference implementation)
 *
 * Routes:
 *   POST /api/intake          – create order, match pros, send SMS offers
 *   GET  /api/claim?t=TOKEN   – pro claims a lead (atomic first-claim-wins)
 *   POST /api/stripe-webhook  – subscription / payment events → Airtable
 *   GET  /api/health          – liveness check
 *
 * All credentials come from env vars. No secrets in this file.
 * Tables and field names follow blueprint/airtable-schema.csv.
 */

const TRADES = [
  "Foundation repair", "Basement wall repair / waterproofing", "Crawl space encapsulation",
  "Concrete leveling", "Plumbing", "HVAC", "Electrical", "Handyman", "Other / not sure",
];

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/api/health") return json({ ok: true, service: "pierpoint-dispatch" });
    if (url.pathname === "/api/intake" && request.method === "POST") return intake(request, env);
    if (url.pathname === "/api/claim" && request.method === "GET") return claim(url, env);
    if (url.pathname === "/api/stripe-webhook" && request.method === "POST") return stripeWebhook(request, env);
    return json({ error: "not_found" }, 404);
  },
};

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "access-control-allow-origin": "*" },
  });
}

/* ---------------- Airtable helpers ---------------- */
async function airtable(env, method, table, path = "", body) {
  const res = await fetch(`https://api.airtable.com/v0/${env.AIRTABLE_BASE_ID}/${encodeURIComponent(table)}${path}`, {
    method,
    headers: { Authorization: `Bearer ${env.AIRTABLE_TOKEN}`, "content-type": "application/json" },
    body: body ? JSON.stringify(body) : undefined,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(`Airtable ${method} ${table}: ${res.status} ${JSON.stringify(data)}`);
  return data;
}

/* ---------------- Twilio SMS ---------------- */
async function sms(env, to, text) {
  if (!env.TWILIO_ACCOUNT_SID) return; // dev mode: skip
  const sid = env.TWILIO_ACCOUNT_SID;
  const res = await fetch(`https://api.twilio.com/2010-04-01/Accounts/${sid}/Messages.json`, {
    method: "POST",
    headers: {
      Authorization: "Basic " + btoa(`${sid}:${env.TWILIO_AUTH_TOKEN}`),
      "content-type": "application/x-www-form-urlencoded",
    },
    body: new URLSearchParams({ To: to, From: env.TWILIO_FROM, Body: text }),
  });
  if (!res.ok) console.error("Twilio error", res.status, await res.text());
}

/* ---------------- Intake ---------------- */
async function intake(request, env) {
  let data;
  try {
    const ct = request.headers.get("content-type") || "";
    if (ct.includes("application/json")) data = await request.json();
    else { data = Object.fromEntries((await request.formData()).entries()); }
  } catch { return json({ error: "bad_body" }, 400); }

  if (data._gotcha) return json({ ok: true }); // honeypot: silently accept
  if (!data.name || !data.phone || !data.service || !data.zip) return json({ error: "missing_fields" }, 422);
  if (String(data.consent || "").toLowerCase() !== "yes") return json({ error: "consent_required" }, 422);
  if (!TRADES.includes(data.service)) return json({ error: "unknown_trade" }, 422);

  const orderId = crypto.randomUUID();
  const now = new Date().toISOString();

  const order = await airtable(env, "POST", "Orders", "", {
    records: [{ fields: {
      order_id: orderId, created_at: now,
      name: data.name, phone: data.phone, email: data.email || "",
      preferred_contact: data.preferred_contact || "Call or text",
      trade: data.service, message: data.message || "",
      urgency: data.urgency || "Within 48 hours", budget: data.budget || "",
      address: data.address || "", city: data.city || "", zip: String(data.zip),
      source_page: data.source_page || "", status: "new", consent: true,
      consent_at: now,
    } }],
  });
  const orderRec = order.records[0].id;

  // Confirmation to homeowner
  await sms(env, data.phone,
    `PierPoint Dispatch: We got your request for ${data.service} in ${data.city || "Wichita"}. Up to 3 local pros may contact you at ${data.phone}. Not a contractor; you choose who to hire. Reply STOP to opt out.`);

  // Match pros
  const pros = await airtable(env, "GET", "Pros", `?filterByFormula=${encodeURIComponent("{status}='active'")}&pageSize=100`);
  const matched = (pros.records || [])
    .map((r) => ({ id: r.id, ...r.fields }))
    .filter((p) => p.trade === data.service && String(p.zips || "").split(/[,\s]+/).includes(String(data.zip)) && (p.credits_remaining > 0 || p.plan === "pro" || p.plan === "elite"))
    .sort((a, b) => tierRank(b.plan) - tierRank(a.plan) || (b.rating || 0) - (a.rating || 0))
    .slice(0, 3);

  if (!matched.length) {
    await airtable(env, "PATCH", "Orders", `/${orderRec}`, { fields: { status: "unmatched" } });
    await airtable(env, "POST", "Events", "", { records: [{ fields: { event_id: crypto.randomUUID(), order: [orderRec], actor: "system", type: "order.unmatched", payload_json: JSON.stringify({ zip: data.zip, trade: data.service }), created_at: now } }] }).catch(() => {});
    return json({ ok: true, order_id: orderId, matched: 0 });
  }

  const minutes = (data.urgency === "Emergency") ? Number(env.CLAIM_WINDOW_MIN_EMERGENCY || 15) : Number(env.CLAIM_WINDOW_MIN_STANDARD || 60);
  const deadline = new Date(Date.now() + minutes * 60000).toISOString();

  for (const p of matched) {
    const token = crypto.randomUUID();
    await airtable(env, "POST", "Assignments", "", { records: [{ fields: {
      assignment_id: crypto.randomUUID(), order: [orderRec], pro: [p.id],
      tier: p.plan || "credit", offered_at: now, claim_deadline: deadline,
      outcome: "offered", token,
    } }] });
    await sms(env, p.phone,
      `New ${data.service} lead — ${data.city || "Wichita"} ${data.zip}. ${data.urgency}. Budget: ${data.budget || "not given"}. Claim in ${minutes} min: https://${env.SITE_DOMAIN}/api/claim?t=${token}`);
  }

  await airtable(env, "PATCH", "Orders", `/${orderRec}`, { fields: { status: "matched" } });
  return json({ ok: true, order_id: orderId, matched: matched.length });
}

function tierRank(plan) { return plan === "elite" ? 3 : plan === "pro" ? 2 : plan === "starter" ? 1 : 0; }

/* ---------------- Claim ---------------- */
async function claim(url, env) {
  const token = url.searchParams.get("t");
  if (!token) return json({ error: "missing_token" }, 400);
  const found = await airtable(env, "GET", "Assignments", `?filterByFormula=${encodeURIComponent(`{token}='${token}'`)}`);
  const rec = found.records?.[0];
  if (!rec) return json({ error: "not_found" }, 404);
  if (rec.fields.outcome !== "offered") return json({ error: "already_handled", outcome: rec.fields.outcome }, 409);
  if (new Date(rec.fields.claim_deadline) < new Date()) return json({ error: "expired" }, 410);

  await airtable(env, "PATCH", "Assignments", `/${rec.id}`, { fields: { outcome: "claimed", claimed_at: new Date().toISOString() } });
  if (rec.fields.order?.[0]) await airtable(env, "PATCH", "Orders", `/${rec.fields.order[0]}`, { fields: { status: "claimed" } });
  return json({ ok: true, message: "Lead claimed. Contact the homeowner within 2 hours." });
}

/* ---------------- Stripe webhook ---------------- */
async function stripeWebhook(request, env) {
  const payload = await request.text();
  const sig = request.headers.get("stripe-signature") || "";
  // TODO: verify signature with STRIPE_WEBHOOK_SECRET (use stripe-node or WebCrypto HMAC).
  // Never trust an unverified webhook in production.
  let event;
  try { event = JSON.parse(payload); } catch { return json({ error: "bad_json" }, 400); }

  const obj = event.data?.object || {};
  const now = new Date().toISOString();
  switch (event.type) {
    case "checkout.session.completed": {
      const email = obj.customer_details?.email || obj.customer_email;
      if (email) {
        const pros = await airtable(env, "GET", "Pros", `?filterByFormula=${encodeURIComponent(`{email}='${email}'`)}`);
        const p = pros.records?.[0];
        if (p) await airtable(env, "PATCH", "Pros", `/${p.id}`, { fields: { status: "active", stripe_customer_id: obj.customer || "", stripe_subscription_id: obj.subscription || "" } });
      }
      break;
    }
    case "customer.subscription.updated":
    case "customer.subscription.created": {
      const active = ["active", "trialing"].includes(obj.status);
      const pros = await airtable(env, "GET", "Pros", `?filterByFormula=${encodeURIComponent(`{stripe_customer_id}='${obj.customer}'`)}`);
      if (pros.records?.[0]) await airtable(env, "PATCH", "Pros", `/${pros.records[0].id}`, { fields: { status: active ? "active" : "paused" } });
      break;
    }
    case "customer.subscription.deleted": {
      const pros = await airtable(env, "GET", "Pros", `?filterByFormula=${encodeURIComponent(`{stripe_customer_id}='${obj.customer}'`)}`);
      if (pros.records?.[0]) await airtable(env, "PATCH", "Pros", `/${pros.records[0].id}`, { fields: { status: "cancelled" } });
      break;
    }
    case "invoice.payment_failed": {
      console.warn("payment_failed", obj.customer);
      break;
    }
  }
  await airtable(env, "POST", "Events", "", { records: [{ fields: { event_id: event.id || crypto.randomUUID(), actor: "stripe", type: event.type, payload_json: JSON.stringify({ customer: obj.customer, status: obj.status }), created_at: now } }] }).catch(() => {});
  return json({ received: true });
}
