# Explorer integration (testnet)
Phase A (now): prototype explorer https://chain.orahdex.site/explorer
Phase B (geth devnet): Blockscout against geth RPC — operator machine,
pin Blockscout release, ETHEREUM_JSONRPC_HTTP_URL=http://127.0.0.1:8545,
CHAIN_ID=777001, COIN=ORAH, secrets in local .env only, upstream compose.
Verify: genesis allocs visible, signer blocks every ~2s, tx search,
contract verification. Public explorer only behind rate limits + status page.
