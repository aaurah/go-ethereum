# Upstream pin + minimal patch list

- Upstream: go-ethereum (geth), fork `aaurah/go-ethereum`, branch
  `orahchain-testnet`. Testnet only — no mainnet, no sale, no keys.
- **Pinned release: `v1.17.12` "Beacon Optics"** (latest stable, verified
  2027-01-01 via GitHub `get_latest_release` on ethereum/go-ethereum;
  tag commit `d3ba1c855165511672968a391c4b51dbfc8db3a0`).
- Branch note: `orahchain-testnet` was created from fork `master`
  (`e3f0d39`, post-v1.17.12) + scaffold commit `5a3c154`. Before any
  public testnet build, operator must rebase/reset the branch onto tag
  `v1.17.12` and re-apply the `orahchain/` scaffold + params patch, then
  verify release signatures/checksums. CI builds the branch as-is and
  also checks the pinned tag exists upstream.
- Minimal OrahChain diff only: `orahchain/` params package + config/
  genesis/bootnodes, client name/version strings if needed, faucet/
  explorer config outside the client. No consensus/EVM changes in
  testnet v1 — every extra diff is audit scope.
- Track upstream security releases; merge cadence + CVE process documented
  before public testnet. Reproducible builds + signed releases for operators.
