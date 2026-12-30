// (c) 2026 Ron1n90c (Ron1n). All rights reserved.
// 27 Dec 2026: a message for Ron1n when something new arrived (report, combat log, review). It goes to his own private Discord channel, whose address is the
// secret NEWS_WEBHOOK in Cloudflare. No secret = nothing happens. Never the text of a report or a review, only what kind of fight it is.
const KEY = 'told', MAX = 10;   // Discord takes at most 10 cards in one message
const clean = (s) => String(s || '').replace(/[^\p{L}\p{N} .,+'-]/gu, '').replace(/\s+/g, ' ').trim().slice(0, 40);
export async function news(env) {
  const hook = String(env.NEWS_WEBHOOK || '').trim();
  if (!/^https:\/\/(?:discord|discordapp)\.com\/api\/webhooks\/\d+\/[\w-]+$/.test(hook)) return 'off';
  const q = (s, ...a) => env.DB.prepare(s).bind(...a), row = await q('SELECT v FROM kv WHERE k = ?', KEY).first(), now = (await q("SELECT datetime('now') n").first()).n;
  const save = () => q('INSERT INTO kv (k, v) VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v', KEY, now).run();
  if (!row) { await save(); return 'started'; }                       // the first run tells nothing old
  const R = (await q('SELECT id, version, world, class, spec, level, fights FROM reports WHERE created >= ? AND created < ? ORDER BY created', row.v, now).all()).results;
  const L = (await q('SELECT id, world, fights, lines FROM logs WHERE created >= ? AND created < ? ORDER BY created', row.v, now).all()).results;
  let V = []; try { V = (await q("SELECT stars FROM reviews WHERE status = 'new' AND updated >= ? AND updated < ? ORDER BY updated", row.v, now).all()).results; } catch { V = []; }
  const n = R.length + L.length + V.length; if (!n) { await save(); return 'nothing'; }
  const S = 'https://ron1n.cc', w = (x) => x === 'forever' ? 'WoW: Forever' : 'Retail', num = (x) => (+x || 0).toLocaleString('en');
  const card = (kind, color, title, url, text, F) => ({ color, title, url: S + url, description: text, thumbnail: { url: `${S}/assets/discord/${kind}.png` },
    fields: F.filter(f => f[1]).map(([name, value]) => ({ name, value: String(value), inline: true })) });
  const T = [
    ...R.map(r => card('report', 0x4aa8ff, 'New report', '/status.html', `**${[clean(r.spec), clean(r.class)].filter(Boolean).join(' ') || 'Unknown class'}**\n${w(r.world)}`,
      [['Level', +r.level || ''], ['Fights', num(r.fights)], ['Ronin', clean(r.version)], ['Code', '`' + r.id + '`']])),
    ...L.map(l => card('log', 0xe0a63c, 'New combat log', '/status.html', `**${w(l.world)}**`, [['Fights', num(l.fights)], ['Lines', num(l.lines)], ['Code', '`' + l.id + '`']])),
    ...V.map(v => card('review', 0xffd369, 'New review', '/review.html', '★'.repeat(Math.max(0, Math.min(5, +v.stars || 0))) + '☆'.repeat(5 - Math.max(0, Math.min(5, +v.stars || 0))) + '\nIt waits for your yes.', []))];
  const E = T.slice(0, MAX); E[0].author = { name: 'Ronin Ultimate Class Macros', url: S, icon_url: S + '/assets/logo-256.png' };
  E[E.length - 1].footer = { text: n > MAX ? `and ${n - MAX} more · ron1n.cc` : 'ron1n.cc', icon_url: S + '/assets/logo-256.png' };
  E[E.length - 1].timestamp = new Date(now.replace(' ', 'T') + 'Z').toISOString();
  const body = { username: 'Ronin', avatar_url: S + '/assets/logo-256.png', allowed_mentions: { parse: [] }, embeds: E };
  const a = await fetch(hook, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) });
  if (a.ok || a.status === 400 || a.status === 404) await save();     // otherwise it tries again in 5 minutes with the same list
  return a.ok ? 'told ' + n : 'answer ' + a.status;
}
