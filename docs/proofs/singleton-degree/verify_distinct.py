"""Exact checks of the finite identities in distinct.md. Python 3.10+."""
from collections import Counter
from itertools import combinations_with_replacement
from math import isqrt
from verify_abundance import Field, gaussian, rank, span, subspaces


def basis_check():
    """Use truth vectors of monomials as normal forms on each nonempty locus."""
    tests = 0
    for mask in range(1, 256):
        points = [i for i in range(8) if mask >> i & 1]
        # One bit per point in each truth vector. The second component of
        # an elimination row is the formal polynomial in monomial bit order.
        truth = [sum(1 << i for i in points if (j & i) == j) for j in range(8)]
        for order in (list(range(8)), sorted(range(8), key=lambda j: (j.bit_count(), j))):
            pivots = {}
            rows = []
            for j in order:
                v, p = truth[j], 1 << j
                while v and v.bit_length() in pivots:
                    w, f = pivots[v.bit_length()]
                    v, p = v ^ w, p ^ f
                if v:
                    pivots[v.bit_length()] = v, p
                elif j in (1, 2, 4):
                    rows.append(p)
            assert len(pivots) == len(points)
            available = set(span(rows))
            for affine in span([1 << i for i in (0, 1, 2, 4)]):
                if all(sum((affine >> j & 1)*(truth[j] >> i & 1)
                           for j in (0, 1, 2, 4)) % 2 == 0 for i in points):
                    assert affine in available
            tests += 1
    print("affine recovery checks", tests)


def example(b, A):
    F = Field(0x11b)
    q, sq = F.q, F.sq
    mul = [bytes(F.mul(x, y) for y in range(q)) for x in range(q)]
    H = set(F.H)
    inverse = [0]+[F.inv(x) for x in range(1, q)]
    ordinates = {}
    for x in range(q):
        rhs = mul[sq[x]][x] ^ mul[A][sq[x]] ^ b
        ordinates[x] = [y for y in range(q) if sq[y] ^ mul[x][y] == rhs]
    first = {c for c in range(1, q) if mul[b][sq[inverse[c]]] in H}
    eligible = {c for c in first if c ^ A in H}
    assert eligible == {c for c in first if ordinates[c]}
    eta = next(x for x in range(q) if sq[x] == b)
    mixed = sum(1 if c ^ mul[eta][inverse[c]] in H else -1 for c in range(1, q))
    assert abs(mixed) <= 2*isqrt(q)
    assert 4*len(eligible) == q-2+(1 if A in H else -1)*(mixed-1)
    roots = {c: [x for x in range(q) if (sq[sq[x]] ^ mul[c][sq[x]]) == b]
             for c in range(1, q)}
    assert all(len(roots[c]) == 2*(c in first) for c in roots)
    solutions = {c: [] for c in eligible}
    lifted = zero_entry = 0
    for x, y in combinations_with_replacement(F.H, 2):
        xy = mul[x][y]
        summation = {c for c in range(1, q)
                     if (sq[xy] ^ mul[c][xy] ^ mul[sq[c]][sq[x ^ y]] ^ b) == 0}
        assert summation <= first and len(summation) <= 2
        if x != y:
            reached = set()
            for u in ordinates[x]:
                for v in ordinates[y]:
                    slope = mul[u ^ v][inverse[x ^ y]]
                    reached.add(sq[slope] ^ slope ^ x ^ y ^ A)
            assert (reached - {0}) == summation.intersection(eligible)
        for c in summation:
            assert bool(ordinates[x] and ordinates[y]) == (c in eligible)
            if c in eligible:
                solutions[c].append((x, y))
                lifted += int(x != y)
                zero_entry += int(not x or not y)
            for a in roots[c]:
                h = mul[xy ^ sq[a]][inverse[c]] ^ x ^ y
                assert sq[h] ^ h == x ^ y
                assert xy ^ sq[a] ^ mul[c][sq[h]] == 0
    # At every possible input center, including nonsolutions, test the
    # stronger equation on one h above x+y for every first-trace target.
    identities = 0
    for c in first:
        a2 = sq[roots[c][0]]
        for x in H:
            for y in H:
                h = F.solve[x ^ y]
                xy = mul[x][y]
                g = xy ^ a2 ^ mul[c][sq[h]]
                f = sq[xy] ^ mul[c][xy] ^ mul[sq[c]][sq[x ^ y]] ^ b
                assert f == sq[g] ^ mul[c][g]
                identities += 1
    print("b", b, "A", A, "eligible", len(eligible), "off-diagonal lifts", lifted,
          "with zero", zero_entry, "center identities", identities)

    # All 4-spaces inside the absolute trace kernel containing the bit pattern 2.
    basis = [2]
    for z in F.H:
        if rank(basis+[z]) > len(basis):
            basis.append(z)
    vals = span(basis)
    idx = {x: i >> 1 for i, x in enumerate(vals)}
    histogram = Counter()
    clean = Counter()
    first_moment = 0
    total = 0
    for rows in subspaces(6, 3):
        U = {vals[2*i+j] for i in span(rows) for j in (0, 1)}
        ordered = 0
        for pairs in solutions.values():
            found = [(x, y) for x, y in pairs if x in U and y in U]
            histogram[len(found)] += 1
            first_moment += len(found)
            if all(x != y for x, y in found):
                clean[len(found)] += 1
            ordered += sum(1+(x != y) for x, y in found)
        assert ordered <= 2*len(U)**2
        total += 1
    assert total == gaussian(6, 3)
    assert sum(histogram.values()) == total*len(eligible)
    assert sum(histogram.values())-sum(clean.values()) <= total*16
    counts = Counter(rank([idx[x], idx[y]]) for pairs in solutions.values() for x, y in pairs)
    assert first_moment == sum(num*gaussian(6-i, 3-i) for i, num in counts.items())
    print("completions", total, "histogram", sorted(histogram.items()))
    print("without diagonal", sorted(clean.items()), "total pairs", first_moment)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    basis_check()
    example(20, 0)
    example(1, 32)
