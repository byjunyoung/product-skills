// The page on this computer. What it calls goes to the hosted service.
import http from 'node:http'
import fs from 'node:fs/promises'
import path from 'node:path'
import { env } from './env.mjs'
const root = path.resolve(import.meta.dirname, '..'), port = Number(process.env.PORT || 4600)
const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css' }
http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://localhost')
  if (url.pathname.startsWith('/api/')) {
    const chunks = []; for await (const c of req) chunks.push(c)
    const r = await fetch(env.HOSTED_URL + url.pathname.slice(4), { method: req.method, headers: { 'content-type': 'application/json', ...(req.headers.authorization && { authorization: req.headers.authorization }) }, body: req.method === 'GET' ? undefined : Buffer.concat(chunks) })
    res.writeHead(r.status, { 'content-type': 'application/json' }).end(await r.text()); return
  }
  const file = path.join(root, url.pathname.startsWith('/display/') ? '' : 'web', url.pathname === '/' ? 'index.html' : path.normalize(url.pathname))
  const found = await fs.readFile(file).catch(() => null)
  if (found) res.writeHead(200, { 'content-type': types[path.extname(file)] || 'application/octet-stream' }).end(found)
  else res.writeHead(404).end('not found')
}).listen(port, '127.0.0.1', () => console.log(`http://localhost:${port}`))
