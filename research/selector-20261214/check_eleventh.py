"""Infinite-depth separators and the two finite shortlists at h=2."""

from fractions import Fraction
from pathlib import Path

from check_center_states import transitions
from check_eighth_classes import shifts
from check_second_states import require


def separators():
    eps = Fraction(1, 1 << 133)
    cut = Fraction(22991, 926)
    require(22991 * 8 * 768**2 * (5*10**9) * 2**64 < 2**133)
    require(Fraction(720, 29) < Fraction(24828, 1000) < cut*(1-eps))
    require((1+eps)/(1-eps) > 1 + 2*eps)
    require(Fraction(422, 17) < Fraction(24828, 1000))
    require(24828*(4*10**7)+1000*16*(9*(4*10**7)+8) < 2**43)
    total = sum(transitions((1 << c)+s) for c in range(7, 12) for s in (-1, 1))
    require(total == 31784 and total//8 * 2080 == 8263840)
    print(total, "center branches and exact gap arithmetic checked")


def shortlist():
    centers = {1, 3, 5, 7, 9, 11, 15, 17, 21, 43, 63, 65, 85}
    extra = {255, 257, 32511, 32513, 32703}
    require({min(r % 1024, -r % 1024) for r in extra - {32703}} == {255, 257})
    require((32703+65) % 65536 == 32768)
    require(len(centers | extra) == 18)
    print("extra classes reduce to ordinary lifts or finite deviations from 65")


def linked_rounding():
    # Read the same literal weight arrays as the three integer verifiers.
    factor = Fraction(22991*104, 926*2583)
    require((factor.numerator, factor.denominator) == (1195532, 1195929))
    require(factor.numerator * 10**7 < 2**44)
    count = 0
    for name in ("extra", "double_shift", "exact"):
        text = Path(__file__).with_name(f"check_{name}.cpp").read_text()
        data = text.split("const vector<I> w={")[1].split("};")[0]
        weights = list(map(int, data.split(",")))
        require(len(weights) == (256 if name == "exact" else 64))
        if name == "double_shift":
            weights += [w*995//1000 for w in weights]
        for base in weights:
            require(8*factor.denominator < base <= 10**7 < 9*factor.denominator)
            require(int(base*factor) < base*factor*(1-Fraction(1, 2**44)))
            count += 1
    require(count == 448)
    print(count, "departing weights checked")


def partition():
    # See the printed integer bounds from the eighth, tenth and eleventh tests.
    ordinary = {
        64: {13: 24823635, 19: 24822124, 25: 24822614, 27: 24825148},
        128: {23: 24804715, 29: 24811564, 31: 24826239, 35: 24826386,
              41: 24815982, 47: 24822882, 49: 24819075, 55: 24770238,
              57: 24777840, 59: 24818473, 61: 24817522},
        256: {33: 24827947, 95: 24798565, 111: 24769190,
              113: 24775211, 125: 24824844},
        512: {85: 24825389, 127: 24823801, 129: 24823272},
        1024: {255: 24825783, 257: 24826004, 511: 24827558},
        2048: {1023: 24828053},
    }
    # (p, q, D) means q*r = ±p mod 2^(D+1).
    delayed = {
        (1, 3, 8): 24826481, (3, 1, 7): 24827657, (5, 1, 6): 24820324,
        (7, 1, 6): 24804444, (9, 1, 6): 24818991, (11, 1, 5): 24826790,
        (15, 1, 7): 24823946, (17, 1, 7): 24816993, (21, 1, 6): 24827263,
        (43, 1, 7): 24818271, (63, 1, 7): 24820352, (65, 1, 7): 24823504,
    }
    cut = Fraction(22991, 926)*(1-Fraction(1, 2**133))
    require(all(0 < v < 10**6*cut for row in ordinary.values() for v in row.values()))
    require(all(0 < v < 10**6*cut for v in delayed.values()))
    counts = [0, 0, 0]
    for r in range(1, 2048, 2):
        a = sum(r % m in (p, m-p) for m in ordinary for p in ordinary[m])
        b = sum(q*r % (2 << d) in (p, (2 << d)-p) for p, q, d in delayed)
        c = int(r in (1, 2047))
        require(a+b+c == 1)
        for i, value in enumerate((a, b, c)):
            counts[i] += value
    require(counts == [726, 296, 2])
    print("ordinary, delayed, linked", counts)
    shifts(5, 1, 6, 2)
    shifts(1, 3, 8, 2)


if __name__ == "__main__":
    separators()
    shortlist()
    linked_rounding()
    partition()
