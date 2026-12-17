"""Finite checks for conditioned.md. Python 3.10+, assertions enabled."""
from collections import Counter
from itertools import product
from verify_abundance import Field, rank
from verify_two import complete
from verify_ordered import curves
from verify_masks import dot, mask_map, swap

ALL = (1 << 16)-1


def labels(F, coeff):
    return [(h << 1) | int(x not in F.solve) for x, h in enumerate(mask_map(F, [coeff]))]


def parity(z):
    return (z ^ (z >> 2)) & 1


def characters(F):
    # Group by the unique b determined by (x,y,c).
    q = F.q
    mul = [[F.mul(x, y) for y in range(q)] for x in range(q)]
    chi = [1 if x in F.solve else -1 for x in range(q)]
    sqrt = {s: x for x, s in enumerate(F.sq)}
    totals = Counter()
    for c in range(1, q):
        groups = [[] for _ in range(q)]
        for x, y in product(range(q), repeat=2):
            xy = mul[x][y]
            b = F.sq[xy] ^ mul[c][xy] ^ mul[F.sq[c]][F.sq[x ^ y]]
            groups[b].append((x, y))
        for b in range(1, q):
            delta = mul[sqrt[b]][F.inv(c)]
            assert F.sq[delta] == mul[b][F.inv(F.sq[c])]
            pts = groups[b]
            assert pts and all(chi[x ^ y] == chi[delta] for x, y in pts)
            sx = sum(chi[x] for x, _ in pts)
            sy = sum(chi[y] for _, y in pts)
            assert sx == sy == -chi[c ^ delta]-chi[c]
            totals[sx] += 1
    print("coefficient pairs", sum(totals.values()), "one-coordinate sums", sorted(totals.items()))


def rule_check():
    # All systems represented by one equation with truth table ALL ^ A.
    factors = [[sum(1 << t for t in range(16) if (t ^ z) & (1 << j) == 0)
                for j in range(4)] for z in range(16)]
    affine = [sum((dot(d, z) ^ b) << z for z in range(16))
              for d, b in product(range(16), range(2))]
    for tau in range(2):
        trace = sum((parity(z) ^ tau) << z for z in range(16))
        cnt = Counter()
        for A in range(ALL+1):
            S = A & ~trace
            g = ALL ^ A
            covered = 0
            for z in range(16):
                if S >> z & 1:
                    continue
                row = trace if trace >> z & 1 else g
                for f in factors[z]:
                    row &= f
                assert row == (1 << z)
                covered ^= row
            assert covered == ALL ^ S
            if S:
                points = [z for z in range(16) if S >> z & 1]
                codim = 4-rank(z ^ points[0] for z in points)
                assert sum(f & S == 0 for f in affine) == 1 << codim
                cnt[codim] += 1
            else:
                assert covered == ALL
                cnt["unit"] += 1
        print("trace", tau, "units", cnt.pop("unit"), "compatible codimensions", sorted(cnt.items()))


def weights(tau):
    admissible = [z for z in range(16) if parity(z) == tau]
    for bits in range(256):
        S = {z for j, z in enumerate(admissible) if bits >> j & 1}
        reverse = {swap(z) for z in S}
        rates = Counter()
        coeff = {}
        for z in admissible:
            if z > swap(z):
                continue
            coeff[z] = int(z in S)+int(swap(z) in S)
            rates[coeff[z]] += 1 if z == swap(z) else 2
        assert sum(rates.values()) == 8
        assert rates[1] == 2*len(S-reverse)
        assert rates[2] == len(S & reverse)
        yield S, coeff, rates[1]


def conditional(F):
    H, T = labels(F, 16), labels(F, 2)
    _, spaces = complete(F, [2])
    full = [U for U in spaces if len({H[x] for x in U}) == 4]
    assert full
    tests = singles = diagonal_only = entries = 0
    rules = [list(weights(tau)) for tau in range(2)]
    all_targets = set()
    for a2 in (0, 32):
        data = curves(F, 20, a2)
        assert all_targets.isdisjoint(data)
        all_targets.update(data)
        tau0 = int(a2 not in F.solve)
        char = sum((-1)**(T[c] & 1) for c in data)
        assert 2*char == -(1+(-1)**tau0)
        print("A2", a2, "cells", sorted(Counter(T[c] for c in data).items()), "trace sum", char)
        for c, pairs in data.items():
            tau = (T[c] & 1) ^ tau0
            assert tau == int(F.mul(20, F.inv(F.sq[c])) not in F.solve)
            pts = [(x, y, H[x] | (H[y] << 2)) for x, y in pairs]
            assert all(parity(z) == tau for x, y, z in pts)
            for U in spaces:
                live = [(x, y, z) for x, y, z in pts if x in U and y in U]
                diag = [z for x, y, z in live if x == y]
                orbits = [min(z, swap(z)) for x, y, z in live if x < y]
                direct = Counter(z for x, y, z in live)
                assert direct == Counter(diag+orbits+[swap(z) for z in orbits])
                entries += 1
                if U != full[0]:
                    continue
                for S, coeff, one_rate in rules[tau]:
                    num = sum(direct[z] for z in S)
                    nd = sum(z in S for z in diag)
                    assert num == nd + sum(coeff[z] for z in orbits)
                    tests += 1
                    singles += num == 1
                    if not one_rate and num == 1:
                        assert nd == 1 and tau == 0
                        diagonal_only += 1
    assert len(all_targets) == 63
    print("vectors", entries, "effective slice tests", tests, "singletons", singles,
          "singletons with zero one-rate", diagonal_only)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    field = Field(0x43)
    characters(field)
    rule_check()
    conditional(field)
