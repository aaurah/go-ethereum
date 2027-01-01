# OrahChain CI / devnet exact steps (testnet only, no mainnet/sale/keys)

## A. Activate CI in fork aaurah/go-ethereum (one-time, Parminder tap)
Connector push to `.github/workflows/` is blocked 403 (no workflow scope),
so CI is not active yet. Either:
1. GitHub web UI: repo aaurah/go-ethereum -> branch orahchain-testnet ->
   Add file -> Create new file -> path `.github/workflows/orahchain-ci.yml`
   -> paste contents of `orahchain/ci/orahchain-ci.yml` -> Commit.
2. Or grant the GitHub connector workflow permission, then Aura pushes it.
Then: Actions tab -> orahchain-ci -> Run workflow / push to branch.
Expected green: pinned tag v1.17.12 exists, `go vet ./orahchain/`,
`make geth`, genesis smoke (chainId 777001, 88 allocs).
Note: branch is from post-v1.17.12 master (see ../UPSTREAM.md); rebase
onto tag v1.17.12 before any public testnet build.

## B. Local devnet (machine with geth built from fork)
```bash
git clone https://github.com/aaurah/go-ethereum.git
cd go-ethereum && git checkout orahchain-testnet && make geth
export PATH="$PWD/build/bin:$PATH"
bash orahchain/scripts/devnet_up.sh        # OrahChain repo: geth/scripts/devnet_up.sh
python3 orahchain/scripts/rpc_health.py http://127.0.0.1:8545
# expect: chainId=777001 (0xbdb29) block=<rising> peers=0, OK line
bash orahchain/scripts/devnet_down.sh
```
devnet_up creates 7 local signer accounts in .devnet/ (gitignored,
never commit/share), inits 7 datadirs, starts node1 only.
Multi-signer test: start nodes 2-7 manually (own --port, --bootnodes
enode from .devnet/node1.log, own signer unlock), then re-check peers>0
and block production with one signer stopped.

## C. Python prototype tests (any machine)
```bash
cd ~/workspace/projects/orahchain
python3 -m unittest discover -s tests   # 58 tests at last verify
python3 geth/scripts/build_geth_genesis.py \
  --alloc geth/config/alloc.devnet.json \
  --signers geth/validators/validators.example.json \
  --out /tmp/genesis.json               # 88 allocs, 6,300,000 ORAH
```
