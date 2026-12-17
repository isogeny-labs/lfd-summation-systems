"""Exact real dilation, carry and two-width checks for the endpoint rows."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import ceil, floor

from check_row_products import SCALE, correlation, data, require


def check_carries(m, t):
    a, b = t.numerator, t.denominator
    q = 1 << m
    carries = range(min(a, 0)-b+1, max(a, 0)+2*b)
    weights = data(m)[2]
    C = correlation(m, True)
    D = {b*d: sum(weights[i]*weights[i-d] for i in range(q) if 0 <= i-d < q)
         for d in range(1-q, q)}
    layers = defaultdict(lambda: defaultdict(list))
    for x, s in product(range(q), carries):
        h, r = divmod(a*x+s, b)
        layers[r][h-floor(t*x)].append((x, a*x+s))
    for parts in layers.values():
        require(len(parts) <= ceil(abs(t))+4)
        for group in parts.values():
            require(len({x for x, _ in group}) == len(group))
            for (x, h), (y, k) in product(group, repeat=2):
                diff = floor(t*x)-floor(t*y)
                require(h-k == b*diff and D.get(h-k, 0) <= C[diff % q])

    # G*G blocks with the outer W factors suppressed.
    for d, s in product(range(1-q, q), carries):
        require(sum(D.get(q*(s-u)-b*d, 0) for u in carries) <= C[d % q])
    # Group direct word choices by their next carry, then check the
    # unwrapped cross Gram entry against the sum in every group.
    count = 0
    for x, y, s in product(range(q), range(q), carries):
        sums = defaultdict(int)
        for i in range(q):
            j = (i-y-(a*x+s)*pow(b, -1, q)) % q
            u, rem = divmod(a*x+s+b*(y-i+j), q)
            require(not rem and u in carries)
            sums[u] += weights[i]*weights[j]
            count += 1
        for u in carries:
            require(sums[u] == D.get(a*x+s-q*u+b*y, 0))
    return count


def check_split(m, n, t):
    q, r, B = 1 << m, 1 << n, ceil(abs(t))
    low, high = data(m)[1], correlation(n, False)
    full = correlation(m+n, True)
    for X, Y in product(range(r), repeat=2):
        fx, fy = floor(t*X), floor(t*Y)
        def local(x, X):
            p = floor(t*(x+q*X))-q*floor(t*X)
            require(p-floor(t*x)-floor(q*(t*X-floor(t*X))) in (0, 1))
            return p

        for x, y in product(range(q), repeat=2):
            d = local(x, X)-local(y, Y)
            total = 0
            for i in range(q):
                j = (i-d) % q
                offset, rem = divmod(d-i+j, q)
                require(not rem and abs(offset) <= B+2)
                total += low[i]*low[j]*high[(fx-fy+offset) % r]
            require(full[(q*(fx-fy)+d) % (q*r)]*SCALE**2 <= total)
    return (q*r)**2


def check():
    odd = [Fraction(a, b) for a in (-5, -2, -1, 1, 2, 5) for b in (1, 3)]
    count = sum(check_carries(m, t) for m in range(1, 5) for t in odd)
    print(count, "carry branches and both Gram families checked")
    slopes = odd + [Fraction(1, 2), Fraction(-3, 4), Fraction(99, 100), Fraction(101, 100)]
    pairs = sum(check_split(m, n, t) for m, n in product(range(1, 4), repeat=2) for t in slopes)
    print(pairs, "real dilation splits checked")
    checks = 0
    for t in odd:
        a, b = t.numerator, t.denominator
        for m in range(1, 7):
            q = 1 << m
            u = a*pow(b, -1, q)
            C = correlation(m, False)
            for x, y in product(range(q), repeat=2):
                if (x-y) % b == 0:
                    require(C[(u*(x-y)) % q] == C[(floor(t*x)-floor(t*y)) % q])
                    checks += 1
    print(checks, "matching rational entries")


if __name__ == "__main__":
    check()
