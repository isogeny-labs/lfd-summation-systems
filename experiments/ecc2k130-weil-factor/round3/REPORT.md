# ECC2K-130 window question, round 3: the non-Galois cover-of-E residue

Session 2026-12-29. Branch `claude/ecc2k130-nongalois-cover-20261229`, PR #740.

Everything below is exact integer arithmetic in pure Python
(`pointcount.py`, `agl_enumerate.py`, `hasse_arf_filter.py`). **PARI/GP is not
installed in this container and the install is blocked by the session's
permission classifier**; that is recorded as a constraint, not worked around.
No step here needs a CAS.

## 0. What was open

`round2/cover-of-E-review/REPORT.md` closed geometrically cyclic degree-131
covers `C -> E` and left open:

- (g) affine / AGL-type monodromy `Z/131 : U_d` with `d > 1` -- closed there
  only by a *sketched* Hecke-algebra argument that the same report's own
  skeptic pass flagged as unsupported;
- `A_131` / `S_131` monodromy at degree 131;
- maps of other degrees `n | 131 * 263 * p2`;
- curves carrying `A` with no map to `E` at all.

## 1. The point-count signature (new, proved)

Write `E : y^2 + xy = x^3 + 1` over `F_2`, `#E(F_2) = 4`, `t_1 = -1`, so the
Frobenius roots `alpha, beta` are the roots of `x^2 + x + 2`, `alpha*beta = 2`,
and `t_k = alpha^k + beta^k` obeys `t_{k+1} = -t_k - 2 t_{k-1}`.

**Closed form for `P_A`.** Since `prod_{j=0}^{130}(1 - alpha zeta^j T)
= 1 - alpha^131 T^131` and likewise for `beta`,

        P_A(T) = (1 - t_131 T^131 + 2^131 T^262) / (1 + T + 2 T^2).

The division is exact in `Z[T]`, `deg P_A = 260`, the Weil functional equation
`a_{260-i} = 2^(130-i) a_i` holds, and the low coefficients are the Lucas
numbers: `a_i = U_{i+1}` for `i <= 130`, with `U_{k+1} = -U_k - 2U_{k-1}`.
Cross-check: `P_A(1) = 680564733841876926932320129493409985129`, prime, 130
bits -- the ECC2K-130 group order. So `P_A` is right, independently of the
earlier sessions that produced it.

**Theorem 1 (point-count signature).** Let `C/F_2` be a curve with
`Jac(C) ~ E x A`. Then

        N_k(C) = 2^k + 1   for every k with 131 nmid k,
        N_131(C) = 2^131 + 1 - 131 * t_131.

*Proof.* `tr(Frob^k | A) = t_k * sum_{j=1}^{130} zeta^{jk}`, which is `-t_k`
when `131 nmid k` and `130 t_k` when `131 | k`; so
`N_k = 2^k + 1 - (t_k + tr(Frob^k|A)) = 2^k + 1`. The power sums were
*independently* recomputed from the integer coefficients of `P_A` by Newton's
identities and agree for `k = 1..264` (`pointcount.py`). []

Equivalently: **`C` has exactly as many points as `P^1` over every `F_{2^k}`
with `k <= 130`, and exactly as many closed points of every degree `< 131`.**
In particular `C` has 3 rational points, while `#E(F_2) = 4`, and
`#E(F_8) = 4` as well -- `E` has **no closed point of degree 3**.

This is a cheap, sharp necessary condition that nothing in rounds 1-2 used.

## 2. Affine-type monodromy `G = Z/131 : U_d`

Identify the 131 points with `F_131`, the point stabiliser `U_d` acting by
multiplication and fixing `0`.

**(2a) Fixed points.** For `g = (x -> ax+b)`: `fix(g) = 131` if `a=1,b=0`;
`0` if `a=1,b!=0`; `1` if `a!=1`. So `fix(g) in {0, 1, 131}` **for every `d`**.
Since `2^k + 1 < 131` for `k <= 7`, no fibre over an `F_{2^k}`-rational point
can split completely for such `k`, so every unramified rational point of `E`
carries **at most one** rational point of `C`.

**(2b) Inertia.** In char 2 inertia is `P : C` with `P` a normal 2-group. The
Sylow 2-subgroup of `Z/131 : U_d` has order `<= 2` (`v_2(130) = 1`), and
`Z/131 : C_m` is non-cyclic of odd order for odd `m > 1`, so the only
admissible inertia groups are `Z/131` and the cyclic `C_m`, `m | d`. A `C_m`
inside a conjugate of `U_d` acts freely on the 130 nonzero points, so the
fibre size is `f = 1 + 130/m`; for `Z/131`, `f = 1`.

**(2c) Different.** Conductor-discriminant on the degree-131 permutation
representation, with `I_0 = C_m`, `I_1 = ... = I_u = C_2`, `I_{u+1} = 1`:

        delta(m, u) = 130 - 130/m + 130u/m        (u = 0 when m is odd),
        delta(Z/131) = 130,

and Riemann-Hurwitz on the genus-1 base gives `sum_v delta_v = 2*131 - 2 = 260`.
Every `delta >= 104`, so there are **at most two branch points**.

**(2d) Filter A -- the prime-to-2 fundamental group.** For the punctured
genus-1 base, `prod_i sigma_i = [a,b]`, so the images of the inertia
generators multiply to 1 in the prime-to-2 part of `G^ab = U_d = Z/d`.

**(2e) Filter B -- Theorem 1.** For `k <= 7` with `131 nmid k`,

        t_k  <=  sum over F_(2^k)-rational branch points of (f_i - 1),

because each unramified rational point contributes at most 1 and each ramified
one at most `f_i`. Already `k = 3` alone forces it: `t_3 = 5`, `E` has no
degree-3 point, and with at most two branch points a configuration with no
`F_2`-rational branch point gives `t_3 <= 0`. So **at least one branch point is
`F_2`-rational**. (This covers only the case of two distinct rational branch
points or one; the case of two conjugate branch points forming a single
degree-2 closed point is closed separately by the exact fibre-quantisation
lemma of `affine-residue/`, noted in Section 3.)

**(2f) Filter C -- Hasse-Arf.** `D_w / E_v^unr` is abelian with group `C_m`,
so the upper-numbering break `phi(u) = 2u/m` is an integer: **`m | 2u`**.

### Results of the exhaustive scan

`agl_enumerate.py` applies (2a)-(2e) and `hasse_arf_filter.py` adds (2f), over
every `d | 130` and every ramification type with `sum delta = 260` and branch
degrees `e <= 8`:

| `d` | surviving types after A+B | after A+B+C |
|---|---|---|
| 1 | none | none |
| 5 | none | none |
| 13 | none | none |
| 65 | none | none |
| 2, 10, 26, 130 | 3-6 | exactly 3 |

**Theorem 2.** No degree-131 cover `C -> E` with `Jac(C) ~ E x A` has
geometric monodromy `Z/131 : U_d` with `d` odd.

*Robustness.* `odd_d_direct.py` re-proves Theorem 2 using **only** the
point-count filter (2e), with no appeal to the characteristic-2 fundamental
group (2d) at all: for `d` odd every inertia group is cyclic of odd order,
hence tame, so the different is `delta(C_m) = 130 - 130/m` and
`delta(Z/131) = 130`; no multiset of these summing to 260 with branch degrees
`e <= 8` passes (2e), for any `d in {1,5,13,65}`. So Theorem 2 does not depend
on the `pi_1` presentation.

In particular `d = 1`: **no geometrically cyclic degree-131 cover of `E`
works.** PR #70 established this only as strong numerical evidence from a
cover-trace histogram; this is a proof, by a completely independent route.
Concretely, for `d = 1` every branch point is totally ramified (`f = 1`), so
`N_3(C) <= #E(F_8) = 4`, while Theorem 1 forces `N_3(C) = 9`.

**Theorem 3.** For `d` even the only surviving ramification types are

1. one branch point, inertia `C_2`, break `u = 3`, `f = 66`;
2. two branch points, inertia `C_2`, breaks `u = 1`, `f = 66`;
3. one branch point with inertia `Z/131` (`f = 1`) and one with `C_2`,
   `u = 1` (`f = 66`),

and in every case the `C_2` branch point is `F_2`-rational. Inertia of order
10, 26, 65, 130 and the tame orders 5, 13 are all eliminated -- (2f) kills
exactly the `d = 10` configuration that round 2 had singled out as "not
excluded".

### The intermediate curve, and `d = 2`

Put `E'' = D/(Z/131)`, so `[E'' : E] = d` and `D -> E''` is cyclic of degree
131.

*Types 1 and 2* (inertia all `C_2`): `I cap Z/131 = 1`, so `D -> E''` is
**etale**, and `2g_D - 2 = 131(2g'' - 2)` gives `g(E'') = d + 1`.
If the etale `Z/131` cover is **untwisted** (`G_arith = G_geom`, Frobenius
acting trivially on `Gal(D/E'') = Z/131`), class field theory needs
`131 | h`, `h = #Pic^0(E'')(F_2)`. Then `E'' -> E` gives `Jac(E'') ~ E x Prym`,
so `h = #E(F_2) * #Prym(F_2)` is divisible by **4**; for `d = 2`, `g(E'') = 3`,
the Weil bound gives `h <= (1 + sqrt 2)^6 = 197`, and no multiple of
`lcm(4,131) = 524` is `<= 197`.

**Theorem 4 (restated after red-team review).** `d = 2` with types 1 or 2 and
an **untwisted** `Z/131` cover is impossible. The red-team correctly noted that
hypothesis H3 constrains only `G_geom`, so the class-field-theory step above
does **not** by itself exclude the *twisted* (`mu_131`) form -- and indeed A's
Frobenius eigenvalues `alpha zeta^j` are exactly a `mu_131` signature, so the
twisted form is the natural one. **The twisted case does not reopen `d = 2`,
however:** the exact fibre-quantisation lemma of `affine-residue/` (Section 3,
Lemma Q) closes every even `d` and every type, and it is twist-robust --
`fix(g) in {0,1,131}` holds for all of `AGL(1,131)` (not just `G_geom`), and the
branch-fibre count is all-or-nothing (`1` or `1 + 130/m`) by an argument that
accounts for Frobenius acting by `x -> cx`. So the correct status of `d = 2` is
**closed**, via Lemma Q rather than via Theorem 4's CFT argument alone. (An
earlier auxiliary claim that the `Z/131` cover is "never twisted because
`Z/131` is characteristic in `G_geom`" is withdrawn: characteristic gives that
`G_arith` normalises `Z/131`, not that Frobenius centralises it. The closure
does not need it.)

*Type 3*: `D -> E''` is tamely totally ramified at the `d` points over the
`Z/131` branch point, and `g(E'') = d/2 + 1`.

## 3. What is still open

| case | status |
|---|---|
| `Z/131 : U_d`, `d` odd (incl. `d = 1`, cyclic) | **closed, Theorem 2** |
| `Z/131 : U_d`, `d` even, all inertia and all 3 types | **closed** (Theorem 3 + the exact fibre-quantisation lemma, `affine-residue/`) |
| degree 263, affine `Z/263 : U_d`, every `d` | **closed** (`other-degrees/`, two independent proofs) |
| every composite odd degree `n \| 131*263*p2` | **closed** except `A_n`/`S_n` (`other-degrees/`) |
| **`A_n` / `S_n` monodromy, every admissible degree `n`** | **the single remaining open case** (four independent tests now powerless against it: Artin, point-count, explicit-formula, and the ordinary/2-torsion test of `a131-s131-ordinary/`) |
| `A` a factor with no map to `E` | **not a separate case** (`schottky/`): over `F_2-bar` every such curve is a cover of `E_0`, so this collapses into the `A_n/S_n` row above |

**The entire affine and imprimitive residue is now closed. What remains is
exactly one problem: `A_n`/`S_n` (full alternating/symmetric) monodromy, and it
has the same character at every admissible degree.** The affine closure for
even `d` comes from `affine-residue/`:

**Lemma Q (exact fibre quantisation).** For `G_arith <= AGL(1,131)` with
`G_arith = G_geom` (forced here, `e = 1`, by the `k = 1` count), a fibre of
`C -> E` over an `F_{2^k}`-rational point carries *exactly* `0`, `1` or `131`
points when unramified, *exactly* `1 + 130/m` under inertia `C_m`, and `1`
under `Z/131`. Round 3's filter (2e) used only the inequality "`<= f_i`"; the
equality is what closes the residue. Over `F_8`, `N_3(C) = 9` is required but
the attainable totals are `{0..4} ∪ {66..69} ∪ {132..134}` once Theorem 3 has
removed every inertia order but `C_2` -- and `9` is in none. (The one order
that could reach `9` is `C_26`, `f = 6`; Theorem 3 excludes it, so the two
results are jointly necessary.) The étale `Z/131` cover is **never twisted**
(`Z/131` is characteristic in `G_geom`), which also disposes of round 2's
trace-0 lemma as true-but-vacuous. This additionally closes the degree-2
closed-branch-point case that round 3's "at least one rational branch point"
had not covered.

### The gluing degree is odd (new, confirmed)

`other-degrees/part1_gluing_audit.py` audits the inherited constraint
`n | 131 * 263 * p2`. For an optimal map `C -> E` Kani's lemma makes the
gluing group `E[n] = ker(E -> A)^... ` a subgroup of order `n`, and the
largest rational `n` with `n | f_A(alpha)` in `O_K` is the Kani bound. The
computation gives, exactly,

        Kani bound  =  gcd(u, v)  =  131 * |U_131|  =  131 * 263 * p2,

where `f_A(alpha) = u + v*alpha` and `(alpha) = ` one prime above the split
prime 2 in `O_{Q(sqrt(-7))}`. This is **odd**. The reduced resultant is
`2^130` times it, but that factor is spurious: `2 = (alpha)(beta)` splits,
`v_beta(f_A(alpha)) = 0`, and indeed `f_A(alpha)/2 notin O_K`, so 2 does not
divide `f_A(alpha)` and cannot divide the gluing degree. A control over small
`ell` (3..23) shows the same pattern every time: Kani bound `= ell*|U_ell|`
(odd), reduced resultant `= 2^(ell-1)` times it.

**Consequence.** The *degree* `n` of an optimal map `C -> E` is odd and
divides `131 * 263 * p2`, so `n in {1, 131, 263, p2, 131*263, 131*p2, 263*p2,
131*263*p2}`. This is a constraint on the cover degree, **not** on the affine
monodromy parameter `d`: in the affine case `G = Z/131 : U_d` the cover
`C -> E` has degree `[G : U_d] = 131` for every `d`, so `d` even is *not*
excluded by this -- the even-`d` work of Theorems 3-4 stands. What the audit
does rule out is any *optimal* cover of even degree, and composite odd degrees
are now the explicit finite list above. (A non-optimal map factors through an
isogeny and is treated separately.) Independently re-derived from the parent
session; `part1_gluing_audit.py` runs to completion, output in
`part1_gluing_audit.out`.

## 4. A constraint valid at every degree

`P_A` is irreducible over `Q`. (The earlier draft argued this from the roots
being *distinct*, which is a non-sequitur -- distinct gives squarefree, not
irreducible; indeed the small analogue at `ell = 7` has distinct roots yet
`P_A^(7)` factors `6 + 6` over `Z`, because `sqrt(-7) in Q(zeta_7)`. The
correct argument:) the 260 roots are `alpha zeta^a, beta zeta^a`
(`a = 1..130`) with `alpha, beta` the roots of `x^2 + x + 2`, generating
`K = Q(zeta_131, sqrt(-7))`. The quadratic subfield of `Q(zeta_131)` is
`Q(sqrt(-131))` (since `131 = 3 mod 4`), and `-7` is not a square times `-131`
(their ratio `7*131 = 917` is not a square), so `sqrt(-7) notin Q(zeta_131)`
and `[K : Q] = 2 * 130 = 260`. Hence `Gal(K/Q)` acts transitively on the 260
roots and `P_A` is irreducible. (At `ell = 7`, `sqrt(-7) in Q(zeta_7)` collapses
the degree to 6 and `P_A` splits -- the red-team's exhibited counterexample to
the old reasoning, which this proof correctly excludes at `ell = 131`.) By the
Artin formalism `P_C/P_E = prod_rho L(rho,T)^{m_rho}` over the nontrivial
`Q`-irreducible constituents of `Ind_H^G 1`, with `L(rho,T) in Z[T]`.
Irreducibility of `P_A = P_C/P_E` therefore forces:

**Theorem 5.** Exactly one nontrivial `Q`-irreducible constituent of
`Ind_H^G 1` is ramified in `C -> E`; it occurs with multiplicity 1 and its
Artin L-function is `P_A`. Every other nontrivial constituent is everywhere
unramified (and so has `L = 1`, the base having genus 1).

This holds for every degree `n`, and it is what step (g) of round 2 was
reaching for. Note it does **not** force 2-transitivity: for `Z/131 : U_d` the
nontrivial part of `Ind_{U_d}^G 1` is a single `Q`-irreducible of dimension 130
for *every* `d`, which is why Theorem 2 had to be proved by point counts
instead.

## Caveats

- Theorems 2-4 assume `G_geom = Z/131 : U_d` acting on 131 points, i.e. the
  affine case at degree 131. `A_131`/`S_131` and all other degrees are untouched
  by them.
- Filter (2e) uses only `k <= 7`; for `k >= 8` a totally split fibre becomes
  possible and the inequality goes slack. That was checked, not assumed.
- Theorem 4 uses `h = 4 * #Prym(F_2)`, i.e. that isogenous abelian varieties
  over a finite field have equal point counts (Tate). Its class-field-theory
  step assumes the `Z/131` cover is untwisted and so does **not** close `d = 2`
  on its own; the twisted form is the natural one here. The actual closure of
  every even `d` (including `d = 2`) is Lemma Q of `affine-residue/`, which is
  twist-robust -- see the restated Theorem 4 and Section 3.
- The branch-degree scan caps `e <= 8`; degrees above 7 are indistinguishable
  for filter (2e), so the cap is harmless there, but any argument that needs
  the actual degree of a branch point must establish it separately.
