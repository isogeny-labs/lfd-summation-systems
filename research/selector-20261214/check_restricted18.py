"""Partition and count the restricted octave from the rank 18 comparison."""
from functools import lru_cache
from fractions import Fraction

from check_center_states import primitive, require, transitions
from check_sixteenth import census
from check_thirteenth_partition import DELAYED, ORDINARY, partition


NEW = {(128, 49): 24808836, (128, 59): 24808253, (128, 61): 24807211,
       (256, 47): 24807535, (256, 81): 24809209}
REFINED = {(1, 3, 9): 24815207, (9, 1, 6): 24805036,
           (11, 1, 8): 24816366, (43, 1, 7): 24804558}
SPLIT = {5: (128, 24816369, 24785916), 17: (256, 24805303, 24780191),
         63: (256, 24816512, 24804068)}


def classes():
    bounds = []
    for r, (kind, p, q, m) in partition().items():
        if kind == "ordinary":
            require(q == 1)
            bounds.append(NEW.get((m, p), ORDINARY[m][p]))
        elif kind == "delayed":
            key = p, q, m.bit_length()-2
            if p in SPLIT:
                modulus, late, first = SPLIT[p]
                require((m, q) == (modulus, 1))
                k = min(r % (2*m), -r % (2*m))
                bounds.append({p: late, m-p: first}[k])
            else:
                bounds.append(REFINED.get(key, DELAYED[key]))
        else:
            require(kind == "pending" and r % 2048 in (1, 2047))
    require((len(bounds), max(bounds)) == (2044, 24816512))
    require(sum(m//2*64**3 for m, _ in NEW) == 117440512)
    require(512*48**3 == 56623104)
    require(2*(128+63+1)*64**3 == 100663296)
    require((125*72+3102)*(6*12)**2*6*10**10 < 2**62)
    require((84+216)*64**3 + 128*48**3 + (304+280+1072)*96**3 == 1557921792)
    print(len(bounds), "residues covered apart from the exact centers")


def centers():
    checks = branches = 0
    for c in range(9, 20):
        for sign in (-1, 1):
            p = (1 << c)+sign
            m = 128 if c < 14 else 96
            if c == 10:
                m = 240 if sign < 0 else 288
            checks += (p+1)*m*(m+1)//4
            branches += transitions(p)
    require((checks, branches) == (4964688048, 8384600))
    require(Fraction(248169, 10000)*Fraction(100000001, 100000000)
            < Fraction(1762, 71))
    unit = 40000000
    require(3*2**25*(3*unit+2) < 2**63)
    require(248169*unit + 10000*16*(9*unit+8) < 2**46)
    print(checks, "center comparisons,", branches, "unfolded branches")


@lru_cache(None)
def box(n):
    # Group ordered odd pairs by their exact odd gcd.
    return ((n+1)//2)**2 - sum(box(n//g) for g in range(3, n+1, 2))


def boxes():
    # Every excluded center has denominator 1 and numerator >= 4194303.
    require(box(8191) == sum(map(sum, census().values())) == 13600523)
    require(2*32767 < 2**16 and box(32767) == 217585349)
    require(primitive(32767) == 435156651)
    require(box(131069) == 3481270309 and primitive(65535) == 1740638809)
    require(box(262141) == 13925314607 and primitive(131071) == 6962678997)
    require(box(524285) == 55701461811 and primitive(262143) == 27850812569)
    require(box(1048573) == 222806983723 and primitive(524287) == 111403611235)
    require(box(2097149) == 891229037535 and primitive(1048575) == 445614686193)
    require(box(4194301) == 3564919519941 and primitive(2097151) == 1782460188033)
    for c, extra, size in ((12452, 1, 24861), (29181, 2, 58320), (49130, 3, 98219)):
        require(2*(c-22)+extra == size)
    print(box(4194301), "in the box,", primitive(2097151), "below sum 4194304")


if __name__ == "__main__":
    classes()
    centers()
    boxes()
