#!/usr/bin/env bash
# Start devnet signers 2-7 after devnet_up.sh (node1). Local rehearsal
# only: 7 signers on ONE machine proves Clique multi-signer block
# production, not independent validators. Keys/password stay in .devnet/
# (gitignored, never commit/share). Works in both layouts: OrahChain repo
# (geth/scripts/) and geth fork (orahchain/scripts/).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
cd "$ROOT/.."
command -v geth >/dev/null || { echo "geth not installed - build fork first ($ROOT/README.md)"; exit 1; }
D=.devnet
[ -f "$D/node1.pid" ] && kill -0 "$(cat "$D/node1.pid")" 2>/dev/null \
  || { echo "node1 not running - run devnet_up.sh first"; exit 1; }
[ -f "$D/signers.json" ] && [ -f "$D/password.txt" ] \
  || { echo "missing $D/signers.json or password.txt - run devnet_up.sh first"; exit 1; }
# Node1 enode from its log (geth prints self=enode://...@127.0.0.1:30303).
ENODE="$(grep -oE 'enode://[0-9a-fA-F]{128}@[^[:space:]]+' "$D/node1.log" | head -n 1 || true)"
[ -n "$ENODE" ] || { echo "could not find node1 enode in $D/node1.log - check the log"; exit 1; }
# Rewrite host to loopback for same-machine peers.
ENODE="$(python3 - "$ENODE" <<'PY'
import re, sys
print(re.sub(r"@[^:]+:", "@127.0.0.1:", sys.argv[1], count=1))
PY
)"
for i in 2 3 4 5 6 7; do
  if [ -f "$D/node$i.pid" ] && kill -0 "$(cat "$D/node$i.pid")" 2>/dev/null; then
    echo "node$i already running (pid $(cat "$D/node$i.pid")) - skipping"; continue
  fi
  ADDR=$(python3 -c "import json;print(json.load(open('.devnet/signers.json'))['validators'][$((i-1))]['signer_address'])")
  geth --datadir "$D/node$i" --networkid 777001 --mine --miner.etherbase "$ADDR" \
    --unlock "$ADDR" --password "$D/password.txt" --allow-insecure-unlock \
    --http --http.addr 127.0.0.1 --http.port $((8544 + i)) --http.api eth,net,web3 \
    --port $((30302 + i)) --bootnodes "$ENODE" > "$D/node$i.log" 2>&1 &
  echo $! > "$D/node$i.pid"
  echo "started node$i signer $ADDR rpc http://127.0.0.1:$((8544 + i)) p2p $((30302 + i))"
done
# Wait until node1 sees peers (multi-signer evidence, not just processes).
for _ in $(seq 1 30); do
  OUT="$(python3 "$HERE/rpc_health.py" http://127.0.0.1:8545 2>/dev/null || true)"
  case "$OUT" in *"peers=0"*) sleep 1 ;; *"peers="*) echo "$OUT"; break ;; *) sleep 1 ;; esac
done
python3 "$HERE/rpc_health.py" http://127.0.0.1:8545
echo "7-signer local devnet up. One-signer-down test: kill \$(cat .devnet/node7.pid),"
echo "wait ~10s, re-run rpc_health - block must keep rising. Stop all: devnet_down.sh"
