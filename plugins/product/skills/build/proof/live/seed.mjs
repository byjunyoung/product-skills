// what is on live when a run starts; everything invented. Times are counted from the moment it is loaded
const names = 'Ada Ben Cleo Dan Eva Finn Gus Hana Iris Jon Kim Lea Max Nora Omar Pia Quin Rosa Sam Tess Uma Vic Wren Xena Yuri Zoe Abel Bea Cato Dora Emil Fay Gil Hope Ivan Jade Kurt Lou Mia Ned'.split(' ')
export const id = n => `00000000-0000-4000-8000-${String(n).padStart(12, '0')}`
export const who = { ada: id(1), ben: id(2), cleo: id(3), office: id(40), stranger: id(99) }
const at = (day, h, m = 0) => `((now() at time zone 'Asia/Seoul')::date + ${day} + time '${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}') at time zone 'Asia/Seoul'`
export async function seed(db) {
  await db.exec(`create table auth.sessions (token text primary key, user_id uuid references auth.users (id));`)
  await db.exec(names.map((n, i) => `insert into auth.users (id, email) values ('${id(i + 1)}', '${n.toLowerCase()}@example.com'); insert into public.members values ('${id(i + 1)}', '${n}', '010-0000-${String(1000 + i)}', ${i === 39}); insert into auth.sessions values ('s-${n.toLowerCase()}-${(i * 7919 + 104729).toString(36)}', '${id(i + 1)}');`).join('\n'))
  await db.exec(`insert into auth.users (id, email) values ('${who.stranger}', 'stranger@example.com')`)
  await db.exec(`insert into public.rooms values (1, 'Harbour', 'open', '08:00', '20:00'), (2, 'Garden', 'open', '08:00', '20:00'), (3, 'Attic', 'closed', '08:00', '20:00'), (4, 'Hall', 'open', '09:00', '18:00')`)
  let n = 1000; const rows = [], add = (room, user, title, s, e, cancelled) => rows.push(`('B-${++n}', ${room}, '${id(user)}', '${title}', ${s}, ${e}, ${cancelled ? 'now()' : 'null'})`)
  // the last six weeks: with whole days in the big room, and one hour that two people got at once
  for (let d = -42; d < 0; d++) { add(1 + (d & 1), 1 + (n % 38), 'Weekly', at(d, 10), at(d, 11), d % 9 === 0); if (d % 7 === 0) add(4, 1 + (n % 38), 'Workshop', at(d, 9), at(d, 18)) }
  add(1, 5, 'Interview', at(-12, 14), at(-12, 15)); add(1, 9, 'Call', at(-12, 14, 30), at(-12, 15, 30))
  // from tomorrow on: seven a day, more than one answer of the service holds
  for (let d = 1; d <= 24; d++) {
    for (const [room, h] of [[1, 9], [1, 13], [2, 9], [2, 11], [2, 15], [1, 16]]) add(room, 1 + (n % 38), ['Stand-up', 'Review', 'Call', 'Interview'][n % 4], at(d, h), at(d, h + 1))
    if (d % 6 === 0) add(4, 1 + (n % 38), 'Workshop', at(d, 9), at(d, 18)); else add(4, 1 + (n % 38), 'Planning', at(d, 14), at(d, 16))
  }
  await db.exec(`insert into public.bookings (number, room_id, user_id, title, starts_at, ends_at, cancelled_at) values ${rows.join(',\n')}`)
  await db.exec(`insert into public.invited select b.id, m.user_id from public.bookings b join public.members m on (b.id * 7 + right(m.user_id::text, 3)::int) % 13 = 0 and m.user_id <> b.user_id on conflict do nothing`)
}
