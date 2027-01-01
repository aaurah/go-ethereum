#!/usr/bin/env python3
"""JSON-RPC health check: chainId/blockNumber/peers. Read-only."""
import json, sys, urllib.request
url = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8545"
def rpc(m):
    req = urllib.request.Request(url, data=json.dumps({"jsonrpc": "2.0", "id": 1, "method": m, "params": []}).encode(),
                                 headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=10))["result"]
cid = int(rpc("eth_chainId"), 16)
print(f"chainId={cid} ({hex(cid)}) block={int(rpc('eth_blockNumber'), 16)} peers={int(rpc('net_peerCount'), 16)}")
assert cid == 777001, "unexpected chainId"
print("OK testnet devnet RPC")
