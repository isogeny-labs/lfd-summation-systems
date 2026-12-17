"""Exact finite checks for ordered.md. Python 3.10+ and verify_abundance."""
from collections import Counter
from itertools import product, permutations
from math import isqrt
from verify_abundance import Field, gaussian, rank, span, subspaces


def curves(F, b, A):
    q, sq = F.q, F.sq
    mul = [[F.mul(x, y) for y in range(q)] for x in range(q)]
    inv = [0]+[F.inv(x) for x in range(1, q)]
    ys = {}
    for x in range(q):
        rhs = mul[sq[x]][x] ^ mul[A][sq[x]] ^ b
        ys[x] = [y for y in range(q) if sq[y] ^ mul[x][y] == rhs]
    targets = [c for c in range(1, q) if ys[c]]
    assert abs(2*len(targets)+1-q) <= 2*isqrt(q)
    solutions = {c: [] for c in targets}
    tr = Counter()
    for x, y in product(range(q), repeat=2):
        xy = mul[x][y]
        found = {c for c in targets
                 if sq[xy] ^ mul[c][xy] ^ mul[sq[c]][sq[x ^ y]] ^ b == 0}
        if x != y:
            reached = set()
            for u, v in product(ys[x], ys[y]):
                slope = mul[u ^ v][inv[x ^ y]]
                reached.add(sq[slope] ^ slope ^ x ^ y ^ A)
            assert found == reached-{0}
        for c in found:
            assert ys[x] and ys[y]
            tau = int(mul[b][inv[sq[c]]] not in F.solve)
            assert tau == int(x ^ y not in F.solve)
            solutions[c].append((x, y))
            tr[tau] += 1
    assert all(abs(len(p)+1-q) <= 2*isqrt(q) for p in solutions.values())
    assert set(tr) == {0, 1}
    print("curve", b, A, "rational targets", len(targets),
          "ordered points by trace", sorted(tr.items()))
    return solutions


def collisions(solutions, seed, reps):
    # Exhaust all binary affine maps with a seed shift for selected offset pairs.
    maps = list(permutations((1, 2, 3), 2))
    def apply(i, x, y):
        return (x if i & 1 else 0) ^ (y if i & 2 else 0)
    colors = [(c, a, b) for c in list(solutions)[:3] for a, b in reps]
    translated = {(c, a, b): {(x ^ a, y ^ b) for x, y in solutions[c]}
                  for c, a, b in colors}
    tested = equal = 0
    for key, points in translated.items():
        c, a, b = key
        for (i, j), u, v in product(maps, seed, seed):
            image = {(apply(i, x, y) ^ u, apply(j, x, y) ^ v) for x, y in points}
            for (d, g, h), other in translated.items():
                expected = c == d and ((i, j) == (1, 2) and (a ^ u, b ^ v) == (g, h)
                                      or (i, j) == (2, 1) and (b ^ u, a ^ v) == (g, h))
                if expected:
                    assert image == other
                    equal += 1
                else:
                    assert len(image & other) <= 16
                tested += 1
    print("affine comparisons", tested, "equivalences", equal)


def histogram(F, solutions):
    seed = {0, 2}
    vals = span([2, 1, 4, 8, 16, 32])
    idx = {v: i >> 1 for i, v in enumerate(vals)}
    # One representative of each ordered pair modulo the seed.
    offsets = list(product(vals[::2], repeat=2))
    colors = list(solutions)
    expected = {}
    admissible = []
    for c in colors:
        for a, b in offsets:
            counts = Counter(rank([idx[x ^ a], idx[y ^ b]]) for x, y in solutions[c])
            expected[c, a, b] = sum(num*gaussian(5-h, 2-h) for h, num in counts.items())
            if a ^ b not in seed and not counts[0]:
                admissible.append((c, a, b))
    first = admissible[0]
    c, a, b = first
    examples = [first, next(z for z in admissible if z[0] != c and z[1:] == (a, b)),
                next(z for z in admissible if z[0] == c and z[1:] not in [(a, b), (b, a)])]
    rankpairs = {}
    for c, a, b in examples:
        rankpairs[c, a, b] = [(idx[x ^ a], idx[y ^ b]) for x, y in solutions[c]]
    joint = Counter()
    observed = Counter()
    hist = Counter()
    total = 0
    for rows in subspaces(5, 2):
        U = [vals[(i << 1) ^ j] for i in span(rows) for j in (0, 1)]
        coset = [min(x ^ z for z in U) for x in range(F.q)]
        reps = sorted(set(coset))
        assert len(reps) == 8
        grid = {}
        columns = Counter()
        for c, points in solutions.items():
            matrix = Counter((coset[x], coset[y]) for x, y in points)
            grid[c] = matrix
            assert all(matrix[i, j] == matrix[j, i] for i, j in product(reps, repeat=2))
            columns.update(matrix[i, j] for i, j in product(reps, repeat=2) if i != j)
            repeated = Counter()
            for a, b in offsets:
                count = matrix[coset[a], coset[b]]
                if coset[a] != coset[b]:
                    repeated[count] += 1
                observed[c, a, b] += count
            direct = Counter(matrix[i, j] for i, j in product(reps, repeat=2) if i != j)
            assert repeated == Counter({z: 16*num for z, num in direct.items()})
        byrow = Counter()
        for i, j in product(reps, repeat=2):
            if i != j:
                byrow.update(grid[c][i, j] for c in colors)
        assert byrow == columns
        hist.update(byrow)
        values = [grid[c][coset[a], coset[b]] for c, a, b in examples]
        for j in (1, 2):
            joint[j] += values[0]*values[j]
        total += 1
    assert total == gaussian(5, 2)
    assert expected == observed
    for j in (1, 2):
        counts = Counter(rank(p+s) for p, s in product(rankpairs[first], rankpairs[examples[j]]))
        predicted = sum(num*gaussian(5-h, 2-h) for h, num in counts.items() if h <= 2)
        assert joint[j] == predicted
    print("completions", total, "first moments", len(expected),
          "joint totals", joint[1], joint[2])
    print("distinct coset entries", sum(hist.values()), "histogram", sorted(hist.items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    field = Field(0x43)
    data = curves(field, 20, 0)
    collisions(data, (0, 2), [(0, 1), (1, 0), (2, 1), (0, 2), (0, 4)])
    histogram(field, data)
