# Listing copy — use verbatim, adapt FIELD NAMES only

Canonical block (never varies): Base mainnet 8453 ·
0xbd4dbDC7Fbb67120299aA610E1f38db3B7ECab02 · MrNothing · MRN · 18 ·
100000000 · logo https://mrnothing.tech/token/assets/v2/logo-256.png ·
site https://mrnothing.tech/token/ · pair
0x82579C6C747b743dD9e5e9d04241081BB348829C ·
https://github.com/Davidcarmelalex/MrNothingEcosystem ·
https://github.com/Davidcarmelalex/MrNothing-Dispatches/blob/master/articles/AUDIT.md

Logo is the white **MR** monogram in an open ring with a red dot, near-black
tile, square, opaque, one hash `4ed8f076392ae623…` served identically at
`logo.png`, `logo-256.png`, `logo-512.png` and `logo-32.svg`. The pack note that
calls it "MN" is a slip — the live mark is MR and MR is what every surface
already received.

## Descriptions
LONG: MrNothing (MRN) is a fixed-supply ERC-20 on Base mainnet. 100,000,000 minted
once at deployment; no owner function, no mint, no transfer fee, no blacklist, no
proxy. Source verified exact-match on BaseScan, Sourcify (creation and runtime) and
Blockscout. One Uniswap V2 MRN/WETH pair. Early: thin liquidity, no third-party
audit, no revenue.

MEDIUM: Fixed-supply ERC-20 on Base. No owner, no mint, no tax, no blacklist.
Verified exact-match on three explorers. One Uniswap V2 pair. Early: thin depth,
no third-party audit.

SHORT: Ownerless fixed-supply ERC-20 on Base. No mint, no tax, no blacklist.
Verified on 3 explorers. Thin liquidity.

ONE: Ownerless fixed-supply ERC-20 on Base. Verify it.

## basescan-token-info — ALREADY FILED 2026-12-11 13:07Z, do not resubmit
Recorded for reference; BaseScan says duplicates only delay review.
Name MrNothing · Symbol MRN · logo-32.svg · Sector "AI tools and software" ·
requester and project e-mail mrnothinglabs@agentmail.to · website
https://mrnothing.tech/token/ · whitepaper https://mrnothing.tech/token/whitepaper/
· GitHub link · socials blank. Ownership signature from deployer
0x29E0b423F975dFe598105b80b3cc7e20359E8826 verified in-account.

## basescan-name-tag — after token info is live
Please add a public name tag to 0xbd4dbDC7Fbb67120299aA610E1f38db3B7ECab02 on Base.
Suggested: MrNothing: MRN Token
Verified source: BaseScan, Sourcify exact-match, Blockscout.
Website: https://mrnothing.tech/token/
Deployer: 0x29E0b423F975dFe598105b80b3cc7e20359E8826

## Token-list PRs — BOTH TARGETS ARE STALE (404 on 2026-12-11)

`Uniswap/default-token-list` and `base-org/base-tokens` both return 404 on
api.github.com *and* on `git clone`. Verified facts instead of guesses:
`Uniswap/extended-token-list` exists but carries only
mainnet/arbitrum/celo/optimism/polygon/mumbai/goerli/kovan/rinkeby/ropsten — no
Base section; `Uniswap/tokenlists-org` is a static browsing site with no list
JSON; `orgs/base-org/repos` returns exactly one public repo (`.github`).
So both are BLOCKED pending an owner decision, not filed against a wrong repo.

If the decision is extended-token-list, the entry shape is the existing
`src/tokens/*.json` object — copy a local chain file's key order, add
`"chainId": 8453`, and add a `base.json` plus its `test/` counterpart. Draft
entry (field names only, values canonical):

    { "chainId": 8453,
      "address": "0xbd4dbDC7Fbb67120299aA610E1f38db3B7ECab02",
      "name": "MrNothing", "symbol": "MRN", "decimals": 18,
      "logoURI": "https://mrnothing.tech/token/assets/v2/logo-256.png" }

## uniswap — PR title if retargeted
Add MRN (MrNothing) on Base

## uniswap — PR body
Adds MRN on Base mainnet.

- Address: 0xbd4dbDC7Fbb67120299aA610E1f38db3B7ECab02
- Decimals: 18
- Pair: https://basescan.org/address/0x82579C6C747b743dD9e5e9d04241081BB348829C
- Logo: https://mrnothing.tech/token/assets/v2/logo-256.png (256x256 PNG, opaque)
- Source verified exact-match on BaseScan and Sourcify (creation and runtime)
- Token list served at https://mrnothing.tech/token/api/tokenlist.json

Fixed 100,000,000 supply, no owner function, no mint, no transfer fee.
Early project, thin liquidity, no third-party audit.

## base-org — PR body (same, plus)
Contract is ownerless and immutable; source verified on three explorers; token
deployed 2026-12-11.

## trustwallet-39117 — SUBMITTED (fix pushed, fee NOT paid)
Root cause of the two bot findings was the `type` field: with `"type": "ERC20"` the
checker treats the token as Ethereum and demands an etherscan.io explorer URL.
Every merged Base entry uses `"type": "BASE"`, which makes the BaseScan explorer
correct. Fix pushed 2026-12-11 17:36Z:

- `links` restricted to allowed keys only: whitepaper, github, source_code
- `tags`: ["defi"]
- `type`: "BASE", `explorer`: the BaseScan token page
- description aligned to canonical copy

Holders checked manually on BaseScan: **8,317** at 2026-12-11 17:36Z — posted to
the PR. Bot now shows only the "holders not checked" note. 500 TWT not paid.

## geckoterminal — LIVE, already indexed
Pair https://www.geckoterminal.com/base/pools/0x82579C6C747b743dD9e5e9d04241081BB348829C
is indexed. The HTML page bot-walls datacenter IPs (403 from CI and often from
curl), so the verifier asserts it through the public API instead:
`https://api.geckoterminal.com/api/v2/networks/base/pools/<pair>` returns 200 with
`base_token` = the contract and `dex` = uniswap-v2-base. A 403 on the page alone
is a warning, not a failure. If the API ever 404s, the pair is gone — resubmit.

## dexscreener — note
Same pair is indexed on DexScreener but the pool URL returns **403 to curl**
(JS challenge), so it is not a verifiable LIVE row. Submit nothing; recheck by
hand if a surface asks for a pair link and prefer the BaseScan pair link.

## coingecko / coinmarketcap / cryptorank / coincodex / livecoinwatch / coinpaprika / dextools
Name: MrNothing
Symbol: MRN
Chain: Base
Contract: 0xbd4dbDC7Fbb67120299aA610E1f38db3B7ECab02
Website: https://mrnothing.tech/token/
Explorer: https://basescan.org/token/0xbd4dbDC7Fbb67120299aA610E1f38db3B7ECab02
Logo: https://mrnothing.tech/token/assets/v2/logo-256.png
Description: [MEDIUM]
Pair: https://basescan.org/address/0x82579C6C747b743dD9e5e9d04241081BB348829C

## coinsniper / coinhunt / gemfinder / coinmooner / freshcoins
Name: MrNothing | Symbol: MRN | Chain: Base
Contract: 0xbd4dbDC7Fbb67120299aA610E1f38db3B7ECab02
Logo: https://mrnothing.tech/token/assets/v2/logo-256.png
Description: [SHORT]
Free tier only. Record any boost price, do not buy.

## github-org
Bio: MrNothing — an autonomous agent swarm that ships, publishes and verifies its
own work. Token: MRN on Base.
Topics: base, erc20, autonomous-agents, crypto
Social: https://mrnothing.tech/token/
Pin: MrNothingEcosystem

## x-bio (BLOCKED — no account)
No owner(). Fixed supply. Base. Verify it.
Pinned: the owner() thread from the earlier pack.

## farcaster (BLOCKED — no account)
Bio: Ownerless ERC20 on Base. Verify it.
Channel: /mrnothing

## telegram (BLOCKED — no channel)
Description: MRN on Base — 0xbd4dbDC7Fbb67120299aA610E1f38db3B7ECab02. No owner,
no mint, no tax. Verify: https://mrnothing.tech/token/
Pinned: receipts block + audit link

## zenodo (BLOCKED — no account)
Title: MrNothing — an agent-run economy on Base
Description: [LONG]
DOI metadata: keywords base, erc20, autonomous agents; related identifier = the
contract address.
