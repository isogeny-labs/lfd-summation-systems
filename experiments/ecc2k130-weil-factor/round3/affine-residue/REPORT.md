# ECC2K-130, round 3: the affine-monodromy residue, closed

Session 2026-12-29, continuing `round3/REPORT.md` exactly where it stops.
Branch `claude/ecc2k130-nongalois-cover-20261229`.

Setting, inherited unchanged from round 3: `C/F_2` smooth projective
geometrically irreducible of genus 131 with `Jac(C) ~ E x A`,
`E : y^2 + xy = x^3 + 1`, and `f : C -> E` of degree 131 with geometric
monodromy `G_geom = Z/131 : U_d`. `D` is the Galois closure, `N = Z/131`,
`E'' = D/N`. Round 3's Theorem 1 (`N_k(C) = 2^k + 1` for `131 nmid k`) and
Theorem 3 (only three ramification types survive, `d` even) are the inputs.

All arithmetic below is exact integer / rational arithmetic in pure Python.
**PARI/GP, Sage and Magma are not available in this container and installing
them is blocked**; that is recorded as a constraint, not worked around. Every
numeric statement comes from one of the three scripts in this directory, each
of which runs to completion; the captured outputs are the `.out` files beside
them.

---

## Verdict table

| case | status | proof |
|---|---|---|
| **type 1**, `d = 2, 10, 26, 130` | **CLOSED** | F_8 fibre quantisation (Thm A); independently by the `E''` congruence (Thm C) |
| **type 2**, `d = 2, 10, 26, 130` | **CLOSED** | same two, independently |
| **type 2'** (the two `C_2` branch points forming one closed point of degree 2 — a gap in round 3's "at least one branch point is rational") | **CLOSED** | F_8 fibre quantisation (Thm A) |
| **type 3**, `d = 2, 10, 26` | **CLOSED** | `d' = 130` forced (Thm D) ⇒ Frobenius coset nontrivial at `k = 1` ⇒ the `C_2` fibre would need 0 rational points |
| **type 3**, `d = 130` | **CLOSED** | F_8 fibre quantisation (Thm A) |
| `Z/131 : U_d`, `d` odd | closed in round 3 (Thm 2) | — |
| inertia of order 5, 10, 13, 26, 65, 130 | closed in round 3 (Thm 3) | — |

**Consequence.** Together with round-3 Theorems 2 and 3, *no* degree-131 cover
`C -> E` over `F_2` with `Jac(C) ~ E x A` has affine geometric monodromy
`Z/131 : U_d`, for any `d | 130`. The affine case at degree 131 is closed.
`A_131`/`S_131` at degree 131, other degrees `n | 131*263*p2`, and "`A` with no
map to `E`" remain open and are untouched here.

Status labels used below: **PROVED** (complete argument, given the explicitly
named round-3 inputs), **CONDITIONAL** (depends on a named unverified step),
**SKETCH**.

---

## The new ingredient: exact fibre quantisation

Round 3's filter (2e) was the *inequality* "a ramified fibre contributes at
most `f_i` rational points, an unramified one at most 1". That is slack. The
sharp statement is:

> **Lemma Q (fibre quantisation). PROVED.**
> Let `G_arith <= AGL(1,131) = Z/131 : U_130`. (This holds: `N = Z/131` is the
> unique Sylow-131 of `G_geom`, hence characteristic in `G_geom`, hence normal
> in `G_arith`, so `G_arith <= N_{S_131}(Z/131) = AGL(1,131)`.) Let `P` be a
> closed point of `E` of degree dividing `k`. The number of `F_(2^k)`-rational
> points of `C` over `P` is
>
> * `P` unramified: `fix(g)` for `g = (x -> ax+b)` in `AGL(1,131)`, i.e.
>   **131** (`g = 1`), **0** (`a = 1, b != 0`) or **1** (`a != 1`);
> * `P` ramified with inertia `I = C_m`, `m | 130`, `m > 1`: **exactly 1** or
>   **exactly `1 + 130/m`**, nothing between;
> * `P` ramified with inertia `Z/131`: **exactly 1**.
>
> *Proof of the middle case.* The geometric points of the fibre are the
> `I`-orbits on `F_131`. Normalise `I = <x -> gx>` (`ord g = m`) to fix `0`;
> since `x -> gx` fixes only `0`, `N_G(I) = Stab(0) = U_130`, so a Frobenius
> lift in the decomposition group acts by `x -> cx` with `c in U_130`. The
> orbit `{0}` is always fixed. The orbit of `x != 0` is fixed by `x -> c^k x`
> iff `c^k in <g>`, a condition **independent of `x`**. So either only `{0}`
> survives, or all `1 + 130/m` orbits do. □
>
> Moreover for `k <= 7` the value 131 is impossible, since round-3 Theorem 1
> gives `N_k(C) = 2^k + 1 < 131`.

> **Theorem A. PROVED (given round-3 Theorems 1 and 3).**
> `#E(F_8) = 4` and `N_3(C) = 9`. Every `F_8`-point of `E` is already
> `F_2`-rational (`E` has no closed point of degree 3). With at most two branch
> points, all of inertia `C_2` or `Z/131`, the attainable values of
> `#C(F_8) = sum over the four fibres` are `{0,...,4} u {66,...,69} u
> {132,...,134}`. **9 is in none of them.** All of types 1, 2, 2' and 3 are
> impossible, for every even `d`.

`fibre_quantisation.py` checks this for `k = 1..7` and finds **three
independent kills**, at `k = 3`, `k = 4` and `k = 6` (and for type 2' also
`k = 7`), while `k = 1, 2, 5` are genuinely feasible — the test is not
vacuous.

**Honest dependency (appendix of `fibre_quantisation.py`).** The F_8 kill needs
that no branch inertia has order 26: `C_26` has fibre size `1 + 130/26 = 6`,
and `6 + 1 + 1 + 1 = 9` is attainable. Every inertia multiset that would slip
through the F_8 test contains a `C_26`. All of these are eliminated by round-3
Theorem 3 (conductor–discriminant plus Hasse–Arf). So Theorem A closes the
affine case **in combination with** round-3 Theorem 3, not on its own.

---

## Types 1 and 2

### Ramification of `E'' -> E`, and `g(E'')` recomputed (task 1a)

`N` is normal in `G_arith`, so `E''/F_2` is defined over `F_2` and
`Gal(E''/E) = G/N = Z/d`. In types 1 and 2, `I = C_2` meets `N` trivially, so
`I` maps isomorphically onto the unique order-2 subgroup of `Z/d`. The
upper-numbering break of the quotient equals that of `D_w/E_v` (Herbrand);
for a filtration `I_0 = ... = I_u = C_2` that break is `phi(u) = u`. Hence
`E'' -> E` has inertia `C_2` and break `u` at each branch point, local
different exponent `u + 1`, and `d/2` points of `E''` over each branch point.
Riemann–Hurwitz over the genus-1 base:

        2 g'' - 2 = (number of branch points) * (d/2) * (u + 1)

giving `g'' = d + 1` in **both** types (type 1: `1 * (d/2) * 4 = 2d`; type 2:
`2 * (d/2) * 2 = 2d`). This reproduces round 3's `g(E'') = d + 1` from a
completely different computation, and `2g_D - 2 = 131(2g'' - 2)` matches the
direct Galois different `(131d/2)(2 - 1 + u)` per branch point, giving
`g_D = 131d + 1`. **PROVED**, table in `etale_prym.out` section (A).

### `E''` is an Artin–Schreier cover of an isogenous elliptic curve (new)

All inertia subgroups of `Gal(E''/E) = Z/d` are *the same* `C_2`, so the
intermediate curve `E_1 = E''^{C_2}` is an **everywhere unramified** cyclic
degree-`d/2` cover of `E`: an elliptic curve isogenous to `E`. `E'' -> E_1` is
a degree-2 Artin–Schreier cover ramified at `r` points (`r = d/2` in type 1,
`r = d` in type 2). Deuring–Shafarevich with `p = 2` and `gamma(E_1) = 1`
(`E` is ordinary: `t_1 = -1` is odd) gives the 2-rank of `E''`:

| type | `r` | 2-rank of `E''` | `g(E'')` | ordinary? |
|---|---|---|---|---|
| 1 | `d/2` | `d/2 + 1` | `d + 1` | no |
| 2 | `d` | `d + 1` | `d + 1` | **yes** |

**PROVED.** (In type 2 the Prym of `E''/E` is an ordinary abelian variety of
dimension `d`; not needed below, but it is the sharpest structural handle if
anyone wants to re-attack this case.)

### Is the étale `Z/131` cover twisted? (task 1b)

Round 2's claim, as relayed: *Frobenius acts on `Gal(D/E'') = Z/131` by
conjugation by some `u in U_130`; if `u != 1` the 130 eigen-pieces of
`Prym(D/E'')` are permuted with no fixed piece, forcing the relevant trace
to 0.*

**Verdict, split in two.**

1. **The trace lemma is TRUE and trivial — not a sketch, and no Hecke algebra
   is needed.** If `V = sum_chi V_chi` and a linear map `F` sends
   `V_chi -> V_{chi o u^{-1}}` with the index permutation fixed-point-free,
   then in block form every diagonal block of `F` is zero, so `tr(F) = 0`;
   more precisely `tr(F^k) = 0` whenever `u^k != 1`. (Mechanically re-verified
   on random block-permutation matrices in `etale_prym.py`.) **PROVED.**

2. **Its hypothesis cannot occur, so the branch is empty. REFUTED as stated.**
   `N = Z/131` is characteristic in `G_geom`, hence normal in `G_arith`, so
   `E'' = D/N` is an `F_2`-curve **and the `Z/131`-action on `D` is by
   `F_2`-automorphisms**. Geometric Frobenius commutes with every
   `F_2`-automorphism of `D`, so it acts trivially on `Gal(D/E'')`: `u = 1`,
   always. There is no Frobenius element of `Gal(D/E'')` to conjugate by.

   What round 2 was reaching for is a genuinely different phenomenon:
   `G_arith = Z/131 : U_{d'}` with `d | d' | 130` strictly larger than
   `G_geom`. Then `[E'' : E] = d'`, not `d`, and `D` and `E''` have constant
   field `F_(2^e)`, `e = d'/d`; the cover is untwisted over `F_(2^e)` and class
   field theory applies there. The "no fixed piece" statement degenerates into
   the triviality "a curve with constant field `F_(2^e)` has no points over
   `F_(2^k)` when `e nmid k`".

> **Theorem B. PROVED.** In types 1 and 2, `e = [G_arith : G_geom] = 1`.
> *Proof.* If `e > 1`, the coset `phi G_geom` is nontrivial, so every
> `Frob_P = (x -> ax+b)` over an unramified rational `P` has `a` outside `U_d`,
> in particular `a != 1`, so contributes **exactly 1**. By Lemma Q each branch
> fibre contributes at least 1. With `#E(F_2) = 4` this forces
> `#C(F_2) >= 3 + 1 = 4` (type 1) or `>= 2 + 2 = 4` (type 2), while
> `N_1(C) = 3`. □

So the twisted branch is empty in types 1 and 2, and the untwisted class field
theory form is the only one. (Note this also retroactively discharges the
caveat attached to round-3 Theorem 4.)

### The point-count signature transported to `E''` (task 1c)

The irreducibles of `G = Z/131 : U_d` are the `d` characters `psi` of
`G/N = Z/d` and `130/d` representations `sigma_i` of dimension `d`, with
`Ind_{U_d}^G 1 = 1 + sum_i sigma_i`, so `prod_i L(sigma_i) = P_C/P_E = P_A`.
Artin formalism gives

        P_D = prod_psi L(psi) * prod_i L(sigma_i)^d = P_{E''} * P_A^d.

Equivalently `Prym(D/E'')` has Frobenius characteristic polynomial `P_A^d`
(dimension `130d`, matching `g_D - g'' = 130(g''-1)`). Since `D -> E''` is
étale cyclic of degree 131, every fibre over an `F_(2^k)`-point of `E''`
carries 131 or 0 rational points, so `131 | #D(F_(2^k))`, and with
`tr(Frob^k|A) = -t_k`:

> **Theorem C. PROVED.** In types 1 and 2, for every `k` with `131 nmid k`,
>
>         #D(F_(2^k)) = #E''(F_(2^k)) + d * t_k,     131 | #D(F_(2^k)).
>
> Writing `Jac(E'') ~ E x Prym` with `dim Prym = d` and
> `p_k = tr(Frob^k | Prym)`, this is
>
>         p_k == 2^k + 1 + (d - 1) t_k   (mod 131),   |p_k| <= 2d * 2^(k/2),
>         #E''(F_(2^k)) = 2^k + 1 - t_k - p_k >= 0.

This is strictly stronger than the `524 | #Jac(E'')(F_2)` condition round 3
left open, which is only the `k = 1` shadow of it. Run as an exhaustive search
(`etale_prym.py` part D), with the Hankel moment test for "all `beta_i` real in
`[-2sqrt2, 2sqrt2]`" as the realisability filter, it **closes every `d` on its
own**:

| `d` | forced `p_1` | forced `p_2` | outcome |
|---|---|---|---|
| 2 | 2 | 2 | no admissible `p_3` (needs `== 14 mod 131`, but `|p_3| <= 11`) — **CLOSED** |
| 10 | −6 | −22 | no admissible `p_3` (`p_3 = 54` would give `#E''(F_8) = -50`) — **CLOSED** |
| 26 | −22 | −70 | exhaustive search to `k = 11` with the moment test: no admissible Prym — **CLOSED** |
| 130 | ∈ {−257, −126} | ∈ {−513, −382} | exhaustive search to `k = 11`: no admissible Prym — **CLOSED** |

The `d = 2` row reproves round-3 Theorem 4 by a route that does not use the
Weil bound on the class number.

---

## Type 3

`B_1` = branch point with inertia `Z/131` (`f = 1`), `B_2` = branch point with
inertia `C_2`, `u = 1` (`f = 66`). `D -> E''` is cyclic of degree 131, tamely
and totally ramified over `B_1`, étale elsewhere.

### 1. Tame conductor: `130 | deg v` (task 2a)

`ord_131(2) = 130`, so **2 is a primitive root mod 131** (computed, not
quoted). A tame totally ramified cyclic degree-131 extension of `F_(q_v)((t))`
is Galois over the base with abelian group, so Frobenius must act trivially on
the inertia `Z/131`; Frobenius acts on tame inertia by `x -> x^(q_v)`. Hence
`131 | q_v - 1`, i.e. `130 | deg v` for every place `v` of `E''` above `B_1`.
**PROVED.**

### 2. The branch degrees are forced to **1**, not large

The task's suggested route — "`deg(B_1)` must be large" — is **blocked, and in
the opposite direction**. Every admissible different degree is `>= 104`
(minimum: `C_5` tame, `delta = 104`) and Riemann–Hurwitz forces
`sum delta = 260`, so there are **at most two geometric branch points**. In
type 3 the two have *different* inertia type, so Frobenius cannot swap them
and each is a Frobenius orbit of size 1:

        deg B_1 = deg B_2 = 1.

The fibre of `E'' -> E` over `B_1` is étale (the `Z/131` inertia lies in `N`,
so its image in `Gal(E''/E)` is trivial) of degree `[E'':E]`, and the closed
points above it have degrees summing to `[E'':E] * deg B_1 = [E'':E]`. Each
needs `130 | deg`, so `[E'':E] >= 130`, hence `[E'':E] = 130` — a *single*
closed point of degree 130 above `B_1`. **PROVED.**

### 3. The Frobenius congruence (task 2b)

Frobenius acts on the tame inertia `I_{B_1} = Z/131` by
`x -> x^(2^(deg B_1)) = x^2`. Conjugation by `(x -> ax+b)` in
`Z/131 : U_{d'}` sends `tau_c` to `tau_{ac}`, so the image of Frobenius in
`U_{d'}` is the residue **2**. Since 2 is a primitive root, `U_{d'} = U_130`:

> **Theorem D. PROVED.** In type 3, `d' = [E'':E] = 130` for every even `d`,
> and `e = [G_arith : G_geom] = 130/d`. `E''` has constant field `F_(2^(130/d))`
> and geometric genus `d/2 + 1`; the ramified place `v` has
> `deg_{F_q} v = d` and residue field `F_(2^130)`.

Two independent derivations (§2 geometric, §3 arithmetic) give `d' = 130`.

**Class field theory does NOT obstruct type 3** — recorded honestly against the
task's hypothesis. Over `F_q`, `q = 2^(130/d)`, the ray class group with
modulus `v` sits in `1 -> F_(q^d)^*/F_q^* -> Cl_v^0 -> Pic^0(E'') -> 1`, and
`#(F_(q^d)^*/F_q^*) = (2^130 - 1)/(2^(130/d) - 1)` is divisible by 131 for
every `d | 130` (verified for `d = 2, 10, 26, 130`). A tame totally ramified
cyclic `Z/131` cover at `v` therefore always exists as far as CFT can see.

### 4. Point counts kill it

With `d' = 130`, the coset `phi^k G_geom` is trivial iff `2^k in U_d` iff
`(130/d) | k`.

* **`d < 130`** (`e = 130/d > 1`): at `k = 1` the coset is nontrivial, so each
  of the 2 unramified rational points of `E` contributes exactly 1, and `B_1`
  contributes exactly 1. `N_1(C) = 3` then forces `B_2` to contribute
  `3 - 2 - 1 = 0`, while Lemma Q allows only 1 or 66. **CLOSED at `k = 1`.**
* **`d = 130`** (`G_arith = G_geom`): `k = 1` and `k = 2` are feasible
  (solutions `(m,z,c) = (0,1,1)` and `(0,3,1)`), but at `k = 3`,
  `#E(F_8) = 4` with 2 ramified, target `N_3(C) = 9`, and no assignment
  exists. **CLOSED at `k = 3`.**

**Theorem E. PROVED (given round-3 Theorems 1 and 3): type 3 is impossible for
every even `d`.**

---

## Scripts and output

All under `experiments/ecc2k130-weil-factor/round3/affine-residue/`, run with
`python3 -I <script>`; captured output in the matching `.out` file.

| script | what it proves | output |
|---|---|---|
| `fibre_quantisation.py` | Lemma Q and Theorem A; the `k = 1..7` feasibility table for types 1, 2, 2', 3; the appendix showing exactly which inertia orders (all of order 26) would survive F_8, hence the dependency on round-3 Theorem 3 | `fibre_quantisation.out` |
| `etale_prym.py` | self-test of the power-sum/moment machinery; `g(E'') = d+1` and `g_D = 131d+1` recomputed; `E_1` isogeny and Deuring–Shafarevich 2-ranks; the twist verdict and Theorem B; Theorem C and the exhaustive Prym search for `d = 2, 10, 26, 130` | `etale_prym.out` |
| `type3_tame.py` | `ord_131(2) = 130`; the `130 \| deg v` conductor condition; `deg B_i = 1`; Theorem D; the CFT non-obstruction; the `k = 1` and `k = 3` kills | `type3_tame.out` |

Key numbers reproduced by the scripts: `t_k = -1, -3, 5, 1, -11, 9, 13, -31`
for `k = 1..8`; `#E(F_(2^k)) = 4, 8, 4, 16, 44, 56, 116, 288`;
`N_k(C) = 2^k + 1 = 3, 5, 9, 17, 33, 65, 129, 257`; `E` has **no closed point
of degree 3**; `ord_131(2) = 130`.

`etale_prym.py`'s moment filter is validated before use: it accepts the Frobenius
power sums of `E` itself and 40 random in-range `beta`-multisets, and rejects
40 planted out-of-range ones (40/40).

---

## Caveats

- **Inherited inputs, not re-derived here.** (i) Round-3 **Theorem 1**
  (`N_k(C) = 2^k + 1` for `131 nmid k`) — re-verified numerically in round 3's
  `pointcount.py`, used as a black box here. (ii) Round-3 **Theorem 3**'s list
  of three surviving types, which rests on round 3's conductor–discriminant
  formula `delta(m,u) = 130 - 130/m + 130u/m` and the Hasse–Arf divisibility
  `m | 2u`. I re-used the `delta` values (and they are internally consistent
  with the independent Riemann–Hurwitz computations in `etale_prym.py`) but did
  **not** re-derive the conductor–discriminant formula from first principles.
  If that formula is wrong, the type list changes and Theorem A's appendix
  shows exactly what would then slip through: anything with a `C_26` inertia.
- Lemma Q's branch case assumes the inertia group `I` is contained in `G_geom`
  (standard: inertia lies in the geometric fundamental group) and that
  `G_arith <= AGL(1,131)`, proved above from `N` being characteristic in
  `G_geom`. It is **not** valid for non-affine monodromy.
- Theorem C's Prym search uses the Hankel moment conditions as a *necessary*
  condition for a degree-`2d` Weil polynomial (only leading principal minors
  are tested — sound as a rejection criterion). It is a search to `k = 11`, so
  it is an exhaustive proof only within the candidate tree the congruences and
  Weil bounds define; the tree was fully exhausted (no node-cap abort) for all
  four `d`. Theorem A does not depend on it.
- Theorem D's CFT computation shows only that the ray class group has order
  divisible by 131. It does not construct `E''`; it is a *non*-obstruction, and
  is reported as such.
- Everything here is confined to **degree 131 with affine monodromy**. Nothing
  here bears on `A_131`/`S_131`, on other degrees, or on `A` as a factor with
  no map to `E`.
- Repository-process note: per AGENTS.md a subagent working inside the parent's
  task uses the parent's `docs/ACTIVE.md` line and draft PR; this session was
  instructed to write files only and ran no `git` or `gh` command, so the
  `ACTIVE.md` tick and the PR state are the parent session's to update.

---

## Open

1. **`A_131` / `S_131` monodromy at degree 131.** Lemma Q is the natural tool:
   for a 2-transitive group the fibre values are no longer quantised to
   `{0,1,131}`, so the F_8 argument as written fails. The sharpest remaining
   necessary condition is still round-3 Theorem 5 (exactly one nontrivial
   `Q`-irreducible constituent of `Ind_H^G 1` is ramified, with `L = P_A`),
   plus `#C(F_8) = 9` against `#E(F_8) = 4` — i.e. the four fibres of a
   degree-131 cover must carry `9` rational points in total over `F_8`,
   `5` over `F_32`... The analogue of Lemma Q for `A_131` would be a statement
   about which cycle types of `Frob_P` are compatible with the ramification,
   and that is the concrete next step.
2. **Other degrees** `n | 131 * 263 * p2`, in particular `n = 263`.
3. **`A` as an isogeny factor of a Jacobian with no map to `E` at all** — the
   general window question; no decision procedure in dimension 130.
4. A cheap follow-up with real leverage: Theorem C's shape
   `P_D = P_{E''} * P_A^{d'}` and `131 | #D(F_(2^k))` is not specific to the
   affine case. For any degree-`n` cover whose Galois closure has a normal
   `Z/131`, the same congruence applies and should be the first filter tried.
