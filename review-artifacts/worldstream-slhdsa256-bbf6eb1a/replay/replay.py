"""Call a separately compiled C driver for every selected NIST test case."""
import datetime,hashlib,json,statistics,struct,subprocess,sys
from pathlib import Path
src, binary, dest=map(Path,sys.argv[1:])
pins={'keyGen':'d7c53a1b6450087047b57aae83a5a51a0ac89ecdb23ebe071e83fbb69ae9d920','sigGen':'62b42e7c27fda5de8a94aba2943ae413b59b6ea08141f3bc035b1eceae235dba','sigVer':'a013fc2104f4ed4799d96d51141f65b965969b2cf10646626a021b6d456ce792'}
results=[]
for op,pin in pins.items():
    data=(src/(op+'.json')).read_bytes()
    assert hashlib.sha256(data).hexdigest()==pin
    for g in json.loads(data)['testGroups']:
        if g['parameterSet']!='SLH-DSA-SHAKE-256s' or g.get('signatureInterface','external')!='external' or g.get('preHash','pure')!='pure':continue
        for t in g['tests']:
            kind=op if op!='sigGen' else ('det' if g['deterministic'] else 'hedged')
            rand=''.join(t[k] for k in ('skSeed','skPrf','pkSeed')) if kind=='keyGen' else (t['additionalRandomness'] if kind=='hedged' else '')
            fields=[bytes.fromhex(s) for s in [rand,t['pk'],t['sk'] if kind!='sigVer' else '',t.get('message',''),t.get('context',''),t.get('signature','')]]
            wire=b''.join(struct.pack('>H',len(b))+b for b in fields)
            out=subprocess.run([binary,kind],input=wire,capture_output=True,timeout=45,check=True)
            st,match,ns,rss=map(int,out.stdout.split())
            want=0 if t.get('testPassed',True) else (2 if len(fields[-1])!=29792 else 5)
            results.append(dict(kind=kind,group=g['tgId'],case=t['tcId'],expected_status=want,status=st,expected_bytes_match=bool(match) if kind!='sigVer' else None,passed=st==want and match==1,duration_ns=ns,process_peak_rss_kib=rss,signature_bytes=len(fields[-1])))
summary={}
for kind in ['keyGen','det','hedged','sigVer']:
    rows=[r for r in results if r['kind']==kind]
    summary[kind]=dict(executed=len(rows),passed=sum(r['passed'] for r in rows),median_ms=statistics.median(r['duration_ns']/1e6 for r in rows),max_process_rss_kib=max(r['process_peak_rss_kib'] for r in rows))
assert len(results)==38
report={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'nist_commit':'975de31eb83d87039ec88934fdc47d8c312b892d','source_json_sha256':pins,'driver_sha256':hashlib.sha256(binary.read_bytes()).hexdigest(),'summary':summary,'results':results}
dest.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(summary))
sys.exit(int(any(not r['passed'] for r in results)))
