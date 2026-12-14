"""Recognize twists by linear congruences. Exhaustive search is only an oracle."""

from itertools import product
from random import Random

from check_active import P, require
from check_profile import mul_mod
from check_reduced import best, scale
from check_transfer import remainder
from check_twist import change, replay
from check_windows import fixture

# Index the 16 roots in the F17 fixture by powers of 3.
ROOTS = [pow(3, i, P) for i in range(16)]
LABEL = {v: i for i, v in enumerate(ROOTS)}


def sites(depths):
    return product(*(range(0, 16, 16 >> d) for d in depths))


def solve(rows, depths):
    """Diagonalize modulo 16. Keep a column transformation to recover a witness."""
    n = len(depths)
    A = [list(row) for row in rows]
    V = [[int(i == j) for j in range(n)] for i in range(n)]
    x = [0] * n
    count = 1
    rank = 0
    for i in range(min(n, len(A))):
        pairs = (
            (A[j][l] & -A[j][l], j, l)
            for j in range(i, len(A))
            for l in range(i, n)
            if A[j][l]
        )
        power, j, l = min(pairs, default=(0, 0, 0))
        if not power:
            break
        A[i], A[j] = A[j], A[i]
        for row in A + V:
            row[i], row[l] = row[l], row[i]
        inv = pow(A[i][i] // power, -1, 16)
        A[i] = [v * inv % 16 for v in A[i]]
        for j in range(i + 1, len(A)):
            c = A[j][i] // power
            A[j] = [(u - c * v) % 16 for u, v in zip(A[j], A[i])]
        for l in range(i + 1, n):
            c = A[i][l] // power
            for row in A + V:
                row[l] = (row[l] - c * row[i]) % 16
        if A[i][-1] % power:
            return None, 0
        x[i] = A[i][-1] // power
        count *= power
        rank += 1
    if any(row[-1] for row in A[rank:]):
        return None, 0
    count *= 16 ** (n - rank)
    count //= 1 << (4 * n - sum(depths))
    e = tuple(
        sum(a * b for a, b in zip(row, x)) % (1 << d) for row, d in zip(V, depths)
    )
    return e, count


def recognize(depths, keep, polys, deadline=None):
    """Map site indices to reduced pivots. Deadline i requires scalar at 2^i."""
    require(
        len(depths) == len(keep)
        and all(0 <= b <= d <= 4 for b, d in zip(keep, depths)),
        "bad depths",
    )
    require(deadline is None or deadline >= 0, "invalid deadline")
    for x, f in polys.items():
        require(
            len(x) == len(depths)
            and all(0 <= a < 16 and a % (16 >> d) == 0 for a, d in zip(x, depths)),
            "invalid site",
        )
        require(
            all(j >= 0 and 0 < v < P for j, v in f.items()),
            "expected sparse nonzero coefficients",
        )
    rows = []
    leaders = {}
    common = None

    def equation(x, y, exponent, u, v):
        rows.append(
            [exponent * (a - b) % 16 for a, b in zip(x, y)]
            + [(LABEL[v] - LABEL[u]) % 16]
        )

    for x, f in polys.items():
        if not f or max(f) == 0:
            continue
        d = max(f)
        q = scale(f, pow(f[d], -1, P))
        key = tuple(a * (1 << (m - b)) % 16 for a, m, b in zip(x, depths, keep))
        y, p = leaders.setdefault(key, (x, q))
        if p.keys() != q.keys():
            return None, 0
        for j in q:
            if j < d and x != y:
                equation(x, y, d - j, q[j], p[j])
        if deadline is not None:
            z = remainder({1: 1}, q, P)
            for _ in range(deadline):
                z = mul_mod(z, z, q)
            if set(z) - {0}:
                return None, 0
            if common is None:
                common = (x, z)
            y, c = common
            if bool(c) != bool(z):
                return None, 0
            if c and x != y:
                equation(x, y, 1 << deadline, z[0], c[0])
    return solve(rows, depths)


def score(B, k, r, b, e, d, t):
    ell = max(1, (d - 1).bit_length())
    n = b + ell
    cut = n // 2
    base = 3 * best(1, B + r)[1] + best(k - r + 2, B + r)[1]
    high = 2 * sum(1 + ((e << i) % (1 << B)).bit_count() for i in range(r, k))
    high += ((e << k) % (1 << B)).bit_count()
    extra = sum(
        (1 << ((i + 1) // 2)) * ((e << i) % (1 << (B - b))).bit_count()
        for i in range(ell)
    )
    return base + high + t * (2 * ((1 << cut) - 1) + (1 << (n - cut)) - 1 + extra)


def choose(B, k, r, polys):
    """Minimum paid cost for the specific one-block schedule of check_twist."""
    d = max(max(q, default=0) for q in polys.values())
    require(1 <= r < k and 1 <= d <= 1 << r, "invalid maximum degree")
    choices = []
    for b in range(B + 1):
        for i in range(r, k + 1):
            e, count = recognize((B,), (b,), polys, i if i < k else None)
            if count:
                choices.append((score(B, k, r, b, e[0], d, i - r), b, e[0]))
    return min(choices)


def direct(depths, keep, polys, e, deadline):
    groups = {}
    values = set()
    for x, q in polys.items():
        if not q or max(q) == 0:
            continue
        u = ROOTS[sum(a * b for a, b in zip(e, x)) % 16]
        p = change(q, pow(u, -1, P))
        p = scale(p, pow(p[max(p)], -1, P))
        key = tuple(pow(ROOTS[a], 1 << (m - b), P) for a, m, b in zip(x, depths, keep))
        if p != groups.setdefault(key, p):
            return False
        if deadline is not None:
            f = remainder({1 << deadline: 1}, p, P)
            if set(f) - {0}:
                return False
            values.add(f.get(0, 0))
    return len(values) <= 1


def sample(depths, keep, rng):
    # Plant a twist, allow one-point perturbations and missing comparisons.
    e = [rng.randrange(1 << d) for d in depths]
    groups = {}
    polys = {}
    for x in sites(depths):
        key = tuple((a * (1 << (m - b))) % 16 for a, m, b in zip(x, depths, keep))
        if key not in groups:
            degree = rng.randint(1, 4)
            groups[key] = {degree: 1, 0: rng.randrange(1, P)}
        u = ROOTS[sum(a * b for a, b in zip(e, x)) % 16]
        q = scale(change(groups[key], u), rng.randrange(1, P))
        if any(x):
            q = rng.choice([q, q, q, {}, {0: 1}])
        polys[x] = q
    if rng.randrange(3) == 0:
        polys[rng.choice(list(polys))] = {1: 1, 0: 3}
    return polys


def main():
    rng = Random(641)
    cases = feasible = 0
    for depths in [(3,), (4,), (2, 2), (1, 3), (1, 1, 1), (2, 1, 2)]:
        for _ in range(20):
            keep = tuple(rng.randrange(m + 1) for m in depths)
            polys = sample(depths, keep, rng)
            for deadline in [None, 1, 2, 3, 4]:
                e, count = recognize(depths, keep, polys, deadline)
                expected = [
                    v
                    for v in product(*(range(1 << d) for d in depths))
                    if direct(depths, keep, polys, v, deadline)
                ]
                require(
                    count == len(expected) and (not count or e in expected),
                    "congruence mismatch",
                )
                cases += 1
                feasible += bool(count)
    print("comparisons", cases, "feasible", feasible)
    bad = {(0,): {1: 1, 0: 1}, (4,): {1: 1, 0: 1}, (8,): {1: 1, 0: 16}}
    require(not recognize((2,), (0,), bad)[1], "incompatible triple")
    for x in bad:
        require(
            recognize((2,), (0,), {y: q for y, q in bad.items() if y != x})[1],
            "pair failed",
        )

    trials = scripts = 0
    for B in range(1, 5):
        for k in [3, 5]:
            for b0 in [0, B // 2, B]:
                polys = sample((B,), (b0,), rng)
                qs = [polys[LABEL[x],] for x in range(1, P) if pow(x, 1 << B, P) == 1]
                _, fs = fixture(B, k, 2, 641, pivots=qs)
                options = []
                for b in range(B + 1):
                    for e in range(1 << B):
                        if direct((B,), (b,), polys, (e,), None):
                            cost, _ = replay(B, k, 2, b, e, qs, fs)
                            options.append(cost)
                            scripts += 1
                price, b, e = choose(B, k, 2, polys)
                require(
                    price == min(options) == replay(B, k, 2, b, e, qs, fs)[0],
                    "minimum mismatch",
                )
                trials += 1
    print("optima", trials, "candidate replays", scripts)


if __name__ == "__main__":
    main()
