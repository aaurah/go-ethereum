# OrahChain validator onboarding pack (testnet only)

**Status: recruiting/preparing independent testnet validators. Mainnet is
NOT launched, no coin sale, no rewards/price/listing promise, not audited.**
Current live demo = 4 validators, one operator — not independent. Target
before any public-testnet claim: **>=7 independent operators**, separate
machines, separate keys, separate regions where possible. Parminder's
phone is never a validator.

## 1. What you are signing up for (honest scope)
- Run a geth-fork Clique signer node for chainId **777001** on testnet.
- Testnet coins have no value. Any future mainnet validator set, rewards,
  commission and slashing rules are undecided and need audit + Australian
  legal review first. Joining testnet guarantees nothing.
- Slashing/downtime penalties are **not implemented** yet; uptime is
  measured and published, that is all. Do not run this expecting income.
- You keep your own keys. Nobody from OrahChain will ever ask for your
  private key, seed phrase, keystore file or password — anyone who does
  is a scammer. Only public data is shared (section 4).

## 2. Minimum hardware / network (testnet)
| Item | Minimum | Recommended |
|---|---|---|
| CPU | 2 cores | 4 cores |
| RAM | 4 GB | 8 GB |
| Disk | 50 GB SSD | 200 GB NVMe |
| Network | 10 Mbps, static IP or DNS name | 100 Mbps, low latency |
| Uptime | 95% target | 99%+, UPS |
| OS | Linux x86_64/arm64, NTP synced | dedicated host/VM, not shared with a hot wallet |

Open P2P port **30303/tcp+udp** to the internet. RPC (8545) stays
**localhost/firewalled** — never expose unlocked-signer RPC publicly.

## 3. Generate your signer key (on your machine only)
```bash
git clone https://github.com/aaurah/go-ethereum.git
cd go-ethereum && git checkout orahchain-testnet && make geth
export PATH="$PWD/build/bin:$PATH"
mkdir -p ~/orahchain-validator && cd ~/orahchain-validator
# Strong unique password in a file only you can read; never reuse a wallet seed/password.
umask 077; openssl rand -hex 24 > password.txt; chmod 600 password.txt
geth --datadir ./data account new --password password.txt
# -> Public address of the key: 0x...   <-- share ONLY this address
```
Back up the keystore (`data/keystore/`) + password offline in two places.
Losing them = losing the signer identity; there is no recovery service.
Hardware/KMS signing is the mainnet-candidate requirement; a local
keystore is acceptable for testnet only.

## 4. Application (public data only)
Copy `application.example.json`, fill it in, validate, then send the file
(GitHub issue/PR or to the coordinator — never by chat with any secret):
```bash
python3 geth/scripts/validate_onboarding.py my-application.json
# fork layout: python3 orahchain/scripts/validate_onboarding.py my-application.json
```
Required: operator label, signer public address, enode URL
(`enode://<128-hex node id>@<host>:30303`, from your node log /
`admin.nodeInfo.enode` on localhost), region, https endpoint (status page
or RPC-over-https if you choose to offer one), commission_bps (0–2000,
plan value only), independence attestation. The validator rejects
secret-like fields (private/seed/mnemonic/password/keystore/token) and
placeholder addresses/enodes.

Independence means: you control the machine and key, you are not running
a second signer under another name, and no single operator may hold
>1/3 of stake/signers (BFT safety — registry tooling enforces it:
`python3 scripts/validate_validators.py config/validators.example.json`).

## 5. Join the devnet/testnet
1. Coordinator builds genesis with the 7+ public signer addresses:
   `python3 geth/scripts/build_geth_genesis.py --alloc <alloc.json> --signers <registry.json> --out genesis.json`
   and publishes the genesis hash + bootnode enodes. Verify the hash
   matches what other operators received before starting.
2. Init and run (signer unlocked only on your host, RPC localhost):
```bash
geth --datadir ./data init genesis.json
geth --datadir ./data --networkid 777001 --mine \
  --miner.etherbase <your-signer-address> \
  --unlock <your-signer-address> --password password.txt \
  --allow-insecure-unlock \
  --http --http.addr 127.0.0.1 --http.port 8545 --http.api eth,net,web3 \
  --port 30303 --bootnodes <bootnode-enode>[,<bootnode-enode>...]
```
3. Prove health (read-only):
```bash
python3 geth/scripts/rpc_health.py http://127.0.0.1:8545
# expect: chainId=777001 (0xbdb29) block=<rising> peers=<>=1 ... OK
```
Local 7-signer rehearsal on one machine first:
`bash geth/scripts/devnet_up.sh && bash geth/scripts/devnet_up_all.sh`
then `bash geth/scripts/devnet_down.sh` (fork layout: `orahchain/...`).
A node1-only run is not a 7-signer test; the multi-signer test passes
only when peers > 0, blocks keep rising, and blocks still rise with any
one signer stopped (Clique tolerates a minority offline).

## 6. Operations checklist
- [ ] NTP synced, disk/RAM alerts, log rotation, automatic restart
      (systemd `Restart=on-failure`), geth version pinned to the
      announced fork commit — no silent upgrades.
- [ ] Monitor: block height vs peers, peer count, signer in-turn rate,
      disk %. Alert if height stalls > 5 minutes.
- [ ] Backups: keystore + password offline (2 copies); datadir backup is
      optional (resync from peers), key backup is not.
- [ ] Incident: if key/machine may be compromised, stop the signer,
      tell the coordinator immediately, generate a NEW signer address;
      never reuse a compromised key. Coordinator removes the old signer
      via Clique signer vote / new genesis for testnet.
- [ ] Upgrades: only on announced fork commit + genesis/config hash;
      verify checksums/signatures when releases are signed (not yet —
      build from source at the pinned commit until then).
- [ ] Never: share keys/seeds/passwords, expose unlocked RPC, run a
      second hidden signer, promise users rewards/returns, or call
      testnet coins real/mainnet coins.

## 7. Coordinator acceptance checklist
- [ ] Application validates; operator/address/enode unique; region spread.
- [ ] >=7 independent operators before "public testnet validators" claim.
- [ ] Genesis hash + bootnodes published; all operators confirm same hash.
- [ ] Multi-signer test evidence: peers>0, rising blocks, one-signer-down
      test, rpc_health output from >=2 operators.
- [ ] Public registry committed (public data only); secret scan clean
      (`bash scripts/ci_local.sh`).
- [ ] Mainnet stays NO-GO until: production client on pinned upstream
      tag, independent validators with uptime record, audit/bug bounty,
      AU legal, trademark/ticker, final tokenomics, multisig/vesting,
      genesis ceremony with fresh offline/hardware public addresses.
