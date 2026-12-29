#!/usr/bin/env python3
"""
Round 3, A_131/S_131 residue: admissible characteristic-2 inertia at a branch
point of a degree-131 cover C -> E, and what Riemann-Hurwitz (sum of differents
= 2*131-2 = 260) allows.  Pure Python.

Model (Serre, Corps Locaux IV).  At a geometric branch point v, the inertia
group I_0 <= G <= S_131 acts faithfully on the 131-point fibre; the lower
filtration is I_0 >= I_1 = P >= I_2 >= ... >= I_u > I_{u+1} = 1 with P the
(normal) wild 2-group and I_0/P cyclic of odd order m.  Conductor-discriminant
on the degree-131 permutation representation gives

    delta_v = sum_{i>=0} (|I_i| / |I_0|) * ind(I_i),   ind(X) = 131 - #orbits(X).

Enumeration rules used (each flagged in the output):
  R1  orbit sizes of a tame C_m divide m and their lcm is m (faithfulness);
  R2  orbit sizes of a 2-group are powers of 2, and a faithful group of order
      2^b with orbit sizes s_1..s_j embeds in prod Sym(s_i), so 2^b | prod (s_i!)_2;
  R3  the total fibre size is 131 (odd), so at least one orbit is a singleton;
  R4  delta_v is an integer (it is a different exponent sum);
  R5  for |P| = 2 the Artin-Schreier break u is prime to 2, i.e. u is odd;
  R6  ind(I_0) >= ind(I_1) >= ... >= ind(I_u) >= 1;
  R7  I_0 acts faithfully, so I_0 embeds in prod Sym(s_i) over its own orbits:
      |I_0| = m * 2^b must divide prod s_i!.
"""
from math import gcd
from itertools import combinations_with_replacement

N = 131
TOTAL = 2 * N - 2          # 260


# --------------------------------------------------------------- tame -------
def tame_types(maxdelta):
    """(m, orbit multiset, delta) for faithful C_m, m odd, with delta <= maxdelta."""
    out = []
    # ind = sum (s-1) over nontrivial orbits, s odd divisor of m, s >= 3
    # so ind is even and >= 2
    for m in range(3, 132, 2):
        divs = [d for d in range(3, m + 1) if m % d == 0]
        if not divs:
            continue
        # multisets of nontrivial orbit sizes with sum(s-1) <= maxdelta
        for r in range(1, maxdelta // 2 + 1):
            for ms in combinations_with_replacement(divs, r):
                ind = sum(s - 1 for s in ms)
                if ind > maxdelta or sum(ms) > N:
                    continue
                l = 1
                for s in ms:
                    l = l * s // gcd(l, s)
                if l != m:                       # R1 faithfulness
                    continue
                out.append((m, ms, ind))
    return out


# --------------------------------------------------------------- wild -------
def pow2_part(n):
    k = 1
    for i in range(2, n + 1):
        while i % 2 == 0:
            i //= 2
            k *= 2
    return k


def two_group_inds(maxind):
    """(order 2^b, orbit multiset, ind) admissible by R2/R3 with ind <= maxind."""
    out = []
    sizes = [2, 4, 8, 16, 32, 64]
    for r in range(1, maxind + 1):
        for ms in combinations_with_replacement(sizes, r):
            ind = sum(s - 1 for s in ms)
            if ind > maxind or sum(ms) > N:
                continue
            cap = 1
            for s in ms:
                cap *= pow2_part(s)              # (s!)_2 for s a power of 2
            b = 1
            while 2 ** b <= cap:
                if 2 ** b >= max(ms):            # must be at least the orbit size
                    out.append((2 ** b, ms, ind))
                b += 1
    return out


def factorial(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def orbit_multisets(ind, cap=N):
    """multisets of orbit sizes s>=2 with sum(s-1) = ind and sum(s) <= cap."""
    out = []
    def rec(rem, minsize, cur, tot):
        if rem == 0:
            out.append(tuple(cur))
            return
        for s in range(minsize, rem + 2):
            if s - 1 > rem or tot + s > cap:
                break
            rec(rem - (s - 1), s, cur + [s], tot + s)
    rec(ind, 2, [], 0)
    return out


def max_group_orders(ind):
    """for I_0 with ind(I_0)=ind: the set of (odd part, 2-part) caps of |I_0|."""
    caps = []
    for ms in orbit_multisets(ind):
        pr = 1
        for s in ms:
            pr *= factorial(s)
        two = 1
        o = pr
        while o % 2 == 0:
            o //= 2
            two *= 2
        caps.append((o, two))
    return caps


def faithful_ok(ind0, m, p2):
    """R7: is there an orbit multiset for I_0 with ind0 such that m*2^b | prod s! ?"""
    for odd, two in max_group_orders(ind0):
        if odd % m == 0 and two >= p2:
            return True
    return False


def enumerate_delta(maxdelta):
    """All admissible (kind, m, |P|, ind-vector, delta) with delta <= maxdelta."""
    res = []
    for m, ms, ind in tame_types(maxdelta):
        res.append(("tame", m, 1, (ind,), ind))
    winds = two_group_inds(maxdelta)
    indset = sorted(set(i for _, _, i in winds))
    minp2 = {}
    for order, ms, i in winds:
        minp2[i] = min(minp2.get(i, order), order)
    def p2_of(i):
        return minp2[i]
    for m in [1] + [x for x in range(3, 132, 2)]:
        for ind1 in indset:
            # ind(I_0) >= ind(I_1);  if m == 1 then I_0 = I_1
            for ind0 in ([ind1] if m == 1 else range(ind1, maxdelta + 1)):
                # the chain I_1 >= ... >= I_u, each ind <= ind1 (R6)
                for u in range(1, 2 * maxdelta + 2):
                    for S in range(u, u * ind1 + 1):
                        if S % m:                       # R4
                            continue
                        delta = ind0 + S // m
                        if delta > maxdelta or delta < 1:
                            continue
                        if m == 1 and ind0 != ind1:
                            continue
                        if not faithful_ok(ind0, m, p2_of(ind1)):   # R7
                            continue
                        if ind1 == 1 and m == 1:
                            # |P| = 2 exactly (one orbit of size 2) -> R5: u odd
                            if u % 2 == 0:
                                continue
                            if S != u:
                                continue
                        res.append(("wild", m, ind1, (ind0,) + (u,), delta))
    return res


print("Riemann-Hurwitz: sum_v delta_v = 2*131 - 2 =", TOTAL)
print()
print("Minimum of delta over all admissible nontrivial inertia types")
ALL = enumerate_delta(8)
dmin = min(d for *_, d in ALL)
print("   min delta =", dmin)
print("   types attaining delta = 2:")
seen = set()
for kind, m, p, iv, d in ALL:
    if d == 2:
        key = (kind, m, p, iv[0], iv[1] if len(iv) > 1 else None)
        if key in seen:
            continue
        seen.add(key)
        if kind == "tame":
            print("     tame   I_0 = C_%d, ind = %d  -> a single 3-cycle" % (m, iv[0]))
        else:
            print("     wild   m = %d, ind(P) = %d, ind(I_0) = %d, u = %d"
                  " -> a single transposition with one break at u = 1"
                  % (m, p, iv[0], iv[1]))
print()
print("   delta values <= 8 that occur:", sorted(set(d for *_, d in ALL)))
print("   tame deltas are always even (orbit sizes odd):",
      all(d % 2 == 0 for k, m, p, iv, d in ALL if k == "tame"))
print("   smallest ODD delta:", min([d for *_, d in ALL if d % 2], default=None),
      "(wild only)")
print()
print("CONSEQUENCES")
print("  (i)  every branch point has delta_v >= 2, so the number of geometric")
print("       branch points r satisfies  r <= 260/2 =", TOTAL // 2)
print("  (ii) r = 130 forces every branch point to be either a single tame")
print("       3-cycle (then G_geom = A_131) or a single wild transposition with")
print("       break u = 1 (then G_geom = S_131).")
print("  (iii) a purely tame cover has every delta_v even, and delta_v = ind(I_0,v)")
print("        <= 130, so r >= 2; r = 1 forces wild inertia.")
print()
# transitivity budget
print("  (iv) the inertia groups generate a transitive (indeed >= A_131) group,")
print("       so sum_v ind(I_0,v) >= 131 - 1 = 130.  Since delta_v >= ind(I_0,v),")
print("       the total 'wild excess' sum_v (delta_v - ind(I_0,v)) is at most")
print("       260 - 130 =", TOTAL - (N - 1))
print()
# explicit admissible configurations summing to 260
print("EXPLICIT ADMISSIBLE CONFIGURATIONS WITH sum delta = 260")
configs = [
    ("130 tame 3-cycles", 130, 2, "A_131", True),
    ("130 wild transpositions, u = 1", 130, 2, "S_131", True),
    ("65 tame 3-cycles + 65 wild transpositions", 130, 2, "S_131", True),
    ("2 tame branch points, I_0 = C_131 (131-cycle), ind = 130", 2, 130, "<= A_131?", False),
    ("1 wild branch point with delta = 260", 1, 260, "A_131 or S_131", True),
]
for name, r, d, grp, ok in configs:
    print("   %-52s r=%3d  delta=%3d  total=%4d  monodromy %s"
          % (name, r, d, r * d, grp))
print()
print("   the C_131 configuration: two branch points totally ramified, tame,")
print("   gives sum delta = 260 but the inertia is a 131-cycle, which generates")
print("   only Z/131 unless other branch points exist -- it is the affine case,")
print("   already closed by Theorem 2.  It is listed to show the enumeration is")
print("   not vacuous.")
