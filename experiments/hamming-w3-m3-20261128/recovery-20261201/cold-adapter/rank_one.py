#!/usr/bin/env python3
"""Proposed one-target adapter; reuses the existing rank_screen scientific code.

No historical rank rows or cached labels are read. Run inside an admitted
fresh-process pipeline, with the pinned repository passed explicitly.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from cold_target import parse_rows, select


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('experiment',type=Path)
    p.add_argument('n',type=int,choices=[17,19])
    p.add_argument('target',type=int,choices=range(12))
    p.add_argument('rows',type=Path)
    a=p.parse_args()
    here=a.experiment.resolve()
    sys.path.insert(0,str(here))
    from rank_screen import (BinaryCurve, base_points, field_and_basis,
                             frobenius, projected_labels, relation_row, matrix_rank)
    from sympy import sqrt_mod
    frozen=(here/'results.json').read_bytes()
    if hashlib.sha256(frozen).hexdigest()!='6c65473e39e1ddcb7dc0165f0b9b070ff88ae5e53eae56058ba44ef851fd6ccc':
        raise ValueError('manifest SHA mismatch')
    _, receipt=select((here/'native_input.txt').read_bytes(),a.n,a.target)
    cell=next(c for c in json.loads(frozen)['cells'] if c['n']==a.n)
    target=tuple(cell['targets'][a.target]['target'])
    if list(target)!=receipt['target']:
        raise ValueError('target manifest mismatch')
    r=cell['subgroup_order']; cofactor=cell['subgroup_cofactor']
    field,modulus,alpha,conjugates=field_and_basis(a.n)
    if (modulus,alpha)!=(cell['modulus'],cell['normal_alpha']):
        raise ValueError('basis identity mismatch')
    curve=BinaryCurve(field,0,1)
    points,_=base_points(a.n,curve,conjugates)
    if len(points)!=cell['signed_base_points']:
        raise ValueError('signed base length mismatch')
    q=tuple(cell['subgroup_generator'])
    if curve.mul(r,q) is not None:
        raise ValueError('subgroup order check failed')
    roots=sqrt_mod(-7,r,all_roots=True)
    possible=[((int(root)-1)*pow(2,-1,r))%r for root in roots]
    tau=next(v for v in possible if curve.mul(v,q)==frobenius(field,q))
    if (tau*tau+tau+2)%r or pow(tau,a.n,r)!=1:
        raise ValueError('Frobenius scalar check failed')
    raw=a.rows.read_bytes()
    indices=[row[1:] for row in parse_rows(raw,a.n,False)]
    if len(indices)!=receipt['expected_rows']:
        raise ValueError('row count mismatch')
    # Use the pinned group operations for fresh signed point checks.
    for i,j,k in indices:
        if curve.add(curve.add(points[i],points[j]),points[k])!=target:
            raise ValueError('point-law verification failed')
    results={}
    for name,fold in [('signed',False),('frobenius',True)]:
        cols,labels=projected_labels(curve,points,cofactor,r,tau,fold)
        rows=[relation_row(idx,labels,r) for idx in indices]
        results[name]={'columns':len(cols),'rank':matrix_rank(rows,len(cols),r)}
    print(json.dumps({**receipt,'rows_sha256':hashlib.sha256(raw).hexdigest(),
                      'rows':len(indices),'r':r,'cofactor':cofactor,'tau':tau,
                      'fresh_rank':results},sort_keys=True))

if __name__=='__main__':
    main()
