const test = require('node:test');
const assert = require('node:assert');
const Stripe = require('stripe');
const { createMock } = require('./mock');
const sample = require('../blueprint/sample-order.json');
const schema = require('../blueprint/airtable-schema.json');

const mock = createMock();
let base, servers;

test.before(async () => {
  const listen = (app) => new Promise((r) => { const s = app.listen(0, () => r(s)); });
  const m = await listen(mock.app);
  const url = `http://127.0.0.1:${m.address().port}`;
  Object.assign(process.env, {
    AIRTABLE_API_URL: `${url}/v0`, AIRTABLE_TOKEN: 'test', AIRTABLE_BASE_ID: 'appTest',
    TWILIO_API_URL: `${url}/twilio`, TWILIO_ACCOUNT_SID: 'ACtest', TWILIO_AUTH_TOKEN: 'test', TWILIO_FROM: '+15550100000',
    STRIPE_WEBHOOK_SECRET: 'whsec_test',
  });
  const a = await listen(require('../src/app'));
  base = `http://127.0.0.1:${a.address().port}`;
  servers = [m, a];
  const pro = (id, fields) => ({ id, fields: { trades: ['Foundation repair'], zip_codes_csv: '67208, 67206', status: 'active', phone: '5550100200', email: `${id}@x.com`, ...fields } });
  mock.db.Pros.push(
    pro('recStarter', { tier: 'Starter', lead_credits_remaining: 2, rating_avg: 5 }),
    pro('recElite', { tier: 'Elite', rating_avg: 4 }),
    pro('recPro', { tier: 'Pro', rating_avg: 4.5 }),
    pro('recCredit', { tier: 'PayAsYouGo', lead_credits_remaining: 9, rating_avg: 5 }),
    pro('recBroke', { tier: 'Starter', lead_credits_remaining: 0 }),
    pro('recPaused', { tier: 'Elite', status: 'paused' }),
  );
});
test.after(() => servers.forEach((s) => { s.closeAllConnections(); s.close(); }));

let caller = 0;
const post = (body) => fetch(`${base}/api/intake`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ ...body, phone: `614555${1000 + caller++}` }) });

// Run after the other tests: checks everything the mock received against the real schema.
function checkSchema() {
  for (const table of schema.tables) {
    for (const { fields } of mock.db[table.name] ?? []) {
      for (const [name, value] of Object.entries(fields)) {
        const field = table.fields.find((f) => f.name === name);
        if (table.name === 'Pros' && value === undefined) continue;
        assert.ok(field, `${table.name}.${name} is not in the schema`);
        if (field.type === 'singleSelect' && value !== 'unmatched') {
          assert.ok(field.options.split(', ').includes(value), `${table.name}.${name}=${value}`);
        }
      }
    }
  }
}

test('health and CORS preflight', async () => {
  assert.deepStrictEqual(await (await fetch(`${base}/api/health`)).json(), { ok: true, service: 'pierpoint-dispatch' });
  const pre = await fetch(`${base}/api/intake`, { method: 'OPTIONS', headers: { Origin: 'https://x.test', 'Access-Control-Request-Method': 'POST' } });
  assert.strictEqual(pre.status, 204);
  assert.strictEqual(pre.headers.get('access-control-allow-origin'), '*');
});

test('validation and honeypot write nothing', async () => {
  assert.strictEqual((await post({ ...sample, consent: 'no' })).status, 422);
  assert.deepStrictEqual(await (await post({ _gotcha: 'bot' })).json(), { ok: true });
  assert.strictEqual(mock.db.Orders.length, 0);
});

test('intake creates order, top 3 assignments and 4 texts, surviving a 429', async () => {
  mock.state.rateLimit = 1;
  const json = await (await post(sample)).json();
  assert.strictEqual(json.ok, true);
  assert.strictEqual(json.matched, 3);
  assert.strictEqual(mock.db.Orders[0].fields.order_id, json.order_id);
  assert.deepStrictEqual(mock.db.Assignments.map((a) => a.fields.pro[0]), ['recElite', 'recPro', 'recStarter']);
  assert.strictEqual(mock.sms.length, 4);
  assert.match(mock.sms[1].Body, /Claim in 60 min: https:\/\/pierpointdispatch\.com\/api\/claim\?t=/);
});

test('every field written and every select value exists in the blueprint schema', async () => {
  const order = mock.db.Orders[0].fields;
  assert.deepStrictEqual(
    [order.status, order.urgency, order.preferred_contact, order.consent_tcpa, order.budget_range],
    ['matched', '48h', 'text', true, undefined]);
  assert.strictEqual(order.problem_description, `${sample.message}\nBudget: ${sample.budget}`);
  mock.db.Pros.push({ id: 'recBase', fields: { trades: ['Plumbing', 'Basement waterproofing'], zip_codes_csv: '67208', status: 'active', tier: 'Elite' } });
  const json = await (await post({ ...sample, service: 'Basement wall repair / waterproofing', budget: '$25,000+' })).json();
  assert.strictEqual(json.matched, 1);
  assert.strictEqual(mock.db.Orders.at(-1).fields.trade, 'Basement waterproofing');
  assert.strictEqual(mock.db.Orders.at(-1).fields.budget_range, '15000_plus');
});

test('multipart emergency with no match is unmatched', async () => {
  const form = new FormData();
  for (const [k, v] of Object.entries({ ...sample, zip: '99999', urgency: 'Emergency' })) form.append(k, v);
  const json = await (await fetch(`${base}/api/intake`, { method: 'POST', body: form })).json();
  assert.strictEqual(json.matched, 0);
  assert.strictEqual(mock.db.Orders.at(-1).fields.status, 'unmatched');
  assert.strictEqual(mock.db.Events.at(-1).fields.event_type, 'fallback_triggered');
});

test('claim: 200, 409, 410, 404', async () => {
  const [a, b] = mock.db.Assignments;
  const claim = async (t) => (await fetch(`${base}/api/claim?t=${t}`, { method: 'POST' })).status;
  const opened = await fetch(`${base}/api/claim?t=${a.fields.claim_token}`);
  assert.match(await opened.text(), /<form method="post"/);
  assert.strictEqual(a.fields.status, 'offered');
  assert.strictEqual(await claim(a.fields.claim_token), 200);
  assert.deepStrictEqual([a.fields.status, a.fields.outcome, mock.db.Orders[0].fields.status], ['claimed', 'won', 'claimed']);
  assert.strictEqual(await claim(a.fields.claim_token), 409);
  b.fields.claim_deadline = new Date(Date.now() - 1000).toISOString();
  assert.strictEqual(await claim(b.fields.claim_token), 410);
  assert.strictEqual(await claim('nope'), 404);
});

test('stripe: signature, activation, cancellation, redelivery', async () => {
  const send = (id, type, object, secret = 'whsec_test') => {
    const payload = JSON.stringify({ id, type, data: { object } });
    const signature = Stripe.webhooks.generateTestHeaderString({ payload, secret });
    return fetch(`${base}/api/stripe-webhook`, { method: 'POST', headers: { 'Content-Type': 'application/json', 'stripe-signature': signature }, body: payload });
  };
  const pro = mock.db.Pros.find((p) => p.id === 'recPaused');
  const checkout = { customer_details: { email: 'RECPAUSED@x.com' }, customer: 'cus_1', subscription: 'sub_1' };
  assert.strictEqual((await send('evt_0', 'checkout.session.completed', checkout, 'whsec_wrong')).status, 400);
  await send('evt_1', 'checkout.session.completed', checkout);
  assert.deepStrictEqual([pro.fields.status, pro.fields.stripe_customer_id, pro.fields.stripe_subscription_id], ['active', 'cus_1', 'sub_1']);
  await send('evt_2', 'customer.subscription.updated', { id: 'sub_1', customer: 'cus_1', status: 'past_due' });
  assert.strictEqual(pro.fields.status, 'paused');
  await send('evt_3', 'customer.subscription.deleted', { id: 'sub_1', customer: 'cus_1', status: 'canceled' });
  assert.strictEqual(pro.fields.status, 'cancelled');
  assert.strictEqual((await (await send('evt_1', 'checkout.session.completed', checkout)).json()).duplicate, true);
  assert.strictEqual(pro.fields.status, 'cancelled');
});

test('intake is rate limited by phone and by IP', async () => {
  const send = (phone, ip) => fetch(`${base}/api/intake`, {
    method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Real-IP': ip },
    body: JSON.stringify({ ...sample, phone, zip: '99999' }),
  });
  for (let i = 0; i < 3; i++) assert.strictEqual((await send('614-555-0001', `10.0.0.${i}`)).status, 200);
  assert.strictEqual((await send('+1 (614) 555-0001', '10.0.0.9')).status, 429);
  for (let i = 0; i < 10; i++) await send(`61455501${10 + i}`, '10.1.1.1');
  const blocked = await send('6145550199', '10.1.1.1');
  assert.strictEqual(blocked.status, 429);
  assert.ok(Number(blocked.headers.get('retry-after')) > 0);
});

test('records match the schema', checkSchema);

test('website visitors behind one proxy address get separate limits, with a ceiling', async () => {
  const send = (visitor) => fetch(`${base}/api/intake`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'X-Real-IP': '10.9.9.9', 'X-Vercel-Forwarded-For': visitor },
    body: '{}',
  }).then((r) => r.status);
  for (let i = 0; i < 10; i++) assert.strictEqual(await send('203.0.113.1'), 422);
  for (let i = 0; i < 5; i++) assert.strictEqual(await send('203.0.113.1'), 429);
  assert.strictEqual(await send('203.0.113.2'), 422);
  for (let i = 0; i < 89; i++) assert.strictEqual(await send(`198.51.100.${i}`), 422);
  assert.strictEqual(await send('192.0.2.1'), 429);
});
