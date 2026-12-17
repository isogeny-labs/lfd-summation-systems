"""Finite checks for skewness.md with Python 3.10+ and assertions enabled."""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb, erfc, exp, factorial, fsum, isclose, log2, pi, sqrt


def scalar(x):
    # Information moments from the independent single-coordinate series.
    pmf = [exp(-x)*x**j/factorial(j) for j in range(25)]
    info = [x*log2(exp(1)) - j*log2(x) + log2(factorial(j)) for j in range(25)]
    h = fsum(p*y for p, y in zip(pmf, info))
    return (h,) + tuple(fsum(p*(y-h)**r for p, y in zip(pmf, info)) for r in (2, 3))


def moments(a, tau, k=1):
    s = 2**(a+1)
    e = s if tau == 0 else 0
    u = s*s//4 - e//2
    return tuple(k*(u*x + e*y) for x, y in zip(scalar(2/s**2), scalar(1/s**2)))


def direct():
    # Sum exact rational weights after factoring out the common exp(-1/2).
    for tau in (0, 1):
        rates = [Fraction(1 + (x != y), 16)
                 for x, y in combinations_with_replacement(range(4), 2)
                 if ((x ^ y) & 1) == tau]
        rows = []
        for degree in range(15):
            mass = Fraction()
            for word in combinations_with_replacement(range(len(rates)), degree):
                q = Fraction(1)
                for i in set(word):
                    n = word.count(i)
                    q *= rates[i]**n / factorial(n)
                mass += q
                prob = exp(-0.5) * float(q)
                rows.append((prob, -log2(prob)))
            assert mass == Fraction(1, 2**degree * factorial(degree))
        assert len(rows) == comb(len(rates)+14, 14)
        h = fsum(p*y for p, y in rows)
        v, c = (fsum(p*(y-h)**r for p, y in rows) for r in (2, 3))
        assert all(isclose(x, y, abs_tol=1e-9, rel_tol=0)
                   for x, y in zip((h, v, c), moments(1, tau)))
        # Check the two atoms used in the Fourier bound.
        p0 = exp(-0.5)
        p1 = fsum(p for p, y in rows if abs(y + log2(p0) - 3) < 1e-10)
        assert isclose(p1, p0 * (0.5 if tau else 0.25))
        print("trace", tau, "vectors", len(rows), "third moment", f"{c:.8f}")


def normal(w):
    density = exp(-w*w/2)/sqrt(2*pi)
    return density-w*erfc(w/sqrt(2))/2, w*density


def large_samples():
    # Trace class 1 has no equal marks. Deleting log-factorials lowers
    # the positive part by at most E sum binom(N_i, 2) = k/(2*s*s).
    a = 10
    s, b = 2**(a+1), 2*a+1
    for k in (512, 2048, 8192):
        h, v, c = moments(a, 1, k)
        mu = k//2
        # Compute Poisson weights relative to the mode, then normalize.
        weights = [0.]*(2*mu+1)
        weights[mu] = 1.
        for j in range(mu, 0, -1):
            weights[j-1] = weights[j]*j/mu
        for j in range(mu+1, 2*mu+1):
            weights[j] = weights[j-1]*mu/j
        # Beyond 2*mu the ratio of successive terms is below 1/2.
        assert weights[-1]*b*(2*mu+2) < 1e-25
        norm = fsum(weights)
        assert isclose(fsum(j*p for j, p in enumerate(weights))/norm, mu, rel_tol=1e-13)
        for w in (-1, 1):
            threshold = h+w*sqrt(v)
            base = fsum(p*max(0., mu*log2(exp(1))+b*j-threshold)
                        for j, p in enumerate(weights))/norm
            G, cubic = normal(w)
            residual = base-sqrt(v)*G
            correction = c*cubic/(6*v)
            lo, hi = residual-1e-8, residual+k/(2*s*s)+1e-8
            assert lo*w > 0 and hi*w > 0
            assert max(abs(lo-correction), abs(hi-correction)) < 0.04
            print("k", k, "w", w, "loss minus leading",
                  f"{lo:.6f} to {hi:.6f}", "correction", f"{correction:.6f}")


def band():
    tests = 0
    for L in range(1, 65):
        for B in (1, 2, 3):
            for num in range(1, L+1):
                p = Fraction(num, L)
                for power in range(-B, B+1):
                    q = Fraction(2)**power / L
                    if q > 1:
                        continue
                    err = abs(-log2(p) - min(-log2(q), log2(L)))
                    if num <= 2**(2*B):
                        assert err <= 2*B + 1e-12
                    else:
                        assert p <= L*p*p / 2**(2*B) and err <= log2(L) + 1e-12
                    tests += 1
    print("threshold band atom cases", tests)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    direct()
    large_samples()
    band()
