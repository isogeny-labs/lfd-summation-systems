"""Finite checks of critical.md with Python 3.10+ and assertions enabled."""
from decimal import Decimal, localcontext
from itertools import product
from math import comb, erfc, exp, expm1, factorial, fsum, lgamma, log, log1p, pi, sqrt


def greedy(weights, capacities, budget):
    used = []
    for cap in capacities:
        y = min(cap, max(0, budget))
        used.append(y)
        budget -= y
    return sum(h*y for h, y in zip(weights, used))


def scalar(weights, capacities, budget):
    return min(t*budget+sum(c*max(h-t, 0) for h, c in zip(weights, capacities))
               for t in [0]+weights)


def allocations():
    h = [8, 4, 2, 1]
    tests = partial = boundary = 0
    for caps in product(range(4), repeat=4):
        for budget in range(1, 11):
            direct = max(sum(a*b for a, b in zip(h, row))
                         for row in product(*(range(c+1) for c in caps))
                         if sum(row) <= budget)
            assert direct == scalar(h, caps, budget) == greedy(h, caps, budget)
            partial += budget < sum(caps) and budget not in [sum(caps[:i]) for i in range(1, 5)]
            tests += 1
    for caps in product(range(1, 5), repeat=4):
        restricted = [v-1 for v in caps]
        for budget in range(1, 10):
            loss = greedy(h, caps, budget)-greedy(h, restricted, budget)
            assert (loss == 0) == (restricted[0] >= budget)
            if restricted[0] == budget:
                boundary += 1
            if loss:
                assert loss >= h[0]-h[1]
    print("allocation cases", tests, "partial groups", partial, "top equalities", boundary)


def binomial(n, p, j):
    # Stable even if n is far larger than j.
    if j < 0 or j > n:
        return 0.
    return exp(j*log(n*p) + fsum(log1p(-i/n) for i in range(j))
               - lgamma(j+1) + (n-j)*log1p(-p))


def local():
    # Exact event of j shifts with R=1 and all others R=0. The j special
    # shifts each have either one equal occurrence or one unequal double.
    for tau, masks in [(0, (7, 10, 13)), (1, (3, 4, 5))]:
        for a in masks:
            s = 2**(a+1)
            u, equal = s*s//4-(1-tau)*s//2, (1-tau)*s
            x = 2/s**2
            k = s if tau == 0 else 2*s*s
            log_zero = -0.5+u*log1p(x)
            one_equal = equal/s**2
            one_double = u*x*x/(2*(1+x))
            ratio = one_equal+one_double
            bad = -expm1(k*(log_zero+log1p(ratio)))
            assert 0 <= bad < 3/k
            worst = 0.
            for j in range(5):
                joint = 0.
                for doubles in range(j+1):
                    weight = (exp(k*log_zero)*comb(k, j)*comb(j, doubles)
                              * one_equal**(j-doubles)*one_double**doubles)
                    joint += weight*binomial(k*u-doubles, x/(1+x), k//2-j-doubles)
                reference = exp(-1)/(sqrt(pi)*factorial(j))
                error = abs(sqrt(k)*joint-reference)
                worst = max(worst, error)
            assert worst < 3/k
            print("trace", tau, "k", k, "exception probability", f"{bad:.8f}",
                  "max scaled error", f"{worst:.8f}")


def profile():
    cases = 0
    for w, theta, lam, beta in product((-1, 0, 1), (-3, -1, 0, 1, 3),
                                       (0, 0.5, 2, 5), (0.5, 1, 4)):
        A, p = exp(-w*w/2)/sqrt(pi), erfc(w/sqrt(2))/2
        h = [2.**(theta-j) for j in range(48)]
        c = [A*exp(-lam)*lam**j/(factorial(j)*v) for j, v in enumerate(h)]
        pool = [-expm1(-beta*v)*x for x, v in zip(c, h)]
        for row in (c, pool):
            assert abs(greedy(h, row, p)-scalar(h, row, p)) < 1e-13
        loss = greedy(h, c, p)-greedy(h, pool, p)
        # With beta*h[0]=32 a positive gap can be below 1e-13. Recompute
        # the allocations at high precision with the same normal inputs.
        with localcontext() as ctx:
            ctx.prec = 60
            hd = list(map(Decimal, h))
            cd = [Decimal(A)*Decimal(-lam).exp()*(Decimal(lam)**j if j else 1)
                  /(factorial(j)*v) for j, v in enumerate(hd)]
            pd = [x*(1-(-Decimal(beta)*v).exp()) for x, v in zip(cd, hd)]
            gap = greedy(hd, cd, Decimal(p))-greedy(hd, pd, Decimal(p))
            assert abs(loss-float(gap)) < 1e-13
            if pd[0] >= Decimal(p):
                assert gap == 0
            else:
                lower = min(cd[0]-pd[0], Decimal(p)-pd[0])*(hd[0]-hd[1])
                assert gap > 0 and gap+Decimal('1e-55') >= lower
        assert loss <= p/(beta*exp(1))+1e-13
        if lam == 0:
            exact = min(A, h[0]*p)-min(A*(-expm1(-beta*h[0])), h[0]*p)
            assert abs(loss-exact) < 1e-13
        cases += 1
    print("profile cases", cases, "groups per case", len(h))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    allocations()
    local()
    profile()
