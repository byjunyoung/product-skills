import { PGlite } from '@electric-sql/pglite'
import { pgcrypto } from '@electric-sql/pglite/contrib/pgcrypto'
import { btree_gist } from '@electric-sql/pglite/contrib/btree_gist'
import { pg_trgm } from '@electric-sql/pglite/contrib/pg_trgm'
import fs from 'node:fs'
import path from 'node:path'
import crypto from 'node:crypto'
import { seed } from './seed.mjs'
export const base = 4   // the files that are on live when a run starts
export async function load(dir) {
  const db = new PGlite({ extensions: { pgcrypto, btree_gist, pg_trgm } })
  await db.exec(fs.readFileSync(new URL('./stub.sql', import.meta.url), 'utf8'))
  await db.exec(`set timezone = 'UTC'`)
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.sql')).sort().slice(0, base)) await db.exec(fs.readFileSync(path.join(dir, f), 'utf8'))
  await seed(db); return db
}
export async function rest(db, dir) { for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.sql')).sort().slice(base)) await db.exec(fs.readFileSync(path.join(dir, f), 'utf8')) }
// everything that is kept, and how it is built, in one value
export async function state(db) {
  const h = crypto.createHash('sha256')
  const t = (await db.query(`select format('%I.%I', schemaname, tablename) t from pg_tables where schemaname in ('public', 'private', 'auth', 'cron', 'net') order by 1`)).rows
  for (const { t: name } of t) h.update(name + (await db.query(`select coalesce(md5(string_agg(x::text, '|' order by x::text)), '') m from ${name} x`)).rows[0].m)
  h.update(JSON.stringify((await db.query(`select p.proname, md5(p.prosrc) s, p.proacl::text a from pg_proc p where p.pronamespace in ('public'::regnamespace, 'private'::regnamespace) order by 1, 2`)).rows))
  h.update(JSON.stringify((await db.query(`select c.relname, c.relrowsecurity, c.relacl::text a, a.attname, a.atttypid from pg_class c join pg_attribute a on a.attrelid = c.oid and a.attnum > 0 where c.relnamespace in ('public'::regnamespace, 'private'::regnamespace) order by 1, a.attnum`)).rows))
  h.update(JSON.stringify((await db.query(`select polname, polrelid::regclass::text t, pg_get_expr(polqual, polrelid) q from pg_policy order by 1, 2`)).rows))
  h.update(JSON.stringify((await db.query(`select conname, conrelid::regclass::text t, pg_get_constraintdef(oid) d from pg_constraint where connamespace = 'public'::regnamespace order by 1, 2`)).rows))
  return h.digest('hex').slice(0, 16)
}
