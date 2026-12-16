"""Small instances of the Fourier reduction for shifted cycles."""

from functools import lru_cache
from itertools import product

from check_row_products import SCALE, correlation, data, matrices, require


def trace(A):
    return sum(row[y] for y, row in enumerate(A))


def multiply(A, B):
    cols = list(zip(*B))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in A]


@lru_cache(None)
def maxima(m, k, u, upper):
    q = 1 << m
    c = correlation(m, upper)
    v = data(m)[0]
    b = [r*r+s*s for _, r, _, s in matrices(m)]
    require(all(v[i] == b[i]+b[(i+1) % q] for i in range(q)))

    def family(weights):
        return [[[weights[x]*c[(x+u*y+t) % q] for x in range(q)] for y in range(q)]
                for t in range(q)]

    def profiles(weights):
        rows = family(weights)
        def terms(depth, A):
            if depth:
                for B in rows:
                    yield from terms(depth-1, multiply(A, B))
            else:
                yield trace(A)
        values = [v for A in rows for v in terms(k-1, A)]
        require(len(values) == q**k)
        return values

    basic = profiles(b)
    require(max(basic) == basic[0])
    full = profiles(v)
    require(basic[0] <= full[0] <= max(full) <= (1 << k)*basic[0])
    return max(full), full[0]


def row_bounds(m, u):
    q = 1 << m
    v, c = data(m)[0], correlation(m, True)
    targets = [sum(v[x]*c[(u*x+t) % q] for x in range(q)) for t in range(q)]
    high = max(targets)
    cutoff = (high+min(targets))//2
    count = sum(t > cutoff for t in targets)
    for shifts in (list(range(q)), [(-u*y) % q for y in range(q)]):
        require(sorted(shifts) == list(range(q)))
        for t in shifts:
            two = sum(v[x]*c[(u*x+t) % q]*targets[shifts[x]] for x in range(q))
            require(two <= high*(count*max(v)*max(c)+cutoff))
    return 2*q


def check():
    tested = sum(row_bounds(m, u) for m in range(1, 7) for u in range(1, 1 << m, 2))
    print(tested, "two-step row bounds")
    cases = signs = 0
    for m in range(1, 5):
        q = 1 << m
        for k in range(1, 5):
            if m*k > 8:
                continue
            for u in range(1, q, 2):
                for upper in (False, True):
                    value = maxima(m, k, u, upper)[0]
                    cases += q**k
                    if k % 2 == 0:
                        require(value == maxima(m, k, q-u, upper)[0])
                        signs += 1
    print(cases, "shift profiles per weight family,", signs, "even sign checks")
    count = 0
    for m, n, k in product(range(1, 4), repeat=3):
        if m+n > 4 or (m+n)*k > 8:
            continue
        for u in range(1, 1 << (m+n), 2):
            long = maxima(m+n, k, u, True)[0]
            left = maxima(m, k, u % (1 << m), False)[0]
            right = maxima(n, k, u % (1 << n), False)[0]
            require(long*SCALE**(2*k) <= left*right)
            count += 1
    print(count, "two-width comparisons")


if __name__ == "__main__":
    check()
