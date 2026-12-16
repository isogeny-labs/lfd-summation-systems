"""Infinite-depth separators and the two finite shortlists at h=2."""

from fractions import Fraction

from check_center_states import transitions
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


if __name__ == "__main__":
    separators()
    shortlist()
