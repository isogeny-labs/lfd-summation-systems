#!/usr/bin/env python3
"""Post-run metadata/byte validation for the previous direct adapter.
Never run this in a measured solver process. Not an admission verifier.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
from cold_target import check_rows, INPUT_SHA, ROW_SHA, BASE

RANK_SHA='73e50a7ba962cd0e3499210d0b7d596c1267f4a2bb7635f3816682b201d1693a'
MANIFEST_SHA='1f17ff5362ac8ad75a2553f106c436f3cf45ca1b017cecb78f77d943492b4589'
FROZEN_SHA='6c65473e39e1ddcb7dc0165f0b9b070ff88ae5e53eae56058ba44ef851fd6ccc'
SOURCE_PINS={
    'native_full_output.cpp':'d50946bd797b17f1de9c1976c6ed54f10b3cadfb21df6587272be73071230af3',
    'native_direct.cpp':'e0415ed617b7827df47bbbc83e4d6691a120c8fee749cda7df8e15380e638ab3',
    'native_input.txt':INPUT_SHA,'results.json':FROZEN_SHA}

def sha(raw): return hashlib.sha256(raw).hexdigest()
def require(condition, label):
    if not condition: raise ValueError(label)
def read_json(raw):
    def pairs(items):
        d={}
        for k,v in items:
            require(k not in d,'duplicate JSON key')
            d[k]=v
        return d
    def invalid(value): raise ValueError('nonfinite JSON number: '+value)
    return json.loads(raw,object_pairs_hook=pairs,parse_constant=invalid)
def number(v): return type(v) in (int,float) and math.isfinite(v) and v>=0

def exact_fields(actual, expected, label):
    for k,v in expected.items():
        require(k in actual and type(actual[k]) is type(v) and actual[k]==v,label+': '+k)

def rank_expectation(rank,n,t):
    exact_fields(rank,{'schema':'hamming-w3-rank.v1','frozen_json_sha256':FROZEN_SHA},'rank oracle')
    cell=next(c for c in rank['cells'] if c['n']==n)
    require(cell['source_rows_sha256']==ROW_SHA[n],'rank oracle row digest')
    targets={name:next(x for x in cell[name]['targets'] if x['target_index']==t) for name in ('signed','frobenius')}
    require(targets['signed']['rows']==targets['frobenius']['rows'],'rank oracle row count')
    return {'r':cell['r'],'cofactor':cell['cofactor'],'tau':cell['tau'],'rows':targets['signed']['rows'],
        'fresh_rank':{name:{'columns':cell[name]['columns'],'rank':targets[name]['rank']} for name in targets}}

def check_metadata(receipt,prep,collect,rank,parity,mapping,expected,rows_raw,target_raw):
    """All inputs supplied by post-run caller; synthetic tests use fixtures."""
    n,t=mapping['n'],mapping['target_index']
    exact_fields(receipt,{'n':n,'target_index':t,'pipeline_status':'completed','acceptance_status':'parity_passed_rank_receipt_review_pending'},'pipeline')
    require([s['stage'] for s in receipt['stages']]==['prepare','collect','rank'],'stage coverage/order')
    for s in receipt['stages']+[receipt['parity_audit']]:
        exact_fields(s,{'status':'completed','exit_code':0},'stage status')
        require(all(number(s[k]) for k in ('wall_seconds','child_cpu_seconds')),'stage timing')
    require(receipt['parity_audit']['stage']=='parity','parity stage name')
    require(all(number(receipt[k]) for k in ('pipeline_wall_seconds','pipeline_cpu_seconds','authorized_wall_limit_seconds')),'pipeline timing')
    require(receipt['authorized_wall_limit_seconds']>0 and receipt['pipeline_wall_seconds']>0,'nonpositive cap or wall')
    require(receipt['pipeline_wall_seconds']+receipt['parity_audit']['wall_seconds']<=receipt['authorized_wall_limit_seconds'],'over-cap pipeline or audit')
    require(receipt['source_sha256']==SOURCE_PINS,'receipt source pins')
    # Allow tiny float summation error, but no missing stage durations.
    require(sum(s['wall_seconds'] for s in receipt['stages'])<=receipt['pipeline_wall_seconds']+1e-8,'stage wall exceeds pipeline')
    require(sha(target_raw)==mapping['child_sha256'],'selected input bytes')
    exact_fields(prep,mapping,'prepare mapping')
    exact_fields(rank,mapping,'rank mapping')
    exact_fields(parity,mapping,'parity mapping')
    exact_fields(collect,{'n':n,'base_points':BASE[n],'targets_checked':1,'rows_emitted':mapping['expected_rows'], 'unordered_pair_attempts':BASE[n]*(BASE[n]+1)//2},'native result')
    for k in ('target_wall','target_cpu'):
        require(type(collect[k]) is list and len(collect[k])==1 and number(collect[k][0]),'native per-target timings')
    exact_fields(rank,expected,'rank oracle mismatch')
    raw_sha=sha(rows_raw)
    exact_fields(rank,{'rows_sha256':raw_sha},'rank row digest')
    exact_fields(parity,{'native_sha256':raw_sha,'archive_sha256':ROW_SHA[n],'rows':mapping['expected_rows'],'exact_parity':True},'parity receipt')
    return {'n':n,'target_index':t,'status':'metadata_verified','rows_sha256':raw_sha,'fresh_rank':rank['fresh_rank'],'wall_seconds':receipt['pipeline_wall_seconds']}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('experiment',type=Path);p.add_argument('run_dir',type=Path)
    a=p.parse_args();d=a.run_dir;e=a.experiment
    receipt=read_json((d/'receipt.json').read_bytes());n,t=receipt['n'],receipt['target_index']
    manifest_raw=Path(__file__).with_name('target-manifest.json').read_bytes()
    require(sha(manifest_raw)==MANIFEST_SHA,'manifest hash')
    mapping=next(m for m in read_json(manifest_raw) if (m['n'],m['target_index'])==(n,t))
    require({k:sha((e/k).read_bytes()) for k in SOURCE_PINS}==SOURCE_PINS,'current source pins')
    rank_raw=(e/'rank_results.json').read_bytes();require(sha(rank_raw)==RANK_SHA,'rank oracle hash')
    rows=(d/'rows.txt').read_bytes()
    # Recompute exact archive parity from actual bytes, not the claimed flag.
    recomputed=check_rows((e/'native_input.txt').read_bytes(),(e/f'full_rows_n{n}.txt').read_bytes(),rows,n,t)
    prep,collect,rank,parity=[read_json((d/(s+'.stdout')).read_bytes()) for s in ('prepare','collect','rank','parity')]
    require(parity==recomputed,'reported parity differs from independent replay')
    out=check_metadata(receipt,prep,collect,rank,parity,mapping,rank_expectation(read_json(rank_raw),n,t),rows,(d/'target.txt').read_bytes())
    out['status']='byte_and_metadata_verified_external_admission_review_pending'
    print(json.dumps(out,sort_keys=True,allow_nan=False))

if __name__=='__main__': main()
