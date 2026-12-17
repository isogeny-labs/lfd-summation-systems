"""Exact cyclic trace, independent digit-carry expansion and trace bounds."""

from functools import lru_cache
from itertools import product

from check_row_joins import combine, norm
from check_row_products import SCALE, correlation, data, require


@lru_cache(None)
def traces(m, h, upper):
    # K is similar to C diag(v). Numerators have scale SCALE^(2h).
    v = data(m)[0]
    c = correlation(m, upper)
    q = 1 << m
    P = [[c[x-y]*v[x] for x in range(q)] for y in range(q)]
    A = P
    for _ in range(1, h):
        cols = list(zip(*P))
        A = [[sum(x*y for x, y in zip(a, b)) for b in cols] for a in A]
    return sum(A[i][i] for i in range(q))


def expand(m, h):
    q = 1 << m
    v, low, high = data(m)
    numbers = [0, 0]
    count = 0
    for X in product(range(q), repeat=h):
        for I in product(range(q), repeat=h):
            total = [1, 1]
            for j in range(h):
                J = carry = 0
                for b in range(m):
                    x, y, i = ((u >> b) & 1 for u in (X[j], X[j-1], I[j]))
                    t = carry-i+x-y
                    digit = t % 2
                    J |= digit << b
                    carry = (t+digit)//2
                    require(-1 <= carry <= 1)
                require(carry*q == X[j]-X[j-1]-I[j]+J)
                for side, w in enumerate((low, high)):
                    total[side] *= v[X[j]]*w[I[j]]*w[J]
            count += 1
            for side in (0, 1):
                numbers[side] += total[side]
    require(count == q**(2*h))
    require(numbers == [traces(m, h, side) for side in (False, True)])
    return count


def cycles(m, h):
    q = 1 << m
    for x in product(range(q), repeat=h):
        for i in product(range(q), repeat=h):
            yield tuple((i[t], (i[t]-x[t]+x[t-1]) % q, x[t]) for t in range(h))


def joins(m, n, h):
    q, length = 1 << m, m+3+n
    seen = set()
    for low, high in product(cycles(m, h), cycles(n, h)):
        def good(t, slot, digit):
            a, b = low[t][slot], high[t][slot]
            word = a + q*(digit+8*b)
            return 28**2*norm(length, word) >= norm(m, a)*norm(n, b)

        guards = [next(b for b in range(3) if good(t, 2, b)) for t in range(h)]
        result = []
        for t, (i, j, x) in enumerate(low):
            s, rem = divmod(x-low[t-1][2]-i+j, q)
            require(rem == 0 and abs(s) <= 1)
            diff = guards[t]-guards[t-1]+s
            require(abs(diff) <= 3)
            v = next(d for d in range(8) if 0 <= d+diff < 8
                     and good(t, 1, d) and good(t, 0, d+diff))
            result.append(combine(low[t], (v+diff, v, guards[t]), high[t], m, 3))
        for t, (i, j, x) in enumerate(result):
            require((x-result[t-1][2]-i+j) % (1 << length) == 0)
        seen.add(tuple(result))
    require(len(seen) == 1 << (2*h*(m+n)))
    return len(seen)


def check():
    paths = sum(expand(m, h) for m in range(1, 5) for h in range(1, 5) if m*h <= 8)
    print(paths, "cyclic word paths matched both integer traces")
    joined = sum(joins(m, n, h) for m, n, h in product(range(1, 4), repeat=3)
                 if (m+n)*h <= 6)
    print(joined, "injective cyclic joins passed")
    pairs = 0
    for m, n, h in product(range(1, 4), range(1, 4), range(1, 6)):
        require(traces(m+n, h, True)*SCALE**(2*h) <=
                traces(m, h, False)*traces(n, h, False))
        pairs += 1
    print(pairs, "two-width trace comparisons passed")
    d, b = 1, 0
    for m in range(1, 7):
        d, b = 6*d+2*b, -4*d-4*b
        require(sum(data(m)[0]) == 2*d)
        require(traces(m, 1, False) <= (2*d*SCALE)**2 <= traces(m, 1, True))
        for upper in (False, True):
            seq = [1 << m]+[traces(m, h, upper) for h in range(1, 6)]
            for h in range(1, 5):
                require(seq[h+1]*seq[h-1] >= seq[h]**2)
                require(seq[h+1]**h <= seq[h]**(h+1))
    print("first trace recurrence and moment inequalities passed")


if __name__ == "__main__":
    check()
