"""Exhaust the odd residue partition at the lower witness for rank 22."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import gcd

from check_center_states import primitive, require
from check_restricted18 import NEW, REFINED, SPLIT
from check_sixteenth_attainment import CENTERS
from check_thirteenth_partition import DELAYED, ORDINARY, endpoint_lifts, lift_transitions, partition

CAP = 24815207  # millionths
ORDINARY22 = {(128, 41): 24812520, (128, 45): 24802220, (1024, 171): 24811772}
# The wide tests at rank 19 supersede only the late side at 5 and 63.
LATE = {5: 24815046, 11: 24815030, 63: 24812608}


def check_partition():
    classes = partition()
    lift_transitions()
    endpoint_lifts()
    ordinary, delayed, high = {}, {}, set()
    centers = set()
    used = Counter()
    for r, (kind, p, q, m) in classes.items():
        if kind == "pending":
            high.add(r)
        elif kind == "ordinary":
            key = (m, p)
            if key in ORDINARY22:
                used[key] += 1
            ordinary[r] = ORDINARY22.get(key, NEW.get(key, ORDINARY[m][p]))
        else:
            require(kind == "delayed")
            centers.add(F(p, q))
            key = (p, q, m.bit_length()-2)
            cap = REFINED.get(key, DELAYED[key])
            if p in SPLIT:
                modulus, late, early = SPLIT[p]
                require(m == modulus and q == 1)
                cap = LATE.get(p, late) if r % (2*m) in (p, 2*m-p) else early
            elif p == 11:
                require(key == (11, 1, 8))
                cap = LATE[11]
            elif p == 129:
                require(key == (129, 1, 8))
                cap = 24804838
            elif p == 3:
                require(key == (3, 1, 9))
                cap = 24812457
            delayed[r] = cap
    require(used == {(128, 41): 64, (128, 45): 64, (1024, 171): 8})
    require(len(ordinary) == 1536 and max(ordinary.values()) == 24813981 < CAP)
    require(len(delayed) == 508 and max(delayed.values()) == CAP)
    require(high == {1, 2047, 2049, 4095})
    excluded = set(CENTERS) | {127, 129, 255, 257, 1023, 1025}
    require(centers-excluded == {F(1, 3), 13, 511, 513})
    require(len(excluded) == 21 and max(excluded) == 1025)
    require(4963*10**6 < 200*CAP and 248149736 < 10*CAP)
    require(24815120 < 24815199 < CAP)
    require(F(248152219, 10*CAP) > F("1.0000005"))
    print("1536 ordinary and 508 delayed residues, 4 high residues")
    require(sum(m//2*96**3 for m, _ in ORDINARY22) == 566231040)
    require((200*72+4963)*72**2*(6*10**10) < 2**63)
    require(6*144**2 == 124416)
    entries = 8*36*8*(96*97//2)*96
    require(entries == 1029832704 < 2**31)
    require((4*81*10**14+9779693-1)//9779693 < 2**32)


@lru_cache(None)
def square(n):
    return ((n+1)//2)**2 - sum(square(n//d) for d in range(3, n+1, 2))


def boxes():
    exact = [511] + [2**c+s for c in range(12, 16) for s in (-1, 1)]
    require(len(exact) == len(set(exact)) == 9)
    require(all(p+1 < 65536 for p in exact))
    require([p for p in exact if p <= 4094] == [511])
    require([p for p in exact if p <= 8190] == [511, 4095, 4097])
    require([p for p in exact if p not in (511, 4095)] ==
            [4097, 8191, 8193, 16383, 16385, 32767, 32769])
    require(2*8190 < 65536 and 248152070 < 248152434 < 248152478 < 248152561)
    require(2*4094 < 65536 and primitive(32767) == 435156651)
    # Direct count against the recurrence over odd common divisors.
    for n, target in ((1025, 213247), (2047, 850105), (4094, 3397225),
                      (4097, 3402793), (8190, 13592333)):
        # There are no new odd parts between 4093 and 4094.
        count = sum(gcd(p, q) == 1 for p in range(1, n+1, 2)
                    for q in range(1, n+1, 2))
        require(count == target == square(n))
        print(n, count, "reduced odd pairs")


if __name__ == "__main__":
    check_partition()
    boxes()
