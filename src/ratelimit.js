// Fixed-window counter held in memory: resets on restart and is per replica.
function createLimiter(max, windowMs) {
  const hits = new Map();
  setInterval(() => {
    const now = Date.now();
    for (const [key, hit] of hits) if (hit.resetAt <= now) hits.delete(key);
  }, windowMs).unref();

  // Counts one hit. Returns 0 if allowed, otherwise the seconds until the window resets.
  return (key) => {
    const now = Date.now();
    let hit = hits.get(key);
    if (!hit || hit.resetAt <= now) hits.set(key, (hit = { count: 0, resetAt: now + windowMs }));
    return ++hit.count > max ? Math.ceil((hit.resetAt - now) / 1000) : 0;
  };
}

module.exports = { createLimiter };
