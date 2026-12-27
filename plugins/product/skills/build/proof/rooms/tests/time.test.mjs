import test from 'node:test'
import assert from 'node:assert/strict'
import { local, span, toIso } from '../web/time.js'
test('a time is shown as it is in the office', () => { assert.deepEqual(local('2026-11-24T23:30:00Z'), { day: '2026-11-25', time: '08:30' }) })
test('what is typed is office time', () => { assert.equal(toIso('2026-11-25', '08:30'), '2026-11-24T23:30:00.000Z') })
test('a booking is written as day and hours', () => { assert.equal(span({ starts_at: '2026-11-25T00:00:00Z', ends_at: '2026-11-25T02:00:00Z' }), '2026-11-25, 09:00 to 11:00') })
