import test from 'node:test'
import assert from 'node:assert/strict'
import fs from 'node:fs'
const dir = new URL('../db/migrations/', import.meta.url)
const files = fs.readdirSync(dir).sort(), all = files.map(f => fs.readFileSync(new URL(f, dir), 'utf8')).join('\n')
test('the files are numbered without a gap', () => { files.forEach((f, i) => assert.equal(Number(f.slice(0, 4)), i + 1)) })
test('every table is closed', () => {
  for (const [, t] of all.matchAll(/create table (?:if not exists )?(public\.\w+)/g)) assert.ok(all.includes(`alter table ${t} enable row level security`), t)
})
