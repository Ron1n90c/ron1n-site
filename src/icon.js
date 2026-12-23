// Copyright (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
// Spell icons for the talent trees, straight from Blizzard's own service (Battle.net API). Without BNET_ID / BNET_SECRET in Cloudflare
// the trees show letters instead. Nothing is stored by us: the answer is a link to Blizzard's picture, kept for 20 days (rule: 30 at most).
let TOK = null, TILL = 0;
const J = (o, age) => new Response(JSON.stringify(o), { headers: { 'content-type': 'application/json', 'cache-control': `public, max-age=${age}` } });
async function token(env) {
  if (TOK && Date.now() < TILL) return TOK;
  const r = await fetch('https://oauth.battle.net/token', { method: 'POST', headers: { authorization: 'Basic ' + btoa(env.BNET_ID.trim() + ':' + env.BNET_SECRET.trim()), 'content-type': 'application/x-www-form-urlencoded' }, body: 'grant_type=client_credentials' });
  if (!r.ok) return null;
  const j = await r.json(); TOK = j.access_token; TILL = Date.now() + (j.expires_in - 300) * 1000; return TOK;
}
export async function icon(req, env, url, ctx) {
  const on = !!(env.BNET_ID && env.BNET_SECRET);
  if (url.pathname === '/api/icon/ready') return J({ ready: on && !!(await token(env).catch(() => null)) }, 300);
  const m = url.pathname.match(/^\/api\/icon\/(\d{1,8})$/);
  if (!m || !on || req.method !== 'GET') return null;
  const key = new Request('https://ron1n.cc/api/icon/' + m[1]), hit = await caches.default.match(key); if (hit) return hit;
  const t = await token(env).catch(() => null); if (!t) return new Response(null, { status: 503 });
  const r = await fetch(`https://eu.api.blizzard.com/data/wow/media/spell/${m[1]}?namespace=static-eu&locale=en_GB`, { headers: { authorization: 'Bearer ' + t } });
  const v = r.ok && ((await r.json()).assets || []).find((a) => a.key === 'icon');
  if (!v || !/^https:\/\/render\.worldofwarcraft\.com\//.test(v.value)) return new Response(null, { status: 404, headers: { 'cache-control': 'public, max-age=86400' } });
  const out = new Response(null, { status: 302, headers: { location: v.value, 'cache-control': 'public, max-age=1728000' } });
  ctx.waitUntil(caches.default.put(key, out.clone())); return out;
}
