"""Integer brackets for weighted Holder moments and finite width tests."""

from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import isqrt

from check_row_joins import lengths, norm
from check_row_products import data, require

SCALE = PRECISION = 10**14
PARAMETERS = [(1, 1, 1), (2, 1, 1), (2, 197, 200), (4, 197, 200)]


@lru_cache(None)
def correlation(m, upper):
    q = 1 << m
    w = []
    for v in data(m)[0]:
        a = v*SCALE**2
        b = isqrt(a)
        require(b*b <= a < (b+1)**2)
        w.append(b+int(upper and b*b < a))
    return [sum(w[i]*w[i-t] for i in range(q)) for t in range(q)]


def radical(c, k, upper):
    # Bracket PRECISION * c^(1/k) for k in {1,2,4}.
    n = c*PRECISION**k
    r = {1: n, 2: isqrt(n), 4: isqrt(isqrt(n))}[k]
    require(r**k <= n < (r+1)**k)
    return r+int(upper and r**k < n)


def changes(m, x):
    bits = [(x >> j) & 1 for j in range(m)]
    return sum(a != b for a, b in zip(bits, bits[1:]))


@lru_cache(None)
def factors(m, params, upper):
    k, a, b = params
    v = data(m)[0]
    N = [changes(m, x) for x in range(1 << m)]
    outer = [z*(b**n*a**(m-1-n))**k for z, n in zip(v, N)]
    inner = [z*a**n*b**(m-1-n) for z, n in zip(v, N)]
    power = [c*radical(c, k, upper) for c in correlation(m, upper)]
    values = [sum(z*power[y-t] for y, z in enumerate(inner))**k for t in range(1 << m)]
    den = (a*b)**(k*(m-1))*PRECISION**k*SCALE**(2*(k+1))
    return outer, values, den


@lru_cache(None)
def maximum(m, params, u, upper):
    q = 1 << m
    outer, values, den = factors(m, params, upper)
    args = [(u*x) % q for x in range(q)]
    scores = [sum(w*values[y+t-q] for w, y in zip(outer, args)) for t in range(q)]
    return Fraction(max(scores), den), Fraction(scores[0], den), Fraction(max(scores[1:]), den)


def joins(a, b, m, n):
    # All low/high shifts, both data words and both free correlation digits.
    q, r = 1 << m, 1 << n
    exact = (a, b) == (1, 1)
    e, g = lengths(a, b)
    if exact:
        g = 3
    G, factor = 1 << g, 28 if exact else 56
    low_inv, high_inv = pow(b, -1, q), pow(b, -1, r)
    count = 0

    def join(x, B, X):
        return x+q*(B+G*X)

    def good(x, B, X):
        return factor**2*norm(m+g+n, join(x, B, X)) >= norm(m, x)*norm(n, X)

    for x, X in product(range(q), range(r)):
        if exact:
            options = (2, 3, 4)
        else:
            residue = (-x*pow(q, -1, b)) % b
            ends = (0, (1 << e)-1)
            options = [residue+(i << e)+(j << (2*e)) for i, j in product(ends, repeat=2)]
        B = next(z for z in options if good(x, z, X))
        xx = join(x, B, X)
        require(changes(m+g+n, xx) >= changes(m, x)+changes(n, X))
        for y, Y in product(range(q), range(r)):
            D = next(z for z in (range(B, B+3) if exact else range(8)) if good(y, z, Y))
            yy = join(y, D, Y)
            require(changes(m+g+n, yy) <= changes(m, y)+changes(n, Y)+g+1)
            for t, T, i, I in product(range(q), range(r), range(q), range(r)):
                j = (i-y+t+a*x*low_inv) % q
                J = (I-Y+T+a*X*high_inv) % r
                s, rem = divmod(b*(y-t-i+j)-a*x, q)
                require(not rem and abs(s) <= abs(a)+2*b)
                d, rem = divmod(s-a*B, b)
                require(not rem)
                diff = D+d
                start = max(0, -diff)
                if not exact:
                    start = (start+7)//8*8
                V = next(z for z in range(start, min(start+8, G, G-diff))
                         if good(j, z, J) and good(i, z+diff, I))
                ii, jj = join(i, V+diff, I), join(j, V, J)
                require((b*(yy-join(t, 0, T)-ii+jj)-a*xx) % (q*G*r) == 0)
                count += 1
    require(count == (q*r)**4)
    return count


def check():
    joined = sum(joins(a, b, m, n) for a, b in ((1, 1), (-3, 1), (5, 3), (-3, 5))
                 for m, n in ((1, 2), (2, 1)))
    print(joined, "guarded word joins")
    profiles = splits = 0
    for m in range(2, 9):
        q = 1 << m
        for params in PARAMETERS:
            k, a, b = params
            lo, zero, _ = maximum(m, params, 1, False)
            hi, _, other = maximum(m, params, 1, True)
            require(other < zero == lo)
            require(lo > Fraction(3500, 141)**(m*(k+1)))
            profiles += q
            for u in range(3, q//2, 2):
                require(maximum(m, params, u, True)[0] < lo)
                profiles += q
            if m == 8:
                for factor in sorted({Fraction(1), Fraction(b, a)**k}):
                    limit = 1 << 42
                    lower = 0
                    while limit-lower > 1:
                        mid = (limit+lower)//2
                        if mid**(k+1) > hi*factor:
                            limit = mid
                        else:
                            lower = mid
                    require((limit-1)**(k+1) < lo*factor < hi*factor < limit**(k+1))
                    print(params, factor, "block root below", limit)
    print(profiles, "affine profiles up to sign")
    for m, n in product(range(1, 4), repeat=2):
        for params in PARAMETERS:
            k, a, b = params
            for u in range(1, 1 << (m+n), 2):
                hi = maximum(m+n, params, u, True)[0]
                lo1 = maximum(m, params, u % (1 << m), False)[0]
                lo2 = maximum(n, params, u % (1 << n), False)[0]
                require(hi <= Fraction(b, a)**k*lo1*lo2)
                splits += 1
    print(splits, "two-width comparisons")


if __name__ == "__main__":
    check()
