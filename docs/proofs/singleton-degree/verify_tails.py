"""Finite tests for tails.md with Python 3.10+ and assertions enabled."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, erfc, exp, fsum, log2, pi, sqrt
from verify_periodic import cumulants


def bernoulli(x):
    r = x % 1
    return r*r-r+Q(1, 6)


def saw(x, strict):
    r = x % 1
    return Q(1, 2) if strict and not r else r-Q(1, 2)


def endpoints():
    cases = ties = 0
    for b in range(3, 34, 2):
        for j in range(16*b):
            r = Q(j, 16*b)
            d = (b*b*(bernoulli(r-Q(1, b))-bernoulli(r))-1)/2
            for strict in (False, True):
                triangular = (1-b*r) if r < Q(1, b) and (r or not strict) else 0
                assert d + b*triangular == -b*saw(r, strict)
                cases += 1
        for j in range(-8*b, 8*b+1):
            z = Q(j, 8)
            diff = max(z, 0)-max(z-1, 0)
            for strict in (False, True):
                triangle = 1-z if 0 <= z < 1 and (z or not strict) else 0
                assert diff + triangle == (z > 0 if strict else z >= 0)
                ties += z == 0
                cases += 1
    print("finite differences", cases, "threshold equalities", ties)


def conditional():
    # Enumerate all states on R=0 for a=1, removing the common exp(-m/2).
    for tau in (0, 1):
        u = 2 if tau == 0 else 4
        x = Q(1, 8)
        p = x/(1+x)
        states = 0
        for m in range(1, 4):
            masses = Counter()
            for counts in product((0, 1), repeat=m*u):
                masses[sum(counts)] += x**sum(counts)
                states += 1
            total = sum(masses.values())
            assert total == (1+x)**(m*u)
            for j, mass in masses.items():
                assert mass/total == comb(m*u, j)*p**j*(1-p)**(m*u-j)
        print("trace", tau, "zero remainder states", states)


def lattices():
    cases = 0
    for b in range(3, 22, 2):
        for j in range(8*b):
            r = j/8
            dist = min(r, b-r)
            direct = fsum(2**(-abs(r+b*i)/2) for i in range(-128, 129))
            formula = (2**(-r/2)+2**(-(b-r)/2))/(1-2**(-b/2))
            assert abs(direct-formula) < 1e-13
            assert formula <= 2*2**(-dist/2)/(1-2**(-b/2)) + 1e-13
            cases += 1
    print("residue weight tests", cases)


def comparisons():
    # Trace class one. On no positive remainder J=k*c0+b*N. The omitted
    # event has probability <= k/(2*s*s) by counting repeated marks.
    a = 16
    b, s = 2*a+1, 2**(a+1)
    for k in (512, 2048, 8192):
        h, v, c3, _ = cumulants(a, k)
        sd, mu = sqrt(v), k//2
        weights = [0.]*(k+1)
        weights[mu] = 1.
        for j in range(mu, 0, -1):
            weights[j-1] = weights[j]*j/mu
        for j in range(mu+1, k+1):
            weights[j] = weights[j-1]*mu/j
        assert weights[-1] < 1e-30  # Tail ratio beyond k is below one half.
        norm = fsum(weights)
        pad = k/(2*s*s)*(1+b/sd)+1e-10
        cases = 0
        worst = 0.
        for offset in (-2, -1, 0, 1, 2):
            for shift in (-b/4, -0.25, 0., 0.25, b/4):
                cut = b*(mu+offset*round(sqrt(mu)))+shift
                ell = mu*log2(exp(1))+cut
                w = (ell-h)/sd
                phi = exp(-w*w/2)/sqrt(2*pi)
                smooth = erfc(w/sqrt(2))/2 + phi*c3*(w*w-1)/(6*sd**3)
                for strict in (False, True):
                    tail = fsum(y for j, y in enumerate(weights)
                                if (b*j > cut if strict else b*j >= cut))/norm
                    prediction = smooth - b/sd*phi*float(saw(-Q(cut)/b, strict))
                    worst = max(worst, abs(tail-prediction)+pad)
                    cases += 1
        assert worst < 1/k
        print("k", k, "comparisons", cases, "max padded error", f"{worst:.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    endpoints()
    conditional()
    lattices()
    comparisons()
