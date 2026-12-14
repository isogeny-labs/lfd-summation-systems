"""Verify the stage formula against all possible terminal representatives."""

from itertools import product

from check_active import P, require
from check_columns import replay
from check_transfer import add, remainder
from check_windows import exact, fixture, mul
from stages import backward, multiply, ranks, residues


def monic_gcd(p, u, prime):
    while u:
        p, u = u, remainder(p, u, prime)
    return add({}, pow(p[max(p)], -1, prime), p, prime)


def divide(p, g, prime):
    f = p.copy()
    out = {}
    while f:
        j = max(f) - max(g)
        require(j >= 0, "not divisible")
        out[j] = f[max(f)]
        add(f, -out[j], {i + j: v for i, v in g.items()}, prime)
    return out


def polys(n, prime):
    for v in product(range(prime), repeat=n):
        yield {j: c for j, c in enumerate(v) if c}


def main():
    pivots = valid = classes = 0
    for prime, limit in [(3, 4), (5, 3)]:
        for d in range(1, limit + 1):
            for f in polys(d, prime):
                p = {**f, d: 1}
                terminal = add({0: 1}, -1, residues(p, 5, prime)[5], prime)
                observed = {}
                for u in polys(d, prime):
                    if multiply(terminal, add(u.copy(), -1, {0: 1}, prime), p, prime):
                        continue
                    valid += 1
                    g = monic_gcd(p, u, prime)
                    key = tuple(sorted(g.items()))
                    price = sum(map(len, backward(p, 5, 2, u, prime).values()))
                    observed[key] = min(observed.get(key, price), price)
                for key, best in observed.items():
                    g = dict(key)
                    require(
                        best
                        == sum(ranks(g, divide(p, g, prime), 5, 2, prime).values()),
                        "minimum mismatch",
                    )
                classes += len(observed)
                pivots += 1
    print("pivots", pivots, "valid lifts", valid, "divisor classes", classes)

    g = mul({1: 1, 0: P - 1}, mul({2: 1, 0: P - 3}, {4: 1, 0: P - 3}))
    p = mul({1: 1}, g)
    qs = [p, p]
    _, fs = fixture(1, 6, 3, 641, pivots=qs)
    counts = [replay(1, 6, 3, 0, qs, fs, divisor=v)[1] for v in (None, {0: 1}, g)]
    require(counts == [24, 7, 6], "mixed example")
    require(exact(p, g) == {1: 1}, "mixed pivot")
    print("mixed case full, ordinary lift, CRT", counts)


if __name__ == "__main__":
    main()
