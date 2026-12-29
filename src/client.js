const crypto = require('node:crypto');

// The address that connected to Railway. For website traffic this is Vercel's proxy.
const peerIp = (req) => req.get('x-real-ip') || req.ip;

// The visitor. Vercel passes their address in x-vercel-forwarded-for. A caller hitting
// Railway directly can fake that header, so never rely on it as the only limit.
const clientIp = (req) => req.get('x-vercel-forwarded-for')?.split(',')[0].trim() || peerIp(req);

// Short hash, so logs can tell visitors apart without storing addresses.
const clientTag = (req) => crypto.createHash('sha256').update(String(clientIp(req))).digest('hex').slice(0, 8);

module.exports = { peerIp, clientIp, clientTag };
