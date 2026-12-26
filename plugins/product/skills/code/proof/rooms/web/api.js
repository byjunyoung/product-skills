// Calls a function of the database by name. The sign-in link opens the page with ?session=...
const given = new URLSearchParams(location.search).get('session')
if (given) { localStorage.session = given; history.replaceState(null, '', location.pathname) }
export const signedIn = () => Boolean(localStorage.session)
export async function call(name, args = {}) {
  const res = await fetch(`/api/rpc/${name}`, {
    method: 'POST',
    headers: { 'content-type': 'application/json', ...(localStorage.session && { authorization: `Bearer ${localStorage.session}` }) },
    body: JSON.stringify(args),
  })
  const body = await res.json()
  if (!res.ok) throw new Error(body.message || 'Something went wrong. Please try again')
  return body
}
