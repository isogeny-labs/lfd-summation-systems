"""Rational margins for the fine mesh, frame and agreement estimates."""
from fractions import Fraction as F
from check_third_constants import (modes, rows, word_norm, sizes, S, quadratic,
                                   lo, cut, radius)

alpha = F(1016505976, 10**9)
linear = F(3104076257572220, 10**15)
base = linear**2 * quadratic / 2
eta = F(2481725, 100000)
target = cut / F(100000001, 100000000)

# Reuse the parent test. Only the rounded term gets the Gram saving.
one = F(48, 10**6) + F(12, 2**14) * F(300, 10**6)
total = (one * radius**2 + (F(7600, S) + alpha*modes(3, 135, sizes)
                            + 8*modes(word_norm, 135, sizes))*radius**3
         + alpha*rows(3) + 8*rows(word_norm))
assert total < F(51, 10**6)
assert base**3 * (alpha + F(51, 10**6)/lo) < eta**3
assert 275 * F(121, 100)**3 < F(788, 100)**3


def log_interval(x):
    """Outward bounds via the positive atanh series for x >= 1."""
    z = (x-1)/(x+1)
    assert 0 <= z < 1
    lower = 2*sum(z**(2*j+1)/(2*j+1) for j in range(48))
    return lower, lower + 2*z**97/(97*(1-z*z))


lam = F(512311, 100000)
assert (lam-1)**2 > 17
a = F(21937, 10**8)
b = F(27993, 10**6)
assert log_interval(target / eta)[0] > a
assert log_interval(lam**2 / eta)[1] < 2*b
assert log_interval(F(788, 100))[1] < F(2065, 1000)
assert 5*log_interval(F(4))[1]+log_interval(F(3, 2))[1] < F(734, 100)
assert 9500*a > F(2065, 1000)
for c, k in [(9500, 16000), (10000, 2304), (12000, 640), (16384, 320),
             (20000, 256), (32768, 192), (65536, 160), (131072, 144),
             (4194304, 128)]:
    assert c*(k*a-b) > k*F(2065, 1000) + F(734, 100)

# Rational limiting multipliers under a finite relative precision condition.
k = 288
assert eta**k * F(31029, 1250)**(k-1) * lam**2 < target**(2*k)
print("fine rate < 24.81725, exact signs from 9500, nine agreement bounds")
