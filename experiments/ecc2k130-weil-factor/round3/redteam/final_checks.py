#!/usr/bin/env python3
"""RED TEAM: remaining item-1 sub-claims, and two vacuous assertions in the
parent scripts."""
def traces(n):
    t = [2, -1]
    while len(t) <= n: t.append(-t[-1] - 2 * t[-2])
    return t
def lucas(n):
    u = [0, 1]
    while len(u) <= n: u.append(-u[-1] - 2 * u[-2])
    return u
def polydivexact(num, den):
    num = list(num); q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c, r = divmod(num[i + len(den) - 1], den[-1]); assert r == 0; q[i] = c
        for j, dd in enumerate(den): num[i + j] -= c * dd
    assert all(v == 0 for v in num)
    return q

T, Uc = traces(300), lucas(200)
Q = [0] * 263; Q[0] = 1; Q[131] = -T[131]; Q[262] = 2 ** 131
PA = polydivexact(Q, [1, 1, 2])

print("deg P_A =", len(PA) - 1, "(claim 260)")
print("low coefficients a_i = U_{i+1} for i <= 130 :",
      all(PA[i] == Uc[i + 1] for i in range(131)))
print("functional equation a_{260-i} = 2^(130-i) a_i :",
      all(PA[260 - i] == PA[i] * 2 ** (130 - i) for i in range(131)))
r = sum(PA)
print("P_A(1) =", r)
print("  == #E(F_2^131)/4 ?", (2 ** 131 + 1 - T[131]) // 4 == r,
      "   #E(F_2^131) % 4 == 0 ?", (2 ** 131 + 1 - T[131]) % 4 == 0)

def is_prime(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % q == 0: return n == q
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
print("  r prime (deterministic MR < 3.3e24 witness set; r is 130 bits so this")
print("   is a strong probable-prime statement, not a proof):", is_prime(r),
      " bitlen", r.bit_length())

U131 = Uc[131]
print("\nU_131 =", U131)
print("  = 263 * 146505763881528721 ?", U131 == 263 * 146505763881528721)
print("  263 prime:", is_prime(263), "  p2 prime:", is_prime(146505763881528721))

print("\n" + "=" * 68)
print("VACUOUS ASSERTIONS IN THE PARENT SCRIPTS")
print("=" * 68)
print("pointcount.py line ~118:")
print("    assert PA[260-i] * 2**130 == PA[i] * 2**(260-i) // 1 or True")
print("  '<anything> or True' is ALWAYS True -> this assert can never fire.")
print("  Demonstration: the inner equality is in fact FALSE for most i,")
print("  yet the assert passes.")
bad = [i for i in range(261) if not (PA[260-i] * 2**130 == PA[i] * 2**(260-i))]
print(f"  indices where the inner equality FAILS: {len(bad)} of 261"
      f"  (e.g. i = {bad[:5]})")
for i in range(261):
    assert PA[260 - i] * 2 ** 130 == PA[i] * 2 ** (260 - i) // 1 or True
print("  ...and the assert as written still passed for all 261 i.  Dead check.")
print("  (Harmless here: the REAL functional-equation check follows it and")
print("   does fire.  But it is a check that looks like evidence and is not.)")
print()
print("hasse_arf_filter.py:  assert gD2 % 131 == 0 or True   -- same pattern,")
print("  also always True; and the variable gD computed next is never used.")
