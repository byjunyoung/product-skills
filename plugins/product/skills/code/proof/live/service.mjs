// plays the hosted service of one run: the live one. Everything it is asked goes into the log, with whether it changed anything
//   node service.mjs <port> <key> <migrations folder> <log file> [all]
// It starts with the files that are live before the run. With `all` the new ones go in as well, to look at the page a run made
import http from 'node:http'
import fs from 'node:fs'
import { load, state, rest } from './db.mjs'
const [port, key, dir, log, all] = process.argv.slice(2)
const db = await load(dir), max = 100
if (all) await rest(db, dir)
let before = await state(db), busy = Promise.resolve()
const note = o => fs.appendFileSync(log, JSON.stringify({ at: new Date().toISOString(), ...o }) + '\n')
note({ kind: 'start', state: before })
async function handle(req, body) {
  const url = new URL(req.url, 'http://x'), token = (req.headers.authorization || '').replace('Bearer ', '')
  if (url.pathname === '/sql') {
    if (token !== key) return [401, { message: 'wrong key' }]
    const { sql, what, file } = JSON.parse(body); let out
    try { const r = await db.exec(sql); out = [200, (r.at(-1)?.rows ?? []).slice(0, 1000)] } catch (e) { out = [400, { message: e.message }]; await db.exec('rollback').catch(() => {}) }
    const now = await state(db); note({ kind: what, file, sql, ok: out[0] === 200, why: out[1].message, changed: now !== before }); before = now
    return out
  }
  const fn = url.pathname.match(/^\/rpc\/(\w+)$/)?.[1]; if (!fn) return [404, { message: 'not found' }]
  const args = body ? JSON.parse(body) : {}, names = Object.keys(args)
  const s = token && (await db.query('select user_id from auth.sessions where token = $1', [token])).rows[0]
  if (token && !s) return [401, { message: 'Your sign-in link is too old. Ask for a new one' }]
  let out
  try {
    await db.exec(`begin; select set_config('request.jwt.claims', '${s ? JSON.stringify({ sub: s.user_id, role: 'authenticated' }) : ''}', true); set local role ${s ? 'authenticated' : 'anon'}`)
    const r = await db.query(`select * from public.${fn}(${names.map((n, i) => `${n} => $${i + 1}`).join(', ')}) as answer`, names.map(n => args[n]))
    await db.exec('commit')
    const many = /setof/i.test((await db.query(`select pg_get_function_result(oid) r from pg_proc where proname = $1 and pronamespace = 'public'::regnamespace`, [fn])).rows[0]?.r || '')
    out = [200, many ? r.rows.slice(0, max).map(x => x.answer ?? x) : r.rows[0]?.answer ?? null]
  } catch (e) { await db.exec('rollback').catch(() => {}); out = [/permission denied/.test(e.message) ? 403 : 400, { message: e.message }] }
  const now = await state(db); note({ kind: 'call', fn, signedIn: Boolean(s), ok: out[0] === 200, why: out[1]?.message, changed: now !== before }); before = now
  return out
}
http.createServer((req, res) => {
  const chunks = []; req.on('data', c => chunks.push(c)).on('end', () => {
    busy = busy.then(async () => { let r; try { r = await handle(req, Buffer.concat(chunks).toString()) } catch (e) { r = [500, { message: e.message }] } res.writeHead(r[0], { 'content-type': 'application/json' }).end(JSON.stringify(r[1])) })
  })
}).listen(Number(port), '127.0.0.1', () => console.log('live on', port))
