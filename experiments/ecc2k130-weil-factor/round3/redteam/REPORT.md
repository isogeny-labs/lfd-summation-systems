# Red-team review of round3/REPORT.md (non-Galois cover-of-E residue)

Reviewer: red-team session 2026-12-29. Target: the committed REPORT.md on
branch `claude/ecc2k130-nongalois-cover-20261229` plus its working-tree edits
(odd_d_direct.py section + "gluing degree is odd" section, which are
uncommitted; the gluing section is NOT reviewed here — it is outside the 8
assigned claims and is working-tree-only).

Method: every number and inference below was re-derived by code I wrote under
`redteam/`, never by re-running the parent's own scripts:
`item1_pointcount.py` (cyclotomic arithmetic in `Z[zeta_131]` from scratch),
`items2to6_independent.py` and `item6_independent.py` (brute-force permutation
groups on `F_131`, Burnside orbit counts, abelianisation), `subclaims.py`,
`items7and8_independent.py`, `final_checks.py`. Pure-Python exact integer /
`Fraction` arithmetic only; no CAS, no installs.

Severity ordering: the two findings that weaken a stated theorem come first.

---

## BROKEN / OVERCLAIMED (highest severity)

### Item 7 — Theorem 4 (d = 2) is overclaimed; the twisted case voids the closure

The arithmetic is all correct (see "CONFIRMED details" below): `g(E'')=3`,
Weil bound `(1+sqrt2)^6 = 99+70*sqrt2`, floor `197`, `lcm(4,131)=524 > 197`,
and `4 | h` via Tate. **But the class-field-theory step requires the cyclic
degree-131 cover `D -> E''` to be UNTWISTED** — i.e. the 131 deck
transformations must be `F_2`-rational, equivalently `G_arith = G_geom`.
Hypothesis H3 of the parent constrains only the *geometric* monodromy
`G_geom = Z/131:U_d`; it says nothing about `G_arith`. Because
`N_{S_131}(Z/131) = AGL(1,131)`, the admissible arithmetic monodromy is
`Z/131:U_{d'}` with `d | d' | 130`, and for `d' > d` the Frobenius conjugates
`Z/131` nontrivially — the twisted (Kummer / `mu_131`) case, whose existence
condition is a `chi`-eigenspace statement, **not** `131 | h`. So `524 | h` is
not forced and Theorem 4's proof does not apply.

This is not a hypothetical corner. `A` carries Frobenius eigenvalues
`alpha*zeta^j` — the `zeta^j` (primitive 131st roots of unity) are the
signature of a `mu_131`-twisted object, so the twisted case is plausibly the
*only* arithmetically relevant one, which would make Theorem 4 nearly vacuous
for the actual window question.

The report **concedes the twist in its Caveats**, but:
- Theorem 4's statement ("`d = 2` with types 1 or 2 is impossible") omits the
  qualifier;
- the status table marks "`d = 2`, types 1 and 2" as **closed, Theorem 4**
  while marking the structurally identical "`d in {10,26,130}`, types 1 and 2"
  as **open** — an inconsistency, since the same twist loophole applies to all
  of them (only the Weil bound differs, and it does not bite for `d=2` either
  once the twist is admitted);
- the Caveat even mis-routes the escape ("folded into the open row for type 3"),
  but a twisted *type 1/2* cover is not type 3.

Cheapest fix / test: either (a) restate Theorem 4 as "`d=2`, types 1-2,
**untwisted**" and move `d=2` to the open list, or (b) prove the twisted
`mu_131`-torsor is also impossible for `g(E'')=3` (a genuinely different
argument — count `F_2`-rational 131-torsion-twists of `Jac(E'')`, or bound the
`chi`-eigenspace). Verdict: **math CONFIRMED, closure BROKEN as stated.**

### Item 8 — Theorem 5: the conclusion is true but the stated proof is a non-sequitur

The report proves "`P_A` is irreducible over `Q`" from "its 260 roots
`alpha*zeta^a, beta*zeta^a` are distinct." **Distinct roots give *squarefree*,
not *irreducible*.** This is a logical gap, not a typo.

Exhibited counterexample to the inference (exact, in `Z[T]`): run the report's
own sentence verbatim with `ell = 7`, same curve, same `alpha/beta`. The 12
roots are distinct for exactly the report's reason ("`alpha/beta` not a root of
unity"), yet

```
P_A^(7) = (1,-1,-1,3,-1,-5,7,-10,-4,24,-16,-32,64)
        = [1,3,2,-1,4,12,8] * [1,-4,9,-15,18,-16,8]
```

factors into two degree-6 polynomials over `Z` (verified: product equals
`P_A^(7)` coefficient-by-coefficient). The reason: `Q(sqrt(-7)) = Q(alpha)` is
the quadratic subfield of `Q(zeta_7)` (7 ≡ 3 mod 4, `7* = -7`), so the Galois
orbit of `alpha*zeta` has size 6, not 12.

The `ell = 131` **conclusion is nevertheless correct**, by the argument the
report omits: the quadratic subfield of `Q(zeta_131)` is `Q(sqrt(-131))`
(131 ≡ 3 mod 4), and `(-7)(-131)=917` is not a square, so
`sqrt(-7) notin Q(zeta_131)`, `[Q(alpha,zeta_131):Q]=260`, and the stabiliser
of `alpha*zeta` in the Galois group is trivial — the orbit is all 260 roots,
so `P_A` is irreducible. I verified the complementary fact that the
`ell=7`-style "quadratic-residue split" at `ell=131` does **not** yield real,
let alone integer, coefficients (max imaginary part ~4e15), consistent with
irreducibility.

The rest of Theorem 5 is sound: Grothendieck-Ogg-Shafarevich gives
`deg L(rho) = (2g_E-2)dim rho + Art = 0 + Art` since `g_E=1`, so an everywhere-
unramified nontrivial irreducible has `L=1`; `P_A` irreducible forces exactly
one ramified constituent, and `P_A` squarefree (the distinct-roots fact, used
*legitimately* here) forces multiplicity one. Degree check `260 = sum delta`
is consistent.

Verdict: **Theorem 5 CONFIRMED; its irreducibility proof must be replaced**
(distinctness → squarefree only; add the `sqrt(-7) notin Q(zeta_131)` /
transitive-orbit step).

---

## CONFIRMED (with the overclaims each one hides, flagged)

### Item 1 — point-count signature `N_k(C)=2^k+1` for `131 nmid k` — CONFIRMED

Rebuilt independently in `Z[zeta_131]` (power-basis reduction mod `Phi_131`)
and `Z[alpha]`:
- `#E(F_2)=4` by direct enumeration of `y^2+xy=x^3+1`; `t_1=-1`.
- `#E(F_2^131)/4 = r = 680564733841876926932320129493409985129`, and this `r`
  is cited independently all over the repo
  (`docs/ecc2k130-weil-factor-A.md`, `docs/proofs/ecc2k130-*-20261128.md`,
  several session logs). Matches.
- `sum_{j=1}^{130} zeta^{jk}` computed directly as a cyclotomic integer `= -1`
  (131∤k) / `130` (131|k); hence `tr(Frob^k|A) = t_k * (that)` and
  `N_k = 2^k+1-(t_k+tr) = 2^k+1`.
- `P_A` rebuilt from the power sums by Newton's identities (no division trick)
  equals the report's closed form; `P_A(1) = r`; functional equation and
  Lucas low-coefficients hold.
- The eigenvalue set `{alpha zeta^j, beta zeta^{-j}}` equals
  `{alpha zeta^j, beta zeta^j}` as a multiset (`-j` reindexes `1..130`), so the
  "`beta zeta^{-j}`" phrasing is harmless and the trace is unaffected.

Minor notes (not errors): (a) `P_A.json` stores the **reciprocal** of the
report's `P_A` (constant term `2^130`, leading `1`) despite the key name
`..._low_to_high`; `P_A(1)=r` is invariant and the report recomputes `P_A`
rather than reading the JSON, so nothing downstream is affected. (b) "`r`
prime" rests on Miller-Rabin (strong probable prime), fine since `r` is the
published ECC2K-130 order.

### Item 2 — `fix(g) in {0,1,131}`; ramified-fibre inference — CONFIRMED

`fix(g) in {0,1,131}` holds over **all** of `AGL(1,131)` (brute force), so it
survives enlarging `G_geom` to any affine `G_arith`. The `(2e)` inequality
re-derived from scratch: summing per-point contributions (`<=1` unramified,
`<=f_i` ramified, disjoint over `E(F_2^k)`) gives
`N_k(C) <= #E(F_2^k) + sum_{rational branch}(f_i-1)`, and with `N_k(C)=2^k+1`
this is exactly `t_k <= sum(f_i-1)`. No double count. Valid at ramified points.

Flag (statement weaker than truth, not an error): the report says a
configuration "cannot satisfy `k=3,4,7` at once"; in fact **`k=3` alone**
suffices, since `E` has no degree-3 point and `t_3=5>0`. Conclusion ("at least
one `F_2`-rational branch point") is correct.

### Item 3 — inertia classification — CONFIRMED (exhaustive)

Brute-forced both subgroup families of `Z/131:U_d` for every `d | 130` and
tested char-2 admissibility (`I = P : C`, `P` = normal Sylow-2, `C` cyclic
prime-to-2):
- every cyclic `C_m`, `m | d`, is admissible; `Z/131` is admissible (tame);
- every `Z/131:C_j` with `j>1` FAILS — Sylow-2 not normal for even `j`,
  non-cyclic odd order for odd `j>1`. So no inertia group properly contains
  `Z/131`.
`v_2(130)=1` ⇒ Sylow-2 has order ≤ 2 (confirmed); `U_d` acts freely on the 130
nonzero points and fixes 0 (confirmed, 0 nontrivial stabilisers); the point
stabiliser is forced to be a complement `= U_d` (Schur-Zassenhaus, 131 prime).
Classification is complete.

### Item 4 — the different `delta(m,u) = 130 - 130/m + 130u/m` — CONFIRMED

Re-derived **independently** of the report's "conductor-discriminant" route,
via Serre IV (`J_i = J cap I_i`) + Burnside:
`Delta_v = sum_i (|I_i|/|I_0|)(131 - #orbits(I_i on Omega))`. I then computed
`#orbits(I_i)` by brute force on the actual permutations of `F_131` for every
`(m,u)` in range and compared to `130-130/m+130u/m`: **0 mismatches** across
`Z/131` and all `C_m`, `u=1..8`. Validated the formula separately on the
regular representation (recovers the textbook Galois different). `min delta =
104` (at `m=5`), so `3*104 > 260` ⇒ at most two branch points; Riemann-Hurwitz
on `g_E=1`, `g_C=131` gives `sum delta = 260`. The error-prone step is correct.

### Item 5 — Hasse-Arf `phi(u)=2u/m`, hence `m | 2u` — CONFIRMED

`phi(u)` computed by exact integration of its definition for `m in {2,10,26,130}`,
`u=1..6`: equals `2u/m` every time. The filtration shape
`I_0=C_m, I_1=...=I_u=C_2, I_{u+1}=1` is **forced** (not assumed): for `i>=1`,
`I_i <= Sylow_2(C_m)` of order 2, and the groups decrease. `I=C_m` is cyclic
hence abelian, so Hasse-Arf legitimately forces the unique upper break `2u/m`
to be an integer. `m=2` gives no constraint (correctly). Applied to a genuinely
abelian local extension.

Flag (overclaim): the report says "(2f) kills **exactly the `d=10`
configuration**." My survivor diff (Hasse-Arf off vs on) shows it removes
**5 types at `d=10`, 2 at `d=26`, and 11 at `d=130`** (and 0 at `d=2`) — every
configuration whose inertia is `C_10`, `C_26` or `C_130` with a break not a
multiple of `m/2`. The `d=10` killing is real; "exactly" understates the
filter's reach.

### Item 6 — prime-to-2 `pi_1` relation (2d); exclusion of all odd `d` — CONFIRMED (relation), with a redundancy flag

`G^ab = Z/d` for `d>1` (brute force: `|[G,G]|=131` always, `|G^ab|=d`), so the
reduction to the odd part `Z/d'` is correct, and `prod sigma_i = [a,b]` in the
char-2 `pi_1` of the punctured genus-1 base ⇒ the inertia images sum to 0 in
`Z/d'`. The presentation is used correctly as a **necessary condition**.

Flag (now explicitly acknowledged by the updated report): **(2d) is not
load-bearing anywhere.** My independent scan shows (i) for odd `d` the only
`delta`-multiset reaching 260 is `{Z/131, Z/131}` (both `f=1`, killed by
`t_3=5>0`) — so Riemann-Hurwitz + point counts exclude odd `d` with no `pi_1`
at all (matching the new `odd_d_direct.py`); (ii) for even `d` the surviving
set is the same 3 types with or without (2d). The claim that (2d) "excludes all
odd `d`" overcredits it; the real work is done by (2c)+(2e). Conclusion
(Theorem 2) is correct.

---

## Lower-severity / hygiene

- **Dead assertions.** `pointcount.py` contains
  `assert PA[260-i] * 2**130 == PA[i] * 2**(260-i) // 1 or True`, and
  `hasse_arf_filter.py` contains `assert gD2 % 131 == 0 or True`. The
  `... or True` makes both **unconditionally pass** — they can never fail and
  are not evidence of anything. (In both cases the inner equality happens to be
  true and a real check follows, so no result is affected, but a reader
  scanning for verified invariants should not count these.)

- **`g_D` unused.** In `hasse_arf_filter.py` the variable `gD` is computed and
  discarded; `g2` is recomputed from `tot`. Cosmetic.

- **Scope hygiene (correct, noted for the record).** Theorems 2-4 are correctly
  scoped to `G_geom = Z/131:U_d` at degree exactly 131. The Burnside dichotomy
  (affine vs `A_131`/`S_131`) for transitive groups of prime degree 131 is the
  right case split, and `A_131`/`S_131` and other degrees are honestly left
  open. No toy instance is passed off as the full case.

---

## Items that must change in the parent report

1. **Theorem 4 (item 7, high).** Add the hypothesis "the `Z/131` cover is
   untwisted (`G_arith = G_geom`)" to the theorem statement, and move
   "`d = 2`, types 1 and 2" from **closed** to **open** in the status table
   (or supply a separate proof ruling out the `mu_131`-twisted torsor at
   `g(E'')=3`). The twist is likely the arithmetically relevant case.

2. **Theorem 5 / §4 (item 8, high).** Replace "its 260 roots are distinct,
   ... hence not a root of unity" as the justification for *irreducibility*:
   distinctness proves only squarefree-ness (exact `ell=7` counterexample:
   `P_A^(7)` is squarefree but factors `6+6`). Add the correct step:
   `sqrt(-7) notin Q(zeta_131)` (since `917` is not a square) ⇒
   `[Q(alpha,zeta_131):Q]=260` ⇒ Galois acts transitively on the 260 roots ⇒
   irreducible. Keep distinctness only for the multiplicity-one claim.

3. **Theorem 3 / §2f (item 5, low).** "kills **exactly** the `d=10`
   configuration" → "kills every `C_10`/`C_26`/`C_130` configuration with
   `m/2 nmid u` (removing 5, 2, 11 types at `d=10,26,130`)."

4. **§2d / §2e (items 6, 2, low).** State that odd `d` and the even-`d`
   survivor set are already pinned by (2c)+(2e) alone; (2d) is a redundant
   cross-check (as the new `odd_d_direct.py` now shows). And `k=3` by itself —
   not `k=3,4,7` jointly — forces an `F_2`-rational branch point.

5. **Scripts (low).** Remove the two `... or True` assertions so the checks are
   real.

No finding overturns Theorems 1, 2, 3, or the *untwisted* part of 4, or the
*conclusion* of 5. The two that matter: Theorem 4 does not close `d=2` (twist),
and Theorem 5's irreducibility is true but mis-proved.
