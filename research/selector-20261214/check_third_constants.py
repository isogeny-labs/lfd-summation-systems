"""Exact arithmetic for the error budget and the individual delay cutoff."""
from fractions import Fraction as F
from math import comb

S = 2**51
alpha = F(1016481678, 10**9)
linear = F(3104218227018166, 10**15)
quadratic = F(5123105626, 10**9)
base = linear**2 * quadratic / 2
radius = F(100001, 100000)
eta = F(248219, 10000)
cut = F(3500, 141)
assert eta * F(31029, 1250) < cut**2
T = [[3072, 6144, 3072], [2720, 0, -2720], [1200, -2400, 1200]]
V = [[[1, 2, 1], [0, -2, -2], [0, 0, 4]],
     [[4, 0, 0], [-2, -2, 0], [1, 2, 1]]]
word_norm = F(11, 10)
assert sum(x*x for row in T for x in row) < (3*3468)**2
for v in V:
    assert sum(sum(a*b for a, b in zip(row, col))**2
               for row in T for col in zip(*v)) < (word_norm*3468*quadratic)**2

# Local row errors and successive mode truncations.
assert 8*64*F(10, 9) + 2 + 1024 < 1600
delta = F(9600, S)


def rows(t):
    return 3 * 25**2 * 4 * t**3 * delta


def modes(t, bound, sizes):
    error = 0
    for j, size in enumerate(sizes, 1):
        assert size**2 >= (96 if bound == 400 else 384)**j * 96**(3-j)
        error = bound*t*error + F(size, S)*(1+t)
    return error


parent = modes(3, 400, [941]*3)
# Central, three unary, three pair and one triple contribution.
loss = (3*F(62, 1000)*radius**2 + F(31, 1000)*radius**3
        + (1+radius)**3*parent + rows(3))
assert loss < F(218, 1000)
lo, hi = F(482, 1000), F(1518, 1000)
sizes = [1900, 3800, 7600]
error = (F(200, 10**6) + F(7600, S) + alpha*modes(3, 135, sizes)
         + 8*modes(word_norm, 135, sizes))
error = error*radius**3 + alpha*rows(3) + 8*rows(word_norm)
assert error < F(203, 10**6)
assert base**3 * (alpha + F(203, 10**6)/lo) < eta**3

# Terminal and initial factors for the Frobenius column expansion.
q_min, q_max = F(289, 512), F(289, 200)
assert q_min > F(56, 100) and (q_min + q_max)/2 < F(101, 100)
assert hi/lo * F(102, 97)**3 < 4
factor = (F(11, 5)*F(117, 100))**2 * F(202, 56)
assert 27*4**2*factor**6 < 66**6
m = 2**17
assert sum(comb(m, j)*(cut/eta*F(10**8,10**8+1)-1)**j for j in range(16)) > 66
print("parent in [.482,1.518], residual < .000203, cube-root rate < 24.8219")
print("both exact signs below 3500/141 from delay", m)
