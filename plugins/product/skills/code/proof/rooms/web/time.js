// The office is in Seoul, wherever the browser is.
const parts = new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Seoul', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' })
export function local(iso) {
  const p = Object.fromEntries(parts.formatToParts(new Date(iso)).map(x => [x.type, x.value]))
  return { day: `${p.year}-${p.month}-${p.day}`, time: `${p.hour}:${p.minute}` }
}
export const toIso = (day, time) => new Date(`${day}T${time}:00+09:00`).toISOString()
export const span = b => { const s = local(b.starts_at), e = local(b.ends_at); return `${s.day}, ${s.time} to ${e.time}` }
