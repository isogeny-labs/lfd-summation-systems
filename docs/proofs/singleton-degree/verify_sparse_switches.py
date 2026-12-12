"""Rational certificates for Sparse exclusions for every rectangle."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt

from verify_phase_maximum import Box, N, S, branch, enclose, scaled, sums
from verify_phase_minimum import ceildiv, exponential, spacing

if not __debug__:
    raise RuntimeError("Enable assertions")


def drift():
    """Bound the two coefficients of q1 = a + c_peak b."""
    l, r = spacing(1, F(1, 3))
    ell = scaled(l, r)
    left = F(3272418363763, 10**14)
    right = left + F(1, 10**14)
    assert branch(-8, ell, Box(left))[1].lo > 0
    assert branch(-8, ell, Box(right))[1].hi < 0
    u, v = Box(left, right).grid()
    s, sy, _, moment = sums(l, r, u, v)
    # Bound the sums with an extra factor n and the negative of S_yy.
    assert N*l >= S and r*2 < S and F(4, 5)*F(N+1, N)**2 < F(6, 7)
    tail = ceildiv(7*N*N * 4**N * S, 5**N)
    a, b, c, d, e, f = 0, tail, 0, tail, 0, tail
    for n in range(N):
        lo, hi = u+n*l, v+n*r
        x, y = isqrt(lo*S), isqrt(hi*S)+1
        el, er = exponential(n*r)[0], exponential(n*l)[1]
        a += n*el*x//S
        b += ceildiv(n*er*y, S)
        c += n*el*S//(2*y)
        d += ceildiv(n*er*S, 2*x)
        e += el*S*S//(4*hi*y)
        f += ceildiv(er*S*S, 4*lo*x)
    ns, nsy, neg_syy = scaled(a, b), scaled(c, d), scaled(e, f)
    factor = scaled(exponential(16*r)[0], exponential(16*l)[1])
    curvature = 2*factor*(s*neg_syy-sy*sy)
    slope_ell = -2*factor*(16*s*sy+ns*sy+s*nsy)
    shape = moment/s-factor*s*s
    assert curvature.lo > 0 and shape.lo > 0 > slope_ell.hi
    enclose("spacing coefficient", F(2, 3)*slope_ell/curvature, 8)
    enclose("peak coefficient", shape/(ell*curvature), 8)


def center_series():
    # Exact substitution into p(1+u(Q(p)+2g/3))=g u modulo u^4.
    count = 0
    for g, q0, q1, q2, q3 in product(
            [F(1, 7), F(1), F(23, 5)], [F(1, 8), F(2, 3)],
            [F(-2), F(-1, 3)], range(-2, 3), range(-2, 3)):
        v = q0+2*g/3
        p = [F(0), g, -g*v, g*(v*v-q1*g)]
        h = [q0, q1*g, q2*g*g-q1*g*v,
             q1*g*(v*v-q1*g)-2*q2*g*g*v+q3*g**3]
        assert h[1] < 0
        for i in range(1, 4):
            square = sum(p[a]*p[i-a] for a in range(i+1))
            cube = sum(p[a]*p[b]*p[i-a-b] for a in range(i+1)
                       for b in range(i-a+1))
            assert h[i] == q1*p[i]+q2*square+q3*cube
            assert p[i]+sum(p[a]*h[i-1-a] for a in range(i)) + (
                2*g*p[i-1]/3) == (g if i == 1 else 0)
        count += 1
    print("cubic substitutions", count)


def determinants():
    count = 0
    for b in [F(-8), F(-1, 4), F(1, 7), F(3), F(21)]:
        k = 1
        while k**3 < 4*abs(b):
            k += 1
        assert (k-1)**3 < 4*abs(b) <= k**3
        n = 2**16*k
        indices = [n+x for x in (0, 1, 2, 37, 113, 16384, 65535, 65536)]
        values = {i: F(7*i-2, 9)+b/i+F(1, i*i)-F(3, i**3)
                  for i in indices}
        for i, j, h in combinations(indices, 3):
            for errors in product((-2, 2), repeat=3):
                a, c, d = [values[u]+F(e, u**4)
                           for u, e in zip((i, j, h), errors)]
                det = (j-i)*(d-a)-(h-i)*(c-a)
                assert det*b > 0 and abs(det) < 1
                count += 1
    print("determinants at error endpoints", count)


if __name__ == "__main__":
    drift()
    center_series()
    determinants()
