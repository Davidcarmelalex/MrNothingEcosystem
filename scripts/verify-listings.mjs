#!/usr/bin/env node
// Listing gate + LIVE-row verifier. Fails the build on any miss.
// Usage: node scripts/verify-listings.mjs [--gate-only | --rows-only]
import { readFileSync } from 'node:fs'

const ADDR = '0xbd4dbDC7Fbb67120299aA610E1f38db3B7ECab02'
const ADDR_LC = ADDR.toLowerCase()
const LOGO = 'https://mrnothing.tech/token/assets/v2/logo-256.png'
const LIST = 'https://mrnothing.tech/token/api/tokenlist.json'
const PAGE = 'https://mrnothing.tech/token/'
const UA = 'mrnothing-listings-verify/1.0 (+https://mrnothing.tech/token/)'

const args = new Set(process.argv.slice(2))
const gateOnly = args.has('--gate-only')
const rowsOnly = args.has('--rows-only')

let fail = 0
const ok = (c, m) => { if (!c) { console.error('FAIL ' + m); fail = 1 } else console.log('ok   ' + m) }

// minimal RFC4180-ish reader: handles quoted fields and embedded commas
function readCsv(path) {
  const rows = []
  let row = [], field = '', q = false
  const s = readFileSync(path, 'utf8')
  for (let i = 0; i < s.length; i++) {
    const c = s[i]
    if (q) {
      if (c === '"' && s[i + 1] === '"') { field += '"'; i++ }
      else if (c === '"') q = false
      else field += c
    } else if (c === '"') q = true
    else if (c === ',') { row.push(field); field = '' }
    else if (c === '\n') { row.push(field); rows.push(row); row = []; field = '' }
    else if (c !== '\r') field += c
  }
  if (field || row.length) { row.push(field); rows.push(row) }
  const head = rows.shift()
  return rows.filter(r => r.some(Boolean)).map(r => Object.fromEntries(head.map((h, i) => [h, r[i] ?? ''])))
}

async function gate() {
  // 1 MX
  const mx = await (await fetch('https://cloudflare-dns.com/dns-query?name=mrnothing.tech&type=MX',
    { headers: { accept: 'application/dns-json', 'user-agent': UA } })).json()
  const mxHits = (mx.Answer || []).filter(a => a.type === 15)
  if (process.env.MX_REQUIRED === 'false') {
    console.log(`${mxHits.length ? 'ok  ' : 'warn'} MX exists (${mxHits.length || 0} record(s))${mxHits.length ? '' : ' — mx gate disabled by MX_REQUIRED=false'}`)
  } else ok(mxHits.length > 0, `MX exists (${mxHits.length || 0} record(s))`)

  // 2/3 logo: 200, png, 256x256, no alpha
  const lr = await fetch(LOGO, { headers: { 'user-agent': UA } })
  ok(lr.status === 200, `logo 200 (got ${lr.status})`)
  ok((lr.headers.get('content-type') || '').startsWith('image/png'), 'logo content-type image/png')
  const buf = Buffer.from(await lr.arrayBuffer())
  ok(buf.subarray(1, 4).toString() === 'PNG', 'logo is a PNG')
  const w = buf.readUInt32BE(16), h = buf.readUInt32BE(20), colorType = buf[25]
  ok(w === 256 && h === 256, `logo is 256x256 (got ${w}x${h})`)
  ok(colorType === 0 || colorType === 2 || colorType === 3, `logo has no alpha channel (color type ${colorType})`)

  // 4 token page carries the contract
  const page = await (await fetch(PAGE, { headers: { 'user-agent': UA } })).text()
  ok(page.toLowerCase().includes(ADDR_LC), 'token page contains the checksummed address')

  // 5 tokenlist canonical block, byte-exact values
  const tr = await fetch(LIST, { headers: { 'user-agent': UA } })
  ok(tr.status === 200, `tokenlist 200 (got ${tr.status})`)
  const list = await tr.json()
  const t = (list.tokens || [])[0] || {}
  ok(t.chainId === 8453, 'tokenlist chainId 8453')
  ok(t.address === ADDR, 'tokenlist address is the checksummed contract')
  ok(t.name === 'MrNothing', 'tokenlist name MrNothing')
  ok(t.symbol === 'MRN', 'tokenlist symbol MRN')
  ok(t.decimals === 18, 'tokenlist decimals 18')
  ok(t.logoURI === LOGO, 'tokenlist logoURI is canonical')
  ok(list.logoURI === LOGO, 'tokenlist top-level logoURI is canonical')
  ok(typeof (list.version || {}).patch === 'number', 'tokenlist carries a version object')
}

async function rows() {
  const rows = readCsv('submissions.csv')
  const live = rows.filter(r => r.status === 'LIVE')
  const bad = rows.filter(r => r.status === 'BLOCKED' && !r.reviewer_note.trim())
  bad.forEach(r => ok(false, `BLOCKED row without reason: ${r.surface}`))

  for (const r of live) {
    // An api_check is the authoritative assertion; the human page may bot-wall
    // datacenter IPs, in which case a non-200 page is a warning, not a failure.
    if (r.api_check) {
      try {
        const ar = await fetch(r.api_check, { headers: { 'user-agent': UA, accept: 'application/json' } })
        ok(ar.status === 200, `${r.surface} api 200 (got ${ar.status})`)
        const ab = (await ar.text()).toLowerCase()
        ok(ab.includes(ADDR_LC), `${r.surface} api references token address`)
        ok(ab.includes('mrn'), `${r.surface} api references MRN`)
      } catch (e) { ok(false, `${r.surface} api unreachable: ${e.message}`) }
    }
    try {
      const res = await fetch(r.url, { redirect: 'follow', headers: { 'user-agent': UA } })
      const body = res.ok ? (await res.text()).toLowerCase() : ''
      if (r.api_check && !res.ok) {
        console.log(`warn ${r.surface} page status ${res.status} (api_check carries the assertion)`)
      } else {
        ok(res.status === 200, `${r.surface} status 200 (got ${res.status})`)
        ok(body.includes(ADDR_LC), `${r.surface} body contains address`)
        ok(body.includes('mrn'), `${r.surface} body contains MRN`)
      }
    } catch (e) { ok(false, `${r.surface} unreachable: ${e.message}`) }
  }
  console.log(`\n${live.length} live row(s) checked, ${rows.length} row(s) in ledger`)
}

if (!rowsOnly) await gate()
if (!gateOnly) await rows()
console.log(fail ? '\nFAILED' : '\nOK')
process.exit(fail)
