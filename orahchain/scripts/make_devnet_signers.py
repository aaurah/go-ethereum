#!/usr/bin/env python3
"""Create 7 LOCAL devnet signer accounts via geth. Keys stay in .devnet/."""
import json, subprocess, sys
from pathlib import Path
D = Path(sys.argv[1]); vals = []
for i in range(1, 8):
    out = subprocess.run(["geth", "--datadir", str(D / f"node{i}"), "account", "new",
                          "--password", str(D / "password.txt")],
                         capture_output=True, text=True, check=True).stdout
    addr = [w for w in out.replace("{", " ").replace("}", " ").split() if w.startswith("0x")][-1]
    vals.append({"index": i, "operator": f"devnet-local-{i}", "signer_address": addr})
(D / "signers.json").write_text(json.dumps({"validators": vals}, indent=2))
print("7 local signer accounts created in .devnet (public addresses in signers.json)")
