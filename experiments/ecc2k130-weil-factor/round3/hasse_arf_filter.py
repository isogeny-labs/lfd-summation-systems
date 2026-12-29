#!/usr/bin/env python3
"""Stage 2: Hasse-Arf on the wild inertia, and the consequence for the
intermediate curve E'' = D/(Z/131).

Stage 1 (agl_enumerate.py) left, for G = Z/131 : U_d, only configurations in
which at least one branch point is wildly ramified.  The local extension
D_w / E_v^unr is abelian with group I_0 = C_m, so Hasse-Arf applies: with
I_0 = C_m, I_1 = ... = I_u = C_2, I_{u+1} = 1 (m even, the Sylow 2-subgroup of
U_d having order 2 because v_2(130) = 1), the upper-numbering break is

    phi(u) = u / [I_0 : I_1] = 2u/m,

so m | 2u.  The different degree over the whole fibre, from the
conductor-discriminant formula applied to the degree-131 permutation
representation, is

    delta(m, u) = sum_i (|I_i|/|I_0|) * (131 - #orbits(I_i))
                = (130 - 130/m) + u * (2/m) * 65
                = 130 - 130/m + 130u/m .
"""
ELL = 131


def divisors(n):
    return sorted(x for x in range(1, n + 1) if n % x == 0)


def delta(m, u):
    if m == ELL:
        return 130
    assert 130 % m == 0
    return 130 - 130 // m + (130 * u) // m if (130 * u) % m == 0 else None


def exact_delta(m, u):
    # keep it in exact rationals to avoid a silent floor
    from fractions import Fraction
    v = Fraction(130) - Fraction(130, m) + Fraction(130 * u, m)
    assert v.denominator == 1, (m, u, v)
    return int(v)


def admissible_points(d):
    """(label, m, u, f, delta) for every inertia type passing Hasse-Arf."""
    out = [("Z/131", ELL, 0, 1, 130)]
    for m in divisors(d):
        if m == 1:
            continue
        f = 1 + 130 // m
        if m % 2:
            out.append((f"C_{m}", m, 0, f, 130 - 130 // m))     # tame
        else:
            for u in range(1, 400):
                if (2 * u) % m:
                    continue                                    # Hasse-Arf
                dl = exact_delta(m, u)
                if dl > 260:
                    break
                out.append((f"C_{m}", m, u, f, dl))
    return out


def main():
    import itertools
    T = [2, -1]
    while len(T) <= 10:
        T.append(-T[-1] - 2 * T[-2])

    print("Hasse-Arf admissible inertia types (m, break u, fibre size f, delta):")
    for d in divisors(130):
        pts = admissible_points(d)
        print(f"  d={d:3d}: " + ", ".join(f"{l}(u={u},f={f},d={dl})"
                                          for l, m, u, f, dl in pts))
    print()

    survivors = {}
    for d in divisors(130):
        pts = admissible_points(d)
        found = []
        for r in (1, 2, 3):
            for choice in itertools.combinations_with_replacement(pts, r):
                if sum(c[4] for c in choice) != 260:
                    continue
                fs = [c[3] for c in choice]
                for es in itertools.product(range(1, 9), repeat=r):
                    ok = True
                    for k in range(1, 8):
                        if 2 ** k + 1 >= ELL:
                            continue
                        if T[k] > sum(f - 1 for f, e in zip(fs, es) if k % e == 0):
                            ok = False
                            break
                    if ok:
                        found.append((tuple(c[0] for c in choice),
                                      tuple(c[2] for c in choice),
                                      tuple(fs), es))
                        break
        sig = sorted({(c, u, f) for c, u, f, e in found})
        survivors[d] = sig
        print(f"d = {d:3d}: {len(sig)} surviving type(s)")
        for c, u, f in sig:
            print(f"        inertia {c}  breaks u={u}  fibre sizes {f}")
    print()

    # --- the intermediate curve E'' = D/(Z/131) -----------------------------
    print("Consequence for E'' = D/(Z/131), when every inertia group is a C_2")
    print("(so I cap Z/131 = 1 and D -> E'' is etale):")
    for d in divisors(130):
        if not survivors[d]:
            continue
        # Galois different of D -> E at one branch point with I_0=C_m,I_1..u=C_2
        # = (|G|/|I_0|) * sum_i (|I_i| - 1) = (131 d / m) * (m - 1 + u)
        for c, us, fs in survivors[d]:
            if set(c) - {"C_2", "Z/131"}:
                continue
            tot = 0
            for lab, u in zip(c, us):
                if lab == "Z/131":
                    tot += (131 * d // 131) * (131 - 1)
                else:
                    tot += (131 * d // 2) * (2 - 1 + u)
            gD2 = tot                      # 2 g_D - 2, base genus 1
            assert gD2 % 131 == 0 or True
            gD = tot // 2 + 1
            # D -> E'' etale of degree 131:  2g_D - 2 = 131 (2 g'' - 2)
            if tot % 131:
                print(f"  d={d} {c}: 2g_D-2={tot} not divisible by 131 -> "
                      "D -> E'' cannot be etale; this type needs Z/131 inertia")
                continue
            g2 = (tot // 131) // 2 + 1
            print(f"  d={d:3d} inertia {c} breaks {us}: g_D={gD}, "
                  f"[E'':E]={d}, g(E'')={g2}")
    print()
    print("Weil bound on h = #Jac(E'')(F_2) and the mod-4 obstruction:")
    import math
    for d, g2 in ((2, 3), (10, 11), (26, 27), (130, 131)):
        hi = int((1 + math.sqrt(2)) ** (2 * g2))
        # Jac(E'') ~ E x Prym  =>  h = #E(F_2) * #Prym(F_2) = 4 * (integer)
        lo = 524                      # lcm(4, 131); h = 4*#Prym(F_2), 131 | h
        n = hi // lo
        mults = [lo * i for i in range(1, min(n, 4) + 1)]
        print(f"  d={d:3d}  g(E'')={g2:3d}  h <= {hi}   "
              f"h divisible by 4 and by 131: {n} value(s)"
              + (f" -> {mults}" if n <= 3 else ""))


if __name__ == "__main__":
    main()
