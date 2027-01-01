#!/usr/bin/env bash
# Stop local devnet nodes 1-7 (devnet_up.sh + devnet_up_all.sh).
# Data kept in .devnet/. Works in both repo layouts.
set -uo pipefail; cd "$(dirname "$0")/../.."
STOPPED=0
for i in 1 2 3 4 5 6 7; do
  F=".devnet/node$i.pid"
  [ -f "$F" ] || continue
  PID="$(cat "$F")"
  case "$PID" in ''|*[!0-9]*) echo "bad pid in $F, not killing anything" ;;
    *) if kill "$PID" 2>/dev/null; then echo "stopped node$i pid $PID"; STOPPED=1;
       else echo "node$i pid $PID not running"; fi ;;
  esac
  rm -f "$F"
done
[ "$STOPPED" = 1 ] || echo "no running devnet nodes found"
echo "devnet stopped (data kept in .devnet/; delete folder to reset)"
