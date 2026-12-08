"""Measure public coinbase-only monetary deltas in three hash-pinned v4 blocks."""
import hashlib
import json
from pathlib import Path
import sqlite3
import sys

d = Path(sys.argv[1]).resolve(strict=True)
wal = d / "node.db-wal"
if wal.exists() and wal.stat().st_size:
    raise SystemExit("NOT RUN: nonempty WAL")
db = sqlite3.connect((d / "node.db").as_uri()+"?mode=ro&immutable=1",uri=True)
db.execute("PRAGMA query_only=ON")
expected = ["000006edc77e21930e3e3e9893bf2379004051923d74cf5ab68080847d84cfd8",
            "00000a569e1ba358440b40f40f0a31caf48c213b20adfd60edd1bc254a0e7a98",
            "00000272d0a647be35b28760d075fbd16ceb5dee2f93faecd2520b31a31d8dcc"]
previous = "000006318609c26bc8946c84252e6932941992ad53922f0d65cffdaa840e511b"
def digest(data):
    return hashlib.sha256(hashlib.sha256(data).digest()).digest()

for height, pinned in enumerate(expected,3346561):
    fil, pos = db.execute("SELECT file_num,data_pos FROM blocks WHERE height=? AND hash=? AND status>=3",
                          (height,bytes.fromhex(pinned)[::-1])).fetchone()
    with (d/"blocks"/f"blk{fil:05d}.dat").open("rb") as f:
        f.seek(pos-8)
        frame=f.read(8)
        assert frame[:4]==bytes.fromhex("24e92764")
        size=int.from_bytes(frame[4:],"little")
        assert 0 < size < 4096
        block=f.read(size)
    hdr=block[:543]
    assert len(block)==size and hdr[140:143]==b"\xfd\x90\x01"
    assert digest(hdr)[::-1].hex()==pinned and hdr[4:36][::-1].hex()==previous
    assert block[543]==1
    tx=block[544:]
    assert digest(tx)==hdr[36:68]
    off=0
    def take(n):
        global off
        assert n>=0 and off+n<=len(tx)
        value=tx[off:off+n]
        off+=n
        return value
    def small_count():
        v=take(1)[0]
        assert v<253
        return v
    def uint(n):
        return int.from_bytes(take(n),"little")
    assert uint(4)==0x80000004 and uint(4)==0x892f2085
    assert small_count()==1 and take(32)==bytes(32) and uint(4)==0xffffffff
    coinbase_script=take(small_count())
    assert coinbase_script[0]==3 and int.from_bytes(coinbase_script[1:4],"little")==height
    uint(4)
    outputs=small_count()
    amount=0
    for _ in range(outputs):
        value=uint(8);script=take(small_count())
        standard=((len(script)==25 and script[:3]==b"\x76\xa9\x14" and script[-2:]==b"\x88\xac")
                  or (len(script)==23 and script[:2]==b"\xa9\x14" and script[-1:]==b"\x87"))
        assert standard and 0 < value <= 39062500
        amount+=value
    uint(4);uint(4)
    assert uint(8)==0 and small_count()==0 and small_count()==0 and small_count()==0 and off==len(tx)
    print(json.dumps(dict(height=height,block_hash=pinned,coinbase_txid=digest(tx)[::-1].hex(),wire_tx_bytes=len(tx),
                          transparent_output_count=outputs,transparent_zat=amount,sprout_delta_zat=0,sapling_delta_zat=0)))
    previous=pinned
db.close()
