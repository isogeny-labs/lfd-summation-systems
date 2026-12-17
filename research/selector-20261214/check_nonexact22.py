"""Audit the nonexact partition and the bounds used to isolate rank 23."""
from fractions import Fraction as F

from check_center_states import require
from check_classes22 import CAP, check_partition
from check_high_states import check


def high():
    # depth, W, rays, packed states, comparisons
    lifts = [(3, 13, 26, 40960, 57507840),
             (4, 5, 22, 81920, 82903040),
             (4, 21, 64, 81920, 681574400)]
    for w in range(1, 32, 2):
        W = w if w % 4 == 1 else -w
        hits = [(d, r) for d, r, *_ in lifts if W % (2 << d) == r]
        require(len(hits) + int(w % 8 in (1, 7)) == 1)
        require((W % 8 == 1) == (not hits))
    for d, W, rays, states, count in lifts:
        require(16*10*16*(2 << d) == states)
        require(4*states*(rays*(rays+1)//2) == count)
        check(d, W)
    require(32*10*32*12 == 122880)
    require(122880*80*81//2 == 398131200)
    require(8*398131200 == 3185049600)
    require(10**7*248152*104//(10000*2583) == 9991408)
    # Validate absolute bounds for the two blends, substitution and comparison.
    B, q = 40000000, 2**25
    require(3*q*(3*B+2) < 2**63)
    diff = 2583*9991408*B + 104*10**7*16*(9*B+8)
    require(diff < 2**63 and 2*diff**2 < 2**127)


def witnesses():
    check_partition()
    limit = F(CAP, 10**6)
    require(F('24.815198478') < F('24.8152') < limit)
    require(F('24.8152219') / limit > F('1.0000006'))
    require(F('24.8152561') / limit > F('1.0000019'))
    require(F('24.8152434') < F('24.8152561'))
    require(F('24.8152219') / F('24.8152') > F('1.00000001'))
    print("nonexact partition, comparison budgets and both accumulation gaps passed")


if __name__ == '__main__':
    high()
    witnesses()
