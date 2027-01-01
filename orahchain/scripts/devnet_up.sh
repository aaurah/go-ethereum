#!/usr/bin/env bash
# Local 7-signer Clique devnet. Keys generated locally, never committed.
# Works in both layouts: OrahChain repo (geth/scripts/) and geth fork
# (orahchain/scripts/). All paths are relative to this script.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"   # .../scripts
ROOT="$(cd "$HERE/.." && pwd)"          # geth/ or orahchain/
cd "$ROOT/.."                           # repo root
command -v geth >/dev/null || { echo "geth not installed - build fork first ($ROOT/README.md)"; exit 1; }
D=.devnet; mkdir -p "$D"
if [ ! -f "$D/signers.json" ]; then
  echo "devnet-local-password-change-me" > "$D/password.txt"; chmod 600 "$D/password.txt"
  python3 "$HERE/make_devnet_signers.py" "$D"
fi
python3 "$HERE/build_geth_genesis.py" --alloc "$ROOT/config/alloc.devnet.json" --signers "$D/signers.json" --out "$D/genesis.json"
for i in 1 2 3 4 5 6 7; do geth --datadir "$D/node$i" init "$D/genesis.json" >/dev/null; done
ADDR=$(python3 -c "import json;print(json.load(open('.devnet/signers.json'))['validators'][0]['signer_address'])")
geth --datadir "$D/node1" --networkid 777001 --mine --miner.etherbase "$ADDR" --unlock "$ADDR" --password "$D/password.txt" --allow-insecure-unlock --http --http.addr 127.0.0.1 --http.port 8545 --http.api eth,net,web3 --port 30303 --nodiscover > "$D/node1.log" 2>&1 &
echo $! > "$D/node1.pid"
echo "devnet RPC http://127.0.0.1:8545 chainId 777001 (0xbdb29), log $D/node1.log"
echo "Start nodes 2-7 similarly with --port 3030X --bootnodes <enode from node1.log>"
