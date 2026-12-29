const crypto = require('node:crypto');
const airtable = require('./airtable');

async function logEvent({ type, actor = 'system', order, pro, assignment, key, payload }) {
  await airtable.create('Events', [{
    event_id: `evt_${crypto.randomUUID()}`,
    event_type: type,
    idempotency_key: key,
    actor,
    order: order ? [order] : undefined,
    pro: pro ? [pro] : undefined,
    assignment: assignment ? [assignment] : undefined,
    payload_json: JSON.stringify(payload ?? {}).slice(0, 100000),
    created_at: new Date().toISOString(),
  }]);
}

module.exports = { logEvent };
