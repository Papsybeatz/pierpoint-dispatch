const app = require('./app');
const { port, airtable } = require('./config');

if (!airtable.token || !airtable.baseId) {
  console.warn('AIRTABLE_TOKEN or AIRTABLE_BASE_ID is missing: intake, claim and webhook will fail');
}

const server = app.listen(port, '0.0.0.0', () => console.log(`pierpoint-dispatch listening on ${port}`));
process.on('SIGTERM', () => server.close(() => process.exit(0)));
