"""Exact replay for the enlarged ordinary-degree range, including grid wrap."""

from collections import Counter
from itertools import product
from random import Random

from check_transfer import add, gcd, reduce_by, remainder, require, shift


def rank(rows, p):
    basis = {}
    for row in rows:
        row = reduce_by(basis, row, p)
        if row:
            pivot = max(row)
            basis[pivot] = add({}, pow(row[pivot], -1, p), row, p)
    return len(basis)


def replay(q, p, k, r):
    d = max(q)
    require(1 <= r < k and 1 <= d <= (2 << r) - 2 and q[d] == 1, "bad input")
    n = 1 << k
    h = d.bit_length() - 1
    low = 1 << h
    support = set(range(d)) | {((1 << i) + j) % n for i in range(k) for j in range(d)}
    width = min(n, 2 * low + (k - h - 1) * d)
    require(len(support) == width, "wrong support count")
    require(all(e.bit_count() <= r + 1 for e in support), "oversized support")

    # Ordinary remainders are computed independently of the cyclic shifts.
    rem = [{0: 1}]
    for _ in range(n + d - 1):
        rem.append(remainder({e + 1: c for e, c in rem[-1].items()}, q, p))
    rows = {e: {} for e in range(d)}
    rows[d] = q
    charges = 0

    def derive(e, bit):
        nonlocal charges
        if e in rows:
            return
        require(bit in bits, "not a chain coordinate")
        source = e - bit
        row = shift(rows[source], bit, n, r + 1)
        charges += 1
        require(row.keys() <= support, "raw product outside support")
        for j, c in rem[source].items():
            add(row, c, rows[bit + j], p)
        expected = add({e % n: 1}, -1, rem[e], p)
        require(row == expected and row.keys() <= support, "wrong correction")
        rows[e] = row

    bits = {1 << i for i in range(k)}
    for e in range(d + 1, low + d):
        derive(e, 2 if h == r and e == 2 * low else 1)
    for i in range(h, k):
        step = 1 << i
        derive(2 * step, step)
        for j in range(1, d):
            derive(2 * step + j, j & -j)

    require(rows.keys() == support | set(range(n, n + d)), "missing exponent")
    require(charges == width - 1, "wrong product count")
    s = max(gcd(q, n, p))
    require(rank((rows[n + j] for j in range(d)), p) == d - s, "terminal rank")
    require(rank(rows.values(), p) == width - s, "restricted rank")
    return "unit" if s == 0 else "divisor" if s == d else "partial"


def cases():
    for d in range(1, 7):
        for c in product(range(3), repeat=d):
            q = {j: a for j, a in enumerate((*c, 1)) if a}
            for k in (3, 5):
                yield q, 3, k, 2
    rng = Random(641)
    for r in range(1, 6):
        for d in range(1, (2 << r) - 1):
            for k in (r + 1, r + 3):
                yield {d: 1, 0: 256}, 257, k, r
                c = [rng.randrange(257) for _ in range(d)]
                yield {j: a for j, a in enumerate((*c, 1)) if a}, 257, k, r


def boundary(r):
    # A monomial unit of weight r+1 generates only its line at budget r+1.
    e = (2 << r) - 1
    n = 2 << r
    q = {e: 1}
    require(gcd(q, n, 3) == {0: 1} and e.bit_count() == r + 1, "bad witness")
    for i in range(r + 1):
        try:
            shift(q, 1 << i, n, r + 1)
        except ValueError as error:
            require(str(error) == "illegal product", "unexpected exception")
        else:
            raise ValueError("saturated multiplication accepted")


if __name__ == "__main__":
    counts = Counter()
    extended = wrap = 0
    for poly, prime, depth, budget in cases():
        counts[replay(poly, prime, depth, budget)] += 1
        extended += max(poly) > 1 << budget
        wrap += max(poly) > 1 << (depth - 1)
    for exponent in range(1, 9):
        boundary(exponent)
    print("verified", sum(counts.values()), dict(counts))
    print("extended", extended, "wrapped intervals", wrap, "boundary witnesses", 8)
