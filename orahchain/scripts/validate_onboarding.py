#!/usr/bin/env python3
"""Validate ONE validator onboarding application. Public data only.

Usage: validate_onboarding.py <application.json> [--allow-example]
--allow-example is for CI checking the shipped template's shape only;
a real application must pass without it (placeholders are rejected).
Never put private keys/seeds/passwords/keystores/tokens in an application.
Testnet only: mainnet not launched, no rewards promise.
"""
import json, re, sys

ADDR_RE = re.compile(r"^0x[0-9a-fA-F]{40}$")
ENODE_RE = re.compile(r"^enode://([0-9a-fA-F]{128})@([A-Za-z0-9.-]+):(\d{1,5})$")
SECRET_FIELD_RE = re.compile(
    r"(private|seed|mnemonic|password|secret|keystore|api[_-]?key|token)", re.I)
PLACEHOLDER_ADDRS = {"0x" + "0" * 39 + str(i) for i in range(1, 8)}


def _reject_secrets(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if SECRET_FIELD_RE.search(str(k)):
                raise ValueError(
                    f"secret-like field {path + str(k)!r} forbidden: "
                    "public validator data only, never keys/seeds/passwords")
            _reject_secrets(v, path + str(k) + ".")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            _reject_secrets(v, f"{path}{i}.")


def validate_application(doc, allow_example=False):
    if not isinstance(doc, dict):
        raise ValueError("application must be a JSON object")
    _reject_secrets(doc)
    operator = str(doc.get("operator", "")).strip()
    if len(operator) < 3:
        raise ValueError("operator label required (public, >=3 chars)")
    addr = str(doc.get("signer_address", "")).strip().lower()
    if not ADDR_RE.match(addr):
        raise ValueError(f"invalid signer_address {addr!r} (want 0x + 40 hex)")
    enode = str(doc.get("enode", "")).strip()
    m = ENODE_RE.match(enode)
    if not m:
        raise ValueError("enode must be enode://<128-hex node id>@<host>:<port>")
    if not (1 <= int(m.group(3)) <= 65535):
        raise ValueError("enode port out of range")
    region = str(doc.get("region", "")).strip()
    if not region:
        raise ValueError("region required (for geographic spread)")
    endpoint = str(doc.get("endpoint", "")).strip()
    if endpoint and not endpoint.startswith("https://"):
        raise ValueError("endpoint must be https:// (or empty)")
    commission = doc.get("commission_bps", 500)
    if not isinstance(commission, int) or isinstance(commission, bool) \
            or not (0 <= commission <= 2000):
        raise ValueError("commission_bps must be int 0..2000 (plan cap 20%)")
    if doc.get("independence_attestation") is not True:
        raise ValueError(
            "independence_attestation must be true: you control the machine "
            "and key and run no second hidden signer")
    if not allow_example:
        if addr in PLACEHOLDER_ADDRS or addr == "0x" + "0" * 40:
            raise ValueError("placeholder signer_address: generate your own "
                             "key locally (see ONBOARDING.md section 3)")
        if set(m.group(1)) == {"0"} or "example.invalid" in enode \
                or "example.invalid" in endpoint \
                or operator.lower().startswith("example"):
            raise ValueError("placeholder enode/endpoint/operator: replace "
                             "every example value with your own")
    return {"operator": operator, "signer_address": addr, "enode": enode,
            "region": region, "endpoint": endpoint,
            "commission_bps": commission,
            "hardware_class": str(doc.get("hardware_class", "")).strip(),
            "contact_public": str(doc.get("contact_public", "")).strip()}


def main(argv):
    args = [a for a in argv[1:] if a != "--allow-example"]
    if len(args) != 1:
        print(__doc__)
        return 2
    with open(args[0]) as f:
        doc = json.load(f)
    row = validate_application(doc, allow_example="--allow-example" in argv)
    print(json.dumps(row, indent=2))
    print("OK: validator application shape valid, public data only "
          "(testnet only, not a mainnet/rewards approval)")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv))
    except (ValueError, OSError, json.JSONDecodeError) as e:
        print(f"REJECTED: {e}", file=sys.stderr)
        raise SystemExit(1)
