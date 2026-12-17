"""Finite checks of occupancy.md with Python 3.10+ and assertions enabled."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, e, erfc, exp, expm1, log1p, pi, sqrt

from verify_window import allocations


def exact():
    tests = sampled = heavy = 0
    for weights in ((1, 2, 3, 4), (1, 1, 1, 17), (1, 1, 9, 9), (1, 1, 1, 1)):
        scale = sum(weights)
        for B, L in product(range(1, 4), range(1, 5)):
            goals = [L*x for x in weights]
            n = [g//scale for g in goals]
            r = [g % scale for g in goals]
            R = L-sum(n)
            levels = [0, scale]+r

            def loss(full, available):
                return max((scale-t)*(L-full) -
                           sum(a*max(f-t, 0) for a, f in zip(available, r))
                           for t in levels)/(scale*L)

            unrestricted = loss(sum(n), [1]*4)
            approx = loss(sum(n), [-expm1(-B*g/scale) for g in goals])
            assert -1e-13 <= approx-unrestricted <= R/(e*B*L)+1e-13
            for counts in allocations(B*L, 4):
                pool = [v for v, count in enumerate(counts) for _ in range(count)]
                full = sum(min(j, m) for j, m in zip(n, counts))
                available = [m > j for m, j in zip(counts, n)]
                # Integer form of the capacity dual, evaluated at all breakpoints.
                predicted = max((scale-t)*(L-full) -
                                sum(max(f-t, 0) for f, ok in zip(r, available) if ok)
                                for t in levels)
                direct = min(sum(max(0, g-scale*row.count(i)) for i, g in enumerate(goals))
                             for row in combinations(pool, L))
                assert predicted == direct
                tests += 1
                sampled += comb(B*L, L)
                heavy += full < sum(n)
    assert heavy
    print("capacity dual", tests, "indexed selections", sampled, "floor shortages", heavy)


def resampling():
    # Uniform choice of a list, with repetitions and strong within-list dependence.
    lists = [(0, 0, 1, 2), (0, 2, 2, 3), (1, 1, 1, 0), (2, 3, 3, 2)]
    freq = Counter(v for row in lists for v in row)
    cases = 0
    for B in range(1, 5):
        draws = list(product(range(len(lists)), repeat=B))
        hits = {d: set().union(*(lists[i] for i in d)) for d in draws}
        for v in freq:
            s = Q(sum(v in row for row in lists), len(lists))
            assert Q(sum(v in hits[d] for d in draws), len(draws)) == 1-(1-s)**B
            excess = sum(row.count(v)-(v in row) for row in lists)
            assert excess <= sum(row.count(v)*(row.count(v)-1) for row in lists)
        for t in range(0, 17):
            # Score is a weighted occupancy multiplied by a common denominator.
            gain = {v: max(0, 4*freq[v]-t) for v in freq}
            z = {d: sum(gain[v] for v in hits[d]) for d in draws}
            mean = Q(sum(z.values()), len(draws))
            var = sum((v-mean)**2 for v in z.values())/len(draws)
            changes = sum((z[d]-z[d[:i]+(j,)+d[i+1:]])**2
                          for d in draws for i in range(B) for j in range(len(lists)))
            assert var <= Q(changes, 2*len(lists)*len(draws))
            cases += 1
    print("resampling variance bounds", cases)


def tied_groups():
    # Each list chooses exactly m of N tied atoms uniformly without replacement.
    # Across lists selections are independent. Compute the variance of coverage
    # from the one-atom and two-atom avoidance probabilities.
    A, p = exp(-0.5)/sqrt(pi), erfc(1/sqrt(2))/2
    for beta in (0.5, 1., 2.):
        for h in (1., A/p, 4.):
            root = 4096
            B, N = round(beta*root), 2**30
            m = round(h*N/root)
            logmiss = B*log1p(-m/N)
            miss = exp(logmiss)
            cov = miss**2*expm1(B*log1p(-m/((N-1)*(N-m))))
            var = miss*(1-miss)/N+(1-1/N)*cov
            assert 0 <= var <= 1/(4*N)
            finite = min(A, h*p)-min(A*(1-miss), h*p)
            limit = min(A, h*p)-min(A*(1-exp(-beta*h)), h*p)
            assert abs(finite-limit)+A*sqrt(var) < 0.0002
            if h == A/p:
                assert abs(limit-A*exp(-beta*A/p)) < 1e-14
                print("beta", beta, "balanced finite", f"{finite:.7f}", "limit", f"{limit:.7f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    exact()
    resampling()
    tied_groups()
