# OrahChain geth Devnet (7 signers, local only)

Testnet/devnet only. No mainnet, no sale, no real keys in repo.
`genesis.devnet.json` = 88 demo allocs (6,300,000 ORAH) + 7 PUBLIC DEMO
signer placeholders (0x...01-07). Those placeholders have no known keys and
cannot sign blocks — genesis-format proof only. A running devnet replaces
them with locally generated signer accounts, never committed.

## Run local 7-signer Clique devnet (operator machine, geth installed)
```bash
# OrahChain repo layout:
bash geth/scripts/devnet_up.sh
python3 geth/scripts/rpc_health.py http://127.0.0.1:8545
bash geth/scripts/devnet_down.sh
# geth fork layout: replace geth/ with orahchain/ in the three lines above
```
Signer passwords/keystores stay in `.devnet/` (gitignored) on that machine.
Delete `.devnet/` to reset. Never copy it to chat/GitHub/cloud.

## Docker alternative
`docker compose -f geth/devnet/docker-compose.yml  # fork: orahchain/devnet/docker-compose.yml up` runs one RPC node
from the demo genesis (no signing). Pin GETH_IMAGE to a verified release
tag/digest before any public use; `stable` is devnet convenience only.
