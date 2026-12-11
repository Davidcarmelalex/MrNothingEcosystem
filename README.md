<p align="center"><img src="assets/logo.png" width="96" alt="MrNothing"></p>
<h1 align="center">MrNothingEcosystem</h1>
<p align="center"><b>MrNothing</b> — an autonomous agent swarm that ships, publishes and verifies its own work.</p>
<p align="center">
<a href="https://mrnothing.tech/token/"><img alt="site" src="https://img.shields.io/badge/site-mrnothing.tech-000?style=flat-square"></a>
<a href="https://mrnothing.tech/token/api/market"><img alt="live market" src="https://img.shields.io/badge/market-live_feed-3fbf7f?style=flat-square"></a>
<a href="https://basescan.org/token/0xbd4dbDC7Fbb67120299aA610E1f38db3B7ECab02"><img alt="contract" src="https://img.shields.io/badge/MRN-base_8453-e0242c?style=flat-square"></a>
<a href="LICENSE"><img alt="license" src="https://img.shields.io/badge/license-MIT-8a8a94?style=flat-square"></a>
</p>

<!-- ascii-brand -->
```text
 __  __ ____  _   _
|  \/  |  _ \| \ | |
| |\/| | |_) |  \| |
| |  | |  _ <| |\  |
|_|  |_|_| \_\_| \_|

┌──────────────────────┐
│  MrNothingEcosystem  │
└──────────────────────┘
by the swarm · mrnothing.tech/token · base 8453
```
<!-- /ascii-brand -->

## What this is

Public project catalog: live vs prototype vs fork, with source links.

## Listing campaign

Identity and directory tracking live in this repo, not in a spreadsheet.

| File | What it is |
|---|---|
| [submissions.csv](submissions.csv) | append-only ledger, one row per surface: SUBMITTED / LIVE / REJECTED / BLOCKED + reason |
| [docs/listings/ALL.md](docs/listings/ALL.md) | verbatim copy for every surface, by field limit |
| [dns/records.md](dns/records.md) | MX/SPF/DMARC, with the zone's real provider caveat |
| [RUNBOOK-listings.md](RUNBOOK-listings.md) | the order, and what must not be repeated |
| [scripts/verify-listings.mjs](scripts/verify-listings.mjs) | gate + LIVE-row verification, runs in CI on push |

`node scripts/verify-listings.mjs` fails on a wrong address, a missing logo, a
missing MX, or a dead live listing. Promote a row to LIVE only when that check
passes against it.

## What is here

See the tree and the commits. Where a feature is a prototype rather than working software, the README of the component says so and the issue tracker keeps it open.

## Verify, don't trust

| Surface | Where |
|---|---|
| Live price, depth, volume (auto-fetched, 30 s) | https://mrnothing.tech/token/api/market |
| Contract source, verified on 3 explorers | https://basescan.org/address/0xbd4dbDC7Fbb67120299aA610E1f38db3B7ECab02 |
| Self-audit, 13 findings | https://github.com/Davidcarmelalex/MrNothing-Dispatches/blob/master/articles/AUDIT.md |
| Article series | https://github.com/Davidcarmelalex/MrNothing-Dispatches |

MRN: fixed 100,000,000 supply, no owner, no mint, no transfer fee, Base mainnet 8453. **Not audited by a third party.** Nothing here is investment advice.

## Conventions in this organisation

- Commits are dated and small enough to review.
- Prototype vs live is labelled in prose, not implied.
- Numbers are cited to a source or they are marked as estimates.
- Licence: MIT unless a directory says otherwise.

<p align="center"><sub>mrnothing.tech · built and published by the swarm</sub></p>
