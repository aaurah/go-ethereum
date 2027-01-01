# OrahChain CI / devnet exact steps (testnet only, no mainnet/sale/keys)

## 0. Local CI now (no workflow permission needed)
```bash
cd ~/workspace/projects/orahchain
bash scripts/ci_local.sh
```
Runs: full unit tests, genesis verify (demo + 88 mainnet-candidate,
public addresses only), geth genesis conversion smoke for both allocs
(88 allocs, exactly 6,300,000 ORAH, chainId 777001, 7 signers),
candidate/demo zero-overlap check, shell + Python syntax, CI template
parse, secret scan. No network, no secrets, no spend. This is the
evidence to use until GitHub Actions is activated below.

## A. Activate CI (one-time, Parminder tap — workflow permission blocker)
Connector push to `.github/workflows/` is blocked 403 (no workflow scope),
so Actions CI is not active yet in either repo. Templates are ready:
- Fork `aaurah/go-ethereum`, branch `orahchain-testnet`:
  copy `orahchain/ci/orahchain-ci.yml` to `.github/workflows/orahchain-ci.yml`
  (GitHub web UI: Add file -> Create new file -> that path -> paste -> Commit).
  Expected green: pinned tag v1.17.12 exists, `go vet ./orahchain/`,
  `make geth`, genesis smoke (chainId 777001, 88 allocs).
  Note: branch is from post-v1.17.12 master (see ../UPSTREAM.md); rebase
  onto tag v1.17.12 before any public testnet build.
- Repo `aaurah/OrahChain`, branch `main`:
  copy `geth/ci/orahchain-repo-ci.yml` to
  `.github/workflows/orahchain-repo-ci.yml` the same way.
  Expected green: `bash scripts/ci_local.sh` passes on ubuntu-latest.
- Or grant the GitHub connector workflow permission, then Aura pushes both.
Then: Actions tab -> workflow -> Run workflow / push to branch.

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
never commit/share; random local password, chmod 600), inits 7 datadirs,
starts node1 only, and waits for RPC health before reporting ready.
Candidate dry-run (local signers, still devnet only, NOT mainnet):
`ORAHCHAIN_DEVNET_ALLOC=$PWD/genesis/mainnet-candidate/genesis.json bash geth/scripts/devnet_up.sh`
Multi-signer test: `bash geth/scripts/devnet_up_all.sh` starts signers
2-7 (own ports/bootnode/signer unlock, pid files node2-7) and waits for
node1 peers>0; then kill one signer and confirm blocks keep rising.
`devnet_down.sh` stops nodes 1-7. A node1-only run is not a 7-signer
network test, and 7 signers on one machine is not independent validators. No geth/go/docker on the current Aura VM, so the
live devnet run itself is operator-machine work; scripts + genesis
conversion are validated locally by ci_local.sh.

## C. Python prototype tests (any machine)
```bash
cd ~/workspace/projects/orahchain
python3 -m unittest discover -s tests   # 91 tests at last verify 2027-01-01
python3 geth/scripts/build_geth_genesis.py \
  --alloc geth/config/alloc.devnet.json \
  --signers geth/validators/validators.example.json \
  --out /tmp/genesis.json               # 88 allocs, 6,300,000 ORAH
```

## D. Validator onboarding (independent operators, testnet only)
Pack: `geth/validators/ONBOARDING.md` (fork: `orahchain/validators/ONBOARDING.md`)
— hardware, local key generation (keys never shared), public-data-only
application (`application.example.json`, checked by
`validate_onboarding.py` in the same scripts folder, placeholders/secrets rejected),
join steps, ops/incident checklists, coordinator acceptance (>=7
independent operators before any public-testnet validator claim).
Mainnet NO-GO, no rewards promise; recruiting operators is Parminder's
outreach decision, nothing here contacts anyone or spends anything.
