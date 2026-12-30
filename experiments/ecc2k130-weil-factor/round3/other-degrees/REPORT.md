# ECC2K-130 cover-of-E: gluing-constraint audit and the degrees beyond 131

Session 2026-12-29. Branch `claude/ecc2k130-nongalois-cover-20261229`.
Continuation of `round3/REPORT.md`. Pure-Python exact integer arithmetic only
(`part1_gluing_audit.py`, `part2_degree263.py`, `part3_other_degrees.py`);
**PARI/GP, Sage and Magma are not installed and installing them is blocked by
the session's permission classifier** — recorded as a constraint, not worked
around. No step needs a CAS.

Notation as in `round3/REPORT.md`: `E : y^2+xy=x^3+1 / F_2`, `#E(F_2)=4`,
`f_E = x^2+x+2`, roots `alpha,beta`, `alpha*beta=2`, `O_K = Z[alpha]` the
maximal order of `K = Q(sqrt(-7))` (disc `-7`, where `2` splits as
`(alpha)(beta)`). `A` is the 130-dim simple ordinary factor,
`f_A = (x^262 - t_131 x^131 + 2^131)/(x^2+x+2) in Z[x]`. `U_131 = 263*p2`,
`p2 = 146505763881528721`; `131, 263, p2` all prime (Miller-Rabin in script).

## Result

- **The inherited constraint `n | 131*263*p2` SURVIVES audit. It is correct.**
  The reduced resultant does carry a factor `2^130`, but that 2-power is
  **not** part of the gluing bound: the bound is the *Kani* divisibility
  `n | f_A(alpha)` in `O_K`, which equals `131*|U_131| = 131*263*p2`, an **odd**
  number. Even `n` are genuinely excluded. (PROVED, below.)
- **Degree 263.** Affine monodromy `Z/263 : U_d` is **impossible** for every
  `d | 262` (two independent proofs). `A_263 / S_263` remain **OPEN**.
- **Other degrees.** `p2`, and every composite divisor except one, are closed
  for all monodromy types other than `A_n / S_n`; `n = 34453 = 131*263` is also
  closed except `A_n/S_n`. The symmetric/alternating case is **OPEN at every
  degree** (`fix` is unconstrained; this is the same residue round 3 left at
  131). No new Riemann-Hurwitz obstruction appears at large `n` — RH is
  degree-free on a genus-1 base.

Status labels throughout: **PROVED** (exact arithmetic + cited standard
theorem), **CONDITIONAL** (depends on a named lemma not re-proved here),
**HEURISTIC/SKETCH**.

## Part 1 — gluing-constraint audit

Script `part1_gluing_audit.py`; output `part1_gluing_audit.out`.

**Two distinct invariants.** The round-2 report computed the *content* / reduced
resultant and called it the gluing bound. These are not the same object:

- **Kani bound (D).** For an optimal `f : C -> E` of degree `n`, Kani's lemma
  gives `E cap P = f^*E[n] =~ E[n]` inside `Jac(C)`, so `f_A(pi)` (which kills
  `A` hence `P`) kills `E[n]`. As an endomorphism of `E`, `f_A(alpha)` kills
  `E[n]` iff `f_A(alpha) in n*End(E) = n*O_K`, i.e. **`n | f_A(alpha)` in
  `O_K`**. The largest such rational `n` is `gcd(u,v)` where
  `f_A(alpha) = u + v*alpha`.
- **Reduced resultant (R).** `Res_red(f_E,f_A)` = smallest positive integer in
  the ideal `(f_A(alpha)) ⊂ O_K`. This is the Howe-Zhu kernel bound for
  gluing inside an *arbitrary* ambient variety; it is weaker here.

**Computed, exactly:**

        f_A(alpha) = u + v*alpha,  closed form  alpha^130 * 131 * U_131   (verified ==)
        (D)  gcd(u,v)            = 131 * |U_131| = 131 * 263 * p2   (ODD)
        (R)  reduced resultant   = 2^130 * 131 * |U_131|
        R / D = 2^130.

So the reduced resultant **does** carry the `2^130` the recorded constraint
drops — the task's suspicion about `(P_A(alpha)) ∩ Z = 2^130·131·U_131·Z` is
**correct as a statement about the ideal**. But the correct *gluing* invariant
is (D), not (R), and (D) is odd. Independent corroboration: `U_k` is **odd for
all `k`** (the Lucas recurrence `U_{k+1}=-U_k-2U_{k-1}` preserves odd parity
mod 2; verified `1<=k<=300`), and `131` is odd, so `131*|U_131|` is odd.

**Why the 2-part drops (PROVED).** `2 = (alpha)(beta)` splits in `O_K`.
`f_A(alpha) = alpha^130·(131·U_131)`. The `v_alpha`-valuation is `130` (this is
the entire `2^130` of the resultant), but `v_beta(f_A(alpha)) = 130·v_beta(alpha)
+ v_beta(131·U_131) = 0 + 0 = 0` since `alpha` is a `beta`-unit and `131·U_131`
is odd. A rational integer `n` divides `f_A(alpha)` in `O_K` only if it divides
it at **both** primes above 2; because `v_beta = 0`, no factor of 2 can appear
in `n`. Direct check in script: `f_A(alpha)/2 ∉ O_K`. The resultant's `2^130` is
the one-sided `v_alpha`; it is an artefact of forcing a *rational* generator and
is irrelevant to gluing `E[n]`.

**Is the gluing group `E[n]` forced to have odd order? — YES (PROVED, for an
optimal map, via Kani).** The argument is purely the divisibility above; it does
not need the connected-étale sequence. For completeness the task's alternative
route also holds: `A` and `E` are both **ordinary**, so over `F_2` the 2-divisible
part of `Jac(C)` splits (connected-étale) compatibly with the isogeny
`Jac(C) ~ E × A`, and `E[2^∞] ∩ A[2^∞] = 0` inside it; the gluing kernel
`E[n]=E∩P` therefore has order prime to 2. Both routes agree: **`n` is odd.**

Small-`ell` control (`Res_{F_2^ell/F_2}(E)`, `ell = 3..23`): the Kani bound is
exactly `ell*|U_ell|` (odd) and the reduced resultant is `2^(ell-1)` times it,
every time — the `2^(deg-1)` artefact is systematic.

**Corrected constraint:** `n | 131*263*p2`, `n` odd, `n > 1`. Identical to the
recorded one. The recorded constraint is **right**; the (unstated) reasoning
"content = bound" was imprecise, but the numeric conclusion stands and even `n`
are correctly excluded.

## Part 2 — degree 263

Script `part2_degree263.py`; output `part2_degree263.out`.

CFSG classification of 2-transitive groups of prime degree (Burnside: prime
degree ⇒ 2-transitive or `≤ AGL(1,p)`), plus the check (in script) that
`263 ≠ (q^e-1)/(q-1)` for any prime power `q`, `263 ∉ {11,23}`, leaves exactly:
**affine `Z/263 : U_d` (`d | 262 = 2·131`), `A_263`, `S_263`.**

**Riemann-Hurwitz is degree-free:** `g_C=131`, `g_E=1` ⇒ `Σ_v δ_v·deg(v) = 260`
for every `n`. Admissible inertia in char 2 (normal 2-group `⋊` cyclic;
`Z/263⋊C_m` is non-cyclic with trivial `O_2` for `m>1`, so inadmissible): the
cyclic `C_m` (`m|d`) and the full tame `Z/263`. Conductor
`δ = (n-1)(m-1+u)/m` (regression-checked against round 3's degree-131 values
104, 156, 260, 130).

**Exhaustive RH scan** over all `d | 262` and all multisets of branch points
with `Σ δ·deg = 260`:

- `d = 1, 2`: the minimum positive `δ` is `262 > 260` — **no ramification
  configuration exists at all**.
- `d = 131, 262`: the **unique** configuration is a single `F_2`-rational
  branch point with inertia `C_131`, `δ = 260`, fibre `{1, 131, 131}` (`f = 3`).

**The surviving configuration is killed twice:**

1. **Filter A (prime-to-2 `π_1`).** For one branch point, the inertia generator
   `σ` must vanish in the prime-to-2 part of `G^ab`. Here `[G,G] = Z/263`,
   `G^ab = U_d`, whose prime-to-2 part is `Z/131`; `σ` has order 131 there,
   image order `131 ≠ 1`. **Contradiction.**
2. **Filter B (Theorem 1 point count).** `N_3(C)` must be `2^3+1 = 9`. With
   `fix ∈ {0,1,263}` and `263 > 2^k+1` for `k ≤ 8`, each unramified rational
   point carries `≤ 1` point of `C`, so `N_3(C) ≤ (#E(F_8)-1)·1 + 3 = 3·1+3 = 6`
   (since `#E(F_8)=4`, `E` has **no degree-3 closed point**). `6 < 9`.
   **Contradiction.**

**The `260 < 263` observation.** `δ_v ≥ n - f_v`, so total ramification
`< degree` forces `f_v ≥ 263 - 260 = 3` at every branch point: **no
degree-263 cover of `E` with `g_C = 131` has a totally ramified point, for any
monodromy group.** In the affine case this already kills inertia `Z/263`
(`f=1`).

**Verdict (degree 263):** affine `Z/263 : U_d` **IMPOSSIBLE** for every
`d | 262` (PROVED). `A_263 / S_263` **OPEN**.

## Part 3 — the remaining degrees

Script `part3_other_degrees.py`; output `part3_other_degrees.out`.
Divisors `> 1` of `131·263·p2`: `131, 263, p2, 131·263 = 34453, 131·p2, 263·p2,
131·263·p2`. All odd, squarefree.

**(A) Affine, prime degree `p2`.** `δ_min ≥ (2/3)(n-1)`. For `n = p2`,
`(2/3)(p2-1) ≈ 9.8·10^16 ≫ 260`: a single branch point already overshoots, and
an unramified cover of `E` is an isogeny (`g=1≠131`). Affine `Z/p2 : U_d`
**IMPOSSIBLE** (PROVED).

**(B) Composite degrees are primitive** (CONDITIONAL on P5/Theorem 5): a block
system gives `C -> C' -> E` with `Jac(C') ~ E × A^b`; `b=0` ⇒ `C'->E` isogeny
(against optimality), `b=1` ⇒ `C->C'` unramified of degree 1. O'Nan-Scott on a
primitive odd-degree squarefree `n`: not diagonal/twisted-wreath (those have
even `|T|`-power degree), not affine (not a prime power), not product action
(not a perfect power). **⇒ almost simple.**

**(C) Minimal-degree vs. the support bound 520.** Every inertia group moves
`≤ 2δ_v` points, so total support `≤ 2·260 = 520`; a nontrivial cover needs
nontrivial inertia, so `G` has an element of support `≤ 520`, i.e. minimal
degree `≤ 520`.

- Babai (CFSG-free): primitive `G ⊉ A_n` has min degree `≥ (√n − 1)/2`. For
  `131·p2`, `263·p2`, `131·263·p2` this is `> 2·10^9 > 520` ⇒ `G ⊇ A_n`.
- `n = 34453 = 131·263`: Babai gives only `92`. Liebeck-Saxl (CFSG):
  min degree `≥ n/3 = 11484 > 520` **unless standard** (`S_m` on `k`-subsets,
  `n = C(m,k)^r`). Squarefree ⇒ `r=1`; the only `k≥2` solution is
  `34453 = C(263,2)`, whose minimal degree (a transposition) is
  `2·C(261,1) = 522 > 520`. **Excluded.** `k=1` is the natural action ⇒
  `A_n/S_n`.

So for **every** composite divisor, all monodromy groups except `A_n/S_n` are
excluded (PROVED mod the cited classification theorems).

**(D) Theorem-5 cross-check.** Independently reproduces primitivity (P5): a
block system forces a sub-cover whose only ramified constituent would again be
`P_A`, so the sub-cover is étale (isogeny, excluded) or genus-131 with a
degree-1 top map.

**(E) RH consistency at huge `n`.** On a genus-1 base RH is `2g_C−2 = Σδ_v` with
**no `n`** — `g_C=131` costs exactly 260 at every degree, so there is no
topological obstruction to enormous `n`. What it forces: `≤ 260` branch points;
no totally ramified point for `n > 260`; each inertia group moves `≤ 520`
points; and the inertia normal closure is transitive with abelian quotient
`G/N` (a quotient of `π_1(E)`). For `G ⊇ A_n` all of this is combinatorially
satisfiable, so the large-degree obstruction, if any, must be **arithmetic**
(Frobenius/point-count), not Riemann-Hurwitz. This is the open `A_n/S_n`
frontier, now seen to be uniform across all degrees.

## Scripts and output

| script | output | what it proves |
|---|---|---|
| `part1_gluing_audit.py` | `part1_gluing_audit.out` | Kani bound `= 131·263·p2` (odd); resultant `= 2^130·` that; 2-part spurious via split prime; `U_k` all odd; small-`ell` control |
| `part2_degree263.py` | `part2_degree263.out` | degree-263 transitive-group list; RH scan; affine case killed by Filters A and B; `260<263` no-total-ramification |
| `part3_other_degrees.py` | `part3_other_degrees.out` | affine `p2` impossible; primitivity; O'Nan-Scott ⇒ almost simple; Babai/Liebeck-Saxl ⇒ `A_n/S_n` only; `C(263,2)` min-degree 522>520; RH degree-free |

All three run to completion under `python3 -I` with the outputs shown in the
`.out` files. Every numeric claim above is emitted by a script.

## Caveats

- **CONDITIONAL on cited theorems not re-proved here:** Kani's lemma
  (`E∩P ≅ E[n]` for optimal maps); the CFSG classification of 2-transitive
  prime-degree groups (Part 2); O'Nan-Scott; Babai's and Liebeck-Saxl's
  minimal-degree bounds (Part 3). These are standard and cited, not verified in
  Python.
- **Primitivity (P5) / Theorem 5** is inherited from round 3 and assumes the
  optimal-map reduction. If `f` is not optimal one passes to the optimal factor
  first; the residual isogeny `E'->E` is trivial here (class number 1, `E` alone
  in its isogeny class), so this is harmless — but it is an assumption.
- The support bound uses `support(g) ≤ 2·(n − #orbits) = 2δ` **per inertia
  group summed with multiplicity**; for wildly ramified points `δ` exceeds
  `n − f`, which only strengthens the bound, so using `≤ 2δ` is safe.
- Filters A, B at degree 263 reuse round 3's machinery verbatim; their
  correctness there was audited in round 3, not re-audited here.
- The 2-part discussion of Part 1 is about `O_K`-divisibility; the
  connected-étale/ordinary route to "`n` odd" is a second, independent argument
  and is labelled as such.

## Open

- **`A_n / S_n` monodromy at every admissible degree** `n ∈ {131, 263, p2,
  34453, 131·p2, 263·p2, 131·263·p2}`. `fix` is unconstrained for these groups,
  so Filter B is weak and no group-theoretic filter bites. This is the single
  remaining frontier; it is **uniform** across degrees (Part 3E).
- The round-3 open affine subcases at degree 131 (`d ∈ {10,26,130}` types 1-2,
  and `d` even type 3) are unchanged by this work.
- An arithmetic (Frobenius cycle-type / point-count) obstruction to
  large-image monodromy is the natural next attack, since RH gives nothing at
  large `n`.

---
*Everything in this report is exact integer arithmetic in pure Python; no CAS
was used or needed.*
