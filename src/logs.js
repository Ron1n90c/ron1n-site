// (c) 2026 Ron1n90c (Ron1n). All rights reserved.
// 25 Dec 2026: combat logs live in R2 (bucket ronin-logs, <id>.gz); D1 keeps only one short line per log.
// - a log is deleted 30 days after it was sent (the text of a report too; the numbers stay for /api/stats)
// - every sender has a daily limit. No IP address is stored: a code made from it with a random key of the day; key and codes are deleted the next day
// - no new logs above FULL bytes, so the free 10 GB of R2 are never passed
// - Ron1n reads a log: UPDATE logs SET want = 1 WHERE id = '...' ; within 5 minutes it lies in log_chunks (want = 2), then tools/get_logs.py
export const DAYS = 30, FULL = 9e9, CHUNK = 900 * 1024;
export const LIMIT = { log: { n: 40, bytes: 40 * 1024 * 1024 }, report: { n: 40, bytes: 1e6 }, message: { n: 30, bytes: 1e5 } };
const key = (id) => id + '.gz';
export const get = async (env, k) => { const r = await env.DB.prepare('SELECT v FROM kv WHERE k = ?').bind(k).first(); return r ? r.v : null; };
const set = (env, k, v) => env.DB.prepare('INSERT INTO kv (k, v) VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v').bind(k, String(v)).run();
const add = (env, k, v) => env.DB.prepare("INSERT INTO kv (k, v) VALUES (?1, CAST(?2 AS INTEGER)) ON CONFLICT(k) DO UPDATE SET v = MAX(0, CAST(v AS INTEGER) + ?2)").bind(k, v);

async function who(req, env, day) {
  let ip = req.headers.get('cf-connecting-ip') || '';
  if (ip.includes(':')) {                                  // one home has a whole IPv6 /64
    const [a, b] = ip.split('::'), l = a.split(':').filter(Boolean), r = b === undefined ? [] : b.split(':').filter(Boolean);
    ip = [...l, ...Array(Math.max(0, 8 - l.length - r.length)).fill('0'), ...r].slice(0, 4).map(x => x.replace(/^0+(?=.)/, '')).join(':');
  }
  const fresh = [...crypto.getRandomValues(new Uint8Array(32))].map(x => x.toString(16).padStart(2, '0')).join('');
  await env.DB.prepare('INSERT OR IGNORE INTO kv (k, v) VALUES (?, ?)').bind('salt:' + day, fresh).run();
  const salt = await get(env, 'salt:' + day);
  const k = await crypto.subtle.importKey('raw', new TextEncoder().encode(salt), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const s = new Uint8Array(await crypto.subtle.sign('HMAC', k, new TextEncoder().encode(ip)));
  return [...s.slice(0, 12)].map(x => x.toString(16).padStart(2, '0')).join('');
}
// true = this sender may still send today
export async function allowed(req, env, kind, bytes) {
  const day = new Date().toISOString().slice(0, 10), w = await who(req, env, day);
  const r = await env.DB.prepare('INSERT INTO quota (day, who, n, bytes) VALUES (?1, ?2, 1, ?3) ON CONFLICT(day, who) DO UPDATE SET n = n + 1, bytes = bytes + ?3 RETURNING n, bytes').bind(day, kind + ':' + w, bytes).first();
  return r.n <= LIMIT[kind].n && r.bytes <= LIMIT[kind].bytes;
}
export const full = async (env) => +(await get(env, 'stored') || 0) >= FULL;

export async function store(env, id, buf, row) {
  await env.LOGS.put(key(id), buf, { httpMetadata: { contentType: 'application/gzip' } });
  try {
    await env.DB.batch([
      env.DB.prepare("INSERT INTO logs (id, created, bytes, raw_bytes, lines, fights, chunks, world, note, hash, stored) VALUES (?, datetime('now'), ?, ?, ?, ?, 0, ?, ?, ?, 1)").bind(id, buf.length, row.raw, row.lines, row.fights, row.world, row.note, row.hash),
      add(env, 'stored', buf.length)]);
  } catch (e) { await env.LOGS.delete(key(id)); throw e; }
}
export async function remove(env, id, hash) {
  const r = await env.DB.prepare('SELECT bytes, stored FROM logs WHERE id = ? AND hash = ?').bind(id, hash).first();
  if (!r) return false;
  if (r.stored) await env.LOGS.delete(key(id));
  const q = [env.DB.prepare('DELETE FROM messages WHERE report = ?').bind(id), env.DB.prepare('DELETE FROM log_chunks WHERE id = ?').bind(id), env.DB.prepare('DELETE FROM logs WHERE id = ?').bind(id)];
  if (r.stored) q.push(add(env, 'stored', -r.bytes));
  await env.DB.batch(q);
  return true;
}
// A message for a report or a log (table messages: id, report, created, text, own, seen). own = 1: the sender has the SHA-256 of what he sent.
// Without it (a code he only follows) the code itself counts. Ron1n reads: SELECT * FROM messages WHERE seen = 0
export async function message(req, env, id, hash, text) {
  text = text.replace(/\r/g, '').replace(/[\u0000-\u0009\u000b-\u001f\u007f]/g, ' ').trim();
  if (!/^[RL]-[A-Z0-9]{8}$/.test(id)) return [400, { error: 'ron1n.cc does not know this code.' }];
  const n = [...text].length;
  if (n < 3) return [400, { error: 'Write a few words first.' }];
  if (n > 1000) return [413, { error: 'This message is too long.' }];
  const r = await env.DB.prepare(`SELECT hash FROM ${id[0] === 'R' ? 'reports' : 'logs'} WHERE id = ?`).bind(id).first();
  if (!r || (hash && hash !== r.hash)) return [404, { error: 'ron1n.cc does not know this code.' }];
  if (!await allowed(req, env, 'message', text.length)) return [429, null];
  if (await env.DB.prepare("SELECT 1 FROM messages WHERE report = ? AND text = ? AND created > datetime('now','-1 day')").bind(id, text).first()) return [200, { ok: true, again: true }];
  await env.DB.prepare("INSERT INTO messages (report, created, text, own) VALUES (?, datetime('now'), ?, ?)").bind(id, text, hash ? 1 : 0).run();
  return [200, { ok: true }];
}
// The public numbers, counted by the clock and not by every visitor (D1 counts every row it reads).
export async function stats(env, force) {
  const old = await get(env, 'stats');
  if (old && !force) { const o = JSON.parse(old); if (o.d.replied !== undefined && Date.now() - o.t < (o.d.logs + o.d.reports > 20000 ? 12 : 1) * 36e5) return o.d; }
  const q = (s) => env.DB.prepare(s);
  const t = await q("SELECT COUNT(*) n, COALESCE(SUM(fights),0) f, COALESCE(SUM(presses),0) p, SUM(created > datetime('now','-7 day')) w, COALESCE(SUM(note <> ''),0) a FROM reports").first();
  const st = (await q('SELECT status, COUNT(*) n FROM reports GROUP BY status').all()).results;
  const ls = (await q('SELECT status, COUNT(*) n FROM logs GROUP BY status').all()).results;
  const wd = (await q('SELECT world, COUNT(*) n FROM reports GROUP BY world').all()).results;
  const lg = await q("SELECT COUNT(*) n, COALESCE(SUM(lines),0) l, SUM(created > datetime('now','-7 day')) w, SUM(status = 'fixed') x, COALESCE(SUM(CASE WHEN stored = 1 THEN bytes END),0) b FROM logs").first();
  const fx = (await q("SELECT world, class, spec, fixed_in, note, created FROM reports WHERE status = 'fixed' ORDER BY created DESC LIMIT 20").all()).results;
  const d = { logs: lg.n, loglines: lg.l, logweek: lg.w || 0, logfixed: lg.x || 0, logstatus: ls, reports: t.n, replied: t.a, week: t.w || 0, fights: t.f, presses: t.p, status: st, worlds: wd, fixed: fx };
  await set(env, 'stats', JSON.stringify({ t: Date.now(), d })); await set(env, 'stored', lg.b);
  return d;
}
// every 5 minutes
export async function clock(env) {
  for (const l of (await env.DB.prepare('SELECT id FROM logs WHERE want = 1 LIMIT 5').all()).results) {      // logs Ron1n wants to read
    const o = await env.LOGS.get(key(l.id));
    if (!o) { await env.DB.prepare('UPDATE logs SET want = 0 WHERE id = ?').bind(l.id).run(); continue; }
    const b = new Uint8Array(await o.arrayBuffer()), n = Math.ceil(b.length / CHUNK);
    for (let i = 0; i < n; i++) await env.DB.prepare('INSERT OR REPLACE INTO log_chunks (id, n, data) VALUES (?, ?, ?)').bind(l.id, i, b.slice(i * CHUNK, (i + 1) * CHUNK)).run();
    await env.DB.prepare('UPDATE logs SET want = 2, chunks = ? WHERE id = ?').bind(n, l.id).run();
  }
  const cut = `datetime('now','-${DAYS} day')`;
  const old = (await env.DB.prepare(`SELECT id, bytes FROM logs WHERE stored = 1 AND created < ${cut} ORDER BY created LIMIT 500`).all()).results;
  if (old.length) {
    await env.LOGS.delete(old.map(x => key(x.id)));                          // first the file, then the note about it: a stop in between is repeated
    const ids = JSON.stringify(old.map(x => x.id));
    await env.DB.batch([
      env.DB.prepare('DELETE FROM log_chunks WHERE id IN (SELECT value FROM json_each(?))').bind(ids),
      env.DB.prepare("UPDATE logs SET stored = 0, want = 0, chunks = 0, note = '' WHERE id IN (SELECT value FROM json_each(?))").bind(ids),
      add(env, 'stored', -old.reduce((a, x) => a + x.bytes, 0))]);
  }
  await env.DB.batch([
    env.DB.prepare(`DELETE FROM log_chunks WHERE id IN (SELECT id FROM logs WHERE chunks > 0 AND created < ${cut})`),       // logs from before R2
    env.DB.prepare(`UPDATE logs SET chunks = 0, note = '' WHERE chunks > 0 AND created < ${cut}`),
    env.DB.prepare(`UPDATE reports SET text = '' WHERE text <> '' AND created < ${cut}`),
    env.DB.prepare(`DELETE FROM messages WHERE created < ${cut}`),
    env.DB.prepare("DELETE FROM quota WHERE day < date('now')"),
    env.DB.prepare("DELETE FROM kv WHERE k LIKE 'salt:%' AND k < 'salt:' || date('now')")]);
  await stats(env);
}
