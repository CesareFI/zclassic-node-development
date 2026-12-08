"""Reproduce the two byte identities in the public block-1 reference. Test evidence only."""
from hashlib import sha256, sha3_256
import struct
import json

wire = bytes.fromhex(
    "010000000100000000000000000000000000000000000000000000000000000000"
    "00000000ffffffff03510101ffffffff01807c814a00000000232102e26fa6c7"
    "08e0f65d4d56a2a49f4e71e0924a83f0a4c50430ecb996733923cf61ac00000000"
)
block = "0004b371c02c41c61c189ce04ac147220daf796e9a60ce90cfee31e5a71dda2d"
merkle = "13e63618e0f7dd61ecbb3ee0607489ead19a10317c2311e50a72585643256f56"
txid_le = sha256(sha256(wire).digest()).digest()
assert txid_le[::-1].hex() == merkle
assert wire[:5] == bytes.fromhex("0100000001")
assert wire[5:37] == bytes(32)
assert wire[37:50] == bytes.fromhex("ffffffff03510101ffffffff01")
amount = struct.unpack_from("<Q", wire, 50)[0]
script_len = wire[58]
script = wire[59:59+script_len]
assert amount == 1_250_000_000 and len(script) == script_len == 35
assert wire[59+script_len:] == bytes(4)
record = txid_le + struct.pack("<IQI", 0, amount, script_len) + script + struct.pack("<IB",1,1)
digest = sha3_256(record).hexdigest()
assert digest == "c4117c56478966cadc146d3fca7c68bb49b98da36f9caf2e05df4ce8d7d80bb9"
print(json.dumps(dict(height=1,bestblock=block,txid=merkle,wire_bytes=len(wire),
                      outputs=1,transparent_zat=amount,utxo_record_sha3_256=digest)))
