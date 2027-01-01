#!/usr/bin/env python3
"""Build a geth Clique genesis from PUBLIC data only.

Alloc input: prototype genesis.json (allocations with amount_base_units at
8 decimals) converted exactly to wei (18 decimals): wei = base_units*10^10.
Signers input: validators registry JSON with public signer_address fields.
Secret-like fields anywhere in inputs are rejected. Testnet/demo only.
"""
import argparse, json, re, sys
from pathlib import Path

SECRET = re.compile(r"(private|seed|mnemonic|keystore|password|secret)", re.I)
ADDR = re.compile(r"^0x[0-9a-fA-F]{40}$")

def reject_secrets(obj, path="$"):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if SECRET.search(str(k)):
                raise SystemExit(f"secret-like field rejected: {path}.{k}")
            reject_secrets(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            reject_secrets(v, f"{path}[{i}]")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alloc", required=True)
    ap.add_argument("--signers", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--chain-id", type=int, default=777001)
    ap.add_argument("--period", type=int, default=2)
    a = ap.parse_args()
    alloc_doc = json.loads(Path(a.alloc).read_text())
    signers_doc = json.loads(Path(a.signers).read_text())
    reject_secrets(alloc_doc); reject_secrets(signers_doc)
    alloc, total_wei = {}, 0
    for row in alloc_doc["allocations"]:
        addr = row["address"].lower()
        if not ADDR.match(addr):
            raise SystemExit(f"bad address {addr}")
        if addr in alloc:
            raise SystemExit(f"duplicate alloc address {addr}")
        wei = int(row["amount_base_units"]) * 10**10
        alloc[addr] = {"balance": str(wei)}
        total_wei += wei
    signers = []
    for v in signers_doc["validators"]:
        s = v["signer_address"].lower()
        if not ADDR.match(s):
            raise SystemExit(f"bad signer {s}")
        signers.append(s)
    if len(signers) < 1 or len(set(signers)) != len(signers):
        raise SystemExit("signers must be unique and non-empty")
    extradata = "0x" + "00" * 32 + "".join(s[2:] for s in sorted(signers)) + "00" * 65
    genesis = {
        "config": {"chainId": a.chain_id, "homesteadBlock": 0, "eip150Block": 0,
                   "eip155Block": 0, "eip158Block": 0, "byzantiumBlock": 0,
                   "constantinopleBlock": 0, "petersburgBlock": 0, "istanbulBlock": 0,
                   "muirGlacierBlock": 0, "berlinBlock": 0, "londonBlock": 0,
                   "arrowGlacierBlock": 0, "grayGlacierBlock": 0, "mergeNetsplitBlock": 0,
                   "shanghaiTime": 0, "cancunTime": 0,
                   "clique": {"period": a.period, "epoch": 30000}},
        "nonce": "0x0", "timestamp": "0x0", "extraData": extradata,
        "gasLimit": hex(30_000_000), "difficulty": "0x1",
        "mixHash": "0x" + "0" * 64,
        "coinbase": "0x" + "0" * 40, "alloc": alloc,
        "number": "0x0", "gasUsed": "0x0", "parentHash": "0x" + "0" * 64,
    }
    Path(a.out).write_text(json.dumps(genesis, indent=2) + "\n")
    print(f"wrote {a.out}: {len(alloc)} allocs, total {total_wei/10**18} ORAH, {len(signers)} signers, chainId {a.chain_id} (testnet only)")

if __name__ == "__main__":
    main()
