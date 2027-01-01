# Fork repo scaffold
Fork created by Parminder 2027-01-01: `aaurah/go-ethereum` (from
ethereum/go-ethereum). Branch `orahchain-testnet`, scaffold under
`orahchain/` (mirrors `aaurah/OrahChain` `geth/`). Pinned upstream
release `v1.17.12` — see UPSTREAM.md (rebase onto tag before public
testnet build). CI: `.github/workflows/orahchain-ci.yml` in the fork.
Devnet scripts are path-relative and work in both layouts:
`bash orahchain/scripts/devnet_up.sh` (fork) or
`bash geth/scripts/devnet_up.sh` (OrahChain repo).
No keys/mainnet/sale.
