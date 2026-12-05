"""Append the five named NIST cases to the two existing test tables. Run once on the pinned base."""
import hashlib
import json
from pathlib import Path
import sys
ref = Path(sys.argv[1])
root = Path('platform/modules/slhdsa/tests')
pins = {'keyGen': 'd7c53a1b6450087047b57aae83a5a51a0ac89ecdb23ebe071e83fbb69ae9d920',
        'sigGen': '62b42e7c27fda5de8a94aba2943ae413b59b6ea08141f3bc035b1eceae235dba',
        'sigVer': 'a013fc2104f4ed4799d96d51141f65b965969b2cf10646626a021b6d456ce792'}
source = {}
for op, digest in pins.items():
    data = (ref / (op+'.json')).read_bytes()
    assert hashlib.sha256(data).hexdigest() == digest
    source[op] = json.loads(data)['testGroups']
def row(op, tg, tc):
    group = next(g for g in source[op] if g['tgId']==tg)
    assert group['parameterSet']=='SLH-DSA-SHAKE-256s'
    t = next(v for v in group['tests'] if v['tcId']==tc)
    if op=='keyGen':
        tokens = ['keygen','256s',str(tc)] + [t[k] for k in ('skSeed','skPrf','pkSeed','sk','pk')]
    else:
        assert group['signatureInterface']=='external' and group['preHash']=='pure'
        if op=='sigGen':
            det=group['deterministic']
            tokens=['sign','256s',str(tc),'pure','det' if det else 'hedged',t['sk'], '-' if det else t['additionalRandomness']]
        else:
            tokens=['verify','256s',str(tc),'pure',str(int(t['testPassed'])),t['pk']]
        tokens.extend(t[k] for k in ('context','message','signature'))
    line=' '.join((s or '-').lower() for s in tokens)+'\n'
    return ''.join('    '+json.dumps(line[i:i+3900])+',\n' for i in range(0,len(line),3900))
for name,cases in [('slhdsa_vectors.h',[('keyGen',10,91),('sigGen',29,258),('sigGen',65,568)]),
                   ('slhdsa_verify_vectors.h',[('sigVer',29,393),('sigVer',29,399)])]:
    p=root/name
    data=p.read_text()
    assert data.endswith('};\n') and '"keygen 256s' not in data and '"verify 256s' not in data
    data=data.replace('SLH-DSA-SHAKE-128s and SLH-DSA-SHAKE-192s known-answer vectors','SLH-DSA-SHAKE small-parameter-set known-answer vectors')
    p.write_text(data[:-3]+'    "# SHAKE-256s ACVP group/case: '+', '.join(f'{op} {tg}/{tc}' for op,tg,tc in cases)+'.\\n",\n'+''.join(row(*c) for c in cases)+'};\n')
