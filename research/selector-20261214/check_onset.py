"""Check sharp scalar onset via Frobenius orbits and actual polynomial remainders."""

from itertools import combinations, product

from check_transfer import gcd, remainder, require


def v2(n):
    return (n & -n).bit_length() - 1


def orbits(size, Q):
    """Labels of roots of unity are discrete indices in a formal cyclic group."""
    todo = set(range(size))
    out = []
    while todo:
        x = min(todo)
        cycle = []
        while x in todo:
            todo.remove(x)
            cycle.append(x)
            x = x * Q % size
        out.append(cycle)
    return out


def steps(labels, k, r):
    for i in range(r, k + 1):
        if len({(x << i) % (1 << k) for x in labels}) <= 1:
            return i - r
    raise ValueError("all labels agree after wrap")


def single(Q, k, r):
    a = v2(Q - 1)
    top = min(k, v2(pow(Q, 1 << r) - 1))
    below = min(k, v2(pow(Q, 1 << (r - 1)) - 1))
    return max(0, below - r, top - a - r)


def multiple(Q, k, r, u):
    return min(k - r, v2(Q * Q - 1) - 1 + v2(u))


def verify(Q, k, r, depth):
    N, L = 1 << k, 1 << r
    roots = orbits(N, Q)
    if not depth:
        # A pair witnesses the order of any subset of a cyclic 2-group.
        choices = [c for c in roots if len(c) <= L]
        choices.extend(x + y for x, y in combinations(roots, 2) if len(x) + len(y) <= L)
        actual = max(steps(group, k, r) for group in choices)
        expected = single(Q, k, r)
    else:
        base = orbits(1 << depth, Q)
        u = max(map(len, base))
        # Enumerate every possible root on every orbit of base points.
        labels = set()
        for length in set(map(len, base)):
            for orbit in orbits(N, pow(Q, length, N)):
                if len(orbit) <= L:
                    labels.update(orbit)
        actual = steps(labels, k, r)
        expected = multiple(Q, k, r, u)
        # Attain the bound with a single orbit and a spare rational point.
        orbit = next(c for c in base if len(c) == u and 0 not in c)
        primitive = N >> (r + expected)
        factor = next(c for c in orbits(N, pow(Q, u, N)) if primitive in c)
        require(len(factor) <= L, "factor too large")
        family = {i: {0} for i in range(1 << depth)}
        for j, z in enumerate(orbit):
            family[z] = {x * pow(Q, j, N) % N for x in factor}
        for z, roots_at_z in family.items():
            require(
                {x * Q % N for x in roots_at_z} == family[z * Q % len(family)],
                "descent",
            )
        require(steps(set.union(*family.values()), k, r) == expected, "witness")
    require(actual == expected, (Q, k, r, depth, actual, expected))


def direct():
    """All monic grid divisors of degree at most L on tiny single fibres."""
    tested = 0
    for p in (3, 5, 7):
        for k, r in [(2, 1), (3, 1), (3, 2), (4, 2)]:
            N = 1 << k
            worst = 0
            for d in range(1, (1 << r) + 1):
                for coeff in product(range(p), repeat=d):
                    f = {j: c for j, c in enumerate((*coeff, 1)) if c}
                    if gcd(f, N, p) != f:
                        continue
                    tested += 1
                    t = next(
                        i - r
                        for i in range(r, k + 1)
                        if max(remainder({1 << i: 1}, f, p), default=0) == 0
                    )
                    worst = max(worst, t)
            require(worst == single(p, k, r), "ordinary polynomial mismatch")
    return tested


def main():
    n = 0
    for Q in [3, 5, 7, 9, 11, 13, 17, 25, 27, 31, 41, 81]:
        for k in range(2, 9):
            for r in range(1, k):
                for depth in range(7):
                    verify(Q, k, r, depth)
                    n += 1
    print("orbit cases", n, "ordinary divisors", direct())


if __name__ == "__main__":
    main()
