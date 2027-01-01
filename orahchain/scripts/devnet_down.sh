#!/usr/bin/env bash
set -uo pipefail; cd "$(dirname "$0")/../.."
[ -f .devnet/node1.pid ] && kill "$(cat .devnet/node1.pid)" 2>/dev/null || true
echo "devnet stopped (data kept in .devnet/; delete folder to reset)"
