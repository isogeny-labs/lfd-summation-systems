"""Exact small-field checks for two-spaces.md (Python 3.10+)."""
from collections import Counter
from itertools import product
from verify_abundance import Field, gaussian, rank, span, subspaces
from verify_ordered import curves


def complete(F, seed):
    basis = list(seed)
    assert rank(basis) == len(seed)
    for i in range(F.n):
        if rank(basis+[1 << i]) > len(basis):
            basis.append(1 << i)
    vals = span(basis)
    r, m = len(seed), F.n//2
    idx = {x: i >> r for i, x in enumerate(vals)}
    out = [set(span(seed+[vals[i << r] for i in rows]))
           for rows in subspaces(F.n-r, m-r)]
    assert len(out) == gaussian(F.n-r, m-r)
    return idx, out


def choose_seed(data):
    for c, pairs in data.items():
        for x, y in pairs:
            if rank([1, x, y]) != 3:
                continue
            A, B = set(span([1, x])), set(span([1, y]))
            if [(a, b) for a, b in pairs if a in A and b in B] == [(x, y)]:
                return c, x, y
    raise AssertionError("No starting pair")


def prefix_check(points):
    # Greedily choose a maximal independent list and check that each
    # remaining pair can increase the total rank by at most one.
    left, right = [], []
    for x, y in points:
        if rank(left+[x]) > len(left) and rank(right+[y]) > len(right):
            left.append(x)
            right.append(y)
    X, Y = set(span(left)), set(span(right))
    assert all(x in X or y in Y for x, y in points)
    extra = 0
    for x, y in points:
        dx = rank(left+[x]) > len(left)
        dy = rank(right+[y]) > len(right)
        assert dx+dy <= 1
        if dx:
            left.append(x)
        if dy:
            right.append(y)
        extra += dx+dy
    assert len(left)+len(right) == rank(x for x, y in points)+rank(y for x, y in points)
    return extra


def census(F, data, c0, x0, y0, common):
    a, b = common+[x0], common+[y0]
    A, B = set(span(a)), set(span(b))
    assert A & B == set(span(common))
    assert [(x, y) for x, y in data[c0] if x in A and y in B] == [(x0, y0)]
    ix, Us = complete(F, a)
    iy, Vs = complete(F, b)
    d, k = F.n-len(a), F.n//2-len(a)

    def contain(h):
        return 0 if h > k else gaussian(d-h, k-h)

    moments, expected = Counter(), Counter()
    intersections, histogram, increments = Counter(), Counter(), Counter()
    joint_targets = [c0, next(c for c in data if c != c0)]
    joint = 0
    preserved = trace_preserved = offdiag = 0
    # Compute each entry by two independent membership tests.
    def support(subs, index):
        return {x: sum(1 << i for i, space in enumerate(subs) if x in space)
                for x in index}
    SX, SY = support(Us, ix), support(Vs, iy)
    for c, pairs in data.items():
        expected[c] = sum(contain(int(ix[x] != 0))*contain(int(iy[y] != 0)) for x, y in pairs)
        assert expected[c] == sum(SX[x].bit_count()*SY[y].bit_count() for x, y in pairs)
    for U, V in product(Us, Vs):
        intersections[len(U & V)] += 1
        assert A & B <= U & V
        counts = {}
        for c, pairs in data.items():
            live = [(x, y) for x, y in pairs if x in U and y in V]
            counts[c] = len(live)
            moments[c] += len(live)
            histogram[len(live)] += 1
            if len(live) == 1:
                offdiag += live[0][0] != live[0][1]
            if common:
                increments[prefix_check([(ix[x], iy[y]) for x, y in live])] += 1
        joint += counts[joint_targets[0]]*counts[joint_targets[1]]
        if counts[c0] == 1:
            preserved += 1
            trace_preserved += int(bool(U-F.solve.keys()) and bool(V-F.solve.keys()))
    assert moments == expected
    assert sum(histogram.values()) == len(Us)*len(Vs)*len(data)
    predicted = 0
    for (x, y), (z, w) in product(data[joint_targets[0]], data[joint_targets[1]]):
        predicted += contain(rank([ix[x], ix[z]]))*contain(rank([iy[y], iy[w]]))
    assert predicted == joint
    # Independent containment count for the sum of intersection sizes.
    assert sum(size*num for size, num in intersections.items()) == sum(
        SX[x].bit_count()*SY[x].bit_count() for x in ix)
    print("common dimension", len(common), "pairs", len(Us)*len(Vs),
          "intersection sizes", sorted(intersections.items()))
    print("preserved", preserved, "including both traces nonzero", trace_preserved,
          "mixed moment total", joint)
    print("histogram", sorted(histogram.items()), "off-diagonal singletons", offdiag)
    if common:
        print("extra ranks", sorted(increments.items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    field = Field(0x43)
    solutions = curves(field, 20, 0)
    c, x, y = choose_seed(solutions)
    print("prescribed target", c, "pair", x, y)
    for shared in ([], [1]):
        census(field, solutions, c, x, y, shared)
    # Nine separate rank increments, alternating the coordinate that grows.
    example = [(1, 1)]+[(1 << i, 1) if i%2 else (1, 1 << i) for i in range(1, 10)]
    assert prefix_check(example) == 9
    print("synthetic extra ranks", 9)
