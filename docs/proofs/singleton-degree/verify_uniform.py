"""Exact checks for uniform.md. Uses only the standard library and verify_abundance."""
from collections import Counter
from itertools import combinations
from math import comb
from verify_abundance import Field, gaussian, rank, span, subspaces


def quotient(field, seed):
    basis = list(seed)
    assert rank(seed) == len(seed) and set(seed) <= set(field.H)
    for x in field.H:
        if rank(basis+[x]) > len(basis):
            basis.append(x)
    assert len(basis) == field.n-1
    return {x: i >> len(seed) for i, x in enumerate(span(basis))}


def sieve():
    # m=5, one seed dimension. Only independent sets of size 0, 1, 2
    # are possible inside a completion. For l=2 the direct sum fills it.
    field = Field(0x409)
    root = 2
    pairs = field.pairs(1, root)
    idx = quotient(field, [root])
    planes = {tuple(sorted((idx[x], idx[y], idx[x]^idx[y]))) for x, y in pairs
              if idx[x] and idx[y] and idx[x] != idx[y]}
    # All 35 possible local planes, each indexed by its three nonzero elements.
    local = [sorted(span(rows)[1:]) for rows in subspaces(4, 2)]
    assert len(local) == 35
    independent = [0, 0, 0]
    restricted = [0, 0, 0]
    good = Counter()
    bad = 0
    witnesses = [0, 0]
    for rows in subspaces(8, 4):
        points = span(rows)
        live = []
        for i, j, k in local:
            p = tuple(sorted((points[i], points[j], points[k])))
            if p in planes:
                live.append(set(p))
        z = len(live)
        direct = sum(a.isdisjoint(b) for a, b in combinations(live, 2))
        b1 = 2*(comb(z, 2)-direct)
        b2 = direct*(z-2)
        witnesses[0] += b1
        witnesses[1] += b2
        is_good = rank(set().union(*live)) == 2*z
        moments = [1, z, direct]
        if is_good:
            assert b1 == b2 == 0
            good[z] += 1
        else:
            bad += 1
            assert 1+2*z+4*direct <= 3*b1+9*b2
        for j, value in enumerate(moments):
            independent[j] += value
            restricted[j] += value*is_good
    assert sum(good.values())+bad == gaussian(8, 4)
    assert independent[1] == len(planes)*gaussian(6, 2)
    total_direct = sum(set(a).isdisjoint(b) for a, b in combinations(planes, 2))
    assert independent[2] == total_direct
    assert witnesses[0] == 2*(comb(len(planes), 2)-total_direct)*gaussian(5, 1)
    assert all(witnesses)
    for k in range(3):
        recovered = sum((-1)**(j-k)*comb(j, k)*restricted[j] for j in range(k, 3))
        assert recovered == good[k]
    print("sieve completions", independent[0], "planes", len(planes),
          "dependent outcomes", bad)
    print("independent totals", independent, "restricted", restricted,
          "witnesses", witnesses, "good masses", sorted(good.items()))


def boundary():
    field = Field(0x1053)
    m = field.n//2
    def conjugate(z):
        for _ in range(m):
            z = field.sq[z]
        return z
    K = [z for z in range(field.q) if conjugate(z) == z]
    s = next(z for z in field.H if conjugate(z) == z^1 and
             field.sq[field.sq[z]] == z^1)
    scaled = {field.mul(s, u) for u in K}
    omega = field.sq[s]^s
    assert field.sq[omega]^omega == 1 and s not in K
    pairs = field.pairs(1, s)
    assert not any(x in scaled and y in scaled for x, y in pairs)
    basis = [s]
    for z in sorted(scaled.intersection(field.H)):
        if rank(basis+[z]) > len(basis):
            basis.append(z)
    assert len(basis) == m-1
    for d in (1, 2, 3):
        idx = quotient(field, basis[:m-d])
        weights = Counter((idx[x], idx[y]) for x, y in pairs)
        ordered = Counter()
        for x, y in pairs | {(s, s)}:
            ordered[idx[x], idx[y]] += 1
            if x != y:
                ordered[idx[y], idx[x]] += 1
        assert max(ordered.values()) <= 8
        hist = Counter()
        for rows in subspaces(m+d-1, d):
            cosets = span(rows)
            X = sum(weights[x, y] for x in cosets for y in cosets)
            hist[X] += 1
            assert X <= 8*4**d
        assert sum(hist.values()) == gaussian(m+d-1, d)
        print("boundary d", d, "completions", sum(hist.values()),
              "max per ordered coset pair", max(ordered.values()),
              "X", sorted(hist.items()))


def coefficients():
    checks = 0
    for m in range(2, 66):
        M = 2**m
        q = M*M
        for a in range(1, m+1):
            d = m-a
            for l in range(1, d//2+1):
                # Compare the two ordered witness count bounds after
                # containment and conversion to unordered independent sets.
                u = (q//2)**l * 12 * 2**(a+2*l)
                v = 17 * (q//2)**(l-1) * 2**(2*a) * 16**l
                assert u*2**(2*l+1+d) == 24*8**l*M**(2*l+1)
                assert v*2**(2*l+2*d) == 34*32**l*M**(2*l)
                checks += 1
    print("witness coefficient comparisons", checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    coefficients()
    sieve()
    boundary()
