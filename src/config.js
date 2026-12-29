const env = process.env;

module.exports = {
  port: Number(env.PORT) || 3000,
  siteDomain: env.SITE_DOMAIN || 'pierpointdispatch.com',
  airtable: {
    token: env.AIRTABLE_TOKEN,
    baseId: env.AIRTABLE_BASE_ID,
    apiUrl: env.AIRTABLE_API_URL || 'https://api.airtable.com/v0',
  },
  twilio: {
    sid: env.TWILIO_ACCOUNT_SID,
    token: env.TWILIO_AUTH_TOKEN,
    from: env.TWILIO_FROM,
    apiUrl: env.TWILIO_API_URL || 'https://api.twilio.com/2010-04-01',
  },
  stripe: {
    secretKey: env.STRIPE_SECRET_KEY,
    webhookSecret: env.STRIPE_WEBHOOK_SECRET,
  },
};
