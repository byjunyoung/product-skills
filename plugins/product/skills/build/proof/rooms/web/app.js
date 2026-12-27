import { call, signedIn } from './api.js'
import { span, toIso } from './time.js'

const list = document.querySelector('#list'), form = document.querySelector('#book')
let bookings = []

function row(b) {
  const li = document.createElement('li'), text = document.createElement('div'), what = document.createElement('small')
  text.textContent = `${b.title} · ${b.room}`
  what.textContent = `${span(b)} · ${b.who} · ${b.number}`
  text.append(what); li.append(text)
  if (b.mine) {
    const cancel = document.createElement('button')
    cancel.className = 'plain'; cancel.textContent = 'Cancel'
    cancel.onclick = async () => { cancel.disabled = true; try { await call('cancel_booking', { p_id: b.id }); await refresh() } catch (e) { cancel.disabled = false; say(e.message, true) } }
    li.append(cancel)
  }
  return li
}
function say(text, bad) { const m = form.querySelector('.message'); m.textContent = text; m.classList.toggle('bad', Boolean(bad)) }

async function refresh() {
  bookings = await call('list_bookings')
  list.replaceChildren(...bookings.map(row))
}

form.onsubmit = async e => {
  e.preventDefault()
  const f = Object.fromEntries(new FormData(form))
  try {
    const b = await call('book', { p_room: Number(f.room), p_starts: toIso(f.day, f.from), p_ends: toIso(f.day, f.to), p_title: f.title })
    form.reset(); say(`Booked. Your number is ${b.number}`); await refresh()
  } catch (err) { say(err.message, true) }
}

document.querySelector('#signin').hidden = signedIn()
form.hidden = !signedIn()
for (const r of await call('list_rooms')) if (r.state === 'open') form.room.add(new Option(r.name, r.id))
await refresh()
