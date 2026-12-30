#!/usr/bin/env python3
"""
Round 3, A_131/S_131 residue: how much does Theorem 1 (N_k(C) = 2^k + 1 for
131 nmid k) constrain an A_131/S_131 cover?

For affine monodromy Z/131:U_d the filter was lethal because fix(g) in {0,1,131}.
For A_n/S_n, fix(g) ranges over 0..n, so the filter can only act through the
*global bookkeeping*: every closed point of C of degree m lies over a closed
point of E of degree d | m, and the fibre over a degree-d point of E is a
partition of 131 into cycle lengths l, each l contributing one closed point of C
of degree d*l.

So the exact question is the feasibility of the transport system

    (a)  for every m:   sum_{d | m} x_{d,m} = B_m(C) = B_m(P^1),
    (b)  for every d:   sum_{m : d | m} (m/d) * x_{d,m} = 131 * B_d(E),
         refined per fibre: each of the B_d(E) fibres is a partition of 131.

x_{d,m} = number of degree-m closed points of C over degree-d points of E.
This script builds an explicit solution for all d <= 10, hence an explicit
Frobenius cycle-type assignment making N_k(C) = 2^k+1 hold EXACTLY for k <= 10.
A solution is a certificate that the point-count filter does not close the
A_131/S_131 case.  (It is a certificate about the numerical data only; it does
not build a cover.)
"""
D = 10

def mobius(n):
    m, r, p = n, 1, 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            r = -r
        p += 1
    return -r if m > 1 else r

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

t = [2, -1]
while len(t) <= 1400:
    t.append(-t[-1] - 2 * t[-2])

NE = [None] + [2 ** k + 1 - t[k] for k in range(1, 1400)]
BE = {d: sum(mobius(e) * NE[d // e] for e in divisors(d)) // d for d in range(1, 1400)}
BC = {d: sum(mobius(e) * (2 ** (d // e) + 1) for e in divisors(d)) // d for d in range(1, 1400)}

print("B_d(E) , d=1..12 :", [BE[d] for d in range(1, 13)])
print("B_d(C) , d=1..12 :", [BC[d] for d in range(1, 13)], "(= B_d(P^1))")
print()

# ---- forced consequences of B_3(E) = 0 -------------------------------------
print("E has no closed point of degree 3, so every degree-3 point of C lies over")
print("a degree-1 point of E: x_{1,3} = B_3(C) =", BC[3],
      "-> the four Frobenius elements at E(F_2) carry exactly", BC[3], "3-cycles.")
print("Degrees d <= 60 with B_d(E) = 0:", [d for d in range(1, 61) if BE[d] == 0])
print()

# ---- build an explicit fibre assignment ------------------------------------
# fibres[d] = list of partitions of 131 (cycle lengths) for the B_d(E) points
fibres = {d: [[] for _ in range(BE[d])] for d in range(1, D + 1)}
used = {}                      # m -> number of degree-m points of C consumed
rem = {d: [131] * BE[d] for d in range(1, D + 1)}

def place(d, idx, l):
    m = d * l
    assert rem[d][idx] >= l, (d, idx, l)
    assert used.get(m, 0) < BC[m], ("ran out of degree-%d points of C" % m)
    fibres[d][idx].append(l)
    rem[d][idx] -= l
    used[m] = used.get(m, 0) + 1

# every closed point of C of degree m <= D must be placed somewhere.
# greedy: for each m ascending, place its B_m(C) points over a degree-d point of
# E (d | m, B_d(E) > 0) with enough room left, preferring the largest d.
for m in range(1, D + 1):
    todo = BC[m]
    for d in sorted([x for x in divisors(m) if x <= D and BE[x] > 0], reverse=True):
        l = m // d
        for idx in range(BE[d]):
            while todo > 0 and rem[d][idx] >= l:
                place(d, idx, l)
                todo -= 1
                if rem[d][idx] < l:
                    break
            if todo == 0:
                break
        if todo == 0:
            break
    assert todo == 0, ("could not place all degree-%d points of C" % m)

# fill the rest of every fibre with parts of length > D (degree > D points of C)
BIG = D + 1
for d in range(1, D + 1):
    for idx in range(BE[d]):
        while rem[d][idx] > 0:
            l = rem[d][idx] if rem[d][idx] <= 131 else 131
            # use the largest length so the resulting C-degree exceeds D
            l = max(l, 0)
            if l <= D:
                # merge: take back one part and extend -- instead use l itself but
                # ensure d*l > D by requiring l > D; if not, bump the previous part
                prev = fibres[d][idx].pop()
                used[d * prev] -= 1
                rem[d][idx] += prev
                l = rem[d][idx]
            place(d, idx, l)

ok = all(sum(f) == 131 for d in fibres for f in fibres[d])
print("every fibre over a closed point of E of degree <= %d is a partition of 131 :" % D, ok)
print("degree-m points of C consumed vs available:")
for m in sorted(used):
    tag = "EXACT" if (m <= D and used[m] == BC[m]) else ("ok" if used[m] <= BC[m] else "OVER")
    print("   m=%3d  used %5d  of  B_m(C)=%d   %s" % (m, used[m], BC[m], tag))
assert all(used[m] <= BC[m] for m in used)
assert all(used.get(m, 0) == BC[m] for m in range(1, D + 1))
print()
print("=> for k <= %d the identity  N_k(C) = sum_{d|k} d * (#F_{2^k}-rational pts" % D)
print("   of C over degree-d points of E)  holds with value 2^k+1 exactly:")
for k in range(1, D + 1):
    val = sum(d * sum(1 for dd in fibres if dd == d
                      for f in fibres[d] for l in f if l == k // d)
              for d in divisors(k) if d <= D)
    # equivalently sum_{d|k} d * x_{d,k}
    val = sum(d * sum(1 for f in fibres[d] for l in f if l == k // d)
              for d in divisors(k) if d <= D)
    # plus contributions of cycles of length dividing k/d, i.e. all e | k
    tot = 0
    for d in divisors(k):
        if d > D:
            continue
        for f in fibres[d]:
            for l in f:
                if (k // d) % l == 0:
                    tot += d * l
    print("   k=%2d :  N_k = %7d   target 2^k+1 = %7d   %s"
          % (k, tot, 2 ** k + 1, "OK" if tot == 2 ** k + 1 else "MISMATCH"))

print()
print("Sample fibre cycle types (cycle lengths of the Frobenius):")
for d in range(1, 4):
    for idx, f in enumerate(fibres[d]):
        print("   deg-%d point #%d of E : %s   (sum = %d, fix = %d)"
              % (d, idx, sorted(f, reverse=True)[:6], sum(f), f.count(1)))


# --------------------------------------------------------------------------
# Parity.  Splitting one part l into (l-a) + a flips the sign of the fibre
# permutation; choosing a with d*a > D and d*(l-a) > D keeps every count for
# m <= D untouched.  So the assignment can be forced into A_131 (all fibres
# even) or into the "G_arith = S_131, G_geom = A_131" shape (sign = (-1)^deg).
def sgn(f):
    return (-1) ** sum(l - 1 for l in f)

print()
print("parity before adjustment:",
      {d: [sgn(f) for f in fibres[d]] for d in range(1, 4)})

for d in range(1, D + 1):
    for idx, f in enumerate(fibres[d]):
        if sgn(f) == -1:
            l = max(f)
            a = None
            for cand in range(D // d + 1, l - D // d):
                if d * cand > D and d * (l - cand) > D:
                    a = cand
                    break
            assert a is not None, (d, idx, f)
            f.remove(l)
            used[d * l] -= 1
            f += [a, l - a]
            used[d * a] = used.get(d * a, 0) + 1
            used[d * (l - a)] = used.get(d * (l - a), 0) + 1

assert all(sum(f) == 131 for d in fibres for f in fibres[d])
assert all(used.get(m, 0) == BC[m] for m in range(1, D + 1)), \
    "low-degree counts disturbed"
assert all(used[m] <= BC[m] for m in used)
print("after adjustment every fibre permutation is EVEN :",
      all(sgn(f) == 1 for d in fibres for f in fibres[d]))
print("low-degree counts still exact for m <= %d :" % D,
      all(used.get(m, 0) == BC[m] for m in range(1, D + 1)))
for k in range(1, D + 1):
    tot = 0
    for d in divisors(k):
        if d > D:
            continue
        for f in fibres[d]:
            for l in f:
                if (k // d) % l == 0:
                    tot += d * l
    assert tot == 2 ** k + 1, k
print("N_k(C) = 2^k+1 still holds exactly for k = 1..%d with all Frobenii in A_131." % D)
print()
print("CONCLUSION: the point-count filter (Theorem 1) is SATISFIABLE for A_131")
print("and for S_131.  Unlike the affine case it closes nothing; its only")
print("non-vacuous consequences are bookkeeping ones, e.g. the two degree-3")
print("points of C must sit over E(F_2) as two 3-cycles in the four Frobenii.")
