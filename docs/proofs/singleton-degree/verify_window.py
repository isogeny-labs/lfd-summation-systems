"""Reproducible finite checks for window.md. Python 3.10+, standard library."""
from fractions import Fraction as R
from itertools import combinations, combinations_with_replacement, product
from math import comb, exp, expm1, factorial, fsum, isclose, lcm, log1p, log2, prod, sqrt


def poisson_moments(x):
    # Compute with log probabilities, then independently use the shifted series.
    pmf = [exp(-x)*x**j/factorial(j) for j in range(28)]
    assert isclose(fsum(pmf), 1, abs_tol=1e-15, rel_tol=0)
    # Preserve the small information contribution of the zero atom.
    info = [-log1p(expm1(-x))*log2(exp(1))]+[-log2(p) for p in pmf[1:]]
    h = fsum(p*i for p, i in zip(pmf, info))
    v = fsum(p*(i-h)**2 for p, i in zip(pmf, info))
    g = [log2(factorial(j)) for j in range(len(pmf))]
    A = fsum(p*w for p, w in zip(pmf, g))
    B = fsum(p*w*w for p, w in zip(pmf, g))
    D = fsum(p*log2(j+1) for j, p in enumerate(pmf))
    b = -log2(x)
    assert isclose(h, x*(log2(exp(1))+b)+A, rel_tol=1e-13)
    assert isclose(v, x*b*b+2*b*x*D+B-A*A, rel_tol=1e-13)
    return h, v, A


def moments():
    c = (1+log2(exp(1)))/2
    for a in (1, 2, 4, 8, 12):
        s = 2**(a+1)
        x, y = 2/s**2, 1/s**2
        h, v, A = poisson_moments(x)
        hh, vv, AA = poisson_moments(y)
        for tau in (0, 1):
            e = s if tau == 0 else 0
            u = s*s//4-e//2
            if a <= 8:
                pairs = list(combinations_with_replacement(range(s), 2))
                assert u == sum(i != j and ((i ^ j) & 1) == tau for i, j in pairs)
                assert e == sum(i == j and ((i ^ j) & 1) == tau for i, j in pairs)
            assert u*x+e*y == 0.5
            H = u*h+e*hh
            V = u*v+e*vv
            assert isclose(H, a+c+e*y+u*A+e*AA, rel_tol=1e-13)
            assert isclose(u*x*x/2+e*y*y/2, 1/(2*s*s)-int(tau == 0)/(2*s**3))
            print(f"a {a} trace {tau} entropy {H:.10f} sd {sqrt(V):.10f}")


def allocations(L, n):
    for bars in combinations(range(1, L+n), n-1):
        pos = (0,)+bars+(L+n,)
        yield tuple(j-i-1 for i, j in zip(pos, pos[1:]))


def optimal(q, L):
    # Each extra observation gains up to 1/L in overlap. All full gains
    # come first, then the largest fractional remainders.
    scaled = [L*p for p in q]
    rem = sorted((v-int(v) for v in scaled), reverse=True)
    return sum(rem[L-sum(map(int, scaled)):], R(0))/L


def weights(a, traces, total_cut):
    # Conditional product on vectors of total <= total_cut.
    s = 1 << (a+1)
    rates = [R(1+(u != v), s*s) for tau in traces
             for u, v in combinations_with_replacement(range(s), 2)
             if ((u ^ v) & 1) == tau]
    out = []
    for j in range(total_cut+1):
        level = []
        for indices in combinations_with_replacement(range(len(rates)), j):
            denom = prod(factorial(indices.count(i)) for i in set(indices))
            level.append(prod((rates[i] for i in indices), start=R(1))/denom)
        assert sum(level) == R(len(traces), 2)**j/factorial(j)
        out.extend(level)
    norm = sum(out)
    return [v/norm for v in out]


def finite_sample():
    checks = trials = 0
    for traces, cap in [([0], 1), ([1], 1), ([1, 0], 1)]:
        q = weights(1, traces, cap)
        for L in range(1, 7):
            best = optimal(q, L)
            scale = 1
            for prob in q:
                scale = lcm(scale, prob.denominator)
            numerators = [int(scale*p) for p in q]
            losses = [sum(max(L*t-scale*n, 0) for t, n in zip(numerators, ns))
                      for ns in allocations(L, len(q))]
            assert len(losses) == comb(L+len(q)-1, L)
            assert best == R(min(losses), L*scale)
            trials += len(losses)
    for traces in ([0], [1], [0, 1]):
        q = weights(1, traces, 3)
        for L, b in product((1, 4, 8, 16, 100, 1024, 4096), (1, 2, 3, 6)):
            best = optimal(q, L)
            eps = R(1, 1 << b)
            lower = sum(p for p in q if L*p < eps)-eps
            upper = sum(p for p in q if L*p < 1/eps)+eps
            assert lower <= best <= upper
            checks += 1
    print("allocations", trials, "support and rounding checks", checks)


def margins():
    checks = 0
    for e in (128, 256, 512):
        n = 1 << e
        a = 1 << (e//40)
        for d in (0, 1, 3):
            k = n//(a+6000*((e//40)+d))
            h = 1+k*d
            assert n-a*k >= 2*h+k*((2*n//k).bit_length()+2)+5000*k
            b = (k*a-2*k)//(2*a)
            B = (k*a+2*k+2*a-1)//(2*a)
            assert 2*a*b >= a*k-3*k and (2*a+5)*B <= a*k+10*k
            checks += 1
    print("margin examples", checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    moments()
    finite_sample()
    margins()
