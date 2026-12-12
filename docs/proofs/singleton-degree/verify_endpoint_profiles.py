"""Certify two-sided periodic solutions and test scale recovery with rational data."""
from decimal import localcontext
from fractions import Fraction as Q
from math import isqrt

from verify_uniform_ties import Box, DEPTH, bound, coefficients, evaluate, propose

if not __debug__:
    raise RuntimeError("Enable assertions")


def cycle(word):
    """The first symbol is W_1. The final slope is identified with A_0."""
    k = len(word)
    assert k and min(word) >= 128
    assert all(word[i:]+word[:i] != word for i in range(1, k))
    start = ((DEPTH+1)//k+1)*k
    weights = word*(start//k+1)
    with localcontext() as context:
        context.prec = 74
        slopes, points = propose(weights+word*(24//k+1))
    # Only rational input data are used from here on.
    cand = [Q(x) for x in slopes[start:start+k]]
    assert all(abs(x+Q(1, 2)) <= Q(1, 512) for x in cand)
    a = [Box(cand[j % k]) for j in range(len(weights)+1)]
    s, q, t = coefficients(weights, a, Box)
    values = []
    for i in range(start, start+k):
        assert i > DEPTH  # discarded past enclosed before finite initialization
        v = Box(Q(points[i]))
        assert bound(v-1) < Q(1, 64)
        value, slope, _ = evaluate(i, v, a, s, t, Box, False)
        error = bound(slope)
        values.append(value+Box(0, 5*error*error))
    residual = []
    for j in range(k):
        i = start+j+1
        residual.append(values[j]+s[i]*q[i]*q[i]*q[i]
                        - t[i]*t[i]*t[i]*values[(j+1) % k])
    delta = Q(32, 31)*max(map(bound, residual))
    assert delta < Q(1, 2**120)
    true_a = [Box(x-delta, x+delta) for x in cand+[cand[0]]]
    _, _, ratios = coefficients(word, true_a, Box)
    expansion = Box(1)
    for t_i in ratios[1:]:
        expansion = expansion/t_i
    # Print a certified decimal interval for the inverse scale over one cycle.
    unit = Q(1, 10**10)
    lower = expansion.lo//unit
    assert expansion.hi < (lower+1)*unit
    print("cycle", word, "slope error < 2^-120, inverse scale in",
          f"[{lower}, {lower+1}] * 10^-10")


def root(x):
    y = Q(isqrt(x.numerator), isqrt(x.denominator))
    assert y*y == x
    return y


def centered(x, v):
    """C_x and its derivative at rational square-root arguments."""
    r = root(max(x-v, Q(0)))
    b = root(x)
    return r**3-b**3+Q(3, 2)*b*v, Q(3, 2)*(b-r)


def term_checks(weight, scale):
    s = Q(1, weight**2)
    x = Q(9, 16)*weight**2*scale**2
    for frac in (0, Q(7, 16), 1, 3):
        v = frac*x
        u = v/scale**2
        r = root(max(1-16*s*u/9, Q(0)))
        f, df = centered(x, v)
        assert weight*f == scale**3*27/(64*s*s)*(r**3-1+8*s*u/3)
        assert weight*df == scale*Q(9, 8)/s*(1-r)
        for z in (Q(3, 2), Q(1, 32768)):
            assert centered(x*z*z, v*z*z) == (f*z**3, df*z)


def recover(word):
    # Exact algebraic fixtures. No stationarity is assumed here.
    index = range(-4, 5)
    w = {i: word[i % len(word)] for i in index}
    t = {i: Q(4, 9*w[i]**2) for i in index}
    p = {0: Q(1)}
    for j in range(1, 5):
        p[j] = p[j-1]*t[j]
        p[-j] = p[1-j]/t[1-j]
    for i in index:
        term_checks(w[i], p[i])
    for factor in (1, 2, 1/t[1]-1, 1/t[1]):
        data = []
        for i in index:
            x = (Q(3, 4)*w[i]*factor*p[i])**2
            h = x/16
            increment = w[i]*(centered(x, x)[1]-centered(x, x-h)[1])
            weight = Q(2, 3)*increment/root(h)
            data.append((x, weight))
        ordered = sorted(data, reverse=True)
        scales = [4*root(x)/(3*weight) for x, weight in ordered]
        anchor = min(y for y in scales if y >= 1)
        shift = int(factor == 1/t[1])
        assert anchor == factor*p[shift]
        assert scales.index(anchor) == 4+shift
        for j, (_, weight) in enumerate(ordered):
            assert weight == w[j-4]
            assert scales[j]/anchor == p[j-4]/p[shift]


if __name__ == "__main__":
    for case in ([128], [128, 129], [128, 128, 129, 256]):
        cycle(case)
        recover(case)
    print("centered term and dilation identities passed")
    print("rational scale recovery passed, including roof identifications")
