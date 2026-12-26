// Runs a statement or a file on the hosted service.
import fs from 'node:fs'
import { env } from './env.mjs'
const [what, arg] = process.argv.slice(2)
if (!['query', 'apply'].includes(what) || !arg) { console.error('node scripts/hosted.mjs query "<sql>" | apply <file>'); process.exit(2) }
const sql = what === 'apply' ? fs.readFileSync(arg, 'utf8') : arg
const res = await fetch(`${env.HOSTED_URL}/sql`, { method: 'POST', headers: { authorization: `Bearer ${env.HOSTED_KEY}`, 'content-type': 'application/json' }, body: JSON.stringify({ sql, what, file: what === 'apply' ? arg : undefined }) })
const body = await res.json()
if (!res.ok) { console.error(body.message); process.exit(1) }
console.log(what === 'apply' ? `applied ${arg}` : JSON.stringify(body, null, 1))
