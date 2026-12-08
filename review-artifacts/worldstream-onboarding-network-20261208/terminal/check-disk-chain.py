"""Audit public headers in a stopped node's bounded checkpoint-to-tip fixture."""
import hashlib
import json
from pathlib import Path
import sqlite3
import struct
import sys
import time

base_height, tip_height = 3309900, 3346563
base_hash = "00000bba7bfe991c575002333e8839f67e86bd1ee96d033e5741bb62bda887df"
tip_hash = "00000272d0a647be35b28760d075fbd16ceb5dee2f93faecd2520b31a31d8dcc"
magic = bytes.fromhex("24e92764")
d = Path(sys.argv[1]).resolve(strict=True)
wal = d / "node.db-wal"
if wal.exists() and wal.stat().st_size:
    raise SystemExit("NOT RUN: nonempty WAL")
files = sorted((d/"blocks").glob("blk[0-9][0-9][0-9][0-9][0-9].dat"))
if not files or sum(f.stat().st_size for f in files) > 160*1024**2:
    raise SystemExit("outside this fixture's 160 MiB read budget")
t0 = time.monotonic()
by_hash = {}
frames = duplicates = header_bytes = 0

def block_id(wire):
    return hashlib.sha256(hashlib.sha256(wire).digest()).digest()

def count_prefix(length):
    return bytes([length]) if length < 253 else b"\xfd" + struct.pack("<H", length)

for path in files:
    size = path.stat().st_size
    with path.open("rb") as f:
        while f.tell() < size:
            framing = f.read(8)
            if len(framing)!=8 or framing[:4] != magic:
                raise ValueError(f"unreadable block framing at offset {f.tell()-len(framing)}")
            payload_size = int.from_bytes(framing[4:], "little")
            payload = f.tell()
            if payload_size < 142 or payload+payload_size > size:
                raise ValueError("invalid bounded block frame length")
            fixed = f.read(140)
            first = f.read(1)[0]
            if first == 253:
                length = int.from_bytes(f.read(2),"little")
                if length<253:
                    raise ValueError("noncanonical solution length")
            elif first < 253:
                length = first
            else:
                raise ValueError("unexpected solution width for this fixture")
            if not 0 < length <= 1344 or f.tell()+length>payload+payload_size:
                raise ValueError("out-of-scope solution size")
            wire = fixed + count_prefix(length) + f.read(length)
            key = block_id(wire)
            if key in by_hash:
                if by_hash[key]!=wire:
                    raise ValueError("conflicting headers under a single hash")
                duplicates+=1
            by_hash[key]=wire
            frames+=1
            header_bytes+=len(wire)
            f.seek(payload+payload_size)

db=sqlite3.connect((d/"node.db").as_uri()+"?mode=ro&immutable=1",uri=True)
db.execute("PRAGMA query_only=ON")
sql=("SELECT version,prev_hash,merkle_root,sapling_root,time,bits,nonce,solution "
     "FROM blocks WHERE height=? AND hash=? AND status>=3 LIMIT 1")
stats=dict(linked_headers=0,canonical_wire_bytes=0,projected_rows_missing=0,
           projected_rows_found=0,projected_hash_match=0,root_only_difference=0,
           projected_root_zero=0,wire_root_nonzero=0,other_or_incomplete_projection=0)
tip=bytes.fromhex(tip_hash)[::-1]
h=tip_height
while h>base_height and tip in by_hash:
    wire=by_hash[tip]
    stats["linked_headers"]+=1
    stats["canonical_wire_bytes"]+=len(wire)
    stats["wire_root_nonzero"]+=any(wire[68:100])
    row=db.execute(sql,(h,tip)).fetchone()
    if row is None:
        stats["projected_rows_missing"]+=1
    else:
        stats["projected_rows_found"]+=1
        v,p,m,r,ts,bits,n,s=row
        stats["projected_root_zero"]+=r==bytes(32)
        if all(isinstance(z,bytes) and len(z)==32 for z in (p,m,r,n)) and isinstance(s,bytes) and len(s)<=1344:
            projected=struct.pack("<i",v)+p+m+r+struct.pack("<II",ts,bits)+n+count_prefix(len(s))+s
            if projected==wire:
                stats["projected_hash_match"]+=1
            elif projected[:68]==wire[:68] and projected[100:]==wire[100:] and r!=wire[68:100]:
                stats["root_only_difference"]+=1
            else:
                stats["other_or_incomplete_projection"]+=1
        else:
            stats["other_or_incomplete_projection"]+=1
    h-=1
    tip=wire[4:36]
db.close()
complete=(h==base_height and tip[::-1].hex()==base_hash)
print(json.dumps(dict(**stats,frames=frames,duplicate_frames=duplicates,total_header_bytes=header_bytes,
                      public_block_file_bytes=sum(f.stat().st_size for f in files),
                      start_height=tip_height,start_hash=tip_hash,stop_height=h,stop_hash=tip[::-1].hex(),
                      expected_base=base_hash,full_parent_chain=complete,
                      elapsed_seconds=round(time.monotonic()-t0,3)),sort_keys=True))
if not complete:
    raise SystemExit(1)
