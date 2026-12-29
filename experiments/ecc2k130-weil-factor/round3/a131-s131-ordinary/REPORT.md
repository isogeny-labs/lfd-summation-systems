# The ordinary + Jac(C)[2](F_2) attack on the A_n/S_n residue

Session 2026-12-29, PR #740. Script `ordinary_two_torsion.py` (exact integer
arithmetic, runs to completion; PARI/GP absent and blocked, none needed).

**Target.** The single case the round-3 analysis left open: `C/F_2` of genus
131 with `Jac(C) ~ E x A`, a degree-`n` map `f : C -> E` (`n` odd, dividing
`131*263*p2`), and geometric monodromy `A_n` or `S_n`. The `a131-s131` report
suggested pressing it with "`C` ordinary and `Jac(C)[2](F_2) = Z/2` versus 130
wild transpositions."

## Verdict: POWERLESS. The test does not close the case.

Both halves of the test are *forced* by the isogeny class and are
*simultaneously satisfiable*; the wild ramification an `A_n/S_n` cover carries
is exactly what an ordinary curve permits. Pressed on five fronts, every one
is consistent. This is a genuine negative — a fourth independent test (after
the Artin constraint, the point-count filter and the explicit-formula bounds)
that `A_n/S_n` survives — not a gap in the argument.

### What is forced (all verified)

1. **`C` is ordinary.** `E` is ordinary (`deg(L_E mod 2) = 1 = g`) and `A` is
   ordinary (`deg(L_A mod 2) = 130 = g`, equivalently its middle coefficient
   `U_131` is odd). p-rank is an isogeny invariant and additive, so
   `p-rank(Jac C) = 1 + 130 = 131 = genus`: `C` is ordinary. This is *forced*,
   and it is *consistent* — ordinarity is not an obstruction, it is automatic.

2. **`Jac(C)[2](F_2) = Z/2`,** forced and isogeny-invariant. For an ordinary
   abelian variety the 2-rank of its `F_2`-points equals the multiplicity of
   `(1-T)` in `L mod 2`. `L_E mod 2 = 1 + T` gives multiplicity 1; `L_A(1) = N`
   is odd so `(1-T)` does not divide `L_A mod 2`, multiplicity 0. Hence
   `dim Jac(C)[2](F_2) = 1`. (Cross-check: `#Jac(C)(F_2) = 4N`, `v_2 = 2`,
   2-Sylow of order 4 with 2-rank 1, i.e. `Z/4`.)

### Why each attack front is consistent, not contradictory

- **The `E` part supplies exactly the `Z/2`.** `f* : E[2](F_2) = Z/2 ->
  Jac(C)[2](F_2)` is split-injective (`deg f = n` odd), and `A(F_2)` has odd
  order `N` so contributes no rational 2-torsion. The `Z/2` is fully accounted
  for; nothing is left over to contradict.

- **Deuring-Shafarevich on the discriminant cover (`S_n`).** The sign map gives
  a `Z/2` Artin-Schreier subcover `E_disc = D/A_n -> E`, branched at the odd
  (transposition) branch points, `R` of them, each wild with break `u = 1`
  (different 2). DS in char 2 gives `gamma(E_disc) = R + 1`, and
  Riemann-Hurwitz gives `g(E_disc) = R + 1`: `E_disc` is **ordinary for every
  `R`** (checked `R = 65, 100, 130`). Exactly as it must be for a subcover of an
  ordinary curve. Its Prym `P` (dim `R`) is the *sign*-isotypic part of
  `Jac(D)`; sign is **not** a constituent of the permutation module
  `1 + std`, so `P` is orthogonal to `Jac(C)` and its rational 2-torsion never
  enters `Jac(C)[2](F_2)`. No contradiction.

- **The 130 wild points cannot inflate `Jac(C)[2](F_2)`.** Ordinarity supplies
  `Jac(C)[2](F_2-bar) = (Z/2)^131`, but the wild branch points live on `E`,
  which has only 4 rational, 2 degree-2 and **no** degree-3 points. 130
  geometric branch points must sit in Galois orbits of growing degree, so the
  2-torsion they generate is defined over extensions, not over `F_2`. The
  geometry *forces* `Jac(C)[2](F_2) = Z/2`, matching the isogeny class rather
  than contradicting it. (For `A_n` there is no sign cover; the minimal wild
  inertia is a double transposition, two wild points of different 2 each, 65
  such branch points — same conclusion.)

- **Weil pairing.** `Jac(C)[2](F_2) = Z/2` is 1-dimensional; the alternating
  Weil pairing is automatically zero on it (isotropic). No parity obstruction.

### New necessary conditions it does yield

- **NC1.** The cover is weakly ramified: every wild branch point has break
  `u = 1` (different exactly 2), and the branch locus carries total different
  `260`. Minimal profiles: `S_n` — 130 wild transpositions; `A_n` — 65 wild
  double transpositions; or mixtures with tame 3-cycles (different 2 each).

- **NC2 (`S_n` only).** The discriminant cover `E_disc -> E` is a specific
  *ordinary* Artin-Schreier `Z/2`-cover of `E` with `R` simple-pole branch
  points (`R` = number of odd branch points), `gamma(E_disc) = g(E_disc) =
  R + 1`.

- **NC3.** The branch points are spread across Galois orbits of degree growing
  at least like `log`, because `E` has `O(2^k/k)` points of degree `k` and no
  degree-3 point at all; they cannot be concentrated at small degree.

### What would be needed to actually close it

The test would bite only if some structure *forced extra `F_2`-rational
2-torsion* — e.g. if the point-count signature forced a wild branch point to be
`F_2`-rational in a way that produced a second rational 2-torsion class in
`Jac(C)` itself (not in an orthogonal isotypic piece). It does not: `E_disc` is
not a subcover of `C` (`Stab(1) = S_{n-1} \not\subseteq A_n`), so its rational
2-torsion is invisible to `Jac(C)`. Closing `A_n/S_n` needs a genuinely
different invariant — the honest residue remains whether `Jac(C) ~ E^131` over
`F_2-bar` can occur with `E` ordinary.

## Caveats

- NC1's break-`u=1` uses that ordinary curves are weakly ramified in their
  `p`-power inertia (Nakajima 1987); the different lower bound `>= 2` itself is
  from the round-3 `a131-s131/` enumeration and does not need ordinarity.
- The DS and RH computations assume the minimal (break 1) profile at each wild
  point; a non-minimal profile would make `C` non-ordinary and is excluded by
  ordinarity, so the restriction is justified, not assumed away.
- Everything is consistency checking of necessary conditions; none of it
  asserts existence of such a `C`.
