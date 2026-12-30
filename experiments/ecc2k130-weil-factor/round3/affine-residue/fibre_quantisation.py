#!/usr/bin/env python3
"""Round 3, affine residue: EXACT fibre quantisation over F_8.

Continues round3/REPORT.md.  Round 3 left exactly three ramification types for
a degree-131 cover C -> E over F_2 with Jac(C) ~ E x A and geometric monodromy
G_geom = Z/131 : U_d, d even:

  TYPE 1  one geometric branch point, inertia C_2, Hasse-Arf break u = 3, f = 66
  TYPE 2  two geometric branch points, inertia C_2, breaks u = 1, f = 66
  TYPE 3  one with inertia Z/131 (f = 1) and one with C_2, u = 1 (f = 66)

Round 3's filter (2e) used the *inequality* "a branch fibre contributes at most
f_i rational points".  That is slack.  This script installs the exact statement.

  LEMMA (fibre quantisation).  Let G_arith <= AGL(1,131) = Z/131 : U_130 be the
  arithmetic monodromy group (G_arith normalises G_geom, and for G_geom with a
  normal Sylow-131 the Sylow is characteristic, so G_arith <= N_{S_131}(Z/131)
  = AGL(1,131)).  Let P be a closed point of E of degree b, b | k.  The number
  of F_(2^k)-rational points of C lying over P is:

    * P unramified:   fix(Frob_P^?) in {0, 1, 131}, because for g = (x -> ax+b)
                      in AGL(1,131),  fix(g) = 131 (g = 1), 0 (a = 1, b != 0),
                      1 (a != 1).
    * P ramified, inertia I = C_m (m | 130, m > 1):  EXACTLY 1 or EXACTLY
                      1 + 130/m.  Geometric points of the fibre = I-orbits on
                      F_131; normalising I = <x -> gx> (ord g = m) to fix 0,
                      N_G(I) = Stab(0) = U_130, so the Frobenius lift acts by
                      x -> cx.  The orbit {0} is always fixed; the orbit of
                      x != 0 is fixed iff c^k x in <g>x iff c^k in <g>.  That is
                      an all-or-nothing condition independent of x, so either
                      only {0} survives (1 point) or all 1 + 130/m do.
    * P ramified, inertia Z/131: the fibre is one point, always rational.

  Moreover for k <= 7 the value 131 is impossible, since Theorem 1 of round 3
  gives N_k(C) = 2^k + 1 < 131.

  THEOREM (this script).  #E(F_8) = 4 and N_3(C) = 9.  In every one of the
  three surviving types, for every even d, no assignment of admissible fibre
  values to the four points of E(F_8) sums to 9.  All three types are closed.

Pure-Python exact integer arithmetic.  No CAS (PARI/GP, Sage, Magma are not
available in this container and installing them is blocked).
"""
import itertools

ELL = 131


def traces(n):
    """t_k = alpha^k + beta^k for E : y^2+xy = x^3+1 over F_2, t_{k+1} = -t_k-2t_{k-1}."""
    t = [2, -1]
    while len(t) <= n:
        t.append(-t[-1] - 2 * t[-2])
    return t


T = traces(16)


def nE(k):
    """#E(F_(2^k))."""
    return 2 ** k + 1 - T[k]


def nC(k):
    """N_k(C) = 2^k + 1 for 131 nmid k   (round 3, Theorem 1)."""
    assert k % ELL != 0
    return 2 ** k + 1


# --------------------------------------------------------------------------
# the three surviving configurations, as lists of closed branch points
#   (label, m, f, degree of the closed point, multiplicity of geometric pts)
# --------------------------------------------------------------------------
def configurations():
    """Every Frobenius-stable arrangement of the geometric branch points.

    Round 3 (2c): every admissible different degree is >= 104 and the total is
    260, so there are AT MOST TWO geometric branch points.  Hence:
      - a single geometric branch point is Frobenius-stable: degree 1;
      - two geometric branch points of *different* inertia type cannot be
        swapped by Frobenius: both degree 1;
      - two geometric branch points of the *same* type are either two rational
        points, or one closed point of degree 2.
    """
    return [
        ("type 1 (C_2, u=3; one branch pt)",
         [("C_2", 2, 66, 1)]),
        ("type 2 (C_2,u=1 twice; two rational branch pts)",
         [("C_2", 2, 66, 1), ("C_2", 2, 66, 1)]),
        ("type 2' (C_2,u=1 twice; ONE branch pt of degree 2)",
         [("C_2", 2, 66, 2)]),
        ("type 3 (Z/131 + C_2,u=1; both rational)",
         [("Z/131", ELL, 1, 1), ("C_2", 2, 66, 1)]),
    ]


def fibre_values(label, m, f, k):
    """Admissible numbers of F_(2^k)-rational points of C in a branch fibre."""
    if label == "Z/131":
        return (1,)
    return (1, f)


def unramified_values(k):
    vals = [0, 1]
    if ELL <= nC(k):            # a totally split fibre needs 131 <= N_k(C)
        vals.append(ELL)
    return tuple(vals)


def feasible(config, k, verbose=False):
    """Is there an assignment of fibre values over E(F_(2^k)) summing to N_k(C)?

    Returns the list of witnessing assignments (empty list = CLOSED at this k).
    """
    target = nC(k)
    pts = nE(k)
    # branch points rational over F_(2^k): those whose closed degree divides k;
    # a closed branch point of degree b contributes b points of E(F_(2^k)).
    ram_slots = []
    for (label, m, f, b) in config:
        if k % b == 0:
            ram_slots.extend([(label, m, f)] * b)
    n_unram = pts - len(ram_slots)
    assert n_unram >= 0, (config, k, pts, len(ram_slots))
    uvals = unramified_values(k)
    out = []
    ram_choices = [fibre_values(l, m, f, k) for (l, m, f) in ram_slots]
    for rc in itertools.product(*ram_choices):
        rest = target - sum(rc)
        # distribute `rest` over n_unram unramified fibres with values in uvals
        for counts in _compositions(rest, n_unram, uvals):
            out.append((rc, counts))
            if len(out) > 3:
                return out
    return out


def _compositions(total, n, vals):
    """All multisets (as value->count dicts) of size n from vals summing to total."""
    res = []
    vals = sorted(vals)

    def rec(i, left_slots, left_sum, acc):
        if i == len(vals):
            if left_slots == 0 and left_sum == 0:
                res.append(dict(acc))
            return
        v = vals[i]
        maxc = left_slots if v == 0 else min(left_slots, left_sum // v if v else left_slots)
        for c in range(maxc + 1):
            if left_sum - c * v < 0:
                continue
            acc[v] = c
            rec(i + 1, left_slots - c, left_sum - c * v, acc)
            del acc[v]
    if total < 0:
        return res
    rec(0, n, total, {})
    return res


def main():
    print("E : y^2 + xy = x^3 + 1 over F_2")
    print("t_k      k=1..8 :", T[1:9])
    print("#E(F_2^k) k=1..8 :", [nE(k) for k in range(1, 9)])
    print("N_k(C)    k=1..8 :", [nC(k) for k in range(1, 9)])
    print()
    print("closed points of E of degree 3:",
          (nE(3) - nE(1)) // 3, " -> every F_8-point of E is F_2-rational")
    print("admissible unramified fibre values by k:",
          {k: unramified_values(k) for k in range(1, 9)})
    print()

    print("=" * 74)
    print("Feasibility of  sum(fibre values over E(F_2^k)) = N_k(C)")
    print("=" * 74)
    verdict = {}
    for name, config in configurations():
        print(f"\n{name}")
        row = []
        for k in range(1, 8):
            sols = feasible(config, k)
            ok = bool(sols)
            row.append((k, ok))
            pts = nE(k)
            ram = sum(b for (_, _, _, b) in config if k % b == 0)
            msg = "feasible" if ok else "IMPOSSIBLE"
            extra = ""
            if ok:
                rc, counts = sols[0]
                extra = f"   e.g. branch={rc} unram={counts}"
            print(f"   k={k}: #E(F_2^{k})={pts:4d} ({ram} ramified), "
                  f"target N_k(C)={nC(k):4d}  -> {msg}{extra}")
        verdict[name] = row
    print()
    print("=" * 74)
    print("VERDICT")
    print("=" * 74)
    for name, row in verdict.items():
        bad = [k for k, ok in row if not ok]
        print(f"  {name}")
        print(f"      first k with no admissible assignment: "
              f"{bad[0] if bad else 'NONE (open)'}   (all bad k <= 7: {bad})")
    allbad = all(any(not ok for k, ok in row) for row in verdict.values())
    print()
    print("ALL FOUR CONFIGURATIONS CLOSED:", allbad)
    print()
    print("Note: the kill is independent of d.  The admissible fibre values are")
    print("{0,1} for unramified, {1,66} for a C_2 branch point and {1} for a")
    print("Z/131 branch point; with at most 2 branch points and #E(F_8) = 4 the")
    print("attainable totals over F_8 are at most 4, or lie in 66..69 / 132..134,")
    print("and 9 is in no such set.")
    assert allbad
    appendix()


def appendix():
    """How much of round-3 Theorem 3 does the F_8 argument actually need?

    The F_8 kill uses only that every branch inertia is C_2 or Z/131.  If other
    inertia orders were allowed, some would survive F_8 -- so the argument is
    NOT independent of round 3's Hasse-Arf elimination.  This lists exactly
    which inertia multisets would slip through, so the dependency is explicit.
    """
    print()
    print("=" * 74)
    print("APPENDIX: which inertia orders would survive the F_8 test?")
    print("=" * 74)
    fs = {m: 1 + 130 // m for m in (2, 5, 10, 13, 26, 65, 130)}
    fs[ELL] = 1
    print("  fibre sizes f = 1 + 130/m:", fs)
    target, pts = nC(3), nE(3)
    survivors = []
    labels = sorted(fs)
    # r = 0, 1 or 2 rational branch points
    for r in range(0, 3):
        for combo in itertools.combinations_with_replacement(labels, r):
            unram = pts - r
            if unram < 0:
                continue
            for choice in itertools.product(*[(1, fs[m]) for m in combo]):
                rest = target - sum(choice)
                if 0 <= rest <= unram:
                    survivors.append((combo, choice, rest))
    print(f"  #E(F_8) = {pts}, N_3(C) = {target}")
    if survivors:
        print("  inertia multisets whose F_8 fibre sums CAN reach 9:")
        for combo, choice, rest in survivors:
            print(f"      inertia orders {combo}: branch fibres {choice} + "
                  f"{rest} unramified points with 1 rational point each")
    else:
        print("  none")
    bad_ms = sorted({m for combo, _, _ in survivors for m in combo})
    print(f"  inertia orders involved: {bad_ms}")
    print("  Every one of these is eliminated by round-3 Theorem 3"
          " (conductor-discriminant + Hasse-Arf),")
    print("  so the F_8 argument CLOSES the affine case only in combination"
          " with that theorem.")
    assert all(set(combo) & {2, ELL} == set() or len(set(combo) - {2, ELL}) > 0
               for combo, _, _ in survivors), \
        "no survivor may consist only of C_2 / Z-131 inertia"


if __name__ == "__main__":
    main()
