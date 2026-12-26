import hashlib, json, subprocess, sys, zipfile
import msgpack
H=lambda b:hashlib.sha256(b).hexdigest()
CAP=8000000
PINS={'linux-64-index':'08eca6c38b171d775995eceb1c38d5a2412fc4df0c5a8ff37c8ecab8a55479f7','noarch-index':'63579597886153fd2b2a86749c0f5c3ed7524f6aebdbbbec6f2c056261843560','linux-64-libboost':'9eb0541e3b3f5b7d5c74fd0f7ac8a5956eccd30ddd0ecc3d1a13933388d6fbdb','linux-64-icu':'b04bc232d4975a74d42376694dcca1c46a56e6069a61d9c290549ebd5ec9fba9','linux-64-scip':'3fdd1446c64419c48c465b63129c9bb91128835f6ac05fb58fdf7545fe54ba1e'}
assert H(open(sys.argv[1],'rb').read())=='db5ba20cfd99e8cb975920656ffdb32828b9ed2b0d3172ed0ec5d25c3d3a0581'
with zipfile.ZipFile(sys.argv[1]) as z:
    assert len(z.namelist())==len(set(z.namelist()))==77 and z.testzip() is None
    data={}
    for key,pin in PINS.items():
        b=z.read(key+'.msgpack.zst'); assert H(b)==pin
        data[key]=msgpack.unpackb(subprocess.check_output(['zstd','-dc','--memory=64MB'],input=b),raw=False)
    for name in ('libboost','icu','scip'):
        assert data['linux-64-index']['shards'][name].hex()==PINS['linux-64-'+name]
        assert name not in data['noarch-index']['shards']
    def records(name):
        d=data['linux-64-'+name]; a=d['packages']; b=d['packages.conda']; assert not set(a)&set(b)
        out={k:v for k,v in (a|b).items() if k not in d.get('removed',[])}
        assert all(v['name']==name and v['subdir']=='linux-64' for v in out.values())
        return out
    root=records('scip')['scip-10.0.3-h311443d_0.conda']
    assert root['sha256'].hex()=='4d93e0677e8c13304d8d624223b1644dd42b3e985f140e29962da6eea39f8961'
    assert 'libboost >=1.90.0,<1.91.0a0' in root['depends']
    boost,icu=records('libboost'),records('icu')
    def requires(v,n): return any(s.split()[0]==n for s in v['depends'])
    def obstruction(b,i): return bool(b) and bool(i) and all(requires(v,'icu') for v in b.values()) and all(type(v['size']) is int and v['size']>CAP for v in i.values())
    assert obstruction(boost,icu)
    assert not obstruction(boost|{'synthetic':{'depends':[]}},icu)
    assert not obstruction(boost,icu|{'synthetic':{'size':CAP}})
    assert not obstruction({},icu) and not obstruction(boost,{})
    print(json.dumps({'boost_all_active':len(boost),'boost_1_90_0':sum(v['version']=='1.90.0' for v in boost.values()),'icu_all_active':len(icu),'icu_minimum':min((v['size'],k) for k,v in icu.items()),'icu_under_or_equal_cap':sum(v['size']<=CAP for v in icu.values()),'negative_controls':4,'shards_and_indexes':len(PINS),'zip_crc':77},sort_keys=True))
