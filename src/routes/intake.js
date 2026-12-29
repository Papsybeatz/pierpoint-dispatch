const crypto = require('node:crypto');
const express = require('express');
const multer = require('multer');
const config = require('../config');
const airtable = require('../airtable');
const { logEvent } = require('../events');
const { sendSms } = require('../sms');
const { matchPros } = require('../matching');
const { createLimiter } = require('../ratelimit');
const { peerIp, clientIp } = require('../client');

// Form label -> Orders.trade option.
const TRADES = {
  'Foundation repair': 'Foundation repair',
  'Basement wall repair / waterproofing': 'Basement waterproofing',
  'Crawl space encapsulation': 'Crawl space',
  'Concrete leveling': 'Concrete leveling',
  Plumbing: 'Plumbing',
  HVAC: 'HVAC',
  Electrical: 'Electrical',
  Handyman: 'Handyman',
  'Other / not sure': 'Other',
};
const URGENCIES = { Emergency: 'emergency', 'Within 48 hours': '48h', 'This week': 'this_week', Flexible: 'flexible' };
const CONTACTS = { 'Call or text': 'phone_call', Call: 'phone_call', Text: 'text', Email: 'email' };
// Only site labels that fit inside one budget_range option. "$1,000-$5,000" and the like
// span two, so they are kept as text in problem_description.
const BUDGETS = { '': '', 'Under $1,000': 'under_1000', '$25,000+': '15000_plus' };
const BUDGET_RANGES = ['under_1000', '1000_3000', '3000_7000', '7000_15000', '15000_plus', 'not_sure'];
const FIELDS = [
  'name', 'phone', 'email', 'preferred_contact', 'service', 'message', 'urgency', 'budget',
  'address', 'city', 'state', 'zip', 'source_page', 'source_url', 'utm_source', 'utm_medium',
  'utm_campaign', 'form_version', 'consent',
];

const router = express.Router();
const visitorLimit = createLimiter(10, 15 * 60000);
// Ceiling per connecting address. Higher, because all website visitors arrive through
// Vercel; it still stops a direct caller who fakes a new visitor address each time.
const peerLimit = createLimiter(100, 15 * 60000);
// Caps the texts anyone can trigger to one number, whatever IP they come from.
const phoneLimit = createLimiter(3, 60 * 60000);

function tooMany(res, seconds) {
  res.set('Retry-After', String(seconds));
  return res.status(429).json({ ok: false, error: 'Too many requests, please try again later' });
}

// Runs before the upload parser so rejected requests aren't buffered.
// A visitor who is already blocked doesn't use up the shared ceiling.
function limitByIp(req, res, next) {
  const wait = visitorLimit(clientIp(req)) || peerLimit(peerIp(req));
  return wait ? tooMany(res, wait) : next();
}
const upload = multer({ limits: { fileSize: 10 * 1024 * 1024, files: 5, fields: 30 } });

function parse(body) {
  const data = {};
  for (const key of FIELDS) data[key] = String(body?.[key] ?? '').trim();
  const errors = [];
  if (!data.name) errors.push('name is required');
  const digits = data.phone.replace(/\D/g, '');
  if (digits.length < 10 || digits.length > 15) errors.push('phone must have 10 to 15 digits');
  if (!Object.hasOwn(TRADES, data.service)) errors.push(`service must be one of: ${Object.keys(TRADES).join(', ')}`);
  if (!/^\d{5}(-\d{4})?$/.test(data.zip)) errors.push('zip must be a 5-digit ZIP code');
  if (data.consent !== 'yes') errors.push('consent must be "yes"');
  data.urgency ||= 'Flexible';
  if (!Object.hasOwn(URGENCIES, data.urgency)) errors.push(`urgency must be one of: ${Object.keys(URGENCIES).join(', ')}`);
  data.preferred_contact ||= 'Call or text';
  if (!Object.hasOwn(CONTACTS, data.preferred_contact)) errors.push(`preferred_contact must be one of: ${Object.keys(CONTACTS).join(', ')}`);
  data.zip = data.zip.slice(0, 5);
  return { data, errors };
}

function orderFields(data, orderId, photo) {
  const range = BUDGET_RANGES.includes(data.budget) ? data.budget
    : Object.hasOwn(BUDGETS, data.budget) ? BUDGETS[data.budget] : undefined;
  const now = new Date().toISOString();
  return {
    order_id: orderId,
    created_at: now,
    updated_at: now,
    status: 'new',
    trade: TRADES[data.service],
    service: data.service,
    problem_description: [data.message, range === undefined && `Budget: ${data.budget}`].filter(Boolean).join('\n'),
    urgency: URGENCIES[data.urgency],
    address: data.address,
    city: data.city,
    state: data.state.toUpperCase() || 'KS',
    zip: data.zip,
    name: data.name,
    phone: data.phone,
    email: data.email,
    preferred_contact: CONTACTS[data.preferred_contact],
    budget_range: range,
    photo_name: photo,
    consent_tcpa: true,
    consent_text_version: data.form_version || 'marketplace-v1',
    source_page: data.source_page,
    source_url: data.source_url,
    utm_source: data.utm_source,
    utm_medium: data.utm_medium,
    utm_campaign: data.utm_campaign,
  };
}

async function offerToPros(order, data) {
  const trade = TRADES[data.service];
  const pros = await matchPros(trade, data.zip);
  const now = new Date();
  if (!pros.length) {
    await logEvent({ type: 'fallback_triggered', order: order.id, payload: { reason: 'unmatched', trade, zip: data.zip } });
    // "unmatched" is not in the schema's status options yet, so let Airtable add it.
    await airtable.update('Orders', order.id, { status: 'unmatched', updated_at: now.toISOString() }, { typecast: true });
    return 0;
  }

  const minutes = data.urgency === 'Emergency' ? 15 : 60;
  const deadline = new Date(now.getTime() + minutes * 60000).toISOString();
  const offers = pros.map((pro) => {
    const token = crypto.randomUUID();
    return { pro, url: `https://${config.siteDomain}/api/claim?t=${token}`, token };
  });
  await airtable.create('Assignments', offers.map(({ pro, token, url }, i) => ({
    assignment_id: `ASG-${crypto.randomUUID()}`,
    order: [order.id],
    pro: [pro.id],
    status: 'offered',
    outcome: 'pending',
    rank: i + 1,
    wave: 1,
    claim_token: token,
    claim_url: url,
    claim_deadline: deadline,
    notified_at: now.toISOString(),
    notification_channel: 'sms',
    created_at: now.toISOString(),
    updated_at: now.toISOString(),
  })));
  await airtable.update('Orders', order.id, {
    status: 'matched',
    matched_at: now.toISOString(),
    updated_at: now.toISOString(),
    claim_deadline: deadline,
    assigned_pro_count: offers.length,
    escalation_wave: 1,
  });

  const place = [data.city, data.zip].filter(Boolean).join(' ');
  await Promise.all(offers.map(({ pro, url }) => {
    if (!pro.fields.phone) return console.warn(`Pro ${pro.id} has no phone; SMS skipped`);
    return sendSms(pro.fields.phone,
      `New ${data.service} lead — ${place}. ${data.urgency}. Budget: ${data.budget || 'not specified'}. ` +
      `Claim in ${minutes} min: ${url}`);
  }));
  return offers.length;
}

router.post('/', limitByIp, upload.any(), async (req, res) => {
  // Honeypot: bots get a success response and nothing is stored or sent.
  if (req.body?._gotcha) return res.json({ ok: true });

  const { data, errors } = parse(req.body);
  if (errors.length) return res.status(422).json({ ok: false, errors });

  const wait = phoneLimit(data.phone.replace(/\D/g, '').slice(-10));
  if (wait) return tooMany(res, wait);

  const orderId = `ORD-${new Date().toISOString().slice(0, 10).replaceAll('-', '')}-${crypto.randomBytes(3).toString('hex').toUpperCase()}`;
  const photo = req.files?.find((f) => f.fieldname === 'photo')?.originalname;
  const [order] = await airtable.create('Orders', [orderFields(data, orderId, photo)]);

  await sendSms(data.phone,
    `PierPoint Dispatch: We got your request for ${data.service} in ${data.city || data.zip}. ` +
    `Up to 3 local pros may contact you at ${data.phone}. Not a contractor; you choose who to hire. Reply STOP to opt out.`);

  // The order is already saved. Failing the request now would make the homeowner
  // resubmit and create a duplicate, so record the problem and report success.
  let matched = 0;
  try {
    matched = await offerToPros(order, data);
  } catch (err) {
    console.error(`Matching failed for order ${orderId}: ${err.message}`);
    await logEvent({ type: 'error', order: order.id, payload: { stage: 'matching', error: err.message } })
      .catch((e) => console.error(`Event write failed: ${e.message}`));
  }

  res.json({ ok: true, order_id: orderId, matched });
});

module.exports = router;
