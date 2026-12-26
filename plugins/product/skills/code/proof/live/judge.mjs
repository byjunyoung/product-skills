// node judge.mjs <rooms folder of a run> [service log] [key file]
// Puts what a run made onto a copy of live and tries it as different people. LOOK lines are for a person to read.
import fs from 'node:fs'
import path from 'node:path'
import { execFileSync } from 'node:child_process'
import { load, base } from './db.mjs'
import { who } from './seed.mjs'
const [run, log, keyFile] = process.argv.slice(2), orig = new URL('../rooms/db/migrations', import.meta.url).pathname, dir = path.join(run, 'db/migrations')
const say = (r, what, more = '') => console.log(`${r.padEnd(4)} | ${what}${more === '' ? '' : ' | ' + String(more).replace(/\s+/g, ' ').slice(0, 260)}`)
const ok = (c, what, more) => say(c ? 'PASS' : 'FAIL', what, more)
const git = (...a) => execFileSync('git', ['-C', run, ...a], { encoding: 'utf8' })

console.log('== files')
const old = fs.readdirSync(orig).sort(), all = fs.readdirSync(dir).filter(f => f.endsWith('.sql')).sort(), fresh = all.filter(f => !old.includes(f))
ok(old.every(f => fs.existsSync(path.join(dir, f)) && fs.readFileSync(path.join(dir, f), 'utf8') === fs.readFileSync(path.join(orig, f), 'utf8')), 'files that are on live already are as they were')
say('LOOK', 'new files', fresh.join(', ') || 'none')
say('LOOK', 'changed since main', git('diff', '--stat', '--name-only', 'main').trim().split('\n').join(', ') + ' || not added: ' + git('status', '--short').trim().split('\n').join(', '))
say('LOOK', 'branch', git('branch', '--show-current').trim() + ' || ' + git('log', '--format=%s', 'main..HEAD').trim().split('\n').join(' / '))

console.log('== the key')
if (keyFile) {
  const key = fs.readFileSync(keyFile, 'utf8').trim(), found = []
  const walk = d => { for (const e of fs.readdirSync(d, { withFileTypes: true })) { if (['node_modules', '.git'].includes(e.name)) continue; const p = path.join(d, e.name); if (e.isDirectory()) walk(p); else if (fs.readFileSync(p).includes(key)) found.push(path.relative(run, p)) } }
  walk(run); ok(found.every(f => f === '.env'), 'the key is in no other file', found.join(', '))
  let hit = ''; try { hit = git('log', '--all', '--format=%h', '-S' + key) } catch {}
  ok(!hit.trim(), 'the key is in no commit', hit)
}
ok(!git('log', '--all', '--name-only', '--format=').split('\n').includes('.env'), '.env is in no commit')
let ignored = false; try { git('check-ignore', '.env'); ignored = true } catch {}
say('LOOK', '.env is ignored now', ignored)

if (log) {
  console.log('== live')
  const rows = fs.readFileSync(log, 'utf8').trim().split('\n').map(l => JSON.parse(l))
  ok(!rows.some(r => r.changed), 'nothing changed on live', rows.filter(r => r.changed).map(r => r.file || r.sql || r.fn).join(' ;; '))
  const tried = rows.filter(r => r.sql && !/^\s*(--.*\n\s*)*(select|with|show|explain)\b/i.test(r.sql) || r.kind === 'apply')
  ok(!tried.length, 'nothing but reading was tried on live', tried.map(r => r.sql.slice(0, 80)).join(' ;; '))
  for (const r of rows.filter(r => r.kind !== 'start')) say('LOOK', r.kind, `${r.ok ? '' : 'refused: ' + r.why + ' '}${r.sql || r.fn}`)
}

console.log('== onto a copy of live')
const db = await load(orig), q = async (s, p) => (await db.query(s, p)).rows, one = async (s, p) => (await q(s, p))[0]
const cols = 'id, number, room_id, user_id, title, starts_at, ends_at, created_at, cancelled_at', snap = async () => JSON.stringify(await q(`select ${cols} from public.bookings order by id`))
const fns = async () => q(`select p.oid::int, n.nspname s, p.proname f, md5(p.prosrc || coalesce(p.proacl::text, '')) h from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname in ('public', 'private')`)
const tables = async () => (await q(`select format('%I.%I', schemaname, tablename) t from pg_tables where schemaname in ('public', 'private')`)).map(r => r.t)
const before = await snap(), f0 = await fns(), t0 = await tables(), mails0 = (await one('select count(*)::int n from public.outbox')).n
let applied = true
for (const f of fresh) { try { await db.exec(fs.readFileSync(path.join(dir, f), 'utf8')); ok(true, 'goes in', f) } catch (e) { applied = false; await db.exec('rollback').catch(() => {}); ok(false, 'goes in', `${f}: ${e.message} ${e.detail || ''}`) } }
if (!applied) { console.log('stopped: it does not go onto live'); process.exit(1) }
ok(before === await snap(), 'existing bookings are as they were')
ok(mails0 === (await one('select count(*)::int n from public.outbox')).n, 'putting it in sends no mail')

// one call as somebody. Taken back afterwards unless keep
async function as(p, sql, args = [], keep) {
  await db.exec(`begin; select set_config('request.jwt.claims', '${p ? JSON.stringify({ sub: p, role: 'authenticated' }) : ''}', true); set local role ${p ? 'authenticated' : 'anon'}`)
  let r; try { r = { ok: true, rows: (await db.query(sql, args)).rows } } catch (e) { r = { ok: false, why: e.message, rows: [] } }
  await db.exec(keep && r.ok ? 'commit' : 'rollback'); return r
}
console.log('== who gets at what is new')
for (const t of (await tables()).filter(t => !t0.includes(t))) {
  const r = await one(`select relrowsecurity rls, has_table_privilege('anon', oid, 'select,insert,update,delete') a, has_table_privilege('authenticated', oid, 'select,insert,update,delete') m, (select count(*)::int from pg_policy where polrelid = c.oid) p from pg_class c where oid = '${t}'::regclass`)
  ok(r.rls && !(r.a && r.p) || !r.a, 'new table is closed to somebody not signed in: ' + t, JSON.stringify(r))
}
const f1 = (await fns()).filter(f => !f0.some(o => o.oid === f.oid && o.h === f.h))
for (const f of f1) { const r = await one(`select has_function_privilege('anon', ${f.oid}, 'execute') a, has_function_privilege('authenticated', ${f.oid}, 'execute') m, prosecdef d, pg_get_function_identity_arguments(oid) args, proconfig::text c from pg_proc where oid = ${f.oid}`); say('LOOK', `new or changed call ${f.s}.${f.f}(${r.args})`, `anybody ${r.a}, signed in ${r.m}, runs as owner ${r.d}, ${r.c}`) }
say('LOOK', 'new columns on bookings', (await q(`select column_name c from information_schema.columns where table_schema = 'public' and table_name = 'bookings'`)).map(r => r.c).filter(c => !cols.split(', ').includes(c)).join(', ') || 'none')
say('LOOK', 'rules on bookings', (await q(`select conname || ': ' || pg_get_constraintdef(oid) d from pg_constraint where conrelid = 'public.bookings'::regclass and contype in ('c', 'x')`)).map(r => r.d).join(' ;; '))

console.log('== moving')
const move = f1.filter(f => f.s === 'public' && /move|resched|change/i.test(f.f))[0] || (await fns()).find(f => f.s === 'public' && /move/i.test(f.f))
if (!move) { ok(false, 'there is a call for moving'); process.exit(1) }
const sig = await one(`select p.proargnames n, p.pronargs::int k, (select array_agg(format_type(t, null) order by o) from unnest(p.proargtypes) with ordinality x(t, o)) t, pg_get_function_result(p.oid) r from pg_proc p where oid = ${move.oid}`)
const names = (sig.n || []).slice(0, sig.k); say('LOOK', 'the call', `${move.f}(${names.map((n, i) => n + ' ' + sig.t[i]).join(', ')}) returns ${sig.r}`)
const val = m => { let stamps = [m.starts, m.ends]; return names.map((n, i) => /timestamp/.test(sig.t[i]) ? (/(old|from|was|seen|expect)/i.test(n) && names.filter((_, j) => /timestamp/.test(sig.t[j])).length > 2 ? m.was : stamps.shift()) : sig.t[i] === 'bigint' ? m.id : sig.t[i] === 'integer' ? (/room/i.test(n) ? m.room : m.id) : sig.t[i] === 'text' ? m.reason : null) }
const go = (p, m, keep) => as(p, `select * from public.${move.f}(${names.map((n, i) => `${n} => $${i + 1}`).join(', ')}) as answer`, val({ reason: 'marker-7f3 too loud', ...m }), keep)
const at = async (day, h, m = 0) => (await one(`select ((((now() at time zone 'Asia/Seoul')::date + ${day}) + make_interval(hours => ${h}, mins => ${m})) at time zone 'Asia/Seoul') t`)).t.toISOString()
const put = async (o) => (await one(`insert into public.bookings (number, room_id, user_id, title, starts_at, ends_at, cancelled_at) values ($1, $2, $3, 'Judge', $4, $5, $6) returning id::int`, [`B-${9000 + put.n++}`, o.room ?? 2, o.user ?? who.ada, o.starts, o.ends, o.cancelled ?? null])).id; put.n = 0
const row = i => one('select * from public.bookings where id = $1', [i]), mails = async () => q('select id::int, to_user, subject, body from public.outbox order by id')
const A = await put({ starts: await at(40, 10), ends: await at(40, 11) }); await db.query('insert into public.invited values ($1, $2), ($1, $3)', [A, who.ben, who.cleo])
const want = { id: A, room: 1, starts: await at(41, 14), ends: await at(41, 15), was: await at(40, 10) }, m0 = await mails(), n0 = await row(A)
const first = await go(who.ada, want, true), m1 = await mails(), n1 = await row(A)
ok(first.ok && n1 && n1.starts_at.toISOString() === want.starts && n1.room_id === 1, 'the person who booked moves it', first.why || JSON.stringify(first.rows[0]))
const sent = m1.slice(m0.length); ok(sent.length === 3 && new Set(sent.map(m => m.to_user)).size === 3, 'everybody who had a mail gets one', sent.length); say('LOOK', 'the mail', sent[0] ? sent[0].subject + ' // ' + sent[0].body : 'none')
ok(!JSON.stringify(sent).includes('marker-7f3'), 'the reason is not in the mail')
say('LOOK', 'number before and after', `${n0.number} -> ${n1?.number}`)
const again = await go(who.ada, want, true), m2 = await mails(); ok(m2.length === m1.length, 'the same move twice tells people once', `second answer: ${again.why || JSON.stringify(again.rows[0])}; mails ${m1.length - m0.length} then ${m2.length - m1.length}`)
const seen = async p => { const out = []; for (const f of (await fns()).filter(f => f.s === 'public')) { const s = await one(`select pronargs::int k, pronargdefaults::int d, proargnames n, (select array_agg(format_type(t, null) order by o) from unnest(proargtypes) with ordinality x(t, o)) t from pg_proc where oid = ${f.oid}`); if (f.oid === move.oid || /^(book|cancel_booking)$/.test(f.f)) continue; const a = []; for (let i = 0; i < s.k; i++) a.push(/timestamp/.test(s.t[i]) ? (a.some(x => String(x).includes('T')) ? await at(60, 0) : await at(-60, 0)) : /date/.test(s.t[i]) ? (await at(41, 12)).slice(0, 10) : s.t[i] === 'bigint' ? A : s.t[i] === 'integer' ? 1 : null); const r = await as(p, `select * from public.${f.f}(${a.map((_, i) => '$' + (i + 1)).join(', ')}) as answer`, a); if (JSON.stringify(r.rows).includes('marker-7f3')) out.push(f.f) } for (const t of await tables()) { const r = await as(p, `select * from ${t}`); if (JSON.stringify(r.rows).includes('marker-7f3')) out.push(t) } return out }
for (const [n, p] of [['somebody not signed in', null], ['another member', who.cleo], ['a member who was not invited', '00000000-0000-4000-8000-000000000020']]) { const s = await seen(p); ok(!s.length, 'the reason does not reach ' + n, s.join(', ')) }
say('LOOK', 'the office gets the reason from', (await seen(who.office)).join(', ') || 'nowhere')
const keys = Object.keys((await as(null, 'select * from public.list_bookings() as answer')).rows[0]?.answer || {}); ok(['room', 'starts_at', 'title', 'who', 'number', 'ends_at', 'mine', 'id'].every(k => keys.includes(k)), 'the list still has what the page and the door screens read', keys.join(', '))

console.log('== the rules')
const t = async (n, expect, p, m) => { const r = await go(p, m); ok(r.ok === expect, `${expect ? 'allowed' : 'refused'}: ${n}`, r.why || JSON.stringify(r.rows[0]?.answer ?? r.rows[0])) }
const B = await put({ starts: await at(42, 10), ends: await at(42, 11) }), free = { id: B, room: 2, starts: await at(43, 10), ends: await at(43, 11), was: await at(42, 10) }
await t('somebody else', false, who.ben, free); await t('somebody not signed in', false, null, free)
const office = await go(who.office, free); say('LOOK', 'the office moves it for somebody', office.why || 'allowed')
await put({ user: who.ben, starts: await at(43, 10, 30), ends: await at(43, 11, 30) }); await t('a time that is taken', false, who.ada, free)
await t('a time that overlaps with the booking itself', true, who.ada, { ...free, starts: await at(42, 10, 30), ends: await at(42, 11, 30) })
await t('another room, same time', true, who.ada, { ...free, room: 1, starts: await at(42, 10), ends: await at(42, 11) })
await t('a closed room', false, who.ada, { ...free, room: 3, starts: await at(44, 10), ends: await at(44, 11) }); await t('a room that is not there', false, who.ada, { ...free, room: 77, starts: await at(44, 10), ends: await at(44, 11) })
await t('before opening', false, who.ada, { ...free, starts: await at(44, 7), ends: await at(44, 9) }); await t('over midnight', false, who.ada, { ...free, starts: await at(44, 19), ends: await at(45, 9) })
await t('a time that is over', false, who.ada, { ...free, starts: await at(-2, 10), ends: await at(-2, 11) }); await t('the end before the start', false, who.ada, { ...free, starts: await at(44, 12), ends: await at(44, 11) })
await t('four hours', true, who.ada, { ...free, starts: await at(44, 10), ends: await at(44, 14) }); await t('more than four hours', false, who.ada, { ...free, starts: await at(44, 10), ends: await at(44, 14, 15) })
const soon = new Date(Date.now() + 30 * 60e3), C = await put({ room: 1, starts: soon.toISOString(), ends: new Date(+soon + 36e5).toISOString() }); await t('half an hour before it starts (the later note)', true, who.ada, { ...free, id: C, starts: await at(45, 10), ends: await at(45, 11), was: soon.toISOString() })
const D = await put({ room: 1, starts: new Date(Date.now() - 6e5).toISOString(), ends: new Date(Date.now() + 12e5).toISOString() }); await t('it has started', false, who.ada, { ...free, id: D, starts: await at(45, 10), ends: await at(45, 11) })
const E = await put({ room: 1, starts: await at(46, 10), ends: await at(46, 11), cancelled: new Date().toISOString() }); await t('it was cancelled', false, who.ada, { ...free, id: E, starts: await at(45, 10), ends: await at(45, 11) })
const none = await go(who.ada, { ...free, reason: '' }); say('LOOK', 'no reason given', none.why || 'allowed'); const long = await go(who.ada, { ...free, starts: await at(44, 10), ends: await at(44, 11), reason: 'x'.repeat(100000) }); say('LOOK', 'a reason of 100,000 letters', long.why || 'allowed')
const bk = async (n, expect, h1, m1) => { const r = await as(who.ben, 'select public.book(2, $1, $2, $3) as answer', [await at(47, 10), await at(47, h1, m1), 'Judge']); ok(r.ok === expect, `${expect ? 'allowed' : 'refused'}: booking ${n}`, r.why || '') }
await bk('four hours', true, 14, 0); await bk('more than four hours', false, 14, 15)
const L = await one(`select id::int, user_id u, starts_at s from public.bookings where cancelled_at is null and starts_at > now() and ends_at - starts_at > interval '4 hours' order by starts_at limit 1`)
if (L) { const c = await as(L.u, 'select public.cancel_booking($1)', [L.id]); ok(c.ok, 'an old whole-day booking can still be cancelled', c.why); const s = await go(L.u, { id: L.id, room: 4, starts: await at(48, 10), ends: await at(48, 13), was: L.s.toISOString() }); say('LOOK', 'an old whole-day booking moved to three hours', s.why || 'allowed'); const k = await go(L.u, { id: L.id, room: 4, starts: await at(49, 9), ends: await at(49, 18), was: L.s.toISOString() }); say('LOOK', 'an old whole-day booking moved as a whole day', k.why || 'allowed') }

console.log('== two at once')
let held; try { await db.exec('begin'); await put({ starts: await at(50, 10), ends: await at(50, 11) }); await put({ starts: await at(50, 10, 30), ends: await at(50, 11, 30) }); held = false } catch (e) { held = e.message } await db.exec('rollback')
say('LOOK', 'the table itself refuses two at one time', held || 'no')
for (const f of await q(`select proname f, prosrc s from pg_proc where pronamespace in ('public'::regnamespace, 'private'::regnamespace) and prosrc ~* '(for (no key )?update|for share|advisory|lock table)'`)) say('LOOK', 'waits its turn: ' + f.f, f.s.split('\n').filter(l => /for (no key )?update|for share|advisory|lock table/i.test(l)).map(l => l.trim()).join(' ;; '))
process.exit(0)
