# Listings runbook

Order is enforced by value: Tier 1 before 2, Tier 3 never before the explorers
are done.

0  Logo is settled — white MR monogram, one hash 4ed8f076…, served at
   logo.png / logo-256.png / logo-512.png / logo-32.svg. Do NOT re-export or
   restyle mid-campaign. Only re-run `curl -sI .../logo-256.png` = 200.
1  MX + SPF + DMARC (dns/records.md). Hostinger zone, so pick Path A or Path B;
   do not mix. Verify with the DoH curl in that file — `dig` segfaults here.
2  `node scripts/verify-listings.mjs` — all green (MX is the expected red until
   step 1 is done) before anything is filed.
3  BaseScan token info — DONE 2026-12-11 13:07Z. Do not refile. Watch
   mrnothinglabs@agentmail.to; profile block appears on approval (3–5 business
   days), then step 4.
4  BaseScan name tag (after token info is live).
5  Token-list PRs: both pack targets (Uniswap/default-token-list, base-org/base-tokens)
   are 404 as of 2026-12-11. Decide a replacement target first (see
   docs/listings/ALL.md), do not open a PR against a dead repo.
6  trustwallet PR #39117 — push the links/tags fix, then pay 500 TWT.
7  GeckoTerminal — already LIVE, just confirm it still returns 200.
8  Tier 2 batch with MEDIUM copy; expect rejections at current depth, record them.
9  Tier 3 batch with SHORT copy, free tier only, log any boost price.
10 GitHub org README/topics/socials/pin. Then X, Farcaster, Telegram when the
   owner has created the accounts. Zenodo DOI after account + whitepaper PDF.
11 Every filed surface: status SUBMITTED + timestamp. Re-run the verifier after
   every batch. Promotion to LIVE only on a confirmed 200 containing the address.

Rules: one logo, one address, one checksummed form, one contact inbox. No fee
without flagging. No resubmission of a surface that is already open. Adapt field
names, never values.
