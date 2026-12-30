import { auth, review } from './auth.js';
import { icon } from './icon.js';
import { news } from './news.js';
import { allowed, full, store, remove, stats, clock, message } from './logs.js';
// Ronin site worker (18 Dec 2026): static site (public/) + anonymous /ronin report inbox.
// POST /api/report  {text, website(honeypot)} -> {id}      GET /api/report/<id> -> status (never the text)
// GET  /api/stats   -> public numbers for /learned.html
// Privacy: no IP, no cookies, no names stored. /ronin report text has no character or realm name.
// 21 Dec 2026 (5.3.0): POST /api/log  gzip body (made in the player's browser: only the player's own lines, every player
// name and player id replaced by P1, P2...) -> {id: L-XXXXXXXX}; the file is stored in R2 (src/logs.js), one line about it in D1,
// GET /api/report/<L-id> = status. Max 10 MB compressed. Ron1n reads them with tools/get_logs.py; deleted after 30 days.
const MAX = 12000;
const json = (o, s = 200, cache = 'no-store') => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': cache } });

async function sha(t) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
}
function newId(p = 'R') {
  const a = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', r = crypto.getRandomValues(new Uint8Array(8));
  return p + '-' + [...r].map(x => a[x % a.length]).join('');
}
const LOG_MAX = 10 * 1024 * 1024;
const ENOUGH = 'That is a lot for one day, thank you! Please send the rest tomorrow.';
async function shaBytes(b) {
  const d = await crypto.subtle.digest('SHA-256', b);
  return [...new Uint8Array(d)].map(x => x.toString(16).padStart(2, '0')).join('');
}
function parse(t) {
  const m = (re) => { const x = t.match(re); return x ? x[1] : null; };
  const world = /^Forever talents:/m.test(t) ? 'forever' : 'retail';   // the add-on writes this line only on a WoW: Forever client
  const ch = t.match(/Character:\s*(Death Knight|Demon Hunter)\s+([A-Za-z ]*?)\s*(\(|\|)/) || t.match(/Character:\s*([A-Za-z ]+?)\s+([A-Za-z ]*?)\s*(\(|\|)/) || t.match(/Character:\s*(\S+)\s+([^(|\n]*?)\s*(\(|\|)/);   // second: Chinese, Russian, Korean clients
  let fights = 0, presses = 0;
  for (const x of t.matchAll(/(\d+) presses in (\d+) fights/g)) { presses += +x[1]; fights += +x[2]; }
  return { version: m(/Ronin (\d+(?:\.\d+){1,3})/), world, cls: ch ? ch[1].trim() : null, spec: ch ? ch[2].trim() : null,
           level: +(m(/level (\d+)/) || 0) || null, fights, presses };
}
// Films in parts: Safari on iPhone / iPad plays a video only when the server answers byte ranges (static assets do not).
async function film(req, env) {
  const full = await env.ASSETS.fetch(new Request(req.url, { method: 'GET' }));
  if (full.status !== 200) return full;
  const h = new Headers(full.headers); h.set('accept-ranges', 'bytes');
  const m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.get('range') || '');
  if (!m || (!m[1] && !m[2])) return new Response(req.method === 'HEAD' ? null : full.body, { status: 200, headers: h });
  const buf = await full.arrayBuffer(), n = buf.byteLength;
  const a = m[1] ? +m[1] : Math.max(0, n - +m[2]), b = m[1] && m[2] ? Math.min(+m[2], n - 1) : n - 1;
  if (a > b || a >= n) return new Response(null, { status: 416, headers: { 'content-range': `bytes */${n}` } });
  h.set('content-range', `bytes ${a}-${b}/${n}`); h.set('content-length', String(b - a + 1));
  return new Response(req.method === 'HEAD' ? null : buf.slice(a, b + 1), { status: 206, headers: h });
}

export default {
  async fetch(req, env, ctx) {
    if ((req.method === 'GET' || req.method === 'HEAD') && /^\/assets\/[\w-]+\.mp4$/.test(new URL(req.url).pathname)) return film(req, env);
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
      if (!await allowed(req, env, 'report', text.length)) return json({ error: ENOUGH }, 429);
      const p = parse(text), id = newId();
      await env.DB.prepare('INSERT INTO reports (id, created, version, world, class, spec, level, fights, presses, text, hash) VALUES (?, datetime(\'now\'), ?, ?, ?, ?, ?, ?, ?, ?, ?)')
        .bind(id, p.version, p.world, p.cls, p.spec, p.level, p.fights, p.presses, text, h).run();
      return json({ id });
    }
    if (url.pathname === '/api/log' && req.method === 'POST') {
      if (req.headers.get('x-ronin-hp')) return json({ id: newId('L') });          // honeypot
      const len = +(req.headers.get('content-length') || 0);
      if (len > LOG_MAX) return json({ error: 'The log is too big after packing (max 10 MB). Send a shorter log: a few fights are enough.' }, 413);
      if (await full(env)) return json({ error: 'The log inbox is full right now. Please try again in a few days, and thank you!' }, 503);
      const buf = new Uint8Array(await req.arrayBuffer());
      if (buf.length < 200 || buf.length > LOG_MAX) return json({ error: 'The log is empty or too big (max 10 MB packed).' }, 400);
      if (buf[0] !== 0x1f || buf[1] !== 0x8b) return json({ error: 'Please use the button on this page: it packs and anonymizes the log for you.' }, 400);
      const h = await shaBytes(buf);
      const dup = await env.DB.prepare("SELECT id FROM logs WHERE hash = ?").bind(h).first();
      if (dup) return json({ id: dup.id, again: true });
      if (!await allowed(req, env, 'log', buf.length)) return json({ error: ENOUGH }, 429);
      const id = newId('L');
      const meta = (k) => { const v = req.headers.get(k); return v == null ? null : String(v).slice(0, 8000); };
      // 24 Dec 2026: a note longer than 300 letters was cut in the middle of a %XX code, decoding failed and the player read "No connection". Everything is read BEFORE the first write now.
      const num = (k) => { const v = Math.floor(+(meta(k) || 0)); return Number.isFinite(v) ? v : 0; };
      const note = (() => { let t = meta('x-ronin-note') || ''; for (let i = 0; i < 12 && t; i++) { try { return decodeURIComponent(t).slice(0, 600); } catch { t = t.slice(0, -1); } } return ''; })();
      await store(env, id, buf, { raw: num('x-ronin-raw'), lines: num('x-ronin-lines'), fights: num('x-ronin-fights'), world: meta('x-ronin-world'), note, hash: h });
      return json({ id });
    }
    // 28 Dec 2026 (Ronin Client 0.3.6): the player writes a few words about his own report. Only Ron1n reads them; no address gives them out.
    if (url.pathname === '/api/message' && req.method === 'POST') {
      if (+(req.headers.get('content-length') || 0) > 9000) return json({ error: 'This message is too long.' }, 413);
      let b; try { b = await req.json(); } catch { return json({ error: 'Send JSON.' }, 400); }
      const [s, o] = await message(req, env, String(b?.id || ''), String(b?.hash || ''), String(b?.text || ''));
      return json(s === 429 ? { error: ENOUGH } : o, s);
    }
    const lm = url.pathname.match(/^\/api\/report\/(L-[A-Z0-9]{8})$/);
    if (lm && req.method === 'GET') {
      const r = await env.DB.prepare('SELECT id, created, world, status, fixed_in, reply AS note FROM logs WHERE id = ?').bind(lm[1]).first();
      return r ? json(Object.assign({ log: true }, r)) : json({ error: 'No combat log with this code.' }, 404);
    }
    // 25 Dec 2026 (Ronin Client): whoever sent a log can delete it. Proof = the SHA-256 of the file, which only the sender has.
    const rm = url.pathname.match(/^\/api\/report\/(R-[A-Z0-9]{8})$/);     // the same for a report: the proof is the SHA-256 of its text
    if (rm && req.method === 'DELETE') {
      const h = req.headers.get('x-ronin-hash') || '';
      if (!/^[0-9a-f]{64}$/.test(h)) return json({ error: 'The proof is missing.' }, 400);
      const r = await env.DB.prepare('DELETE FROM reports WHERE id = ? AND hash = ?').bind(rm[1], h).run();
      if (r.meta.changes) await env.DB.prepare('DELETE FROM messages WHERE report = ?').bind(rm[1]).run();
      return r.meta.changes ? json({ deleted: true }) : json({ error: 'No report with this code.' }, 404);
    }
    const dm = url.pathname.match(/^\/api\/log\/(L-[A-Z0-9]{8})$/);
    if (dm && req.method === 'DELETE') {
      const h = req.headers.get('x-ronin-hash') || '';
      if (!/^[0-9a-f]{64}$/.test(h)) return json({ error: 'The proof is missing.' }, 400);
      return await remove(env, dm[1], h) ? json({ deleted: true }) : json({ error: 'No combat log with this code.' }, 404);
    }
    const sm = url.pathname.match(/^\/api\/report\/(R-[A-Z0-9]{8})$/);
    if (sm && req.method === 'GET') {
      const r = await env.DB.prepare('SELECT id, created, version, world, class, spec, status, fixed_in, note FROM reports WHERE id = ?').bind(sm[1]).first();
      return r ? json(r) : json({ error: 'No report with this code.' }, 404);
    }
    if (url.pathname === '/api/stats' && req.method === 'GET') {
      return json(await stats(env), 200, 'public, max-age=300');
    }
    if (url.pathname.startsWith('/api/auth/')) { const r = await auth(req, env, url); if (r) return r; }
    if (url.pathname.startsWith('/api/icon/')) { const r = await icon(req, env, url, ctx); if (r) return r; }
    { const r = url.pathname.startsWith('/api/') && await review(req, env, url); if (r) return r; }
    if (url.pathname.startsWith('/api/')) return json({ error: 'Not found.' }, 404);
    return env.ASSETS.fetch(req);
  },
  async scheduled(ev, env) { try { await news(env); } catch (e) { console.log('news', String(e)); } await clock(env); }
};
