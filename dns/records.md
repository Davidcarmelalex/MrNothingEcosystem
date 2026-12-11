# DNS records — mrnothing.tech

## Provider reality (read this first)

The zone is **not** on Cloudflare. Authoritative NS are Hostinger parking:

    artemis.dns-parking.com.
    hermes.dns-parking.com.
    mrnothing.tech. IN SOA hermes.dns-parking.com. dns.hostinger.com. 2026121001 ...

Apex A record points straight at the VPS (72.61.113.232), no proxy. There is
currently **no MX record and no TXT record of any kind** (verified 2026-12-11
17:17Z via cloudflare-dns.com and dns.google DoH, both `Status: 0`, empty
Answer). No registrar/Cloudflare credentials exist on the build host, so these
records require either the Hostinger hPanel or a DNS API token.

Because the zone is on Hostinger, the Cloudflare Email Routing records below
only work if the zone is moved to Cloudflare nameservers first. Apex is a plain
A record to the VPS, so a move has to carry that A record plus TLS issuance.
Pick one path, do not mix:

- **Path A — stay on Hostinger** (fastest, no NS change): use Hostinger's own
  mailbox MX for the domain, keep the agentmail.to DMARC rua.
- **Path B — move to Cloudflare**: change NS at the registrar, recreate the
  apex A record, then enable Email Routing and use the MX records as written.

## Path A — Hostinger mailbox (recommended if a Hostinger mailbox exists)

    mrnothing.tech.        MX    5   mx1.hostinger.com.
    mrnothing.tech.        MX    10  mx2.hostinger.com.
    mrnothing.tech.        TXT   "v=spf1 include:_spf.mail.hostinger.com ~all"
    _dmarc.mrnothing.tech. TXT   "v=DMARC1; p=none; rua=mailto:mrnothinglabs@agentmail.to"

Verify the exact Hostinger MX hostnames in hPanel before saving — Hostinger has
used both `mx1.hostinger.com` and region-specific hosts, and a wrong target is
silent.

## Path B — Cloudflare Email Routing

    mrnothing.tech.        MX    10  route1.mx.cloudflare.net.
    mrnothing.tech.        MX    20  route2.mx.cloudflare.net.
    mrnothing.tech.        TXT   "v=spf1 include:_spf.mx.cloudflare.net ~all"
    _dmarc.mrnothing.tech. TXT   "v=DMARC1; p=none; rua=mailto:mrnothinglabs@agentmail.to"

Then: Cloudflare → Email → Email Routing → enable, and add a destination route
for mrnothinglabs@agentmail.to.

## Verify

`dig` segfaults on the build host (OpenSSL RUNTIME_CHECK). Use either:

    python3 -c "import dns.resolver;print([str(r.exchange) for r in dns.resolver.resolve('mrnothing.tech','MX')])"

    curl -s -H 'accept: application/dns-json' \
      'https://cloudflare-dns.com/dns-query?name=mrnothing.tech&type=MX'

Pass condition: at least one `Answer` entry of type 15. The listing gate
(`scripts/verify-listings.mjs`) fails until that is true.

## Why this blocks BaseScan-adjacent work

BaseScan token-info was already accepted for review 2026-12-11 13:07Z. The
pending ticket and every later surface expect a project address that can
receive mail. Until MX exists, mrnothinglabs@agentmail.to is the only working
contact and no surface should be filed that asks for a domain mailbox.
