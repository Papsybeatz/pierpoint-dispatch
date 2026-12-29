const airtable = require('./airtable');

const TIERS = { Elite: 3, Pro: 2, Starter: 1, PayAsYouGo: 0 };
const zipList = (zips) => String(zips || '').split(/[\s,]+/).filter(Boolean);

async function matchPros(trade, zip) {
  const pros = await airtable.list('Pros', "{status}='active'");
  return pros
    .filter((p) => [p.fields.trades].flat().includes(trade))
    .filter((p) => zipList(p.fields.zip_codes_csv).includes(zip))
    .filter((p) => Number(p.fields.lead_credits_remaining) > 0 || ['Pro', 'Elite'].includes(p.fields.tier))
    .sort((a, b) =>
      (TIERS[b.fields.tier] ?? 0) - (TIERS[a.fields.tier] ?? 0) ||
      (Number(b.fields.rating_avg) || 0) - (Number(a.fields.rating_avg) || 0))
    .slice(0, 3);
}

module.exports = { matchPros };
