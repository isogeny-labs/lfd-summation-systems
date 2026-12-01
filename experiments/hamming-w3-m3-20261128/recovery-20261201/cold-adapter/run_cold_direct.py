#!/usr/bin/env python3
"""Proposed direct-arm orchestration. NOT an admission/lease implementation.

Run only after external ownership, tracking and admission gates have passed.
No solver or archive rows are used inside the measured pipeline.
"""
import argparse
import hashlib
import json
import platform
from pathlib import Path
import resource
import subprocess
import sys
import time

HERE=Path(__file__).resolve().parent
SOURCE_PINS={
    'native_full_output.cpp':'d50946bd797b17f1de9c1976c6ed54f10b3cadfb21df6587272be73071230af3',
    'native_direct.cpp':'e0415ed617b7827df47bbbc83e4d6691a120c8fee749cda7df8e15380e638ab3',
    'native_input.txt':'d271876bb4019a9005de2d49f941dd9d25eb2ba1a1443539078afabd37858a64',
    'results.json':'6c65473e39e1ddcb7dc0165f0b9b070ff88ae5e53eae56058ba44ef851fd6ccc',
}


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def children_cpu():
    r=resource.getrusage(resource.RUSAGE_CHILDREN)
    return r.ru_utime+r.ru_stime


def run_stage(name,argv,directory,deadline):
    start=time.perf_counter(); cpu=children_cpu()
    status='not_started'; code=None
    with (directory/(name+'.stdout')).open('xb') as out, (directory/(name+'.stderr')).open('xb') as err:
        remaining=deadline-time.perf_counter()
        if remaining>0:
            try:
                result=subprocess.run(argv,stdout=out,stderr=err,timeout=remaining)
                code=result.returncode; status='completed' if code==0 else 'failed'
            except subprocess.TimeoutExpired:
                status='censored'
            except OSError as e:
                err.write(str(e).encode()); status='launch_failed'
        else:
            status='censored_before_launch'
    return {'stage':name,'argv':argv,'status':status,'exit_code':code,
            'wall_seconds':time.perf_counter()-start,'child_cpu_seconds':children_cpu()-cpu}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('experiment',type=Path); p.add_argument('binary',type=Path)
    p.add_argument('n',type=int,choices=[17,19]); p.add_argument('target',type=int,choices=range(12))
    p.add_argument('run_dir',type=Path)
    p.add_argument('--admission-record',required=True,help='external receipt identifier; not validated by this adapter')
    p.add_argument('--wall-limit',type=float,required=True,help='externally authorized direct-pipeline cap, seconds')
    a=p.parse_args()
    if not 0<a.wall_limit<float('inf'): p.error('wall limit must be finite and positive')
    exp=a.experiment.resolve(); binary=a.binary.resolve(); d=a.run_dir.resolve()
    pins={name:digest(exp/name) for name in SOURCE_PINS}
    if pins!=SOURCE_PINS: raise ValueError('source pin mismatch')
    # Validate binary provenance, compiler, host identity, full pinned checkout
    # and actual admission externally. SHA alone does not prove any of these.
    binary_sha=digest(binary)
    d.mkdir(parents=False,exist_ok=False)
    receipt={'n':a.n,'target_index':a.target,'admission_record_unvalidated':a.admission_record,
             'platform':platform.platform(),'python':sys.version,'source_sha256':pins,
             'binary_sha256':binary_sha,'authorized_wall_limit_seconds':a.wall_limit,'stages':[]}
    selected=d/'target.txt'; rows=d/'rows.txt'
    py=sys.executable
    stages=[('prepare',[py,str(HERE/'cold_target.py'),str(exp/'native_input.txt'),str(a.n),str(a.target),'prepare',str(selected)]),
            ('collect',[str(binary),str(selected),str(a.n),str(rows)]),
            ('rank',[py,str(HERE/'rank_one.py'),str(exp),str(a.n),str(a.target),str(rows)])]
    start=time.perf_counter(); cpu=time.process_time(); cc=children_cpu()
    for name,argv in stages:
        s=run_stage(name,argv,d,start+a.wall_limit); receipt['stages'].append(s)
        if s['status']!='completed': break
    receipt.update({'pipeline_wall_seconds':time.perf_counter()-start,
                    'pipeline_cpu_seconds':time.process_time()-cpu+children_cpu()-cc,
                    'pipeline_status':receipt['stages'][-1]['status']})
    # Parity audit is an external acceptance check and its cost is reported
    # separately. Collection and fresh group-law/rank verification were timed.
    if receipt['pipeline_status']=='completed' and len(receipt['stages'])==3:
        audit=run_stage('parity',[py,str(HERE/'cold_target.py'),str(exp/'native_input.txt'),str(a.n),str(a.target),'check',str(exp/f'full_rows_n{a.n}.txt'),str(rows)],d,start+a.wall_limit)
        receipt['parity_audit']=audit
        receipt['acceptance_status']='parity_passed_rank_receipt_review_pending' if audit['status']=='completed' else 'parity_not_passed'
    else:
        receipt['acceptance_status']='incomplete'
    with (d/'receipt.json').open('x') as f: json.dump(receipt,f,indent=2); f.write('\n')
    return 0 if receipt['acceptance_status']=='parity_passed_rank_receipt_review_pending' else 1

if __name__=='__main__': sys.exit(main())
