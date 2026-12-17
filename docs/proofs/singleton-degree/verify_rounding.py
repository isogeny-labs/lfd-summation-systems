"""Finite checks of rounding.md with Python 3.10+ and assertions enabled."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import comb, erfc, exp, fsum, isqrt, lcm, pi, sqrt
from verify_window import allocations, optimal, weights


def dual(q, L):
    scaled = [L*x for x in q]
    r = [x % 1 for x in scaled]
    R = sum(r)
    assert R.denominator == 1
    heavy = [x for x in scaled if x >= 1]
    rare_mass = sum(x for x in scaled if x < 1)
    candidates = sorted({Q(0), Q(1), *r})
    values = []
    for t in candidates:
        val = sum(min(x, t) for x in r)-t*R
        relaxed = sum(min(x, t) for x in scaled)-t*rare_mass
        assert 0 <= relaxed-val <= 2*t*len(heavy)
        values.append(val/L)
    cutoff = sorted(r, reverse=True)[int(R)-1] if R else Q(1)
    assert values[candidates.index(cutoff)] == max(values)
    partial = sum(x > cutoff for x in r) < R < sum(x >= cutoff for x in r)
    return max(values), partial


def exhaustive():
    laws = [[Q(x, sum(a)) for x in a] for n in (2, 3, 4, 5)
            for a in combinations_with_replacement(range(1, 6), n)]
    laws += [weights(1, traces, 1) for traces in ([0], [1], [0, 1])]
    trials = ties = tested = 0
    for q in laws:
        scale = lcm(*(v.denominator for v in q))
        nums = [int(scale*v) for v in q]
        for L in range(1, 8):
            val, partial = dual(q, L)
            assert val == optimal(q, L)
            # Direct enumeration of all nonnegative count vectors summing to L.
            losses = [sum(max(L*v-scale*j, 0) for j, v in zip(row, nums))
                      for row in allocations(L, len(q))]
            assert len(losses) == comb(L+len(q)-1, L)
            assert val == Q(min(losses), L*scale)
            trials += len(losses)
            tested += 1
            ties += partial
    assert ties
    print("laws", len(laws), "cases", tested, "allocations", trials, "partial ties", ties)


def endpoint():
    checks = 0
    for b in range(3, 34, 2):
        def kernel(u):
            return u-0.5 + 2**(-b*u)/(1-2**(-b))
        assert abs(kernel(0)-kernel(1)) < 1e-14
        for i in range(b*8):
            u = i/(b*8)
            r = (-u) % 1
            strict = 0.5 if r == 0 else r-0.5
            lattice = fsum(2**(-b*(j+u)) for j in range(40))
            assert abs(kernel(u) - (lattice-strict)) < 1e-13
            checks += 1
    print("endpoint and lattice cases", checks)


def partial_groups():
    a = 30
    s, b = 2**(a+1), 2*a+1
    target = erfc(1/sqrt(2))/2
    group = exp(-0.5)/sqrt(pi)
    for k in (512, 2048, 8192, 32768):
        mu = k//2
        cut = mu+isqrt(mu)
        weights_p = [0.]*(2*mu+1)
        weights_p[mu] = 1.
        for j in range(mu, 0, -1):
            weights_p[j-1] = weights_p[j]*j/mu
        for j in range(mu+1, 2*mu+1):
            weights_p[j] = weights_p[j-1]*mu/j
        norm = fsum(weights_p)
        assert weights_p[-1] < 1e-30
        assert isqrt(mu)**2 == mu
        # Information at cut is 1/k bits below z0 in this diagnostic.
        t = 2**(1/k)/sqrt(k)
        mass = weights_p[cut]/norm
        tail = fsum(weights_p[cut:])/norm
        # Account for repetition, the atom count below cut and numerical error.
        repeat = k/(2*s*s)
        prior = (2**(-b)+repeat)/t
        pad = prior+repeat+1e-10
        assert (mass-repeat)/t > tail+pad
        assert tail-pad > prior
        excess = sqrt(k)*(mass-tail*t)
        gap = sqrt(k)*tail*t
        assert abs(excess-(group-target)) < 1/sqrt(k)
        assert abs(gap-target) < 1/sqrt(k)
        print("k", k, "group/L", f"{mass/t:.7f}", "tail", f"{tail:.7f}",
              "scaled excess", f"{excess:.7f}", "scaled gap", f"{gap:.7f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    exhaustive()
    endpoint()
    partial_groups()
