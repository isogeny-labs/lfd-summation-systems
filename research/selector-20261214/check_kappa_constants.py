"""Bounds on the errors in the eleven twisted Gram certificates."""
from fractions import Fraction as F

from check_third_constants import base, S, radius, delta, word_norm
from check_fine_constants import alpha as fine_alpha, lo, base as fine_base, target

alpha = F('1.0056')


def row_error(t):
    return 2*25*4*t*t*delta


def mode_error(t, n, m):
    return (1+t)*F(t*400*n+m, S)


assert 167**2 >= 96*288
parent = F('.110')*radius**2 + (1+radius)**2*mode_error(3,96,96) + row_error(3)
assert F('.73')-parent > F('.61')
assert F('1.21')+parent < F('1.33')
residual = (F('.0032') + F(288,S) + alpha*mode_error(3,167,288)
            + 4*mode_error(word_norm,167,288))*radius**2
residual += alpha*row_error(3) + 4*row_error(word_norm)
assert residual < F('.00321')
assert base**2*(alpha + F('.00321')/F('.61')) < F('24.81726')**2
assert fine_base**3*(fine_alpha + F('.000051')/lo) < F('24.81722')**3
assert F('24.81722')*F(15170,611) < target**2
assert 100*4*3*17**2*S**2 < 2**127

# A finite upper bound using ordinary Frobenius boundary data.
D = F('2.2')**2*F('1.17')**2*F('2.02')/F('.56')
assert F(133,61)*F(102,97)**2*D**2 < 40**2
print("twisted trace roots < 24.81726, prefactor 40, untwisted root < 24.81722")
