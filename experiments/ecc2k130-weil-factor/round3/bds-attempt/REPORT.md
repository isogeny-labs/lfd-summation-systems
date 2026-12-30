# Attempting the BDS construction past the primitive-root barrier

PR #740, 2026-12-30. Scripts `target_and_barrier.py`, `brute_ell5.py`,
`brute_ell5_deg12.py` (exact, no CAS; run to completion, outputs saved).

**Goal.** Build a curve `C/F_2` of genus `ell` with `Jac(C) ~ E_0 x A_ell`
(`A_ell` the `(ell-1)`-dim factor of `Res_{F_2^ell/F_2}(E_0)`), adapting the
Bouw-Diem-Scholten machine to the ECC2K-130 regime where `2` is a primitive
root mod `ell` (`ell = 131`). A success would be a genus-131 DLP target.

## Outcome: the attempt does NOT break the barrier.

No construction past the primitive-root barrier was found. Concretely:
- the only natural BDS realisation of the required eigenvalue pattern is a
  cyclic `Z/ell` cover of `E_0`, which round-3 Theorem 2 / PR #70 **closed**;
- an exhaustive brute force of genus-5 **hyperelliptic** curves over `F_2`
  (the smallest arithmetically-possible analog) found **no** realisation.

The window stays where the Hom-form verdict left it -- open, not obstructed --
but this adds concrete negative evidence on the "hard to construct" side.

## 1. The exact target (decisive, clean)

The curve must have L-polynomial
```
    P_C(T) = P_{E_0}(T) * P_{A_ell}(T) = 1 - t_ell T^ell + 2^ell T^(2 ell)
           = (1 - alpha^ell T^ell)(1 - beta^ell T^ell) = L_{E'}(T^ell),
```
`E' = E_0 x F_{2^ell}`. So `C` is a genus-`ell` curve whose zeta is `E_0`'s
pulled back along `T -> T^ell`: `N_k(C) = 2^k + 1` for `ell nmid k`, Frobenius
eigenvalues `{alpha zeta^j, beta zeta^j : j = 0..ell-1}`. (Matches round-3
Theorem 1.) This is the cleanest statement of what any construction must hit.

## 2. The barrier

The eigenvalue pattern `alpha * mu_ell` union `beta * mu_ell` is exactly what a
`Z/ell` action with quotient `E_0` produces -- a **cyclic degree-`ell` cover of
`E_0`**. Frobenius permutes the `ell-1` nontrivial characters by `chi -> chi^2`;
`2` a primitive root means they form a **single orbit of size `ell-1`**, so no
character eigenspace is `F_2`-rational and a ramified such cover gives
`N_3(C) <= #E_0(F_8) = 4` against the required `N_3 = 9`. Closed. Any BDS-style
construction realising the pattern through a `Z/ell` action on a quotient `= E_0`
is this cover. Escaping needs non-cyclic (`A_ell`/`S_ell`) monodromy -- the open
residue -- or a source for the pattern with no `Z/ell` action (none known).

## 3. Why small analogs cannot be decided by polarization theory

- `ell = 3` (`t_3 = +5`): `N_3 = 9 - 15 = -6 < 0`, so **no genus-3 curve** has
  `Jac ~ E_0 x A_3`. But `ell = 3` is unrepresentative (`t_ell > 0`, unlike
  `t_131 < 0`) and is the *only* analog of genus `<= 3`, where "indecomposable
  ppav `=` Jacobian" would have made it decidable.
- Every arithmetically-possible primitive-root analog (`ell = 5,11,13,...,131`,
  all with `t_ell` giving `N_ell >= 0`) has genus `= ell >= 5`, i.e. already in
  the **Schottky regime**. So no small analog is decidable by the Howe/ppav
  machinery -- the same wall as `ell = 131`. Brute force over curves is the only
  decisive small-case tool.

## 4. Brute force at `ell = 5` (genus 5, smallest valid analog)

Target zeta `N_1..N_6 = (3, 5, 9, 17, 88, 65)`. Scanned all genus-5
**hyperelliptic** curves `y^2 + h(x) y = f(x)` over `F_2` in standard models:
- `deg f = 11, deg h <= 5` (imaginary, 1 point at infinity): 131072 curves;
- `deg f = 12, deg h <= 6` (degree-`2g+2`, infinity handled exactly): 524288
  curves.

**Result: 0 hits in 655360 curves.** The scan is non-vacuous: 12288 curves
reach `N_1 = 3` and 768 reach the full `P^1`-signature `N_1..N_4 = (3,5,9,17)`,
but **none** attains `N_5 = 88`. The obstruction is precisely at the `ell`-th
point count -- the near-Weil-boundary value `N_5 = 2^5 + 1 - 5 t_5 = 88`
(Weil cap `~89.6`). GF arithmetic validated against `E_0`'s own counts
(`4,8,4,16,44,56`, exact).

**Scope.** This rules out the **hyperelliptic** realisation at `ell = 5` (any
monodromy -- brute force does not care how the curve is built). Non-hyperelliptic
genus-5 curves are not enumerable in pure Python and are not covered; and
`ell = 5` is only the smallest analog, not `131`.

## 5. Verdict

The BDS construction does not adapt past the primitive-root barrier by any route
tried: the natural realisation is the closed cyclic cover, and the only decisive
small-case test (genus-5 hyperelliptic brute force) is negative. This is honest
negative evidence, not a closure: a non-hyperelliptic genus-5 curve, or a
genus-131 curve of some other kind, is not excluded, and the Hom-form showed no
obstruction exists in principle. The attempt sharpens the picture to:

- **target**: `P_C = (1 - alpha^ell T^ell)(1 - beta^ell T^ell)`, the obstruction
  concentrated at `N_ell` (the Weil-boundary count);
- **barrier**: primitive root `=>` single Frobenius orbit on characters `=>` the
  cyclic cover (the natural construction) is closed;
- **evidence**: no hyperelliptic realisation at `ell = 5`.

Constructing such a `C` -- the live attack -- remains open and now has a concrete
negative data point; closing it still needs a new `E^ell`-specific Schottky
argument.

## Caveats

- `brute_ell5*` cover hyperelliptic curves with a rational point at infinity in
  the standard models; a genus-5 hyperelliptic curve with no such model, and all
  non-hyperelliptic genus-5 curves, are not scanned. The `ell = 5` result is
  therefore a strong partial negative, not a proof of non-existence.
- `t_ell`, `N_ell` and the Weil band are exact; the "within Weil band" check uses
  a float `sqrt` for display only.
