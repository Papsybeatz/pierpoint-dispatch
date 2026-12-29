const { twilio: cfg } = require('./config');

function toE164(phone) {
  const digits = String(phone).replace(/\D/g, '');
  if (digits.length === 10) return `+1${digits}`;
  return `+${digits}`;
}

// Never throws: a failed text must not fail the request that triggered it.
async function sendSms(to, body) {
  if (!cfg.sid || !cfg.token || !cfg.from) {
    console.warn('SMS skipped: TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN or TWILIO_FROM is missing');
    return false;
  }
  try {
    const res = await fetch(`${cfg.apiUrl}/Accounts/${cfg.sid}/Messages.json`, {
      method: 'POST',
      headers: { Authorization: `Basic ${Buffer.from(`${cfg.sid}:${cfg.token}`).toString('base64')}` },
      body: new URLSearchParams({ To: toE164(to), From: cfg.from, Body: body }),
      signal: AbortSignal.timeout(10000),
    });
    if (!res.ok) console.error(`SMS failed: ${res.status} ${await res.text()}`);
    return res.ok;
  } catch (err) {
    console.error(`SMS failed: ${err.message}`);
    return false;
  }
}

module.exports = { sendSms };
