const express = require('express');
const airtable = require('../airtable');
const { logEvent } = require('../events');

const router = express.Router();
// Stops two simultaneous taps on one link from both claiming (single instance only).
const inFlight = new Set();

const unavailable = [409, 'This lead offer is no longer available'];

// Looks up an offer and says why it can't be claimed, if it can't.
async function findOffer(token) {
  const notFound = [404, 'Claim link not found'];
  if (!token) return { problem: notFound };
  const [assignment] = await airtable.list('Assignments', `{claim_token}=${airtable.quote(token)}`);
  if (!assignment) return { problem: notFound };
  const { status, claim_deadline: deadline } = assignment.fields;
  if (status !== 'offered') return { problem: unavailable };
  if (!(Date.parse(deadline) >= Date.now())) return { problem: [410, 'The claim window has closed'] };
  return { assignment };
}

const tokenOf = (req) => (typeof req.query.t === 'string' ? req.query.t : '');
const refuse = (res, [status, error]) => res.status(status).json({ ok: false, error });

const page = (body) => `<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>PierPoint Dispatch</title>
<style>body{font:18px system-ui,sans-serif;max-width:24rem;margin:20vh auto;padding:0 1rem;text-align:center}
button{font:inherit;width:100%;padding:1rem;border:0;border-radius:8px;background:#14532d;color:#fff}</style>
${body}</html>`;

// Opening the link never claims: SMS scanners and link previews send GET requests.
router.get('/', async (req, res) => {
  const token = tokenOf(req);
  const { problem } = await findOffer(token);
  res.set({ 'Cache-Control': 'no-store', 'Referrer-Policy': 'no-referrer' });
  if (problem) return res.status(problem[0]).send(page(`<h1>${problem[1]}</h1>`));
  res.send(page(`<h1>New lead for you</h1>
<form method="post" action="/api/claim?t=${encodeURIComponent(token)}"><button>Claim lead</button></form>`));
});

router.post('/', async (req, res) => {
  const token = tokenOf(req);
  if (inFlight.has(token)) return refuse(res, unavailable);
  inFlight.add(token);
  try {
    const { assignment, problem } = await findOffer(token);
    if (problem) return refuse(res, problem);
    const { order, pro } = assignment.fields;

    const claimedAt = new Date().toISOString();
    await airtable.update('Assignments', assignment.id, { status: 'claimed', outcome: 'won', claimed_at: claimedAt, updated_at: claimedAt });
    if (order?.[0]) await airtable.update('Orders', order[0], { status: 'claimed', claimed_at: claimedAt, updated_at: claimedAt });
    await logEvent({ type: 'lead_claimed', actor: 'pro', order: order?.[0], pro: pro?.[0], assignment: assignment.id, payload: { claimed_at: claimedAt } })
      .catch((e) => console.error(`Event write failed: ${e.message}`));
    const message = 'Lead claimed. Contact the homeowner soon.';
    // The button submits a form, so a browser gets a page and API clients get JSON.
    if (req.accepts(['json', 'html']) === 'html') return res.send(page(`<h1>${message}</h1>`));
    res.json({ ok: true, message, claimed_at: claimedAt });
  } finally {
    inFlight.delete(token);
  }
});

module.exports = router;
