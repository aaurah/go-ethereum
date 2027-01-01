#!/usr/bin/env bash
# Stop local devnet node1 (started by devnet_up.sh). Data kept in .devnet/.
set -uo pipefail; cd "$(dirname "$0")/../.."
if [ -f .devnet/node1.pid ]; then
  PID="$(cat .devnet/node1.pid)"
  case "$PID" in ''|*[!0-9]*) echo "bad pid file, not killing anything" ;;
    *) kill "$PID" 2>/dev/null && echo "stopped node1 pid $PID" || echo "node1 pid $PID not running" ;;
  esac
  rm -f .devnet/node1.pid
else
  echo "no .devnet/node1.pid - nothing to stop"
fi
echo "devnet stopped (data kept in .devnet/; delete folder to reset)"
