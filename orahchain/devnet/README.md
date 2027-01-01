# OrahChain geth Devnet (7 signers, local only)

Testnet/devnet only. No mainnet, no sale, no real keys in repo.
`genesis.devnet.json` = 88 demo allocs (6,300,000 ORAH) + 7 PUBLIC DEMO
signer placeholders (0x...01-07). Those placeholders have no known keys and
cannot sign blocks — genesis-format proof only. A running devnet replaces
them with locally generated signer accounts, never committed.

## Run local Clique devnet (operator machine, geth installed)

`devnet_up.sh` creates 7 local signer accounts + genesis and inits 7
datadirs, but starts only node1 (signer 1, RPC 8545) — enough to
produce blocks locally. `bash geth/scripts/devnet_up_all.sh` then starts
signers 2-7 (own ports/bootnode/unlock) and waits for peers>0;
`devnet_down.sh` stops nodes 1-7. Do not call a node1-only run a
7-signer network test, or one-machine signers independent validators.
Independent-operator pack: `geth/validators/ONBOARDING.md`.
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
`docker compose -f geth/devnet/docker-compose.yml up` (fork: `orahchain/devnet/docker-compose.yml`) runs one RPC node
from the demo genesis (no signing). Pin GETH_IMAGE to a verified release
tag/digest before any public use; `stable` is devnet convenience only.

Candidate dry-run: `ORAHCHAIN_DEVNET_ALLOC=$PWD/genesis/mainnet-candidate/genesis.json bash geth/scripts/devnet_up.sh`
uses the 88 candidate public addresses with LOCAL devnet signers only —
still devnet, not a mainnet launch/original coins. devnet_up uses a
random local password (chmod 600, in gitignored `.devnet/`), refuses to
double-start node1, and waits for RPC health before reporting ready.
Validate everything without geth: `bash scripts/ci_local.sh`.
