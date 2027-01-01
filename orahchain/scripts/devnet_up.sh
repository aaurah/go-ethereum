#!/usr/bin/env bash
# Local 7-signer Clique devnet. Keys generated locally, never committed.
# Works in both layouts: OrahChain repo (geth/scripts/) and geth fork
# (orahchain/scripts/). All paths are relative to this script.
# Optional: ORAHCHAIN_DEVNET_ALLOC=/path/to/alloc.json overrides the demo
# alloc (e.g. genesis/mainnet-candidate/genesis.json for a candidate
# dry-run with LOCAL signers - still devnet only, not a mainnet launch).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"   # .../scripts
ROOT="$(cd "$HERE/.." && pwd)"          # geth/ or orahchain/
cd "$ROOT/.."                           # repo root
command -v geth >/dev/null || { echo "geth not installed - build fork first ($ROOT/README.md)"; exit 1; }
D=.devnet; mkdir -p "$D"
if [ -f "$D/node1.pid" ] && kill -0 "$(cat "$D/node1.pid")" 2>/dev/null; then
  echo "devnet node1 already running (pid $(cat "$D/node1.pid")) - run devnet_down.sh first"; exit 1
fi
if [ ! -f "$D/signers.json" ]; then
  # Random local-only password; never a known/committed value.
  python3 -c "import secrets; open('.devnet/password.txt','w').write(secrets.token_hex(24))"
  chmod 600 "$D/password.txt"
  python3 "$HERE/make_devnet_signers.py" "$D"
fi
ALLOC="${ORAHCHAIN_DEVNET_ALLOC:-$ROOT/config/alloc.devnet.json}"
[ -f "$ALLOC" ] || { echo "alloc file not found: $ALLOC"; exit 1; }
python3 "$HERE/build_geth_genesis.py" --alloc "$ALLOC" --signers "$D/signers.json" --out "$D/genesis.json"
for i in 1 2 3 4 5 6 7; do geth --datadir "$D/node$i" init "$D/genesis.json" >/dev/null; done
ADDR=$(python3 -c "import json;print(json.load(open('.devnet/signers.json'))['validators'][0]['signer_address'])")
geth --datadir "$D/node1" --networkid 777001 --mine --miner.etherbase "$ADDR" --unlock "$ADDR" --password "$D/password.txt" --allow-insecure-unlock --http --http.addr 127.0.0.1 --http.port 8545 --http.api eth,net,web3 --port 30303 --nodiscover > "$D/node1.log" 2>&1 &
echo $! > "$D/node1.pid"
for _ in $(seq 1 30); do
  if python3 "$HERE/rpc_health.py" http://127.0.0.1:8545 2>/dev/null; then break; fi
  kill -0 "$(cat "$D/node1.pid")" 2>/dev/null || { echo "node1 exited - see $D/node1.log"; tail -n 20 "$D/node1.log"; exit 1; }
  sleep 1
done
echo "devnet RPC http://127.0.0.1:8545 chainId 777001 (0xbdb29), log $D/node1.log"
echo "Start nodes 2-7 similarly with --port 3030X --bootnodes <enode from node1.log>"
