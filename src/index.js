// Ronin site worker (18 Dec 2026): static site (public/) + anonymous /ronin report inbox.
// POST /api/report  {text, website(honeypot)} -> {id}      GET /api/report/<id> -> status (never the text)
// GET  /api/stats   -> public numbers for /learned.html
// Privacy: no IP, no cookies, no names stored. /ronin report text has no character or realm name.
const MAX = 12000;
const json = (o, s = 200, cache = 'no-store') => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': cache } });

async function sha(t) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
}
function newId() {
  const a = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', r = crypto.getRandomValues(new Uint8Array(8));
  return 'R-' + [...r].map(x => a[x % a.length]).join('');
}
function parse(t) {
  const m = (re) => { const x = t.match(re); return x ? x[1] : null; };
  const world = /^Forever talents:/m.test(t) ? 'forever' : 'retail';   // the add-on writes this line only on a WoW: Forever client
  const ch = t.match(/Character:\s*([A-Za-z ]+?)\s+([A-Za-z ]*?)\s*(\(|\|)/);
  let fights = 0, presses = 0;
  for (const x of t.matchAll(/(\d+) presses in (\d+) fights/g)) { presses += +x[1]; fights += +x[2]; }
  return { version: m(/Ronin (\d+(?:\.\d+){1,3})/), world, cls: ch ? ch[1].trim() : null, spec: ch ? ch[2].trim() : null,
           level: +(m(/level (\d+)/) || 0) || null, fights, presses };
}
export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname === '/api/report' && req.method === 'POST') {
      let body; try { body = await req.json(); } catch { return json({ error: 'Send JSON.' }, 400); }
      if (body.website) return json({ id: newId() });   // honeypot: bots fill every field
      let text = String(body.text || '').replace(/\r/g, '').trim();
      if (text.length < 40 || text.length > MAX) return json({ error: 'Paste the whole /ronin report text (up to ' + MAX + ' letters).' }, 400);
      if (!/^Ronin \d/m.test(text) || !/Character:/.test(text)) return json({ error: 'This does not look like a /ronin report. In game: /ronin report, Copy, then paste it here.' }, 400);
      const extra = String(body.what || '').trim().slice(0, 600);
      if (extra) text += '\nPlayer note: ' + extra;
      const h = await sha(text);
      const dup = await env.DB.prepare("SELECT id FROM reports WHERE hash = ? AND created > datetime('now','-1 day')").bind(h).first();
      if (dup) return json({ id: dup.id, again: true });
      const p = parse(text), id = newId();
      await env.DB.prepare('INSERT INTO reports (id, created, version, world, class, spec, level, fights, presses, text, hash) VALUES (?, datetime(\'now\'), ?, ?, ?, ?, ?, ?, ?, ?, ?)')
        .bind(id, p.version, p.world, p.cls, p.spec, p.level, p.fights, p.presses, text, h).run();
      return json({ id });
    }
    const sm = url.pathname.match(/^\/api\/report\/(R-[A-Z0-9]{8})$/);
    if (sm && req.method === 'GET') {
      const r = await env.DB.prepare('SELECT id, created, version, world, class, spec, status, fixed_in, note FROM reports WHERE id = ?').bind(sm[1]).first();
      return r ? json(r) : json({ error: 'No report with this code.' }, 404);
    }
    if (url.pathname === '/api/stats' && req.method === 'GET') {
      const t = await env.DB.prepare("SELECT COUNT(*) n, COALESCE(SUM(fights),0) f, COALESCE(SUM(presses),0) p, SUM(created > datetime('now','-7 day')) w FROM reports").first();
      const st = (await env.DB.prepare('SELECT status, COUNT(*) n FROM reports GROUP BY status').all()).results;
      const wd = (await env.DB.prepare('SELECT world, COUNT(*) n FROM reports GROUP BY world').all()).results;
      const fx = (await env.DB.prepare("SELECT world, class, spec, fixed_in, note, created FROM reports WHERE status = 'fixed' ORDER BY created DESC LIMIT 20").all()).results;
      return json({ reports: t.n, week: t.w || 0, fights: t.f, presses: t.p, status: st, worlds: wd, fixed: fx }, 200, 'public, max-age=300');
    }
    if (url.pathname.startsWith('/api/')) return json({ error: 'Not found.' }, 404);
    return env.ASSETS.fetch(req);
  }
};
