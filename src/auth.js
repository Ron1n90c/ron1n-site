// Copyright (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
// Login with Discord + reviews (5.5, 23 Dec 2026). Closed until Ron1n says yes: with REVIEW_LIVE != "1" only the admin can log in.
// Secrets live only in Cloudflare: DISCORD_CLIENT_SECRET, ADMIN_DISCORD_ID.
// Stored: a scrambled code made from the Discord ID (not the ID itself), the display name, the reviews. Never: email, servers,
// messages, IP address. The Discord key is given back at once. A player can delete everything with one button.
const CLIENT = '1585371247259422804', SITE = 'https://ron1n.cc', BACK = SITE + '/api/auth/callback', API = 'https://discord.com/api/v10';
const STATE = '__Host-ronin_state', SESSION = '__Host-ronin_s', DAYS = 30;
export const TARGETS = /^ronin$/;   // one review for Ronin as a whole, no classes (Ron1n, 26 Dec 2026)
const json = (o, s = 200, h = {}) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...h } });
const go = (to, cookies) => { const h = new Headers({ location: to, 'cache-control': 'no-store', 'referrer-policy': 'no-referrer' }); for (const c of cookies) h.append('set-cookie', c); return new Response(null, { status: 302, headers: h }); };
const cookie = (n, v, age) => `${n}=${v}; Path=/; Max-Age=${age}; HttpOnly; Secure; SameSite=Lax`;
const rnd = () => [...crypto.getRandomValues(new Uint8Array(24))].map((x) => x.toString(16).padStart(2, '0')).join('');
const hex = (b) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, '0')).join('');
const sha = async (t) => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)));
async function scramble(id, key) {
  const k = await crypto.subtle.importKey('raw', new TextEncoder().encode(key), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return hex(await crypto.subtle.sign('HMAC', k, new TextEncoder().encode('ronin-user:' + id)));
}
const form = (path, o) => fetch(API + path, { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(o) });
const read = (req, n) => { const m = (req.headers.get('cookie') || '').match(new RegExp('(?:^|;\\s*)' + n + '=([0-9a-f]{48})')); return m ? m[1] : null; };
const live = (env) => String(env.REVIEW_LIVE || '').trim() === '1';

async function who(req, env) {
  const t = read(req, SESSION); if (!t) return null;
  const u = await env.DB.prepare("SELECT u.id, u.name, u.admin FROM sessions s JOIN users u ON u.id = s.user WHERE s.token = ? AND s.expires > datetime('now')").bind(await sha(t)).first();
  return u && (live(env) || u.admin) ? u : null;
}
const clean = (t, n) => String(t || '').replace(/[\u0000-\u0009\u000b-\u001f\u007f\u200b-\u200f\u202a-\u202e\u2060-\u2069\ufeff]/g, '').replace(/\n{3,}/g, '\n\n').trim().slice(0, n);

export async function auth(req, env, url) {
  const p = url.pathname, secret = (env.DISCORD_CLIENT_SECRET || '').trim(), admin = (env.ADMIN_DISCORD_ID || '').trim();
  if (p === '/api/auth/login' && req.method === 'GET') {
    if (!secret) return go('/review.html#login-not-ready', []);
    const state = rnd();
    return go('https://discord.com/oauth2/authorize?' + new URLSearchParams({ client_id: CLIENT, response_type: 'code', redirect_uri: BACK, scope: 'identify', state }), [cookie(STATE, state, 600)]);
  }
  if (p === '/api/auth/callback' && req.method === 'GET') {
    const st = url.searchParams.get('state'), have = read(req, STATE), off = cookie(STATE, '', 0);
    if (!have || !st || have !== st) return go('/review.html#login-again', [off]);
    const code = url.searchParams.get('code') || '';
    if (url.searchParams.get('error') || !code || !secret) return go('/review.html#login-stopped', [off]);
    try {
      const r = await form('/oauth2/token', { client_id: CLIENT, client_secret: secret, grant_type: 'authorization_code', code, redirect_uri: BACK });
      const t = await r.json().catch(() => ({}));
      if (!r.ok || !t.access_token) return go('/review.html#login-again', [off]);
      const u = await (await fetch(API + '/users/@me', { headers: { authorization: 'Bearer ' + t.access_token } })).json();
      await form('/oauth2/token/revoke', { client_id: CLIENT, client_secret: secret, token: t.access_token }).catch(() => {});
      if (!u.id) return go('/review.html#login-again', [off]);
      const isAdmin = !!admin && u.id === admin;
      if (!live(env) && !isAdmin) return go('/review.html#soon', [off]);                       // closed: nothing is stored
      const id = await scramble(u.id, secret), name = clean(u.global_name || u.username, 40) || 'Player', tok = rnd();
      await env.DB.batch([
        env.DB.prepare("INSERT INTO users (id, name, admin, created) VALUES (?, ?, ?, datetime('now')) ON CONFLICT(id) DO UPDATE SET name = excluded.name, admin = excluded.admin").bind(id, name, isAdmin ? 1 : 0),
        env.DB.prepare("DELETE FROM sessions WHERE expires < datetime('now')"),
        env.DB.prepare(`INSERT INTO sessions (token, user, expires) VALUES (?, ?, datetime('now', '+${DAYS} days'))`).bind(await sha(tok), id)]);
      return go('/review.html', [off, cookie(SESSION, tok, DAYS * 86400)]);
    } catch (e) { return go('/review.html#login-again', [off]); }
  }
  return null;
}

export async function review(req, env, url) {
  const p = url.pathname;
  if (p === '/api/reviews' && req.method === 'GET') {
    if (!live(env)) return json({ live: false, reviews: [], score: {} });
    const rows = (await env.DB.prepare("SELECT target, stars, text, plays, reply, shown, updated FROM reviews WHERE status = 'ok' ORDER BY updated DESC LIMIT 200").all()).results;
    const sc = (await env.DB.prepare("SELECT target, COUNT(*) n, AVG(stars) a FROM reviews WHERE status = 'ok' GROUP BY target").all()).results, score = {};
    for (const s of sc) score[s.target] = s.n >= 5 ? { n: s.n, a: Math.round(s.a * 10) / 10 } : { n: s.n };   // an average only from 5 reviews
    return json({ live: true, reviews: rows, score }, 200, { 'cache-control': 'public, max-age=60' });
  }
  const me = await who(req, env);
  if (p === '/api/me' && req.method === 'GET') {
    if (!me) return json({ in: false, live: live(env) });
    const mine = (await env.DB.prepare('SELECT target, stars, text, better, plays, answer, status, reply, shown FROM reviews WHERE user = ?').bind(me.id).all()).results;
    return json({ in: true, live: live(env), name: me.name, admin: !!me.admin, mine });
  }
  if (p === '/api/admin/reviews' && req.method === 'GET') {
    if (!me || !me.admin) return json({ error: 'Not found.' }, 404);
    return json({ reviews: (await env.DB.prepare("SELECT r.id, r.target, r.stars, r.text, r.better, r.plays, r.answer, r.status, r.reply, r.updated, u.name FROM reviews r JOIN users u ON u.id = r.user ORDER BY r.status = 'new' DESC, r.updated DESC LIMIT 300").all()).results });
  }
  if (req.method !== 'POST' || !['/api/review', '/api/logout', '/api/delete-me', '/api/admin/review'].includes(p)) return null;
  // only our own page may send: same origin + our header
  if (req.headers.get('origin') !== SITE || req.headers.get('x-ronin') !== '1') return json({ error: 'Please use the page on ron1n.cc.' }, 403);
  if (!me) return json({ error: 'Please log in again.' }, 401);
  if (p === '/api/logout') { await env.DB.prepare('DELETE FROM sessions WHERE token = ?').bind(await sha(read(req, SESSION))).run(); return json({ ok: 1 }, 200, { 'set-cookie': cookie(SESSION, '', 0) }); }
  if (p === '/api/delete-me') {
    await env.DB.batch(['reviews WHERE user', 'sessions WHERE user', 'users WHERE id'].map((x) => env.DB.prepare(`DELETE FROM ${x} = ?`).bind(me.id)));
    return json({ ok: 1 }, 200, { 'set-cookie': cookie(SESSION, '', 0) });
  }
  let b; try { b = await req.json(); } catch { return json({ error: 'Send JSON.' }, 400); }
  if (p === '/api/admin/review') {
    if (!me.admin) return json({ error: 'Not found.' }, 404);
    if (!Number.isInteger(b.id) || !['ok', 'no', 'new'].includes(b.status)) return json({ error: 'Unknown review.' }, 400);
    await env.DB.prepare('UPDATE reviews SET status = ?, reply = ?, answer = ? WHERE id = ?').bind(b.status, clean(b.reply, 600) || null, clean(b.answer, 600) || null, b.id).run();
    return json({ ok: 1 });
  }
  const target = String(b.target || ''), stars = b.stars, text = clean(b.text, 800);
  const better = clean(b.better, 1200), plays = ['Retail', 'WoW: Forever', 'Retail and WoW: Forever'].includes(b.plays) ? b.plays : null;   // better = only for Ron1n, never in /api/reviews
  if (!TARGETS.test(target) || target.length > 80) return json({ error: 'Please use the page on ron1n.cc.' }, 400);
  if (!Number.isInteger(stars) || stars < 1 || stars > 5) return json({ error: 'Pick 1 to 5 stars.' }, 400);
  const n = await env.DB.prepare("SELECT COUNT(*) n FROM reviews WHERE user = ? AND updated > datetime('now', '-1 day')").bind(me.id).first();
  if (n && n.n >= 20) return json({ error: 'That is a lot of reviews for one day. Please go on tomorrow.' }, 429);
  await env.DB.prepare("INSERT INTO reviews (user, target, stars, text, better, plays, shown, status, created, updated) VALUES (?, ?, ?, ?, ?, ?, ?, 'new', datetime('now'), datetime('now')) ON CONFLICT(user, target) DO UPDATE SET stars = excluded.stars, text = excluded.text, better = excluded.better, plays = excluded.plays, shown = excluded.shown, status = 'new', reply = NULL, answer = NULL, updated = excluded.updated")
    .bind(me.id, target, stars, text || null, better || null, plays, b.showName ? me.name : null).run();
  return json({ ok: 1 });
}
