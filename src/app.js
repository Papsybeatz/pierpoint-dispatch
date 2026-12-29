const express = require('express');
const cors = require('cors');
const morgan = require('morgan');
const { clientTag } = require('./client');

const app = express();
app.disable('x-powered-by');

// Claim tokens are credentials, so they are masked in the request log.
morgan.token('safe-url', (req) => req.originalUrl.replace(/([?&]t=)[^&]*/g, '$1[redacted]'));
morgan.token('client', clientTag);
app.use(morgan(':method :safe-url :status :response-time ms client=:client'));
app.use('/api', cors());

// Mounted before the JSON parser: signature checks need the raw bytes.
app.use('/api/stripe-webhook', require('./routes/stripe'));

app.use(express.json({ limit: '10mb' }));
app.use(express.urlencoded({ extended: false, limit: '10mb' }));

app.get('/api/health', (req, res) => res.json({ ok: true, service: 'pierpoint-dispatch' }));
app.use('/api/intake', require('./routes/intake'));
app.use('/api/claim', require('./routes/claim'));

app.use((req, res) => res.status(404).json({ ok: false, error: 'Not found' }));

app.use((err, req, res, next) => {
  if (res.headersSent) return next(err);
  const status = err.status || (err.name === 'MulterError' ? 400 : 500);
  console.error(err.message);
  res.status(status).json({ ok: false, error: status < 500 ? 'Bad request' : 'Service error, please try again' });
});

module.exports = app;
