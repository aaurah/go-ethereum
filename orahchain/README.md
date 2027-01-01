# OrahChain geth Fork Scaffold (Phase 2b)

Testnet only. No mainnet, no coin sale, no keys in this repo.

## Layout
- `config/chain-params.json` — testnet candidate chain parameters
- `config/genesis.template.json` — Clique genesis template (placeholders)
- `config/bootnodes.example.txt` — public bootnode enode placeholders
- `validators/validators.example.json` — 7-signer public registry example
- `scripts/build_geth_genesis.py` — demo alloc + public signers → genesis
- `UPSTREAM.md` — pinned upstream + minimal patch list

## Build (operator machine with Go toolchain)
```bash
# 1. Fork go-ethereum on GitHub (separate repo, e.g. aaurah/go-ethereum),
#    branch from a pinned release tag recorded in UPSTREAM.md.
git clone https://github.com/aaurah/go-ethereum.git
cd go-ethereum && git checkout orahchain-testnet  # pinned upstream v1.17.12, see UPSTREAM.md
make geth            # binary: build/bin/geth

# 2. Build a demo/testnet genesis from public data only:
cd ~/workspace/projects/orahchain
# OrahChain repo layout (fork: replace geth/ with orahchain/):
python3 geth/scripts/build_geth_genesis.py \
  --alloc geth/config/alloc.devnet.json \
  --signers geth/validators/validators.example.json \
  --out /tmp/orahchain-testnet-genesis.json

# 3. Init + run a non-signer RPC node (signers run their own keys locally):
geth --datadir /tmp/orahchain-node init /tmp/orahchain-testnet-genesis.json
geth --datadir /tmp/orahchain-node --networkid 777001 \
  --http --http.addr 127.0.0.1 --http.port 8545 \
  --http.api eth,net,web3 --syncmode full
```
Signer nodes additionally unlock only their own signer account locally
(Clef preferred); never share keystores/passwords. Public RPC must sit
behind rate limiting; never expose `personal`/`admin` APIs publicly.

## Verify
- `eth_chainId` returns `0xbdb29` (777001) on the testnet candidate.
- MetaMask/Rabby/Trust can add the network and sign a testnet transfer.
- Explorer (Blockscout) indexes blocks/txs from the RPC endpoint.
- Genesis alloc total equals the published checksum/amounts exactly.
