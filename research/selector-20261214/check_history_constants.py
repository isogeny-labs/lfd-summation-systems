"""Rational checks for the parallel trace and delayed entropy estimate."""
from fractions import Fraction as F
import sys

from check_fine_constants import (base, eta, lam, log_interval, target)
from check_third_constants import S, radius, delta, word_norm

alpha2 = F(1011948634, 10**9)
beta = F(2482916, 100000)


def modes2(t, bound, first, last):
    return (1+t)*F(bound*t*first + last, S)


def rows2(t):
    return 2 * 25 * 4 * t**2 * delta


loss = (F(130, 1000)*radius**2 + rows2(3)
        + (1+radius)**2*modes2(3, 400, 96, 96))
assert loss < F(131, 1000)
lo, hi = F(658, 1000), F(1431, 1000)
error = (F(44, 10**6) + F(12, 2**14)*F(200, 10**6))*radius
error += (F(384, S) + alpha2*modes2(3, 135, 192, 384)
          + 4*modes2(word_norm, 135, 192, 384))*radius**2
error += alpha2*rows2(3) + 4*rows2(word_norm)
assert error < F(45, 10**6)
assert base**2 * (alpha2 + F(45, 10**6)/lo) < beta**2
assert hi/lo * F(102, 97)**2 * F(16, 10)**4 * 4 < 64
assert 128**2 * (2**14)**2 * (F(200, 10**6)*S)**2 < 2**127

# The same polygon and gauge must be used in both finite bounds.
with open(sys.argv[1], 'rb') as fine, open(sys.argv[2], 'rb') as parallel:
    header = fine.read(2048)
    assert len(header) == 2048 and header == parallel.read(2048)

carry = F(1325, 1000)
assert 2*F(121, 100)**2/(1+F(121, 100)) < carry
assert eta**3 * beta**2 < F(248221, 10000)**5 < target**5
k = 144
assert eta**(2*k-1) * F(31029, 1250)**(2*k) * beta**2 * lam**2 < target**(4*k+2)
print("parallel trace root < 24.82916, two-edge limit < 24.8221")

# Use logarithms of small rational ratios to avoid large exponents.
for k, width in [(2, 82000), (3, 27000), (4, 19600), (5, 16600),
                 (6, 15100), (8, 13400), (10, 12600), (16, 11400),
                 (32, 10600), (64, 10200), (128, 10000)]:
    lhs = 3*width*((2*k-1)*log_interval(target/eta)[0] - 2*log_interval(beta/target)[1])
    # log(275) = 4 log(4) + log(275/256), log(64) = 3 log(4)
    rhs = (3*(2*k+1)*log_interval(carry)[1]
           + (2*k-1)*log_interval(F(275, 256))[1]
           + (4*(2*k-1)+9)*log_interval(F(4))[1])
    assert lhs > rhs, (k, width)
    print("steps", k, "minimum width", width)
