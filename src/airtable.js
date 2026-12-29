const { airtable: cfg } = require('./config');

const MAX_ATTEMPTS = 5;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function request(method, table, { id, query, body } = {}) {
  if (!cfg.token || !cfg.baseId) {
    const err = new Error('Airtable is not configured: set AIRTABLE_TOKEN and AIRTABLE_BASE_ID');
    err.status = 503;
    throw err;
  }
  let url = `${cfg.apiUrl}/${cfg.baseId}/${encodeURIComponent(table)}`;
  if (id) url += `/${id}`;
  if (query) url += `?${new URLSearchParams(query)}`;

  for (let attempt = 1; ; attempt++) {
    const res = await fetch(url, {
      method,
      headers: { Authorization: `Bearer ${cfg.token}`, 'Content-Type': 'application/json' },
      body: body && JSON.stringify(body),
      signal: AbortSignal.timeout(15000),
    });
    if (res.ok) return res.json();
    // A 429 was not processed, so any method is safe to repeat. A 5xx on a create may
    // already have written the row, so only reads and updates retry it.
    const retryable = res.status === 429 || (res.status >= 500 && method !== 'POST');
    if (retryable && attempt < MAX_ATTEMPTS) {
      const retryAfter = Number(res.headers.get('retry-after')) * 1000;
      await sleep(retryAfter || 500 * 2 ** (attempt - 1));
      continue;
    }
    throw new Error(`Airtable ${method} ${table} failed: ${res.status} ${await res.text()}`);
  }
}

// Airtable rejects empty strings on typed fields, so blank values are left out.
const clean = (fields) =>
  Object.fromEntries(Object.entries(fields).filter(([, v]) => v !== undefined && v !== null && v !== ''));

async function create(table, rows) {
  const created = [];
  for (let i = 0; i < rows.length; i += 10) {
    const records = rows.slice(i, i + 10).map((fields) => ({ fields: clean(fields) }));
    const res = await request('POST', table, { body: { records } });
    created.push(...res.records);
  }
  return created;
}

// typecast lets Airtable add a missing select option; only pass it on purpose.
const update = (table, id, fields, { typecast = false } = {}) =>
  request('PATCH', table, { id, body: { fields: clean(fields), typecast } });

async function list(table, filterByFormula) {
  const records = [];
  let offset;
  do {
    const query = { filterByFormula, pageSize: '100', ...(offset && { offset }) };
    const page = await request('GET', table, { query });
    records.push(...page.records);
    offset = page.offset;
  } while (offset);
  return records;
}

// Quotes a value for use inside a formula.
const quote = (value) => `'${String(value).replace(/\\/g, '\\\\').replace(/'/g, "\\'")}'`;

module.exports = { create, update, list, quote };
