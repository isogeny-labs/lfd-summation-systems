"""Exact finite checks for frobenius.md with Python 3.10+."""
from collections import Counter, defaultdict
from itertools import product
from verify_abundance import Field, gaussian, rank
from verify_ordered import curves
from verify_two import complete
from verify_conditioned import labels


def powers(F, f):
    columns = [list(range(F.q))]
    for _ in range(F.n//f):
        row = columns[-1]
        for _ in range(f):
            row = [F.sq[x] for x in row]
        columns.append(row)
    assert columns.pop() == columns[0]
    return columns


def rank_patterns(F, P, data, T, seed):
    N = len(P)
    short = {c for c in data if len({row[c] for row in P}) < N}
    seed_hits = {c for c, pairs in data.items()
                 if any(x in seed and y in seed for x, y in pairs)}
    assert len(seed_hits) <= 2*len(seed)**2
    ranks = Counter()
    patterns = cells = pairs = exceptional = 0
    for bits in range(1, 1 << N):
        I = [i for i in range(N) if (bits >> i) & 1]
        h = rank([1]+[P[-i][2] for i in I])
        ranks[h] += 1
        all_labels = Counter()
        by_cell = defaultdict(list)
        shifts = {}
        for c in range(F.q):
            z = tuple(T[P[i][c]] for i in I)
            for i, value in zip(I, z):
                pulled = F.mul(P[-i][2], c)
                assert value == int(c not in F.solve) + 2*int(pulled not in F.solve)
            all_labels[z] += 1
            if c in data:
                by_cell[z].append(c)
                shifts[c] = {P[i][c] for i in I}
        assert len(all_labels) == 1 << h
        assert set(all_labels.values()) == {F.q >> h}
        patterns += len(all_labels)
        cells += len(by_cell)
        assert sum(len(v) for v in by_cell.values()) == len(data)
        removed = short | {c for c in data if shifts[c] & seed_hits}
        assert len(removed) <= len(short)+len(I)*len(seed_hits)
        for starts in by_cell.values():
            bad = 0
            for c in starts:
                expected = {P[(i-j) % N][c] for i in I for j in I}
                for d in starts:
                    collision = bool(shifts[c] & shifts[d])
                    assert collision == (d in expected)
                    if c in removed or d in removed or collision:
                        bad += 1
                    else:
                        assert len(shifts[c] | shifts[d]) == 2*len(I)
            assert bad <= (2*len(removed)+len(I)**2)*len(starts)
            pairs += len(starts)**2
            exceptional += bad
    print("shifts", N, "short starts", len(short), "subsets by rank", sorted(ranks.items()))
    print("attainable patterns", patterns, "populated", cells,
          "start pairs", pairs, "exceptional", exceptional)


def joint_check(F, P, data, H, seed):
    ix, spaces = complete(F, [seed])
    N = len(P)
    start = next(c for c in data if len({row[c] for row in P}) == N)
    targets = [row[start] for row in P[:3]]
    reps = [[(x, y) for x, y in data[c] if x < y] for c in targets]
    sizes = {j: gaussian(5-j, 2-j) if j <= 2 else 0 for j in range(7)}
    expected = Counter()
    for triple in product(*reps):
        r = rank(ix[x] for pair in triple for x in pair)
        if sizes[r]:
            marks = tuple(tuple(sorted((H[x], H[y]))) for x, y in triple)
            expected[marks] += sizes[r]
    actual = Counter()
    simultaneous = 0
    for U in spaces:
        live = [[pair for pair in pairs if set(pair) <= U] for pairs in reps]
        # Select the order with increasing labels at every target.
        grouped = [sum(H[x] != H[y] for x, y in pairs) for pairs in live]
        ordered = [sum(x in U and y in U and H[x] < H[y] for x, y in data[c])
                   for c in targets]
        assert ordered == grouped
        simultaneous += grouped == [1, 1, 1]
        for triple in product(*live):
            marks = tuple(tuple(sorted((H[x], H[y]))) for x, y in triple)
            actual[marks] += 1
    assert actual and actual == expected
    print("simultaneous oriented singletons", simultaneous)
    print("targets", targets, "triple moments", len(actual), "total", sum(actual.values()))


def invariant_check(F, P, data):
    # The unique subfield of order eight is Frobenius invariant.
    U = {x for x in range(F.q) if F.sq[F.sq[F.sq[x]]] == x}
    assert len(U) == 8
    invariant_totals = Counter()
    _, spaces = complete(F, [1])
    moved = 0
    for c, pts in data.items():
        live = {(x, y) for x, y in pts if x < y and x in U and y in U}
        invariant_totals[len(live)] += 1
        for row in P:
            lifted = {(row[x], row[y]) for x, y in pts}
            assert lifted == set(data[row[c]])
            count = sum(x < y and x in U and y in U for x, y in lifted)
            assert count == len(live)
        for S in spaces:
            lhs = sum(x < y and x in S and y in S for x, y in pts)
            rhs = sum(x < y and x in S and y in S for x, y in data[P[1][c]])
            moved += lhs != rhs
    assert moved
    print("invariant totals", sorted(invariant_totals.items()), "changed on completions", moved)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    F = Field(0x43)
    H, T = labels(F, 16), labels(F, 2)
    for f, b in [(1, 1), (2, 58)]:
        P = powers(F, f)
        assert P[1][b] == b
        data = curves(F, b, 0)
        rank_patterns(F, P, data, T, {0, 1})
        joint_check(F, P, data, H, 1)
        invariant_check(F, P, data)
