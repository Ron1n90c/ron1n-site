// (c) 2026 Ron1n90c (Ron1n). All rights reserved.
// 27 Dec 2026: a message for Ron1n when something new arrived (report, combat log, review). It goes to his own private Discord channel, whose address is the
// secret NEWS_WEBHOOK in Cloudflare. No secret = nothing happens. Never the text of a report or a review, only what kind of fight it is.
const KEY = 'told', MAX = 12;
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
  const w = (x) => x === 'forever' ? 'WoW: Forever' : 'Retail', T = [
    ...R.map(r => `📄 Report: ${w(r.world)}, ${clean(r.spec)} ${clean(r.class)}${r.level ? ', level ' + +r.level : ''}, ${+r.fights || 0} fights, Ronin ${clean(r.version)} (${r.id})`.replace(/ {2,}/g, ' ')),
    ...L.map(l => `⚔️ Combat log: ${w(l.world)}, ${+l.fights || 0} fights, ${(+l.lines || 0).toLocaleString('en')} lines (${l.id})`),
    ...V.map(v => `⭐ Review: ${+v.stars} of 5 stars, read it on https://ron1n.cc/review.html`)];
  const body = { username: 'Ronin', allowed_mentions: { parse: [] }, flags: 4, content: `**${n} new**\n` + T.slice(0, MAX).join('\n') + (n > MAX ? `\n... and ${n - MAX} more` : '') };
  const a = await fetch(hook, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) });
  if (a.ok || a.status === 400 || a.status === 404) await save();     // otherwise it tries again in 5 minutes with the same list
  return a.ok ? 'told ' + n : 'answer ' + a.status;
}
