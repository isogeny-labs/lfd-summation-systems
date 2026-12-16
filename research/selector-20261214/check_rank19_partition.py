"""Check the full partition and the new gap ratios at h=2."""

from collections import Counter
from fractions import Fraction as F

from check_center_states import require
from check_restricted18 import NEW, REFINED, SPLIT
from check_thirteenth_partition import DELAYED, ORDINARY, partition


CAP = 24816200  # millionths


def residues():
    ordinary, delayed, pending = {}, {}, []
    for r, (kind, p, q, m) in partition().items():
        if kind == "pending":
            pending.append(r)
        elif kind == "ordinary":
            ordinary[r] = NEW.get((m, p), ORDINARY[m][p])
        elif p in SPLIT:
            modulus, late, first = SPLIT[p]
            require(q == 1 and m == modulus)
            delayed[r] = late if (r-p) % (2*m) == 0 or (r+p) % (2*m) == 0 else first
        else:
            key = (p, q, m.bit_length()-2)
            delayed[r] = REFINED.get(key, DELAYED[key])
    require(sorted(pending) == [1, 2047, 2049, 4095])
    require(len(ordinary) == 1536 and max(ordinary.values()) == 24815982)
    require(len(delayed) == 508 and max(delayed.values()) == 24816512)
    bad = {r for r, cost in delayed.items() if cost > CAP}
    expected = {}
    for p, m in ((5, 256), (11, 512), (63, 512)):
        for r in range(1, 4096, 2):
            if r % m in (p, m-p):
                require(r not in expected)
                expected[r] = p
    require(bad == expected.keys() and len(bad) == 64)
    require(Counter(expected.values()) == {5: 32, 11: 16, 63: 16})
    require(max(delayed[r] for r in delayed.keys()-bad) <= CAP)
    require(384*96**3 == 339738624)
    require(280*128**3 == 587202560 and 304*128**3 == 637534208)
    require((4*81*10**7*10**7+9500000-1)//9500000 == 3410526316 < 2**32)
    for r, p in expected.items():
        delayed[r] = {5: 24815046, 11: 24815030, 63: 24812608}[p]
    require(max(delayed.values()) <= CAP)
    bad = {r for r, cost in delayed.items() if cost > CAP}
    require(not bad)
    print(len(ordinary), "ordinary and", len(delayed)-len(bad), "delayed classes at cap")
    require(len(ordinary)+len(delayed)+len(pending) == 2048)


def high():
    classes = {}
    for w in range(1, 32, 2):
        normalized = w if w % 4 == 1 else -w
        if normalized % 8 == 1:
            name = "second delay"
        elif normalized % 16 == 13:
            name = "lift13"
        else:
            name = "lift5" if normalized % 32 == 5 else "lift21"
        classes.setdefault(name, []).append(w)
    require(classes == {"lift13": [3, 13, 19, 29], "lift5": [5, 27],
                        "lift21": [11, 21], "second delay": [1, 7, 9, 15, 17, 23, 25, 31]})
    require(248162*104*10**7//(10000*2583) == 9991811)
    checks = 0
    for depth, rays, size in ((3, 26, 14376960), (4, 22, 20725760), (4, 48, 96337920)):
        # The transfer uses 10 folded carry positions at D=8 and L=5.
        states = 16*10*16*(2 << depth)
        require(states*rays*(rays+1)//2 == size)
        checks += 4*size
    require(checks == 525762560)
    states = 32*10*32*12
    entries = states*64*65//2
    require(states == 122880 and entries == 255590400 and 8*entries == 2044723200)
    require(10**7*248162*104 == 258088480000000 < 2**48)
    require(248162*104 < 10000*2583)
    print(8*entries, "two-shift comparisons")
    print(classes, checks, "new high comparisons")


def gaps():
    lower127 = F(206006, 8301)
    outside = F(248169, 10000)
    require(lower127/outside == F(2060060000, 2060050869) > F(206006000000, 206005925301))
    require(max(248165120, 248163721, 248159590) < outside*10**7)
    require(max(24815982, 24815199, 24816100, 24816000, 24815000, 24800000) <= CAP)
    require(CAP*10 < 248162440 < 248162656 < 248162788 < 248163001 < 248163505 < 248163721)
    require(513*1792*1793//2 == 824148864)
    require(512*4342*4343//2 == 4827470336)
    require(24815834 < 24816100 and F(248162440, CAP*10) == F(6204061, 6204050))
    ratios = (lower127/F(248163721, 10**7), F(248163505, 248163001),
              F(248162788, 248162656), F(248162440, CAP*10))
    require(ratios == (F(2060060000000, 2060007048021), F(248163505, 248163001),
                       F(62040697, 62040664), F(6204061, 6204050)))
    for rank, ratio in enumerate(ratios, 18):
        require(ratio > 1)
        print(rank, "gap ratio", ratio)


if __name__ == "__main__":
    residues()
    high()
    gaps()
