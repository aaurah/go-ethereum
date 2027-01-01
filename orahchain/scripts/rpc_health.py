#!/usr/bin/env python3
"""JSON-RPC health check: chainId/blockNumber/peers. Read-only.
Usage: rpc_health.py [url] [expected_chain_id]"""
import json, sys, urllib.error, urllib.request
url = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8545"
expected = int(sys.argv[2]) if len(sys.argv) > 2 else 777001
def rpc(m):
    req = urllib.request.Request(url, data=json.dumps({"jsonrpc": "2.0", "id": 1, "method": m, "params": []}).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=10) as r:
        doc = json.load(r)
    if "error" in doc:
        raise SystemExit(f"{m} error: {doc['error']}")
    return doc["result"]
try:
    cid = int(rpc("eth_chainId"), 16)
    print(f"chainId={cid} ({hex(cid)}) block={int(rpc('eth_blockNumber'), 16)} peers={int(rpc('net_peerCount'), 16)}")
except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as e:
    raise SystemExit(f"RPC not reachable at {url}: {e}")
assert cid == expected, f"unexpected chainId {cid}, expected {expected}"
print("OK testnet devnet RPC")
