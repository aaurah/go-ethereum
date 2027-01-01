# Upstream pin + minimal patch list

- Upstream: go-ethereum (geth), fork into a separate repo; do not vendor
  source here. Pin an exact release tag before building and record it here
  with the commit SHA. (Not pinned yet - choose current stable at fork time,
  verify release signatures/checksums.)
- Minimal OrahChain diff only: chain params/genesis, network ID/bootnodes,
  client name/version strings, faucet/explorer config outside the client.
  No consensus/EVM changes in testnet v1 - every extra diff is audit scope.
- Track upstream security releases; merge cadence + CVE process documented
  before public testnet. Reproducible builds + signed releases for operators.
