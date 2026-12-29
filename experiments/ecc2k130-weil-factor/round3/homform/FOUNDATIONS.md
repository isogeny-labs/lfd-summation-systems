# E^131-Jacobian question: Hom-form foundations (verified)

PR #740, 2026-12-29. `efield_collapse.py` (exact integer arithmetic, exit 0).
These are the established, computation-backed facts; the verdict (does an
ordinary E^131 Jacobian exist?) is in REPORT.md once the char-p literature is
in.

## Established

1. **Geometric collapse.** Over `F_{2^131}` (already, not just `F_2-bar`) the
   130-dim factor `A` becomes `E'^130` with `E' = E_0 x F_{2^131}`, because
   `(alpha zeta^j)^131 = alpha^131` for every `j`. Hence
   `Jac(C) ~ E x A ~ E^131` over `F_2-bar`, `E` the base-change of
   `E_0 : y^2+xy=x^3+1`.

2. **E is ordinary with maximal CM.** `t_131` is odd so `E'` is ordinary;
   `End(E_0) = Z[alpha] = O_{Q(sqrt-7)}` is the maximal order (`disc = -7`,
   `h = 1`), and base change keeps it maximal, so `End(E) = O_{-7}`.

3. **Conductor = U_131.** `Z[Frob_{F_{2^131}}] = Z[alpha^131] = Z + U_131 O_{-7}`
   has conductor exactly `|U_131| = 263 * p2` in `O_{-7}` (because `t_131` and
   `U_131` are odd and `alpha^131 = (t_131 + U_131 sqrt(-7))/2`). The Hom-form
   conductor is the SAME `U_131` that bounds the gluing degree -- a clean
   consistency with the Kani constraint `n | 131*263*p2`.

4. **Hom-form reduction.** ppavs on `E^131` <-> positive-definite unimodular
   Hermitian `O_{-7}`-lattices of rank 131 (Serre's Hermitian appendix to
   Lauter). The product polarization `O^131` is decomposable (not a Jacobian);
   a Jacobian of a smooth curve must be an **indecomposable** such lattice
   (necessary, not sufficient -- Schottky for `g >= 4`), carrying an `F_2`
   descent structure (lead 1's parity rule).

5. **No rank obstruction.** The Minkowski-Siegel-Hermitian mass of the genus of
   rank-131 unimodular `O_{-7}`-lattices is `~ 10^9381` (factorial-dominated;
   the `L`-factors are `O(1)`). Automorphism groups are finite and decomposable
   (orthogonal-sum) classes are a vanishing fraction, so indecomposable
   unimodular Hermitian `O_{-7}`-lattices of rank 131 are abundant. **The
   Hom-form imposes no upper bound on the rank; it does not obstruct 131.**

## What remains for the verdict

Whether an indecomposable one carries the `F_2` descent giving `E x A` AND lies
in the Torelli/Jacobian locus. The second is the Schottky problem in dim 131
(no decision procedure). The decisive external input is whether char-p
geometry gives an upper bound on `g` for an **ordinary** `E^g` Jacobian (would
close it) or constructions reaching large `g` (would confirm no soft
obstruction) -- pursued in LITERATURE.md.
