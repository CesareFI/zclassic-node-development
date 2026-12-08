"""Recompute the four public block identifiers and their measured projection mismatch."""
import hashlib
import json
from pathlib import Path

def displayed_hash(wire):
    return hashlib.sha256(hashlib.sha256(wire).digest()).digest()[::-1].hex()

for case in json.loads(Path("header-examples.json").read_text()):
    wire = bytes.fromhex(case["header_hex"])
    assert len(wire) == case["header_bytes"] == 543
    assert hashlib.sha256(wire).hexdigest() == case["wire_sha256"]
    assert displayed_hash(wire) == case["block_hash"]
    assert wire[68:100][::-1].hex() == case["committed_root"]
    root = bytes.fromhex(case["projected_root"])[::-1]
    projected = wire[:68] + root + wire[100:]
    assert root == bytes(32) and displayed_hash(projected) == case["projected_hash"]
    assert displayed_hash(projected) != case["block_hash"]
    print(case["height"], "wire hash matched; projected hash differed")
