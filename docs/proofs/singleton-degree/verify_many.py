"""Exact finite checks for many.md, using the standard library and verify_abundance."""
from collections import Counter
from itertools import combinations_with_replacement
from math import isqrt
from verify_abundance import Field, gaussian, rank, span, subspaces


def dimensions():
    for t in range(1, 257):
        D = 1 << t
        h = 40+7*(t+1)
        w = 2*t*((8*h+2*t-1)//(2*t))
        Q = D << 128
        p = Q**3+Q**2+Q+1
        n = w*p
        R = 4*h*D
        assert 8*h <= w < 9*h and n % (2*t) == 0
        assert n > 4*D*(6*R+3)
        # With k < n/64, the exponent gap beats all scalar exclusions.
        k = n//64
        assert n-k >= 2*(t+2*k)+6
        assert t+2*k < n//2
        assert n <= 9*h*4*(2**128)**3*D**3
    print("tower sizes", 256)


def mask(elements):
    return sum(1 << x for x in set(elements))


def lifts(F, mul, b, A, coord):
    sq = F.sq
    abscissas = set()
    for x in range(1, F.q):
        rhs = mul[sq[x]][x] ^ mul[A][sq[x]] ^ b
        ys = [y for y in range(F.q) if sq[y] ^ mul[x][y] == rhs]
        assert bool(ys) == ((x ^ A ^ mul[b][F.inv(sq[x])]) in F.solve)
        if ys:
            abscissas.add(x)
            assert len(ys) == 2
            for y in ys:
                slope = x ^ mul[y][F.inv(x)]
                assert sq[slope] ^ slope ^ A == coord[x]
    for x, c in coord.items():
        if c:
            assert (x in abscissas) == (c in abscissas)
    eta = next(x for x in range(F.q) if sq[x] == b)
    def chi(x):
        return 1 if x in F.solve else -1
    mixed = sum(chi(x ^ mul[eta][F.inv(x)]) for x in range(1, F.q))
    assert abs(mixed) <= 2*isqrt(F.q)
    eligible = set(F.H) & abscissas
    assert 4*len(eligible) == F.q-2+chi(A)*(mixed-1)
    return eligible


def enumerate_spaces(F, b, A, seed):
    sq = F.sq
    mul = [bytes(F.mul(i, j) for j in range(F.q)) for i in range(F.q)]
    H = set(F.H)
    W = set(span(seed))
    r, m = len(seed), F.n//2
    assert len(W) == 2**r and W <= H
    coord = {x: sq[x] ^ mul[b][F.inv(sq[x])] for x in range(1, F.q)}
    eligible = lifts(F, mul, b, A, coord)
    # Find all unordered solutions for all nonzero targets in the hyperplane.
    # Bit masks represent the required set of input elements, not their span.
    zero = {c: [] for c in range(1, F.q)}
    for x, y in combinations_with_replacement(F.H, 2):
        p = mul[x][y]
        u, v = sq[p] ^ b, sq[x ^ y]
        for c in zero:
            if u ^ mul[c][p] ^ mul[sq[c]][v] == 0:
                zero[c].append((1 << x) | (1 << y))
    assert sum((p & mask(W)) == p for p in zero[coord[seed[0]]]) == 1

    def wins(x, space):
        c = coord[x]
        return c != 0 and sum((p & space) == p for p in zero[c]) == 1

    basis = list(seed)
    for x in F.H:
        if rank(basis+[x]) > len(basis):
            basis.append(x)
    vals = span(basis)
    idx = {x: i >> r for i, x in enumerate(vals)}
    D, d = len(basis)-r, m-r
    counts, totals, successful = Counter(), Counter(), Counter()
    for rows in subspaces(D, d):
        U = set(span(seed+[vals[i << r] for i in rows]))
        assert len(U) == 2**m
        h = mask(U)
        # Count coordinates by scanning all targets independently of rooting.
        targets = {c for c, pairs in zero.items() if sum(p.bit_count() for p in pairs if (p & h) == p) == 1}
        roots = [x for x in U if x and wins(x, h)]
        assert len(roots) == len(targets) and {coord[x] for x in roots} == targets
        Y = len(roots)
        lifted = len(eligible.intersection(roots))
        counts[Y, lifted] += 1
        for x in U - {0}:
            for y in U - {0}:
                totals[x, y] += 1
        for x in roots:
            for y in roots:
                successful[x, y] += 1

    assert sum(counts.values()) == gaussian(D, d)
    assert sum(y*y*v for (y, _), v in counts.items()) == sum(successful.values())
    assert sum(l*l*v for (_, l), v in counts.items()) == sum(
        v for (x, y), v in successful.items() if x in eligible and y in eligible)
    exceptional = 0
    good = 0
    for x in H - {0}:
        for y in H - {0}:
            j = rank([idx[x], idx[y]])
            assert totals[x, y] == (gaussian(D-j, d-j) if j <= d else 0)
            if j != 2:
                continue
            enlarged = mask(span(seed+[x, y]))
            if coord[x] == coord[y] or not (wins(x, enlarged) and wins(y, enlarged)):
                assert successful[x, y] == 0
                exceptional += 1
            else:
                good += 1
    print("b", b, "A", A, "seed", seed, "liftable roots", len(eligible),
          "completions", sum(counts.values()))
    print("independent root pairs clean", good, "exceptional", exceptional,
          "sum Y", sum(y*v for (y, _), v in counts.items()),
          "sum Y^2", sum(successful.values()), "sum lifted", sum(l*v for (_, l), v in counts.items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    dimensions()
    field = Field(0x11b)
    enumerate_spaces(field, 20, 0, [2])
    enumerate_spaces(field, 20, 32, [2, 5])
    enumerate_spaces(field, 1, 0, [2])
