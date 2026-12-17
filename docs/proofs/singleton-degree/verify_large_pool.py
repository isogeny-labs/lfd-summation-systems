"""Finite checks and an integer enclosure for large-pool.md. Python 3.10+."""
from fractions import Fraction as Q
from functools import lru_cache
from math import exp, expm1, factorial, isclose


def lower():
    # Charge all remaining replacement budget at price 2^-6 after five groups.
    q, x = Q(113, 200), Q(31, 100)

    def low(t):
        return sum((-t)**i/factorial(i) for i in range(62))

    val = sum(q**i*(2**i-Q(1, 64))*low(x*2**i) for i in range(6))
    val -= sum((Q(1, 2**l)-Q(1, 64))*(1-low(x/2**l))/q**l
               for l in range(1, 6))
    val *= (1-q)*x
    assert val > Q(2175, 10000)
    print("rational lower bound above 0.2175")


# All cell coordinates and intermediate bounds use the same binary scale.
S = 1 << 96
DEPTH = 35
J = 12


def up(a, b):
    return (a+b-1)//b


@lru_cache(maxsize=4096)
def ladder(x):
    # Enclose exp(-x * 2^i), -J <= i <= 21, by repeated squaring.
    # Start at z=x * 2^(-J-DEPTH) with 1-z <= exp(-z) <= 1/(1+z).
    den = 1 << (J+DEPTH)
    lo = S-up(x, den)
    hi = up(S*S*den, S*den+x)
    steps = []
    for i in range(-DEPTH, J+22):
        if i >= 0:
            steps.append((lo, hi))
        lo = lo*lo//S
        hi = up(hi*hi, S)
    return steps


def upper(a, b, c, d):
    # Rectangle [a,b] times [c,d]. Return an upper bound for G, scaled by S.
    cl, dl = ladder(c), ladder(d)
    low, high = S-b, S-a
    loss = S >> 58  # tail starting at c * 2^i >= 64
    left = 0
    for i in range(22):
        if c << i >= 64*S:
            break
        loss += up(high*(d << i)*cl[J+i][1], S*S)
        left += low*dl[J+i][0]//S
        low = low*a//S
        high = up(high*b, S)
    factor = S-b
    replacement = 0
    for l in range(1, J+1):
        factor = factor*S//b
        take = min(left, factor*(S-cl[J-l][1])//S)
        replacement += take >> l
        left -= take
        if not left:
            break
    return loss-c*replacement//S


def cover():
    # Start with dyadic x strips, then bisect both coordinates as needed.
    todo = [(0, S, S*2 >> i, S*4 >> i) for i in range(17)]
    tested = 0
    while todo:
        a, b, c, d = todo.pop()
        tested += 1
        if 10000*upper(a, b, c, d) < 2176*S:
            continue
        mid, half = (a+b)//2, (c+d)//2
        assert a < mid < b and c < half < d
        for q1, q2 in [(a, mid), (mid, b)]:
            for x1, x2 in [(c, half), (half, d)]:
                todo.append((q1, q2, x1, x2))
    print("upper bound below 0.2176 rectangles tested", tested)


def replacement(d, caps):
    val = 0.
    for l, cap in enumerate(caps, start=1):
        spent = min(d, cap)
        val += spent*2**(-l)
        d -= spent
    return val, d


def finite():
    # Compare direct value differences with (2) for finite mass lists.
    from verify_critical import greedy
    n = 24
    costs = [2**j for j in range(n)]
    values = [1/c for c in costs]
    cases = slack = partial = 0
    for lam in (.25, 2., 10., 15.):
        pi = [exp(-lam)*lam**j/factorial(j) for j in range(n)]
        raw = [p*c for p, c in zip(pi, costs)]
        ends = [0.]+[sum(raw[:i+1]) for i in range(n)]
        for T in (1., 2., 5., 30., 100.):
            def gap(s):
                pool = [-v*expm1(-T*s/c) for v, c in zip(raw, costs)]
                return T*(greedy(values, raw, s)-greedy(values, pool, s))

            for m in range(n):
                u, s = ends[m:m+2]
                x = T*s/2**m
                left = sum(raw[j]*exp(-T*s/costs[j]) for j in range(m+1))/s
                loss = T*sum(pi[j]*exp(-T*s/costs[j]) for j in range(m+1))
                caps = [-raw[j]*expm1(-T*s/costs[j])/s for j in range(m+1, n)]
                val, tail = replacement(left, caps)
                slack += tail > 1e-10
                partial += 1e-10 < left < sum(caps)-1e-10
                assert isclose(gap(s), loss-x*val, abs_tol=2e-12)
                for f in (.25, .5, .75):
                    assert gap(u+f*(s-u)) <= (1-f)*gap(u)+f*gap(s)+2e-12
                cases += 1
    assert slack and partial
    print("breakpoints", cases, "positive slack", slack, "interior budgets", partial)


def local(q, x, m=None):
    # Ratios avoid tiny Poisson probabilities even at large m.
    w = [1.]
    for i in range(160):
        w.append(w[-1]*q*(1-i/m if m else 1))
    z = sum(w)
    left = loss = 0.
    for i, raw in enumerate(w):
        miss = raw*exp(-x*2**i)/z
        left += miss
        loss += x*2**i*miss
    ratio = 1/z
    caps = []
    for l in range(1, 55):
        ratio /= q*(1+l/m if m else 1)
        caps.append(-ratio*expm1(-x*2**(-l)))
    return loss-x*replacement(left, caps)[0]


def limits():
    for m in (1000, 1000000):
        err = max(abs(local(q, x, m)-local(q, x))
                  for q in (.25, .5, .565, .75) for x in (.1, .31, 1.))
        assert err < 10/m
        print("moving cutoff", m, "largest difference", format(err, ".9f"))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    finite()
    limits()
    lower()
    cover()
