"""Small exact tests of the completion theorem. Python 3.10+, standard library."""
from collections import Counter
from itertools import combinations
from math import comb, isqrt, prod


def span(rows):
    out = [0]
    for v in rows:
        out += [x ^ v for x in out]
    return out


def rank(rows):
    piv = {}
    for v in rows:
        while v and v.bit_length() in piv:
            v ^= piv[v.bit_length()]
        if v:
            piv[v.bit_length()] = v
    return len(piv)


def subspaces(d, k):
    for piv in combinations(range(d), k):
        free = [(i, j) for i, t in enumerate(piv) for j in range(t+1, d) if j not in piv]
        for mask in range(1 << len(free)):
            rows = [1 << t for t in piv]
            for bit, (i, j) in enumerate(free):
                if mask >> bit & 1:
                    rows[i] |= 1 << j
            yield rows


def gaussian(d, k):
    return prod(2**d-2**i for i in range(k)) // prod(2**k-2**i for i in range(k))


class Field:
    def __init__(self, poly):
        self.n = poly.bit_length()-1
        self.q = 1 << self.n
        self.poly = poly
        self.sq = [self.mul(i, i) for i in range(self.q)]
        # Frobenius^n = identity, with no proper subdegree factor.
        x = 2
        for j in range(1, self.n+1):
            x = self.sq[x]
            if j < self.n and self.n % j == 0:
                r, s = poly, x ^ 2
                while s:
                    if r.bit_length() < s.bit_length():
                        r, s = s, r
                    else:
                        r ^= s << (r.bit_length()-s.bit_length())
                assert r == 1
        assert x == 2
        self.solve = {self.sq[z] ^ z: z for z in range(self.q)}
        self.H = sorted(self.solve)
        assert len(self.H) == self.q//2
        for y in range(self.q):
            z = y
            for _ in range(self.n-1):
                z = self.sq[z] ^ y
            assert z == int(y not in self.solve)

    def mul(self, x, y):
        ans = 0
        while y:
            if y & 1:
                ans ^= x
            y >>= 1
            x <<= 1
            if x & self.q:
                x ^= self.poly
        return ans

    def inv(self, x):
        assert x
        y = 1
        for _ in range(self.n-1):
            y = self.mul(self.sq[y], x)
        y = self.sq[y]
        assert self.mul(x, y) == 1
        return y

    def pairs(self, c, root):
        mul, sq = self.mul, self.sq
        b = sq[sq[root]] ^ mul(c, sq[root])
        assert b and b != mul(sq[c], sq[root])
        def test(x, y):
            p = mul(x, y)
            return sq[p] ^ mul(c, p) ^ mul(sq[c], sq[x ^ y]) ^ b == 0
        # Solve A*y^2+B*y+C=0 by one Artin-Schreier lookup.
        points = set()
        ic = self.inv(c)
        for x in range(self.q):
            A, B, C = sq[x ^ c], mul(c, x), mul(sq[c], sq[x]) ^ b
            if A == 0:
                ys = [mul(C, self.inv(B))]
            elif B == 0:
                y = mul(C, self.inv(A))
                for _ in range(self.n-1):
                    y = sq[y]
                ys = [y]
            else:
                t = mul(mul(A, C), self.inv(sq[B]))
                if t not in self.solve:
                    continue
                z = self.solve[t]
                r = mul(B, self.inv(A))
                ys = [mul(r, z), mul(r, z ^ 1)]
            for y in ys:
                assert test(x, y)
                h = mul(ic, mul(x, y) ^ sq[root]) ^ x ^ y
                assert sq[h] ^ h == x ^ y
                assert (x in self.solve) == (y in self.solve)
                points.add((x, y))
        assert all((y, x) in points for x, y in points)
        if self.n <= 8:
            assert points == {(x, y) for x in range(self.q) for y in range(self.q) if test(x, y)}
        affine = {(x, y) for x, y in points if x in self.solve}
        # At the two infinities the regular right hand side is c.
        cover = 2*len(affine) + 4*(c in self.solve)
        assert abs(cover-self.q-1) <= 2*isqrt(self.q)
        print("degree", self.n, "c", c, "root", root, "ordered", len(points),
              "trace zero", len(affine), "cover", cover)
        return {(x, y) for x, y in affine if x <= y and (x, y) != (root, root)}

def completions(field, pairs, root, a):
    n, m = field.n, field.n//2
    basis = [root]
    for x in field.H:
        if len(basis) == a:
            break
        if rank(basis+[x]) == len(basis)+1:
            cand = set(span(basis+[x]))
            if not any(s in cand and t in cand for s, t in pairs):
                basis.append(x)
    assert len(basis) == a
    for x in field.H:
        if rank(basis+[x]) == len(basis)+1:
            basis.append(x)
    vals = span(basis)
    idx = {x: i >> a for i, x in enumerate(vals)}
    assert sorted(vals) == field.H
    reps = Counter(frozenset(span([idx[x], idx[y]])) for x, y in pairs)
    assert all(len(p) in (2, 4) for p in reps)
    planes = [p for p in reps if len(p) == 4]
    d, k = n-1-a, m-a
    actual, merged = Counter(), Counter()
    good = disagreements = 0
    for rows in subspaces(d, k):
        S = set(span(rows))
        U = basis[:a]+[vals[i << a] for i in rows]
        elements = set(span(U))
        x = sum(u in elements and v in elements for u, v in pairs)
        z = sum(p <= S for p in planes)
        assert x == sum(count for p, count in reps.items() if p <= S)
        assert z <= x
        disagreements += int(x != z)
        actual[x] += 1
        merged[z] += 1
        if not x and rank(field.mul(u, v) for u in U for v in U) == n:
            good += 1
    total = sum(actual.values())
    assert total == gaussian(d, k) >= 2**(k*(d-k))
    for j in range(1, 4):
        counts = Counter(rank(set().union(*items)) for items in combinations(planes, j))
        predicted = sum(v*gaussian(d-r, k-r) for r, v in counts.items() if r <= k)
        assert predicted == sum(v*comb(t, j) for t, v in merged.items())
    print(" seed", a, "completions", total, "planes", len(planes),
          "duplicates", sum(reps[p]-1 for p in planes), "X!=Z", disagreements,
          "X", sorted(actual.items()), "singleton full span", good)


def bounds():
    assert 29**25 < 2**122
    cases = 0
    for m in [4096, 10000, 2**16, 2**32, 10**50, 10**100, 10**200]:
        for a in [1, isqrt(m), m//128, m//64, 10**(len(str(m))*24//25)]:
            L = m//(64*(a+isqrt(m-1)+1))
            if not L:
                continue
            assert 2*L <= m-a
            assert 2*((2*a+4*L+16)*(L+2)+L) <= m
            cases += 1
    for j in range(1, 129):
        for a in (1, 8, 256):
            B = 1 << (2*a+4*j+6)
            C = 1 << ((2*a+4*j+16)*(j+2))
            assert 8**j*2**(2*j+a) + 12**j*B**j*(2+B) <= 4*12**j*B**(j+1) <= C
    inversions = 0
    for L in range(1, 25):
        for k in range(L):
            for v in range(41):
                approx = sum((-1)**(j-k)*comb(j, k)*comb(v, j) for j in range(k, L))
                err = abs(approx - int(v == k))
                assert err == (0 if v < L else comb(v, k)*comb(v-k-1, L-1-k))
                assert err <= comb(L, k)*comb(v, L)
                inversions += 1
    print("truncation cases", cases, "moment inequalities", 384, "inversions", inversions)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    bounds()
    for poly in [0x11b, 0x409, 0x1053, 0x1100b]:
        F = Field(poly)
        root = next(x for x in F.H if x not in (0, 1))
        pairs = F.pairs(1, root)
        if F.n == 8:
            completions(F, pairs, root, 1)
            completions(F, pairs, root, 2)
        if F.n == 10:
            completions(F, pairs, root, 3)
        c = next(x for x in range(2, F.q) if x not in F.solve and F.sq[x] != (1 ^ x))
        pairs = F.pairs(c, 1)
        if F.n == 8:
            completions(F, pairs, 1, 1)
