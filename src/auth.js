// Copyright (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
// Login with Discord, TEST (23 Dec 2026): no button on the site leads here, nothing is stored, the Discord key is given back at once.
// GET /api/auth/login -> Discord -> GET /api/auth/callback -> a page that says if it worked.
// Secrets live only in Cloudflare: DISCORD_CLIENT_SECRET, ADMIN_DISCORD_ID.
const CLIENT = '1585371247259422804', BACK = 'https://ron1n.cc/api/auth/callback', API = 'https://discord.com/api/v10';
const COOKIE = '__Host-ronin_state';
const esc = (t) => String(t).replace(/[&<>"']/g, (c) => '&#' + c.charCodeAt(0) + ';');
const cookie = (v, age) => `${COOKIE}=${v}; Path=/; Max-Age=${age}; HttpOnly; Secure; SameSite=Lax`;
function page(title, lines, status = 200, again = true) {
  return new Response(`<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><meta name="robots" content="noindex"><title>${esc(title)}</title>
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#070b18;color:#e8edfb;font:17px/1.6 system-ui,sans-serif}main{box-sizing:border-box;width:min(94vw,460px);background:#0f1730;border-radius:18px;padding:30px 28px}h1{margin:0 0 12px;font-size:26px;line-height:1.25;color:#fff}p{margin:0 0 10px;overflow-wrap:anywhere}a{color:#7cc8ff}</style></head>
<body><main><h1>${esc(title)}</h1>${lines.map((l) => `<p>${esc(l)}</p>`).join('')}<p>${again ? '<a href="/api/auth/login">Try again</a> · ' : ''}<a href="/">Back to Ronin</a></p></main></body></html>`,
    { status, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'referrer-policy': 'no-referrer', 'x-frame-options': 'DENY',
      'content-security-policy': "default-src 'none'; style-src 'unsafe-inline'", 'set-cookie': cookie('', 0) } });
}
const form = (path, o) => fetch(API + path, { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(o) });

export async function auth(req, env, url) {
  if (req.method !== 'GET') return null;
  const secret = (env.DISCORD_CLIENT_SECRET || '').trim(), admin = (env.ADMIN_DISCORD_ID || '').trim();
  if (url.pathname === '/api/auth/login') {
    if (!secret) return page('Login is not ready yet', [
      'DISCORD_CLIENT_SECRET: ' + ('DISCORD_CLIENT_SECRET' in env ? 'there, but empty' : 'missing'),
      'ADMIN_DISCORD_ID: ' + (admin ? 'ok' : 'ADMIN_DISCORD_ID' in env ? 'there, but empty' : 'missing'),
      // only yes / no: a wrong name is never printed, it could be the secret itself in the wrong box
      'Something else was added under another name: ' + (Object.keys(env).some((k) => !['DB', 'ASSETS', 'ADMIN_DISCORD_ID', 'DISCORD_CLIENT_SECRET'].includes(k)) ? 'yes' : 'no')], 503, false);
    const state = [...crypto.getRandomValues(new Uint8Array(24))].map((x) => x.toString(16).padStart(2, '0')).join('');
    const to = 'https://discord.com/oauth2/authorize?' + new URLSearchParams({ client_id: CLIENT, response_type: 'code', redirect_uri: BACK, scope: 'identify', state });
    return new Response(null, { status: 302, headers: { location: to, 'set-cookie': cookie(state, 600), 'cache-control': 'no-store' } });
  }
  if (url.pathname === '/api/auth/callback') {
    const have = (req.headers.get('cookie') || '').match(/(?:^|;\s*)__Host-ronin_state=([0-9a-f]{48})/), state = url.searchParams.get('state');
    if (!have || !state || have[1] !== state) return page('Please start again', ['This login was not started in this browser, or it is older than 10 minutes.'], 400);
    if (url.searchParams.get('error')) return page('Login stopped', ['You pressed Cancel on Discord. Nothing happened.']);
    const code = url.searchParams.get('code') || '';
    if (!secret || !code) return page('Login did not work', ['No code from Discord.'], 400);
    try {
      const r = await form('/oauth2/token', { client_id: CLIENT, client_secret: secret, grant_type: 'authorization_code', code, redirect_uri: BACK });
      const t = await r.json().catch(() => ({}));
      if (!r.ok || !t.access_token) return page('Login did not work', [`Discord answered: ${t.error || r.status}`], 502);
      const u = await (await fetch(API + '/users/@me', { headers: { authorization: 'Bearer ' + t.access_token } })).json();
      await form('/oauth2/token/revoke', { client_id: CLIENT, client_secret: secret, token: t.access_token }).catch(() => {});
      if (!u.id) return page('Login did not work', ['Discord did not send your profile.'], 502);
      return page('It works!', [`Hello ${u.global_name || u.username}.`,
        !admin ? 'Admin: ADMIN_DISCORD_ID is missing in Cloudflare.' : admin === u.id ? 'Admin: yes, this is you. You will approve the reviews.' : 'Admin: no. This account is not the one in ADMIN_DISCORD_ID.',
        'This was only a test. Nothing was stored.']);
    } catch (e) { return page('Login did not work', ['Discord did not answer. Please try again in a minute.'], 502); }
  }
  return null;
}
