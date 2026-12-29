// In-memory stand-in for the Airtable and Twilio REST APIs (tests and local preview).
const express = require('express');

function createMock() {
  const db = { Orders: [], Pros: [], Assignments: [], Events: [] };
  const sms = [];
  const state = { rateLimit: 0 };
  let n = 0;
  const app = express();
  app.use(express.json(), express.urlencoded({ extended: false }));
  app.post('/twilio/Accounts/:sid/Messages.json', (req, res) => { sms.push(req.body); res.status(201).json({}); });
  app.use('/v0/:base/:table', (req, res, next) => {
    if (state.rateLimit > 0) { state.rateLimit--; return res.status(429).json({}); }
    next();
  });
  app.get('/v0/:base/:table', (req, res) => {
    const m = /^(?:LOWER\()?\{(\w+)\}\)?='(.*)'$/.exec(req.query.filterByFormula);
    const records = db[req.params.table].filter((r) => String(r.fields[m[1]] ?? '').toLowerCase() === m[2].toLowerCase());
    res.json({ records });
  });
  app.post('/v0/:base/:table', (req, res) => {
    const records = req.body.records.map((r) => ({ id: `rec${++n}`, fields: r.fields }));
    db[req.params.table].push(...records);
    res.json({ records });
  });
  app.patch('/v0/:base/:table/:id', (req, res) => {
    const record = db[req.params.table].find((r) => r.id === req.params.id);
    Object.assign(record.fields, req.body.fields);
    res.json(record);
  });
  return { app, db, sms, state };
}

module.exports = { createMock };
