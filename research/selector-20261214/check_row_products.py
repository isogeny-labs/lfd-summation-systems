"""Finite exact checks for the row matrices H_m(a,b).

Bracket each W by integers divided by SCALE, so H has denominator
SCALE**2. These are small examples, not a floating-point spectral test.
"""

from collections import Counter
from functools import lru_cache
from itertools import product
from math import isqrt


SCALE = 10**6
ODD = (1, 3, 5)
LENGTHS = (1, 2, 3)


def require(condition):
    if not condition:
        raise ArithmeticError("row product check failed")


@lru_cache(None)
def matrices(m):
    # The low digit acts first on columns, hence it multiplies on the right.
    if not m:
        return ((1, 0, 0, 1),)
    out = []
    for a, b, c, d in matrices(m-1):
        out.append((a+b, -2*b, c+d, -2*d))
        out.append((-2*a, a+b, -2*c, c+d))
    return tuple(out)


@lru_cache(None)
def data(m):
    v = tuple(sum(z*z for z in mat) for mat in matrices(m))
    low = tuple(isqrt(x*SCALE**2) for x in v)
    high = tuple(t + (t*t < x*SCALE**2) for x, t in zip(v, low))
    for i, x in enumerate(v):
        require(low[i]**2 <= x*SCALE**2 <= high[i]**2)
        require(x == v[-1-i] and x <= 6*v[i-1] and v[i-1] <= 6*x)
        require(x <= 6*v[-i] and v[-i] <= 6*x)
    return v, low, high


@lru_cache(None)
def correlation(m, upper):
    q = 1 << m
    w = data(m)[2 if upper else 1]
    c = tuple(sum(w[j]*w[(j+t) % q] for j in range(q)) for t in range(q))
    for t in range(q):
        require(c[t] == c[-t])
        # Fold the two nonperiodic correlations, with disjoint index sets.
        require(c[t] == sum(w[i]*w[i+t] for i in range(q-t)) +
                sum(w[i]*w[i+q-t] for i in range(t)))
    return c


def carries(a, b):
    limit = abs(a)+2*b
    return range(-limit, limit+1)


@lru_cache(None)
def rows(m, a, b, upper):
    q = 1 << m
    inv = pow(b, -1, q)
    v = data(m)[0]
    c = correlation(m, upper)
    return tuple(tuple(v[x]*sum(c[(x+(a*y+t)*inv) % q] for t in carries(a, b))
                       for x in range(q)) for y in range(q))


def words(m, n):
    # On these grids the brackets are even tight enough to compare
    # an upper long-word value to a product of lower short-word values.
    q = 1 << m
    for i, (a, b, c, d) in enumerate(matrices(m)):
        for j, (e, f, g, h) in enumerate(matrices(n)):
            k = i+q*j
            require(matrices(m+n)[k] == (e*a+f*c, e*b+f*d, g*a+h*c, g*b+h*d))
            require(data(m+n)[0][k] <= data(m)[0][i]*data(n)[0][j])
            require(SCALE*data(m+n)[2][k] <= data(m)[1][i]*data(n)[1][j])


def tensor(m, n, a, b):
    q, r = 1 << m, 1 << n
    high_inv = pow(b, -1, r)
    v, low, _ = data(m)
    V = data(n)[0]
    small, large = rows(m, a, b, False), rows(n, a, b, False)
    full = rows(m+n, a, b, True)
    c = correlation(n, False)
    shifts = entries = 0
    for y, x in product(range(q), repeat=2):
        # Enumerate both low digits independently. Keep their actual
        # outgoing carry instead of reducing it modulo the high radix.
        split = Counter()
        for t, i, j in product(carries(a, b), range(q), range(q)):
            s, rem = divmod(a*y+t+b*(x-i+j), q)
            if rem:
                continue
            require(s in carries(a, b))
            split[s] += low[i]*low[j]
            shifts += 1
        require(v[x]*sum(split.values()) == small[y][x])
        for Y, X in product(range(r), repeat=2):
            unfolded = v[x]*V[X]*sum(z*c[(X+(a*Y+s)*high_inv) % r]
                                      for s, z in split.items())
            require(SCALE**2*full[y+q*Y][x+q*X] <= unfolded <= small[y][x]*large[Y][X])
            entries += 1
    require(shifts == q**3*len(carries(a, b)))
    return shifts, entries


def signs(m, a, b):
    # For P:x -> -x, H_- = P H_+ and H_- <= 6 H_+ P.
    # Flipping the intermediate index bounds the square in both directions.
    q = 1 << m
    v = data(m)[0]
    for upper in (False, True):
        pos, neg = rows(m, a, b, upper), rows(m, -a, b, upper)
        for y, x in product(range(q), repeat=2):
            require(neg[y][x] == pos[-y][x])
            require(v[-x]*neg[y][x] == v[x]*pos[y][-x])
            require(neg[y][x] <= 6*pos[y][-x] and pos[y][x] <= 6*neg[y][-x])
            if m <= 3:
                p = sum(pos[y][j]*pos[j][x] for j in range(q))
                n = sum(neg[y][j]*neg[j][x] for j in range(q))
                require(n <= 6*p and p <= 6*n)
    return 2*q*q


def check():
    shifts = entries = signed = 0
    for m, n in product(LENGTHS, repeat=2):
        words(m, n)
        for a, b in product(ODD, repeat=2):
            for sign in (-1, 1):
                count, pairs = tensor(m, n, sign*a, b)
                shifts += count
                entries += pairs
    for m, a, b in product(range(1, 2*max(LENGTHS)+1), ODD, ODD):
        signed += signs(m, a, b)
    require((shifts, entries, signed) == (599184, 127008, 98280))
    print(shifts, "low shifts,", entries, "tensor entries,", signed, "signed comparisons")


if __name__ == "__main__":
    check()
