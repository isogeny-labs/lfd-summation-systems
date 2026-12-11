# The 130-dimensional Weil-restriction factor A of ECC2K-130: exact invariants

Date: 2026-11-23. Follows the transfer survey (`docs/ecc2k130-transfer-survey.md`, PR #47), which left
one open route: is `A`, the 130-dimensional factor of the Weil restriction of ECC2K-130, isogenous to
the Jacobian of a curve of genus about 130 to 300, by a computable map? This note computes `A`'s exact
invariants directly (not by citation), as the first rigorous step. Reproduce with
`python3 experiments/ecc2k130-weil-factor/compute_A.py`; the polynomial is in `P_A.json`.

## Setup

`E / F_2 : y^2 + xy = x^3 + 1` (the Koblitz curve `a = 0, b = 1`), `#E(F_2) = 4`, Frobenius
`pi^2 + pi + 2 = 0` (trace `t = -1`), so `E` has CM by `Q(sqrt(-7))`. The Weil restriction
`W = Res_{F_2^131 / F_2} E` has dimension 131 and splits `W ~ E x A` with `dim A = 130`. The
2-Frobenius eigenvalues of `W` are `{alpha zeta^j, beta zeta^j : j = 0..130}`, `zeta` a primitive
131st root of unity; `j = 0` is `E`, the other 130 pairs are `A`.

## Exact result

The characteristic polynomial of 2-Frobenius on `W` is
`P_W(x) = (x^131 - alpha^131)(x^131 - beta^131) = x^262 - s_131 x^131 + 2^131`,
with `s_131 = alpha^131 + beta^131 = -22283658519494248867`. Dividing by `E`'s Weil polynomial
`x^2 + x + 2` (exact, remainder zero) gives the degree-260 integer polynomial `P_A`.

Everything below is computed exactly and cross-checked:

| Invariant | Value / verdict |
|---|---|
| `#E(F_2^131) = #W(F_2)` | `2722258935367507707729280517973639940516`, cofactor exactly 4 |
| `#A(F_2) = P_A(1)` | `680564733841876926932320129493409985129` — **prime, 130 bits** |
| `deg P_A` | 260 (= 2·dim) |
| constant term | `2^130` (functional equation) |
| middle coefficient | **odd ⇒ `A` is ordinary** (p-rank 130 = dim) |
| `P_A` squarefree | yes (`gcd(P_A, P_A') = 1`) |
| CM field | `K = Q(zeta_131, sqrt(-7))`, degree 260 (`sqrt(-7) ∉ Q(zeta_131)` since `7 ∤ 131`) |
| `P_A` mod 3, 5, 13 | two irreducible factors of degree 130 each |

**`A` is simple** (two independent proofs):
- *Direct* (not Honda-Tate by citation): the only `sigma ∈ Gal(K/Q)` that could fix `alpha·zeta` would
  need `alpha/beta = (-3 - sqrt(-7))/4` to be a 131st root of unity; it has trace `-3/2`, so it is not an
  algebraic integer, hence not a root of unity. So `alpha·zeta` has trivial stabiliser,
  `[Q(alpha·zeta):Q] = 260 = deg P_A`, and `P_A` is irreducible.
- *By CAS*: `python-flint` factors `P_A` over `Z` into a single irreducible factor of degree 260.

(Consistent with the mod-p pattern: `Gal(K/Q) ≅ C_130 x C_2` is non-cyclic, so `P_A` never factors into
a single piece mod `p`, but always into equal-degree pieces — degree 130 at `p = 3, 5, 13`.)

`P_A` is a genuine Weil polynomial for `q = 2`: all 260 complex roots satisfy `|root| = sqrt(2)`
(checked numerically), and the coefficients obey the functional equation `a_i = 2^(g-i) a_{2g-i}`
(`g = 130`), verified exactly.

### What this settles

- The easiest hope — that `A` splits into a smaller transfer target — is **false**: `A` is simple.
- `#A(F_2) = r`, the 130-bit ECDLP prime, so `A` genuinely carries the discrete logarithm: a group
  isomorphism `A(F_2) ≅ E(F_2^131)[r]` follows from the Weil-restriction structure. Any Jacobian
  search must match `P_A` exactly; the polynomial is now pinned (`P_A.json`).
- `A` is **ordinary**, so there is no supersingular/p-rank obstruction to being a Jacobian.

## Where the window question stands

`A` carries a rational order-131 automorphism `rho` (the `Gal(F_2^131 / F_2)` action on the Weil
restriction, defined over `F_2`). This is **consistent** with `A` being a Jacobian factor: a genus-130
cyclic cover of `P^1` of degree 131 exists by Riemann–Hurwitz (`2·130 - 2 = 131·(-2) + 130·r` gives
`r = 4` branch points), and its Jacobian carries exactly such a `rho`. So `rho` is not by itself an
obstruction — `A` even has one.

The open, discriminating question is therefore a **CM-type match**: does the CM type of `A` (which 130
of the 260 embeddings `K -> C` are the Frobenius half) coincide with the CM type of a degree-131 cyclic
cover's Jacobian factor (fixed by the branch exponents `a_1 + ... + a_4 ≡ 0 mod 131` via
Shimura–Taniyama)? `A`'s CM field `Q(zeta_131, sqrt(-7))` strictly contains `Q(zeta_131)`, so the extra
`sqrt(-7)` (from `E`'s CM) must also be produced by the cover — which is exactly the constraint that, in
`crypto/research/.../RESEARCH_ECC2K130_CURVE_CONSTRUCTION.md`, pushes any carrier with an order-131
symmetry to genus ≥ 394, outside the usable window. Reconciling that bound against this CM-type
computation is the next concrete step; it is a finite check, not a run.

## Jacobian necessary-condition tests (passed)

If `A` were isogenous to the Jacobian of a genus-130 curve `C / F_2`, then `C`'s zeta numerator is the
reciprocal of `P_A`, and both the point counts `#C(F_{2^k}) = 2^k + 1 - p_k` (`p_k` = power sums of
`P_A`'s roots) and the closed-place counts `a_d = (1/d) sum_{e|d} mu(d/e) #C(F_{2^e})` must be
non-negative integers. A single negative value would prove no curve has this zeta function, hence `A`
is not a Jacobian. Computed in `experiments/ecc2k130-weil-factor/jacobian_tests.py` (`p_k` by Newton's
identities, cross-checked against the exact `p_k = -s_k^E` for `131 ∤ k`, `130 s_k^E` for `131 | k`):

- `#C(F_2) = 2`, `#C(F_4) = 2`, `#C(F_8) = 14`, `#C(F_16) = 18`; **all `#C(F_{2^k}) ≥ 0`** (min 2,
  checked `k = 1..1599`).
- closed-place counts `a_1 = 2, a_2 = 0, a_3 = 4, a_4 = 4, ...`; **all `a_d ≥ 0` integers** (min 0,
  checked `d = 1..400`).

So **`A` passes every cheap decisive test**: its virtual zeta function is that of a genuine genus-130
curve candidate. There is no point-count or place-count obstruction to `A` being a Jacobian.

## What is at stake: index-calculus cost if A is a Jacobian

To make the window question's payoff precise, `experiments/ecc2k130-weil-factor/ic_cost_model.py`
computes the standard smooth-divisor index-calculus cost for the *hypothetical* genus-130 curve `C`
(whose place counts `a_d` and effective-divisor counts `B_m` are fixed by `P_A`). Factor base = places
of degree `<= t`; a relation is a `t`-smooth reduced divisor of degree `~ g`; cost = `N(t)/P_smooth`
trials plus sparse linear algebra `~ N(t) g`.

- Effective-divisor counts `B_m` are all `>= 0` (a further consistency check).
- Optimal `t = 24`, `|FB| ~ 1.46e6`: relation collection `~ 2^33` trials (`~ 2^47` operations with a
  conservative `g^2 ~ 2^14` per-trial smoothness-test factor), sparse linear algebra `~ 2^27.5`.
- So, **conditional on `A ~ Jac(C)`, ECDLP on ECC2K-130 would cost about `2^33`-`2^47`, i.e. 14 to 28
  bits below the matched Pollard rho reference (`~ 2^61`).** This refines the `2^37.17` figure in the
  crypto notes with exact counts.

Two hard caveats: (1) this is **conditional** on the open window question; (2) even if `A ~ Jac(C)`,
running index calculus needs the *explicit* curve `C` and an *evaluatable* isogeny `A -> Jac(C)`, which
existence alone does not provide. This is a cost model, not a validated run (no replay/validation-gate
evidence), and claims nothing about `A` being a Jacobian.

## CORRECTION / RETRACTION (2026-11-24, red-team catch)

An independent red-team review found a genuine error in the `sqrt(-7)` argument used below and in
`not_a_jacobian.py`. **It is RETRACTED.** The error: I claimed the Frobenius eigenvalues of a `mu_131`
cyclic cover of `P^1` lie in `Q(zeta_131)`. That holds only for 1-dimensional character eigenspaces
(3 branch points). With 4 branch points (the genus-130 case, forced by Riemann-Hurwitz), each nontrivial
character eigenspace is **2-dimensional** (Chevalley-Weil), Frobenius acts as a 2x2 block, and only the
*characteristic polynomial coefficients* (trace, determinant) are forced into `Q(zeta_131)` -- the
eigenvalues may lie in a quadratic extension. And `A` satisfies exactly this: its eigenvalue pairs
`{alpha^130 zeta^-m, beta^130 zeta^-m}` have `sum = s_130 zeta^-m` and `prod = 2^130 zeta^-2m` with
`s_130 = alpha^130+beta^130 = 73000192456347156057` an integer, both in `Q(zeta_131)`; the discriminant
is `-7 (c zeta^-m)^2`, a non-square in `Q(zeta_131)`, so the eigenvalues carry `sqrt(-7)` -- perfectly
compatible with a 2-dim eigenspace of a 4-branch-point `P^1` cover. **So the `sqrt(-7)` "obstruction" is
illusory**, the P^1-cover exclusion and the genus `>= 458`/`917 | N` bound below are NOT established,
and the not-a-Jacobian theorem's step 5 fails. `A` being the Jacobian of a 4-branch-point cyclic cover
of `P^1` is NOT ruled out by the field argument -- it is attack-relevant and open.

A possible *eigenvalue-independent* rescue (class field theory): an `F_2`-rational order-131 automorphism
makes the deck group the constant group scheme `Z/131`, and a constant-`Z/131` cover of `P^1` with branch
total degree 4 needs `131 | |Cl^0_m(P^1)|`, but `|Cl^0_m|` is coprime to 131 for every degree-4 branch
configuration (it needs a degree-130 place, `ord_131(2) = 130`). If sound, this would re-close the
isomorphism case -- but it is a CANDIDATE pending independent review, not a claim, and it does not touch
the isogeny case. The ray-class cover-of-E result (`rayclass_cover_E.py`) uses the same mechanism and is
likewise downgraded to "candidate, pending re-review". The decisive test the red-team recommends: compute
the 2x2 Frobenius block of an explicit 4-branch-point cover via Jacobi sums and check whether any matches
`A`'s `{alpha^130 zeta^-m, beta^130 zeta^-m}`.

---

## (RETRACTED) Sub-result: cyclic covers OF P^1 cannot realize A in-window

**Scope correction (2026-11-24).** An earlier version of this note claimed this result closed "every
construction with abelian symmetry". That was an overstatement: the argument below rules out cyclic /
abelian covers of **`P^1`** only. Covers of `E` itself (the CM base) escape it entirely and are treated
in the next section, where the route is *reopened*.

The standard way to build a Jacobian with prescribed CM is a cyclic (superelliptic) cover of `P^1`;
this is the family the crypto notes' genus >= 394 bound targets. For covers of `P^1` it is **rigorously
excluded** (`experiments/ecc2k130-weil-factor/cyclic_cover_exclusion.py`):

- *Mechanism.* For an abelian cover `C -> P^1` with Galois group of exponent `N` (char 2, `N` odd),
  every Frobenius eigenvalue on `Jac(C)` is a Jacobi sum, so lies in `Q(zeta_N)` (Weil). If `A` were an
  isogeny factor, its eigenvalues would lie in `Q(zeta_N)`, forcing the CM field
  `K = Q(zeta_131, sqrt(-7))` (which `A`'s eigenvalues generate, `A` being simple) into `Q(zeta_N)`,
  i.e. `conductor(K) = lcm(131, 7) = 917 | N`.
- *The obstruction is `sqrt(-7)`.* `A`'s base-change eigenvalues to `F_{2^130}` are
  `alpha^130 * zeta_131^{-j}` with `alpha = (-1 + sqrt(-7))/2`. Computed exactly,
  `alpha^130 = (73000192456347156057 - 4061839345336951189 sqrt(-7))/2`, which has a **nonzero
  `sqrt(-7)` component**, so `alpha^130 notin Q(zeta_131)` (because `Q(sqrt(-7)) cap Q(zeta_131) = Q`,
  as `7 nmid 131`). A pure `Z/131` cover has all eigenvalues in `Q(zeta_131)` and therefore cannot carry
  `A`. The `sqrt(-7)` that `A` inherits from `E`'s CM is exactly what a `Z/131` cover lacks.
- *Genus consequence.* Supplying `sqrt(-7)` needs `7 | N` (since `sqrt(-7) in Q(zeta_7)`, `7 ≡ 3 mod 4`),
  so `917 | N`. A tame `Z/917` cover of `P^1` has genus `>= 458` (`r = 3` branch points; more branch
  points only raise it) -- far above the usable window (`~130`-`300`). So **no cyclic cover realizes `A`
  at usable genus.** This gives a clean mechanism for, and sharpens, the crypto notes' `>= 394` bound.

For contrast, a `Z/131` cover with 4 branch points has genus exactly 130 (in-window) -- but its
eigenvalues live in `Q(zeta_131)`, so it carries a *different* (no-`sqrt(-7)`) abelian variety, not `A`.

This closes the `P^1`-based cyclic/abelian covers. It does **not** close covers of `E`, nor the fully
general case.

## Cover of E / Prym route: CANDIDATE closure (class field theory), PENDING RE-REVIEW

The natural carrier for `A` is a cyclic cover of `E` itself, not of `P^1`. A degree-131 cover
`C -> E` totally ramified at a degree-2 conductor has genus 131 (`2g-2 = 131(2*1-2) + 130*2 = 260`),
in-window, with `Jac(C) ~ E x Prym`, `dim Prym = 130`. For `Prym ~ A` we need `Jac(C) ~ E x A = W`,
where `W = Res_{F_2^131/F_2}(E)` has `P_W = (x^2+x+2) P_A = x^262 - s_131 x^131 + 2^131`. The `P^1` field
obstruction does **not** apply here (`E` already has CM by `sqrt(-7)`), and `W` passes the place-count
necessary conditions (`cover_of_E_reduction.py`): all `a_d >= 0`, and strikingly `#C(F_2^k) = 2^k + 1`
for all `k = 1..130` (the virtual curve is `P^1`-like up to degree 130). So the cheap tests do not close
it.

But **class field theory does** (`experiments/ecc2k130-weil-factor/rayclass_cover_E.py`). A
geometrically connected cyclic degree-131 cover of `E` with conductor `m` corresponds to an order-131
character of the ray class group `Cl_m(E)` that is *nontrivial on the degree-0 part* `Cl^0_m`
(characters through the degree map give the disconnected constant-field extension `Res(E)` itself, not a
connected curve). Since `E` has a degree-1 place, `Cl_m = Z (+) Cl^0_m`, so such a character exists
**iff `131 | |Cl^0_m|`**, and `|Cl^0_m| = #E(F_2) * |ray part|`, `#E(F_2) = 4`, ray part (tame, since
`131` is coprime to char 2) `= prod_{v|m}(2^deg(v) - 1)` up to a 2-power.

`A` as the Prym forces `g_C = 131`, hence conductor of total degree 2. Both cases give
`|Cl^0_m| in {4, 12}`, **coprime to 131** -- so there is no such character and **no connected cyclic
degree-131 cover of `E` has genus 131: `A` is not its Prym.** 131-torsion in the ray class group first
appears when the conductor contains a degree-130 place (`ord_131(2) = 130`, so `131 | 2^d - 1` iff
`130 | d`), which forces genus `>= 8451` -- astronomically outside the window. (A connected degree-131
cover is Galois iff cyclic since 131 is prime, and `A`'s `zeta_131`-eigenvalue structure requires the
cyclic one.)

So the cover-of-E route is a **candidate** closure (pending review -- same mechanism as the retracted-and-
candidate P^1 ray-class rescue), by the same `ord_131(2) = 130` prime-degree obstruction that
governs every other level of this problem -- now realized as the ray class group lacking 131-torsion
below a degree-130 conductor. Correcting the record: an earlier version called this route "open"; class
field theory closes it. What remains genuinely open is only the fully general case -- `A` as the
Jacobian of a curve with *no* cover structure or useful symmetry -- which has no known decision
procedure at dimension 130 and, lacking any construction, carries no attack.

**Literature grounding.** Scholten realizes `Res_{L/K}(E)` as a genus-2 Jacobian for quadratic `L/K`;
genus-3 cover attacks do the analogue for cubic extensions. But Freeman (ePrint 2009/103) notes the Weil
restriction is *generally not itself a Jacobian* for higher degree -- one must find a curve whose
Jacobian is isogenous to it -- and the converse direction (a curve with a nonconstant map to `E` has
Jacobian isogenous to `Res(E)`) is exactly our reduction. The standard GHS cover of `P^1` for ECC2K-130
is forced to genus `~2^130` or the zero map (the crypto survey), so GHS does not produce the genus-131
object; whether a *non-GHS* degree-131 cover of `E` does is the open window question, right at the genus
floor (`>= 130`).

**Why no cheap obstruction (structure).** The Prym eigenvalues come from *ramified* order-131 twists of
`E`: a nontrivial *unramified* rank-1 local system `L` on the genus-1 curve `E` has `H^1(E, L) = 0`
(`chi = rank * (2 - 2g) = 0`), so it contributes nothing; a twist ramified at 2 points has
`chi_c = -2`, contributing exactly 2 eigenvalues per character, `260` total `= dim Prym * 2`. So `A`'s
eigenvalue pairs `{alpha zeta^t, beta zeta^t}` would have to be the `H^1(E, rho^t)` eigenvalues of a
*ramified* character -- a concrete existence condition with no a-priori contradiction. (This corrects an
earlier mistaken intuition that `A`'s eigenvalues carried an "unramified signature".)

Still genuinely open, needing cohomology / polarization theory or a specialized search (the field
`F_2^131` is too big to brute-force): whether such a ramified character / genus-131 cover exists, and
whether `W` admits an *indecomposable* principal polarization (a Jacobian's theta divisor is irreducible;
`W` is only *isogenous*, not isomorphic, to `E x A`, so this is not settled by the isogeny
decomposition).

## Honest status

What is established by direct computation: `A` is simple, ordinary, carries the ECDLP prime, has CM
field `Q(zeta_131, sqrt(-7))`, and is **not ruled out** by any computable zeta-function obstruction
(point counts, place counts, effective-divisor counts all pass, for both `A` and `W = E x A`). The easy
escapes (splitting, a p-rank obstruction, a negative virtual count) are closed. Cyclic/abelian covers of
`P^1` are rigorously excluded (the `sqrt(-7)` obstruction).

**The "no automorphism" case turns out to be constrained.** The natural model of `A` (with its full CM
ring `End(A) = O_K`) carries a rational order-131 automorphism `rho = zeta_131` (the Weil-restriction
deck transformation), and `rho` preserves every polarization (Rosati = complex conjugation on `K`,
`zeta * conj(zeta) = 1`). The earlier `sqrt(-7)` proof that **`A` is not isomorphic to a Jacobian is
RETRACTED** (see CORRECTION above; the eigenvalue-field step was wrong). A candidate ray-class rescue of
the isomorphism case is noted there, pending review. The sketch below is kept only to show the structure; if
`(A, theta) ~= (Jac C, theta_C)`, Torelli forces an order-131 automorphism of the genus-130 curve `C`,
Riemann-Hurwitz forces `C -> P^1` cyclic degree-131 (the unique solution is `g_D = 0`, 4 branch points),
and then `Jac(C)`'s eigenvalues lie in `Q(zeta_131)` -- contradicting `A`'s `sqrt(-7)`. The "curve with
no useful automorphism group" cannot occur for the natural model: `A`'s own automorphism forces one onto
any isomorphic curve, collapsing the general case back onto the (excluded) `P^1`-cover case.

**What is genuinely left (isogeny residue).** The ECDLP transfer needs only `A` *isogenous* to a
Jacobian. A different model `A'` in the isogeny class, with `End(A')` a smaller order NOT containing
`zeta_131`, would have no forced automorphism and is not excluded by the argument above. So the open
residue is precisely: **does the minimal endomorphism ring `Z[pi, pi-bar]` contain `zeta_131`?** If yes,
every isogenous model carries the automorphism and `A` is not isogenous to a Jacobian (full closure); if
no, a `no-automorphism` model `A'` is not excluded. This is a concrete endomorphism-ring question, not
resolved here. (History: an earlier summary wrongly called the whole window "closed"; it was corrected
to "cover-of-E open"; class field theory then closed the cover-of-E route; and the automorphism/Torelli
argument now closes the isomorphism case, leaving only the isogeny residue above. This result should be
independently reviewed.)

## Cheap obstructions for the cover-of-E route: exhausted (none closes it)

Recording which obstructions were tried and FAIL, so they are not re-attempted:

- **Place / point / divisor counts for W:** all pass (above). Not an obstruction.
- **The sqrt(-7) field argument:** does not apply to covers of E (E has the CM). Not an obstruction.
- **A per-character c_1 trace argument** ("the degree-1 trace of L(E, rho^t) must equal zeta^t, a sum of
  roots of unity that cannot hold"): **INVALID.** It assumes an F_2-rational order-131 Hecke character
  rho^t, but `ord_131(2) = 130` means the 130 nontrivial order-131 characters form a single Frobenius
  orbit, so there is NO nontrivial F_2-rational order-131 character; the per-piece trace is only defined
  over F_{2^130} (a sum over ~2^130 points, with no cheap form). This attempt does not close the route.
- **E[131] as a Galois module:** `x^2 + x + 2` is irreducible mod 131 (disc `-7` is a non-residue), so
  E[131] is irreducible over F_2 and **E has no rational 131-isogeny**. This is suggestive *toward* the
  route staying open: the E<->A gluing inside W cannot split rationally, so W is plausibly
  *indecomposable* as a ppav (a necessary condition to be a Jacobian) -- but indecomposability is not
  thereby proven, and it is only necessary, not sufficient.

Net: the *cheap counting* obstructions do not close the cover-of-E route -- but **class field theory
does** (see "Cover of E / Prym route: CLOSED for cyclic covers" above). The ray class group `Cl^0_m` of
`E` for a genus-131 conductor has order `4` or `12`, coprime to 131, so no connected cyclic degree-131
cover of genus 131 exists; 131-torsion needs a degree-130 place in the conductor, forcing genus
`>= 8451`. The `E[131]`-irreducibility note above was *suggestive toward* openness; the ray class group
computation is the actual decision, and it closes the route. (The per-character `c_1` attempt remains
recorded as invalid.)

## Cover-of-P^1 route: small-ell test (corrected 2026-11-26)

By Torelli, if `A` (natural model) were isomorphic to a Jacobian it would be the Jacobian of a 4-branch-point
cyclic degree-`ell` cover of `P^1`. Over `F_q = F_{2^{ell-1}}`, `A_ell`'s eigenspace traces are `s*zeta^-j`
with `s` = E's trace over `F_q`. For a cover `y^ell = f(x)`, `#C(F_q) = q+1+sum_m (S_m + eps)` with
`S_m = sum_{f(x)!=0} chi^m(f(x))` and `eps = 1` for the unramified point(s) at infinity, so the trace is
`-(S_m+eps)`; `S_m` is the Galois conjugate of `S_1`, so a match needs `-(S_1+eps) = s*zeta^k`, i.e. the
`dlog`-histogram `h' = h + eps*e_0` constant except one entry offset by exactly `-s`
(`experiments/ecc2k130-weil-factor/cover_trace_test.py`).

| ell | q | A needs | covers (4 rational branch pts) | spread min/max | coherent-trace covers: trace integers | match |
|---|---|---|---|---|---|---|
| 5 | 16 | 1 | 169 | 2/5 | -3, 2 | 0 |
| 11 | 1024 | 57 | 92,911 | 4/64 | -64, -53, -20, 13, 24, 35, 46 | 0 |
| 13 | 4096 | -47 | 544,369 | 4/128 | -128, -102, -76, -37, -24, -11, 80 | 0 |

No cover with four `F_q`-rational branch points matches `A_ell` at `ell = 5, 11, 13`. Some covers do have
the coherent "integer times root of unity" trace structure, but with other integers (e.g. `-64`, `-128`
equal traces of supersingular curves over `F_2`), never `s`.

**All branch configurations (`cover_trace_nonrational.py`).** Conjugate branch points must carry equal
exponents, so a 4-point branch locus over `F_q` is: 4 rational; 2 rational + a conjugate pair; two
conjugate pairs; 1 rational + a cubic orbit (a single degree-4 orbit would need `4a = 0 mod ell`, impossible).
Each family was enumerated exhaustively up to PGL_2(F_q) (sharply 3-transitive on rational points,
transitive on conjugate pairs) and exponent scaling, with the point count `#C = q+1+sum_m(S_m+eps)`
validated against direct counting on random covers of every family, the degenerate `f = q1^ell` case
excluded, and every coherent hit checked against the Weil bound `2 sqrt(q)`:

| configuration | ell=5 | ell=11 | ell=13 | matches |
|---|---|---|---|---|
| 4 rational | 169 | 92,911 | 544,369 | 0 |
| 2 rational + pair | 24 | 4,608 | 22,528 | 0 |
| two conjugate pairs | 119 | 523,775 | 8,386,559 | 0 |
| rational + cubic orbit | 85 | 349,525 | 5,592,405 | 0 |

`ell = 19` (`F_2^18`), sampled: 20,000 random covers with four rational branch points, max spread 972
(Weil bound 1024), no coherent-trace cover, no match (`cover_trace_sample19.py`; a random sample,
not exhaustive).

**Correction.** The first version of this section (PR #70 draft) said covers' histograms have spread
`<= 4` and are "incompatible by a wide margin". That was wrong: 4 was the *minimum* spread; the maximum is
64 / 128, which contains the needed 57 / 47. The detector also looked only for a spike up and omitted the
point at infinity. The tables above are the corrected result. The conclusion (no match) stands, as an
exhaustive check over every branch configuration at `ell = 5, 11, 13`, not as a margin argument.
`ell = 5` is also confirmed independently by brute-force point counting over `F_16^k`. The trace is a
necessary condition, so no determinant check is needed: nothing passes the trace test.

Scope: so at `ell = 5, 11, 13` no 4-branch-point cyclic cover of `P^1` over `F_{2^{ell-1}}` has a Jacobian
with `A_ell`'s eigenspace traces -- by Torelli, `A_ell` (natural model, with its order-`ell` automorphism)
is not isomorphic to a Jacobian at these `ell`. Not covered: `ell = 131` itself (an extrapolation from
small `ell`), and the isogeny case (a model `A'` in the isogeny class without the order-`ell`
automorphism).

## Isogeny residue: zeta_131 is NOT in Z[pi, pi-bar] (2026-11-27)

The cover-trace evidence above applies to models of A that carry the order-131 automorphism zeta.
By Deligne's equivalence for ordinary abelian varieties, every order R with Z[pi, pi-bar] <= R <= O_K
is End(A') for some A' isogenous to A. So the question is whether zeta lies in Z[pi, pi-bar].

Set pi = alpha*zeta and pi-bar = beta*zeta^-1, with pi*pi-bar = 2. Then Z[pi, pi-bar] is the Z-span of
pi^0..pi^259 and pi-bar^1..pi-bar^259, written in the basis of O_K = Z[zeta_131] (x) Z[(1+sqrt-7)/2].

| ell | U_ell (Lucas, x^2+x+2) | [O_K : Z[pi,pi-bar]] | zeta in Z[pi,pi-bar]? |
|---|---|---|---|
| 5 | -1 | 1 | yes |
| 11 | 23 | 23^9 | **no** |
| 13 | -1 | 1 | yes |
| 19 | -457 | 457^17 | **no** |
| 131 | 263 * 146505763881528721 | (263 * 146505763881528721)^129 | **no** |

Two independent methods give these answers:
- `zeta_in_order.gp`: exact Hermite normal form over Z, with the index and an exact membership solve.
  The denominator of zeta's coordinates is |U_ell|.
- `zeta_in_order_modp.py`: pure Python, no PARI. Mod p = 263, the 519 generators span only 131 of 260
  dimensions, and adding zeta raises the rank to 132. So zeta is not in Z[pi, pi-bar] + 263 O_K, and hence
  not in Z[pi, pi-bar]. The same test reports the rank drop at ell = 11 (p = 23) and ell = 19 (p = 457).
  The controls (ell = 5 and 13, and p = 3 at ell = 131) give full rank, with no false positive.

**Structure (now PROVED, see `lead2_index/PROOF.md`; originally computed at four ell).** At these four ell, Z[pi, pi-bar] fails to be
maximal exactly at the primes dividing the Lucas number U_ell = (alpha^ell - beta^ell)/(alpha - beta),
and the index is |U_ell|^(ell-2). The mechanism: modulo a prime p dividing U_ell, alpha/beta is an
ell-th root of unity, so pi-bar collapses onto pi's span and the rank halves (131 of 260). So zeta lies
in the minimal order iff U_ell = +-1. Among primes ell <= 37, that happens only for ell = 2, 3, 5, 13.

**Consequence: the isogeny residue is a real gap.** Some varieties A' isogenous to A have
End(A') = Z[pi, pi-bar]. Such an A' contains no nontrivial power of zeta, so it has no order-131
automorphism. The Torelli reduction (a Jacobian in the isogeny class must be a cyclic degree-131 cover of
P^1) does not apply to these models, and neither does the cover-trace evidence.

The gap is localized:
- The models differ from the natural one only at p = 263 and p = 146505763881528721. They are reached
  from A by isogenies whose degree is a power of these primes.
- That degree is coprime to N = #A(F_2), so the ECDLP would transfer to any of them for free.
- Whether one of them is principally polarized and a Jacobian stays open. No construction is known.

This is a reversal of the hoped-for closure, and the record should say so: the cover-of-P^1 evidence
covers the natural model only, not the isogeny class.

**Index formula: proof (lead 2, 2026-11-27).** `experiments/ecc2k130-weil-factor/lead2_index/PROOF.md` proves, for every
odd prime ell, that [O_F (x) Z[zeta_ell] : Z[pi, pi-bar]] = |U_ell|^(ell-2), that the quotient is (Z/|U_ell|)^(ell-2),
that |U_ell| O_K is contained in Z[pi, pi-bar], and that zeta lies in the order iff U_ell = +-1. For ell != 7 the ring
O_F (x) Z[zeta_ell] is O_K.

How the proof works:
- Lift to O_F[T]/(T^ell - 1). There Z[alpha T, beta T^-1] is graded, and each graded piece has index |U_ell| by the
  pairing D(alpha^i, beta^j) = U_{i+j}.
- Divide by the norm line O_F * N, which meets the ring in f O_F * N (index f^2). This gives f^ell / f^2.

Every prime dividing U_ell is congruent to +-1 mod ell: 263 = 2*131 + 1, and 146505763881528721 = -1 mod 131.
The formula was checked by exact HNF and SNF for every prime ell <= 113, by an independent pure-Python HNF for ell <= 61,
and here independently by SNF at ell = 11, 17, 19, 23, 29. No Lean proof yet; the container has no Lean toolchain.

## Principal polarizations: every ppav in the class lacks zeta_131 (lead 1, 2026-11-27)

`experiments/ecc2k130-weil-factor/lead1_polarization/REPORT.md` derives a parity rule from Deligne modules, Howe's
polarization criterion and Hilbert reciprocity over K+. Let eps = (-7/ell), and let n(T) count the
self-glued inert places v0 (above primes dividing U_ell that are -1 mod ell and inert in Q(sqrt-7)) where
End(T) is non-maximal. A Deligne module T carries a principal polarization only if eps * (-1)^n(T) = +1,
and every conjugation-stable order with that parity occurs.

**At ell = 131.** eps = -1, 263 is of split type, and p2 = 146505763881528721 is of inert type. So:
- **A_131 itself (End = O_K) is NOT principally polarizable.** This is consistent with the natural
  restricted-product polarization, whose degree is 131^2 (docs/ecc2k130-explicit-ppav.md).
- **Every ppav in the isogeny class has End non-maximal at v0 above p2,** so zeta_131 is not in End.
- **Such ppavs exist:** the explicit module of PR #57, re-audited independently, has det 1, positive type,
  and is non-maximal exactly at v0.

**Consequence for the record.** No Jacobian isogenous to A_131 can have an F_2-rational automorphism of
order 131. So the Torelli -> cyclic-cover-of-P^1 reduction, and the cover-trace evidence above (PR #70),
apply to NO Jacobian in this class. That evidence remains correct as a statement about cyclic covers,
but it does not bear on the window question. The window question is exactly: is one of the ppavs
(End non-maximal at v0, no order-131 automorphism) a Jacobian? This is the "no useful automorphism"
case, with no known decision procedure at dimension 130.

**Controls.** The rule matches every computed case:
- ell = 3, 5, 13, 19: no ppav at all. At ell = 3 this is also confirmed unconditionally by enumerating
  all 768 genus-2 curves over F_2.
- ell = 11: O_K is principally polarizable.
- ell = 17, the same type as 131: a ppav exists iff End is non-maximal at v0 (45/45 vs 0/45 classes).

The small-ell enumerations assume GRH. The ell = 131 statement does not.

## Explicit models without zeta_131, and where the Jacobian candidates live (lead 3, 2026-11-27)

`experiments/ecc2k130-weil-factor/lead3_deligne/REPORT.md` constructs A' explicitly as a Deligne module, checked by two
independent methods (PARI and pure Python).

- **Minimal degree.** The smallest isogeny A -> A' with zeta not in End(A') has degree 263, and this is proved
  minimal. The smallest degree among those of p2-power order is p2.
- **End and Aut.** End(A') is a Gorenstein order of index p in O_K, and Aut(A') = {+-1}.
- **Kernel.** The isogeny kernel is cyclic, and Frobenius acts on it by lambda with lambda^2 = 2.

**Combined with lead 1.** 263 is of split type, so no index-263 model is principally polarizable. Every
possible Jacobian in the class (a ppav, End non-maximal at v0 above p2) is reached from A only through
isogenies of p2-power degree. On the minimal such isogeny, Frobenius acts on the kernel with order
(p2-1)/12, about 1.2e16. So the kernel points are defined only over F_{2^(1.2e16)}.

**Practical note: SUPERSEDED (2026-11-28, see 'Round 2' below). The kernel-field fact holds, but it is not an evaluation barrier.** Even if such a model were a
Jacobian, carrying the ECDLP across that isogeny would need an isogeny evaluation in dimension 130 with
kernel points over a field of degree about 1.2e16. No known method does this. The window question is
therefore open in principle (is one of these ppavs a Jacobian?), but any affirmative answer would also
need a way to cross this isogeny before it gave an attack.

## Round 2: all open leads in parallel (2026-11-27/28)

These are agent reports in `experiments/ecc2k130-weil-factor/round2/*/REPORT.md`. The independent skeptic pass failed on a usage
limit and is being re-run. Until it finishes, everything below is an agent result reviewed only by the parent session.

**Red-team of lead 1 (`redteam-lead1`).**
- **Upheld at ell=131.** Theorems A and B were re-derived and recomputed, unconditionally. No ppav in the class has
  zeta_131 in End, and A itself has no principal polarization. The independent cross-check: lambda_nat has valuation
  -128 (even) at the place above 131, while the PR #57 ppav has odd valuations exactly at that place and at v0.
- **Bug found.** A false-negative bug in `decide_ppav.gp` changed the small-ell counts but no verdict; corrected in
  `lead1_polarization/REPORT.md`.
- **Hypothesis.** The general rule needs v_p(U_ell) = 1.

**ell = 29 and 37 (`prediction-29-37`).** The parity rule is confirmed by unconditional det-1 certificates: ppavs with
End = O_K exist, and at ell=37 so does one on the order non-maximal at both self-glued places. Orders non-maximal at
exactly one v0 are excluded. The finer point: the specific module O_K (A_ell itself) is not principally polarizable at
29 or 37, for a narrow-class reason (the ramified prime above ell has no totally definite generator).

**Jacobian obstructions and expected count (`jacobian-obstructions`).** No known obstruction that varies within the
isogeny class rules out a Jacobian. Newly settled for the whole class:
- **Serre's twist obstruction is vacuous.** P_A(-x) would need #C(F_4) < #C(F_2).
- **No hyperelliptic curve.** a_1 = 2 and a_2 = 0 are incompatible.
- **Every ppav is geometrically indecomposable.**
- **A rational symmetric theta divisor always exists.** P_A = x^130 Phi_131 mod 2.

A curve with Jacobian in the class would be non-hyperelliptic, with Aut_{F_2}(C) = 1. The random-model heuristic gives
log2 E[#Jacobians] about -3697 (arithmetic band [-3700, -3567]). It rests on Lang-Weil leading terms that are not
justified at q=2, g=130, so read it as "no reason to expect one", not as a bound. The computed inputs include
h^-(K_131), about 2^209.46, from the analytic formula, cross-checked against the cyclotomic tables and bnfinit at
small ell.

**Isogeny evaluation (`isogeny-evaluation`). This corrects the previous section.**
- **(a) The kernel-field fact is a theorem, conditional on lead 1.** Every F_2-isogeny between A and a principally
  polarizable variety has kernel points defined only over F_{2^m} with (p2-1)/12 | m.
- **(b) It is NOT an evaluation barrier.** If some ppav were Jac(C) over F_2, there would be a nonconstant map
  f: C -> E over F_{2^131}. Then Phi = Tr o f^* is an F_2-isogeny A -> Jac(C) that can be evaluated in
  poly(deg f, g) group operations, with no kernel points.
- **The least deg f** is the minimum of an explicit Hermitian lattice. Blichfeldt gives <= 58 for the PR #57 module.
- **So the real barrier is the existence of C,** not kernel fields. The earlier "practical barrier" note is withdrawn.

**Cover of E (`cover-of-E-review`). This upgrades the old candidate status.** The old class-field-theory argument
(`rayclass_cover_E.py`) had a gap. It ignored twisted deck groups, and mu_131 Kummer covers of genus 131 do exist.
New results:
- **Twisted forms excluded by a trace lemma.** Frobenius permutes the eigenspaces with no fixed point, so the Prym
  trace is 0, but tr(pi|A) = 1.
- **Every geometrically Galois cover is closed** (any group, any twisted form, genus 131 with Jac(C) ~ E x A'). A
  gluing-degree constraint (Kani) forces deg(C -> E) to divide 131 * 263 * p2. Together with Riemann-Hurwitz, this
  leaves only 131, which the trace lemma and class field theory close.
- **Constant dihedral degree-131 cover excluded (PR #80 and PR #81, conditional scope).**
  If the full arithmetic and geometric Galois group of the closure is `C_131 semidirect C_2`,
  tame order-131 inertia would require a branch place of degree at least 65 and contribute
  at least 8450 to a different of degree 260. Thus the normal `C_131` layer is unramified.
  The [quotient gate](../experiments/ecc2k130-agl2-gate-20261127/SCREEN.md) then
  excludes that layer by a genus-three Jacobian order bound; see also the
  [ramification proof](../experiments/ecc2k130-affine-ramification-20261127/SCREEN.md).
- **Geometric dihedral degree-131 cover excluded for the required Weil class (PR #82).**
  If arithmetic Frobenius has a multiplier outside `{+1,-1}`, each of the four
  rational base points has exactly one rational preimage, regardless of whether
  its inertia is trivial, order two, or order 131. This forces `#C(F_2)=4`,
  whereas `Jac(C) ~ E x A` requires `#C(F_2)=3`. If the multiplier is in
  `{+1,-1}`, the constant dihedral gates above apply. See the
  [rational-fiber proof](../experiments/ecc2k130-dihedral-fiber-count-20261127/SCREEN.md).
- **Still open:**
  - degree-131 maps with a geometric affine complement of order greater than two
    (a degree-ten configuration remains conditional on `131 | h(E')` for a genus-11 `E'`);
  - A_131 / S_131 monodromy and the other divisors n.
- **Lead 1 does not exclude this route.** The Prym is not principally polarized; it has type (1^128, n, n).

## Round 2: skeptic pass and the remaining leads (2026-11-28)

An independent skeptic re-ran the decisive computation of each lead with its own code. The core of all five leads is
upheld. Scope and label corrections:
- **jacobian-obstructions.** "Aut = {+-1} for every ppav" is conditional on lead 1. Note that lead 1 has since been
  upheld by the red-team, but only as an agent derivation. The ppav count of 2^4431 is heuristic and conditional on
  Theorem B.
- **isogeny-evaluation.**
  - "Any useful transfer must be an isogeny" holds only for algebraic maps into abelian varieties; other transfers are
    excluded only heuristically.
  - The ell = 11 and 17 sampling, and the Hermitian d_min formula, could not be reproduced (a script load failure), so
    they are unsupported.
  - The kernel-field lemma (a) stands, modulo lead 1.
- **redteam-lead1.** The skeptic's from-scratch End = O_K decider and its place structure above p2 (one self-glued v0,
  64 glued pairs) agree. Not re-checked: the ell = 29 lattice (timed out) and the Theorem B existence direction
  (rests on the PR #57 certificate).
- **prediction-29-37.** The narrow-class obstruction for T = O_K was re-proved by an independent route. "Every order
  non-maximal at exactly one v0 is excluded" is checked only for orders maximal away from v0.
- **cover-of-E-review.** The trace lemma, the gluing-degree constraint and the Galois exclusion are upheld; the content
  of P_A(alpha) = 131 * U_131 was recomputed two ways. The AGL arithmetic-equals-geometric monodromy step is
  unsupported (that case is listed as open anyway).

**Loose ends (`round2/loose-ends`, skeptic-upheld).**
- p2 and 263 are proved prime by independent pure-Python Lehmer (N-1) and Morrison (N+1) certificates, with controls.
- Pic of the index-p orders follows a closed formula, h_K (p -+ 1)/(ell Q), which matches ell = 11, 17, 19 (GRH).
- At ell = 131, the number of isomorphism classes with End = the order at v0 is h_K (p2+1)/262, about
  6.3e77 * h^+(K+). Here h^-(K_131), about 1.13e63, is unconditional, and h^+ is unknown.
- **Lean: blocked.** Running the elan installer was denied by the session's permission classifier, and the agent did
  not work around it. Lemmas 1 and 2 of the index proof were checked symbolically only.

**Extension fields and A as a factor (`round2/extension-and-factor-routes`).**
- **For 131 not dividing k: proved.** Q(pi^k) = K, so End and Aut do not grow over F_{2^k}, and no order-131
  automorphism appears for any Jacobian in the class.
- **At 131 | k: heuristic dead end.** A ~ E^130 there, but transferring into a genus-130 Jacobian over F_{2^131}
  (order about 2^17030) costs about 2^680 by large-genus index calculus.
- **A as a factor of a larger Jacobian.** GHS covers of P^1 and all geometrically Galois covers of E are closed.
  Non-Galois maps to E, and curves with no map to E, remain open.

## Dimension-two construction control: explicit normalization (2026-12-02)

The separate abelian-surface control now has an explicit genus-three model.
The [global geometry review](session-logs/2026-12-02-jacobian-global-geometry-review.md)
and [independent arithmetic review](session-logs/2026-12-02-jacobian-orbit-jet-arithmetic-review.md)
identify the three preferred cuspidal divisors' smooth normalizations, under
the stated finite certificate contract, with the smooth projective model of

```text
C*: y^2+y = x + x/(x^3+x+1) + 1   over F2.
```

This conclusion uses an exhaustive classification within a fourteen-model
Artin-Schreier family, together with proved membership in that family.
Equality of Weil polynomials alone is not an isomorphism argument. The
point counts over F2, F4 and F8 are respectively 1, 5 and 4, and

```text
P_C*(X) = (X^4-X^3-X^2-2X+4)(X^2-X+2).
```

The [execution receipt](session-logs/2026-12-02-jacobian-rust-model-execution-receipt.md)
records Rust 1.85.1 replay of the five upstream computations with exact
archived output hashes, agreement with all 24 frozen first-jet triples,
direct descent checks of all twelve node branch lines, and the complete
fourteen-model screen. The boundary control is made precise: four of the
five degree-three orbits admit alternate affine lifts, while the nonzero
two-torsion orbit requires a boundary chart.

Explicit rational functions mapping C* to the archived divisors and their
abelian surface are still required. This control has an extra elliptic
factor and is not a genus-130 Jacobian realization. The high-dimensional
Torelli and evaluatable-transfer questions above remain open.

## Explicit degree-three control maps (2026-12-02)

The [written map note](session-logs/2026-12-02-jacobian-explicit-degree-three-maps.md) gives a degree-three map from C* to E over F8 and its two conjugates, excludes degree two and classifies degree-three projections modulo inversion. Conditional on #337, Weil adjunction identifies the archived divisors as an unordered set. Independent review, Rust replay, individual labels and exceptional charts remain open. No genus-130 conclusion.

## Explicit map exceptional charts and archive labels (2026-12-02)

The [written chart and label certificate](session-logs/2026-12-02-jacobian-explicit-map-chart-labels.md) gives all exceptional projection values and exact ramification (different 2 at the double-zero point and infinity, none elsewhere), and matches the three conjugate maps to A, B, A+B via their common-cover origin slopes, conditional on #346 and #337. The wrong embedding order produces the disjoint opposite-orientation slopes. Rust replay and independent review are still required; no genus-130 conclusion.

## Explicit map replay preparation (2026-12-02)

The [pinned Rust verifier and replay contract](session-logs/2026-12-02-jacobian-explicit-map-replay.md) implement exact cross-multiplication, valuation and differential checks, residue orientation gates and matched mutations for the dimension-two control. Source is uncompiled and unexecuted; independent review and single-double completeness review remain pending. No new genus-130 conclusion.

## Explicit-map runner and completeness audit (2026-12-02)

The [runner and single-double audit](session-logs/2026-12-02-jacobian-explicit-map-ci-audit.md) establishes that earlier green CI did not execute the explicit-map verifier. The pinned existing Jacobian CI job now invokes the exact frozen source as an additional check with separate compile and execution receipts. The written classification handles the unordered simple pole pair explicitly over the algebraic closure: selecting the pole b=a^2 forces the forbidden collision d=a. The other one-double case would force three roots of a monic quadratic. Conditional on the prior identities, the six based degree-three maps have minimal field F8. Execution of the new check and independent geometric review remain pending; the genus-130 realization question is unchanged.

## Exact explicit-map arithmetic receipt (2026-12-02)

The [execution receipt](session-logs/2026-12-02-jacobian-explicit-map-execution-receipt.md) recovers the actual pinned Rust 1.85.1 CI run 47029196263, job 143989644098, artifact 15682107757. Both compile and run exited 0. The downloaded ZIP digest, five output hashes and full reconstructed stdout agree with the runner. Three rational identities, six negative mutations, twelve double-double orientation checks, three degree-two residue gates, twelve exceptional charts, three differential identities and both sets of three slopes executed successfully. This closes the arithmetic execution gap only. The one-double geometric proof and common-cover archive-label correspondence remain subject to independent review; the general genus-130 realization remains open.

## Noncircular explicit-map archive zero bound (2026-12-02)

The [connected common-cover proof](session-logs/2026-12-02-jacobian-explicit-map-zero-bound.md) proves the degree-nine etale pullback of the explicit genus-three curve is geometrically integral of genus 19. The actual section substitution has pole degree at most 270 without assuming archive matching; 271 distinct regular zeros force global vanishing. F4096 has at least 1395 regular points by Hasse-Weil and the pole bound. The sharper 91-point gate assumes the earlier unordered matching and is not used for noncircular verification. Written proof only: Rust implementation, exact label evaluation, and independent review pending. General genus-130 realization unchanged.

## Regular-lift replay preparation (2026-12-02)

The [pinned Rust regular-lift verifier and report](session-logs/2026-12-02-jacobian-regular-lift-replay.md) add the deterministic F4096 archive test to the existing pinned runner. Exact trace recurrence gives #E(F4096)=4144, coprime to 3, so [3] is bijective on rational points and every rational curve point has a unique rational lift. The verifier indexes lifts and evaluates the first 271 distinct regular points per conjugate, independent of section values; three predicted labels and six wrong-column checks are frozen. New source is not yet compiled or executed. Next recover actual CI receipts and independently review the geometric bridge. General genus-130 realization remains open.

## Exact regular-lift execution (2026-12-03)

The [execution receipt](session-logs/2026-12-03-jacobian-regular-lift-execution-receipt.md) and [complete stdout](session-logs/2026-12-03-jacobian-regular-lift-stdout.txt) establish that the pinned Rust 1.85.1 gate executed successfully: 271 distinct regular lifts for each conjugate, every predicted column zero, all 1626 wrong-column values nonzero. Source and stdout SHA256 independently match CI. Given the connected-cover and section-trivialization premises, the pole bound 270 forces the predicted global identities. Archive fidelity and independent geometric review remain open; this is not a genus-130 realization or obstruction.

## Archive fidelity and projective uniqueness audit (2026-12-03)

The [primary-source audit](session-logs/2026-12-03-jacobian-archive-fidelity-audit.md) verifies literal continuity of the projector basis, twist matrix and F8 coefficients through the regular-lift source, and proves that projective agreement on the irreducible spanning image of a complete section system determines the linear action up to scalar, even with base points. The Picard and deck identities were rechecked from the original custody files. Under the prior arithmetic and geometric contracts, the three explicit image maps identify the archived divisors, and the genus-three normalizations are isomorphic by degree divisibility and Riemann-Hurwitz. Same-coordinator source/proof audit only; no independent signoff or new Rust execution. Return to the genus-130 Deligne module and polarization certificate next. General realization remains open.

## Fixed-form principal overlattices: compact ideal certificate (2026-12-03)

The [codifferent audit](session-logs/2026-12-03-jacobian-codifferent-overlattices.md) returns to the actual genus-130 explicit polarization. Writing lambda for its trace parameter, lambda O = (F-V) D^-1 exactly, where D^-1 is the codifferent. Hence O^#=(F-V)^-1 O and the discriminant group is O/(F-V), with residue factors F_263 x F_263 and F_(p2^2), p2=146505763881528721. Each primary factor is a perfect alternating plane with scalar F,V. The fixed integral form therefore has exactly (263+1)(p2+1) principal stable superlattices between O and its dual. All have index 263*p2 over O; 2(p2+1) have multiplier index p2 and (263-1)(p2+1) have multiplier index 263*p2. These are distinct lattices, not necessarily distinct ppavs, and not a classification across the isogeny class. Written algebraic verification conditional on the archived unit/sign and Lucas/primality certificates; no fresh coefficient replay or independent reviewer. No Jacobian obstruction or realization established. Next exact Rust replay of the source-bound unit/projector and a necessary Torelli condition on the fixed-form family.

### Independent high-dimensional unit/generator replay (2026-12-03)

See [the exact replay and sign proof](session-logs/2026-12-03-jacobian-unit-generator-replay.md). Two rational endpoint inequalities independently establish the complete negative sign set (26..65,91..130). A new pinned Rust verifier uses a bounded exact 2048-bit cyclic group-ring product, not the original polynomial-division expansion, to check all 260 unit coefficients and 130 signatures. It also verifies the archived normalized local generator via F,V eigenrelations and split/inert line tests. Source and CI gate published; new execution receipt and independent review pending. No Jacobian verdict or upgrade of the prior conditional lattice classification.

### Source-bound high-dimensional ppav execution (2026-12-03)

The [execution receipt](session-logs/2026-12-03-jacobian-unit-generator-execution-receipt.md) recovers successful pinned Rust 1.85.1 execution, CI 47097780812 job 144223417382, with compile/run exit 0. All 260 unit coefficients, 130 signatures, 1040 F/V entries, two local-line checks, and frozen controls passed. Both source/input SHA256 hashes, downloaded artifact ZIP SHA256 and all six output manifest hashes independently matched; all four CI jobs passed at the preceding source head's synthetic merge. This closes the arithmetic execution gap only. CM-type orientation, local factorization premises and independent mathematical review remain open, and no dense matrix reconstruction or Torelli-locus conclusion is claimed. Next review those premises, then seek a polarization-sensitive necessary condition in characteristic two.

### CM orientation and fixed-form polarized isomorphism quotient (2026-12-03)

The [written audit](session-logs/2026-12-03-jacobian-cm-orientation-isomorphism-quotient.md) explicitly fixes the Witt embedding convention and proves positivity by b(x,(alpha-beta)x)>0, derives split/inert local types directly from the Lucas ratio order, and proves that the mixed-line stratum (multiplier index 263*p2) has exactly 2*(p2+1) distinct F2-polarized isomorphism classes within the fixed-form family. Common O-saturation forces a polarized isomorphism to be a norm-one unit, hence a root of unity; the effective order-131 action on the lines is free. Coordinate-line strata have (p2+1)/131 classes each within their own saturation; cross-saturation equivalence remains unresolved. These counts are conditional on the archived arithmetic premises, not an exhaustive isogeny-class count, a Jacobian count, or a Torelli obstruction. Written proof only, independent review pending; genus-130 realization remains open.


### Quadratic subfield saturation obstruction (2026-12-03)

The [written proof](session-logs/2026-12-03-jacobian-quadratic-saturation-obstruction.md) closes cross-equivalence between coordinate strata: in the quadratic subfield Q(sqrt(-131)), the primes over 263 have nontrivial order-five ideal classes (five reduced forms, no element of norm 263). Relative ideal norm distinguishes the maximal-order saturations O^#, P O^#, Pbar O^# even without requiring polarization. Within each saturation the effective order-131 root-of-unity action is free at the inert prime p2. Hence the entire fixed-form family has exactly 264*(p2+1)/131 = 295248256982622768 arithmetic polarized isomorphism classes, conditional on the archived arithmetic premises. Not an exhaustive ppav count, Jacobian count, or Torelli obstruction. Written proof and exact small arithmetic checks only; independent review pending. Next seek a polarization-sensitive characteristic-two Torelli condition. General realization remains open.

## Rational theta-translate intersection gate (2026-12-03)

The [written proof and controls](session-logs/2026-12-03-jacobian-rational-theta-intersection.md) specialize a classical algebraic theta-translate intersection argument to the actual genus-130 class. A hypothetical nonhyperelliptic curve has two rational points P,Q. For the nonzero rational generator a=[P-Q], theta intersect (theta-a) must be a reduced pure dimension-128 scheme with precisely two geometrically irreducible F2-defined components, exchanged by x -> -x-a for a symmetric representative. The support is Q+W_128 and K_C-P-W_128 in Pic^129. The Riemann-Roch and tangent-space argument works in characteristic two. The same a gives a length-130 distinct rational progression in theta, hence at least 129 rational points of the intersection. A smooth plane quartic in characteristic two is a written positive control; a product polarization and a conjugate hyperelliptic pair test the scope. The gate is necessary only, and does not require a full second-order theta coordinate vector to state. No efficient equation or point-membership oracle, universal shift exclusion, target test or independent review has been established. The genus-130 question remains open.

## Component theta-dual scheme certificate (2026-12-03)

The [written component-dual proof](session-logs/2026-12-03-jacobian-theta-dual-certificate.md) (merged PR #372, proof blob a554730a01d53de81de4b4a7afaf9f2b0c38af50) uses Riemann–Roch and a dominant finite-fiber map of effective divisors to canonical normals to show that for a nonhyperelliptic Jacobian the plus theta-duals of the two rational translate-intersection components are the smooth embedded curves C-Q and P-C. Their intersection consists of exactly two reduced rational points 0,a, with distinct canonical tangent lines. This yields necessary component and combined normal ranks 129 and 130 at both points for a genus-130 realization. Rank witnesses alone do not establish global support. Written characteristic-two plane-quartic and degeneration controls only; no target evaluation, no new Rust run, no independent review. The efficient local theta representation and geometrically indecomposable non-Jacobian control remain open, as does general genus-130 realization. Workspace index #320 records this checkpoint. No review or merge of the proof was requested by the bounded writer; external merge occurred before canonical update.

## Whole theta-dual gate is universal (2026-12-03)

The [Koszul scope audit](session-logs/2026-12-03-jacobian-theta-dual-scope.md) (PR #377, proof commit 320f56cf50558da273b5c2af03e41f37e738afdd, blob 3d350ff42d33050b5f335e7c0ad72486a24f273c) proves in arbitrary characteristic that for any ppav of dimension at least two with a nonzero shift and a reduced proper theta complete intersection, its whole plus theta-dual is exactly the two reduced points 0,a, and the combined normal span has full rank. The proof uses anti-ample cohomology vanishing and first-order Picard deformations, not Jacobian geometry. An explicit product control and an existential geometrically indecomposable non-Jacobian generic-shift control class pass this gate. These whole-intersection invariants are therefore redundant as Torelli rejection tests under those premises. Retain the component count, individual rank g-1, smooth genus-g component duals and rational progression as separate necessary conditions, not sufficient criteria. No explicit arithmetic non-Jacobian fixture, target equations, fresh Rust execution or independent review. General genus-130 realization open. Next focus on componentwise local certificates and an explicit control, not combined rank alone.

## Explicit ordinary geometrically indecomposable non-Jacobian control (2026-12-03)

The [E8 control proof](session-logs/2026-12-03-jacobian-e8-control.md) (PR #378, proof commit bc6ae7c7d08fe68362296f8b9eb90a1b7e028665, blob 2d6d89bf12237ab83b0efe2c130221b689a6e941) supplies the explicit arithmetic input missing from #377. On E^8 over F2, E: y^2+xy=x^3+x^2+1, take the E8 Cartan principal polarization. The ordinary endomorphism ring has discriminant -7; the Hermitian norm bound and connected norm-two basis rule out geometric polarized product decomposition. The product of two adjacent root reflections has exact order three and fixed abelian dimension six. Strong Torelli and tame Riemann-Hurwitz exclude a genus-eight Jacobian geometrically (14 < 30). The matched control is the product polarization on the same E^8. Generic shifts satisfy the universal whole-dual gate of #377, but no actual shift, theta section representation, or componentwise rank has been computed. Finite normal witnesses of rank g-1 give only a lower bound, not equality; a certified smooth curve inclusion provides an upper bound. Written proof only, no new Rust/CI or independent review. General genus-130 realization open. Next obtain a source-bound theta representation and a specified shift on the explicit control.

## Explicit E8 theta descent and quotient chart (2026-12-03)

The [written construction](session-logs/2026-12-03-jacobian-e8-theta-descent.md) (PR #378, proof commit 8aafc3e6b2af8ca05c4a658155ca64ef328181f7, blob 8a531945005138528803ff811247a21d7fc922e9) realizes the negative control's theta section on an orthogonal-root-frame degree-256 isogeny as an exact 16-term orbit sum indexed by a self-dual doubly-even binary [8,4] code. Group-scheme descent selects a particular representative of the same principal polarization. A specified nonzero rational order-two shift toggles the first exponent and gives a disjoint 16-term support. On the connected quotient, the invariant Laurent lattice and etale Artin-Schreier chart give valid local first differentials; the remaining quotient is etale. Naive differentiation on the inseparable full cover loses tangent directions. Properness holds, but reducedness, component decomposition, translation trivialization for comparing normals, boundary coverage, executable evaluation and independent review remain open. The control shift is not a target shift. No genus-130 conclusion. Next implement and qualify the exact quotient-chart evaluator and transport normals.

### First E8 quotient-torus component certificate (2026-12-03)

The [written component proof](session-logs/2026-12-03-jacobian-e8-torus-component.md) (PR #378, proof commit 2144fd6b04ab90f61c5b53f9018d16e104a11a84, blob d38030f329c628f9cc4e8c2fbfd7b0c30b4216c9) factors the control intersection ideal as (F,(x1^2-1)S), with S=x1 B in the invariant lattice ring. The first branch (F,x1^2-1) is a geometrically integral height-two torus component: the pullback of F to the reduced seven-coordinate torus is the irreducible punctured-code orbit polynomial (multiaffine factorization would split a dimension-four distance-three code into length-three and length-four codes of total dimension at most two). An exponent-span argument separates S from that prime, proving generic reducedness, preserved locally by the etale AS chart and etale descent. This is not a global component count or a normal-rank evaluation. The second branch, AS splitting, boundary coverage, invariant differential transport and independent review remain open. Written proof only; Rust unavailable locally; no CI or target evaluation. General genus-130 realization open.

### E8 second branch and whole open-chart reducedness (2026-12-03)

The [written proof](session-logs/2026-12-03-jacobian-e8-second-torus-branch.md) (PR #378, proof commit e0b2bd7cc42993eb34da93b4e956ce7abc0f1df3, blob 079f1d95a2c53fe0e30d8c5cb7b587f5e4a834d2) eliminates x2 from the second branch (A,B) via the pair variables r_i=u_i v_i, s_i=u_i/v_i. The Laurent resultant D=f(r)+f(s), f(t)=sum_(i<j)(t_i+t_i^-1)(t_j+t_j^-1), is squarefree: multiplying by u2 gives a primitive quadratic with nonzero constant derivative K, and coprime primitive binomials exclude hidden content. The omitted denominator locus has dimension at most four versus five for components in seven variables. Thus (A,B) is reduced by the complete-intersection argument, and faithfully flat descent gives reduced (F,S) with no component in z=0. Together with the first branch this proves reduced (F,zS) on the quotient torus and its etale AS chart/downstairs open. The first-branch w1 equation splits into two constant roots exchanged by a code action; no full AS splitting, global boundary, irreducible second-branch count, rank or target verdict. Written proof only, no Rust/CI/independent review; general genus-130 realization open. Next factor D, resolve AS splitting and boundary, then transport invariant normals.


### E8 invariant coframe transport and naive-comparison obstruction (2026-12-03)

The [written certificate](session-logs/2026-12-03-jacobian-e8-invariant-coframe.md) (PR #380, proof acd335f9c1cd23848226a361ec869f93846e21c4, blob 1f59e5ca3c2418ff4cea337ba730dcc34e3a6402) identifies the connected code quotient with (E^(2))^4 x E^4 via (F_E(P_I), P_J-A^t P_I). In the alternate systematic lattice basis, invariant coframe transport is triangular with determinant one: beta_j=dlog z_j+sum_i lambda_ij dlog X_i; lambda is the logarithmic derivative of h_j=x(Q_j)/z_j descended through full Frobenius. The precise rational square-root identity and derivative operator are supplied. A boundary valuation of one proves dlog z_j has a genuine pole and cannot be a global invariant differential: cross-point comparisons of uncorrected chart normals are invalid. Pointwise rank is unaffected. Written identity/diagonal connected-kernel controls only; no explicit h_j extraction, component chart availability, AS splitting, global boundary coverage, numerical rank, Rust/CI or independent review. General realization open. Next extract/evaluate h_j on a certified component chart, retain geometric factorization and AS splitting gates.

## E8 explicit invariant correction and first-component domain (2026-12-03)

The [written certificate](session-logs/2026-12-03-jacobian-e8-explicit-coframe.md) derives a square-root-free addition recursion for all four correction functions and their exact first jets from the AS chart. Conditional on the earlier punctured-code irreducibility, all recursion denominators are nonzero on a dense open of every intermediate AS component over the first branch, independently of the unresolved AS splitting. The second-branch domain, component labels, global boundary, actual ranks, Rust replay and independent review remain open. No genus-130 conclusion.


### E8 rational first-jet qualification source (2026-12-03)

The [run contract and source review](session-logs/2026-12-03-jacobian-e8-jet-qualification.md) and [Rust implementation](session-logs/2026-12-03-jacobian-e8-jet-controls.rs) (PR #386, source commit 16057e2a76ccd18ff6e9913619743e1184d5b303, blob 40bce64ba9436d129a73e512ebd6979cae26357d) prepare deterministic exhaustive GF(16) controls of the preceding rational addition and first jets. Matched ordinary chord, Frobenius-curve chord, AS derivative, exceptional denominator, omitted-derivative mutation and four-input parenthesization controls are specified with censor accounting. The existing hosted Rust 1.85.1 replay gate is extended with separate source/proof pins and receipt files, retaining the preceding contracts and 120s timeout. Local compiler absent; no new execution or measured result, hosted qualification and independent review pending. Actual component labels, eight-dimensional invariant normal evaluation, boundary coverage and general genus-130 realization remain open.


### E8 first-jet hosted execution and deck-component orbit (2026-12-03)

The [source-bound receipt and written lemma](session-logs/2026-12-03-jacobian-e8-jet-execution-receipt.md) records Rust 1.85.1 hosted success (run 47274996228, job 144848534754), 156 regular pairs of 196, 624 pair jets, 408 mutation detections, 13,592 jointly regular four-tuples of 38,416 and 54,368 compared jets; all censor counts preserved. Reconstructed stdout and zero-status SHA256 match logs, source/proof blobs checked; ZIP not downloaded and broader Python publication guard failed. Conditional on the archived chart, the AS deck group acts transitively on geometric components above each integral torus component, through actual abelian automorphisms, preserving the dimensions of invariant conormal spans. A verified single-component full-span witness on D1 therefore suffices for its AS orbit; unlabeled pooling remains invalid and the invariant coframe action need not be identity. No rank evaluation, second-branch factorization, boundary coverage, independent review or genus-130 verdict. Next establish a common component label and corrected normal witnesses.


### E8 first-branch exact AS labels (2026-12-03)

The [written certificate](session-logs/2026-12-03-jacobian-e8-as-labels.md) (PR #390, proof commit d5827ca31d82333733fea04850f0d0556a5dc2bf) proves all seven free Artin–Schreier classes independent by separate odd-pole valuations in the punctured-code hypersurface function field. Conditional on the archived chart and first-branch integrality, there are exactly two geometric intermediate components, distinguished solely by w1, each of generic degree 128. The residual etale code action exchanges them, giving one irreducible image closure on the specified open. Regular first-branch samples sharing w1 now have certified common-component membership. Second branch, boundary, actual corrected normal ranks and independent review remain open. Written proof only; no new Rust or CI execution, no target verdict. Next evaluate same-label corrected normal witnesses, rejecting singular/other-branch and exceptional denominator samples.


### E8 first-branch exact invariant normal span (2026-12-04)

The [written certificate](session-logs/2026-12-04-jacobian-e8-first-branch-normal-span.md) (PR #394, proof commit 67627314666d49d7e27eeafbac5345c1c4081b86, blob e1b668264f4b0b6c62746c34e819ee0525acc1bd) proves, conditional on the archived chart, coframe, integrality and AS labels, that the invariant conormal span of either labeled first-branch component and its image in B is exactly eight. Laurent support forces surjective projection to the four beta coordinates; same-label pivot sign involutions act by Verschiebung shears and recover the three remaining alpha directions, while X1=1 supplies alpha1. This is an exact geometric rank certificate, not an executed finite-field witness; it fails the g-1=7 necessary rank gate for this component of the negative control. No target inference. Second branch, boundary, independent review and general genus-130 realization remain open. Next determine the second-branch factors and their same-component sign stabilizers, then test the analogous projection argument. No new scientific computation or CI.


### E8 second-branch geometric integrality (2026-12-04)

The [written certificate](session-logs/2026-12-04-jacobian-e8-second-branch-integrality.md) (PR #397, proof commit 2a467a4c33590721cb7ff27bbfd4e54993a3424f, blob 09a32aa9f08c733a52b23ea6c43e07b631740c16) proves the eliminated Laurent resultant D irreducible: normalize its quadratic in U to Y^2+Y=pq/K^2; over the algebraic closure of the four-variable coefficient field, subtract the coboundary of sqrt(PQ)/K times (W+W^-1). The remaining simple pole at W=0 obstructs any rational AS root. Primitive Laurent content and the prior denominator dimension/reducedness arguments give geometric integrality of the full second quotient-torus branch. This is conditional on the archived theta-descent construction, not the subsequent AS pullback, omitted boundary, or target genus-130 realization. Written proof and matched failure controls only, no new Rust/CI or independent review. Next compute the AS relation space and same-component sign stabilizers, then invariant conormal span.


### E8 second-branch exact Artin–Schreier independence (2026-12-04)

The [written certificate](session-logs/2026-12-04-jacobian-e8-second-as.md) (PR #399, proof commit 8b04f66c22f6a558e6c875e551c720861d00c189, blob 755b380408ded18701577f994f0ba522093bb0e0) proves conditional independence of all eight AS classes on the integral second branch. A smooth partial compactification point with x2=0, r=(1,1,t), s=(1,t,1), t!=0,1, yields an isolated order-one valuation by a nonzero two-by-two minor and transversality. Affine symmetry of the self-dual code fixing coordinate 1 transports it to all seven other coordinates; free x1 supplies the eighth. Odd poles exclude every nonzero binary combination from the AS coboundaries even in the ordinary covering field. Hence the intermediate AS chart over D2 is geometrically integral of degree 256, with unique component preserved by any D2-preserving sign automorphism. This is conditional on the archived theta chart and ordinary branch integrality; no claim of rank, omitted boundary coverage, target realization or independent review. Written proof only, no new Rust/CI. Next verify pivot sign preservation, beta projection and full invariant conormal span.


### E8 second-branch exact invariant conormal span (2026-12-04)

The [written certificate](session-logs/2026-12-04-jacobian-e8-second-branch-normal-span.md) (PR #399, proof commit 6bcad129e815880fa474613fa4b4f95f70be5a0e, blob 6d3b7b2e4a6ac13f52dd940736937b3a8664665c) proves conditionally that the beta projection is exactly the hyperplane t4+t6+t7=0, not surjective to k^4. The free first elliptic factor gives an explicit annihilator; resultant divisibility and Laurent support weights prove it is the only beta annihilator. Pivot sign shears recover three alpha directions; a nonpivot sign shear recovers alpha1, so the second-branch invariant conormal span is exactly seven. This component PASSES the necessary genus-eight g-1 rank gate while the first branch fails with rank eight. Both are conditional exact written certificates on the open negative control, not target results, and demonstrate that the component rank test alone is not sufficient. Global boundary coverage and independent scientific review remain open. Next audit components supported entirely on the omitted coordinate boundary and review inherited premises. No new Rust/CI execution or general genus-130 verdict.


### E8 global theta boundary coverage (2026-12-04)

The [written certificate](session-logs/2026-12-04-jacobian-e8-boundary.md) (PR #399, proof commit 66c2de8eea3d90e78f02c212b8de8a9861462179, blob 8c16100ff8b6853cf9a1a8834fb43ca1f0412ce7) uses the homogeneous code and coset theta sections on (P^1)^8. On each of the 16 coordinate faces, both supports are disjoint affine cosets of the punctured shortened [7,3,4] code. Multiaffinity and minimum distance four prohibit any Cartesian support factorization on seven coordinates; dual distance rules out fixed coordinates and homogenization boundary factors. Thus two distinct integral face divisors intersect in dimension at most five. Finiteness of the x-map and frame isogeny descends this dimension bound, excluding boundary-only dimension-six components. Conditional on inherited open reducedness and component certificates, the proper theta intersection is globally reduced by complete-intersection unmixedness and has exactly two geometric components, with conormal spans of ranks 8 and 7. No claim of smooth boundary or individual lower-dimensional boundary strata. Written proof and matched failure controls only; no Rust/CI or independent review. Next independent geometric review, scope of the difference-of-points gate, then target representation/polarization obligations. No general genus-130 realization verdict.


### Paired-shift rank scope correction and E8 component permutation (2026-12-04)

The [scope audit and correction](session-logs/2026-12-04-jacobian-e8-rank-scope-audit.md) distinguishes the two single-shift theta-normal spans N_0(Z), N_a(Z) from the conormal-plane span M(Z)=N_0(Z)+N_a(Z) on each irreducible component. For a nonhyperelliptic Jacobian and a difference of distinct curve points the single-shift ranks are g-1 each, but their sum has rank g on EACH component by canonical separation. Thus the previously derived E8 conormal-plane ranks 8 and 7 do not respectively reject and pass that conormal criterion; the correct interpretation is pass and reject. The E8 theta section is symmetric by its finite pullback, and the affine involution z -> -z-a fixes BOTH global component closures, as its lift inverts x1 and preserves each torus branch. This fails the necessary component-exchange gate without the rank calculation. Since the involution exchanges the theta divisors with scalar differential, on each fixed component the two single-shift spans are equal to M, recovering the actual single-shift pairs (8,8) and (7,7) conditionally. The first fails the single-shift g-1 test, the second passes it but fails the sum test. This explicitly supersedes the rank interpretation in the earlier E8 notes, without changing their conditional ranks. The target genus-130 gate is two exchanged components with ranks 129,129,130 on EACH component. No target theta representation, independent signoff, new Rust/CI or target verdict. Next return to the actual fixed-form family and its evaluatable theta representation with this corrected predicate; general realization open.

### Canonical target symmetric bundle and odd orthogonal frame (2026-12-04)

The [written construction](session-logs/2026-12-04-jacobian-target-odd-frame.md) (PR #399, proof commit 8406de4e23fe07605ddb4dfc78a8f20d8ddd7c39, blob 7e3127d939f481f688cab42c81c596bedef26347) identifies the actual symmetric Pic representative of the fixed-form polarization using M=O_E(P), P the unique nonzero geometric 2-torsion point. Every elliptic endomorphism c satisfies c^*M=M^(deg c) in Pic, giving an exact functorial Hermitian bundle N_H with T^*N_H=N_(T^*HT). Uniqueness of the rational symmetric bundle on A identifies it as the pullback for every fixed-form principal quotient. Since the Hermitian determinant a is odd, split CRT modulo 2 followed by integral positive Schur elimination gives an odd-degree etale orthogonal frame with positive odd diagonal d_i; the exact pullback is the external product of O_E(d_i P). Unlike the even E8 control frame, cotangent transport loses no directions. Conditional written proof with odd/even/isogeny and singular mod-2 controls; no target matrix extraction, explicit quotient linearization, projected section, degree bound, execution, independent review or target verdict. Next extract H mod 2 and seek a size-controlled frame; general genus-130 realization remains open.

### Target source-bound CRT and minor-controlled odd orthogonal frame (2026-12-04)

The [written certificate](session-logs/2026-12-04-jacobian-target-minor-frame.md) (PR #399, proof commit 4c855c09776a50f310d3f1461586dab9efc9513a, blob 015d93a6a2eb9d7b00f330257b7ba045d3731b60) derives H_e=J L(u_e)L(m_e) from the pinned actual ppav coefficients in the two mod-two CRT factors, with H_1=H_0^t and both invertible. The binary lift T0=beta I+alpha H_1^-1 gives identity modulo two. For K=T0^*HT0 and its positive odd leading minors Delta_j, the adjugate columns v_j give exact diagonal degrees d_j=Delta_(j-1)Delta_j and total degree <= L^16900 for L>=max K_ii. This avoids repeated scaling of the Schur blocks, but is not a tractability guarantee. [Rust checker](session-logs/2026-12-04-jacobian-target-mod2.rs) prepared with pinned input, compiler and deterministic matched controls; uncompiled/unexecuted (local toolchain missing, git DNS failed), no actual bit matrices or minor sizes reported, no CI or independent review. Next execute and archive CRT matrices, then exact integer minors with resource caps. Quotient linearization, theta evaluation and general genus-130 realization remain open.

### Actual target CRT execution and unimodular frame lift (2026-12-04)

[Execution receipt and written lift proof](session-logs/2026-12-04-jacobian-target-crt-execution.md) (commit 35641c0e85575cb4e8ff424fa47f66e3577d8c11, blob b2507c1d9bcaf719b6941cabaca4ff3f5ddca766) qualifies the actual archived binary polarization arithmetic. Pinned Rust 1.85.1 hosted CI run 47388156500 job 145234232922 passed: both CRT components invertible, Hermitian transpose, three inverse/congruence identities, independent multiplication checks and matched singular/mutation controls. All three 130x130 matrices are [archived](session-logs/2026-12-04-jacobian-target-crt-matrices.txt) with SHA256 87eff42c9aa6bc29a4f36cc7a2286c96e1cdd805c7654eff33c4a874f2537d15; source/input/stdout hashes matched independently and remote matrix readback matched runner logs. Aggregate CI and independent geometric review not established. Written refinement: factor the binary inverse C into transvections and lift each I+E_ij to I+alpha E_ij. Their product U has CRT (I,C), determinant one and U^*HU congruent to I modulo two, hence the terminal principal minor is exactly det H=a on the archived premises. This removes the artificial preprocessing determinant factor but may increase intermediate minors; actual integer lift and minors not executed. Next compare integer sizes under explicit caps, then fraction-free elimination and quotient linearization. General genus-130 Jacobian realization remains open; no transfer or cost claim.

The [bounded PLU lift proof](session-logs/2026-12-04-jacobian-target-bounded-plu.md) (PR #401, proof commit 8394f44baee74b96a6ece39eade317445950eba7, blob 91a3dbbeb27d0ad0b4b337ffe3a5014784e818e2) proves that every binary invertible n-by-n matrix C admits a determinant-one integral CRT lift U with max coefficient weight |a|+2|b| <=196n in Z[alpha]. Binary row-pivoted PLU gives two unitriangular lifts and two lifted disjoint-swap involutions, each with row-sum weight <=7. For n=130 the bound is 25480; signed 16-bit coefficients suffice for U itself. This eliminates the uncontrolled coefficient-growth concern for the prior long transvection lift but does not ensure smaller principal minors than the direct lift. Written exact proof and matched identity/swap/orientation/singular controls only; no actual PLU extraction, new Rust execution, CI or independent review. Next deterministic pinned Rust extraction and exact CRT verification, compare actual lift sizes, then capped multiprecision minors and quotient linearization. General genus-130 realization remains open.


### Deterministic target PLU qualification (2026-12-04)

[Run report](session-logs/2026-12-04-jacobian-target-plu-qualification.md) (PR #403, report commit 9ee86fe6f4bad7acd4084dfb8f5b36db22ad37bc, blob 88fedd353b2c4fd2b5515c622f3cdc909a330f44); [Rust source](session-logs/2026-12-04-jacobian-target-plu.rs) a06892b279c6f00dab1e433eff5f766534c14608 blob cf9479d3f42b83bf501bd337d6d54d6faa162508. Deterministic first-pivot PLU, checked inverse permutation reflections, exact ring lift with CRT and block determinant assertions, full factor and integer-entry output, exhaustive 512 binary 3x3 controls with independent kernel oracle, matched target singular and bit-mutation controls. Existing hosted Rust 1.85.1 gate extended by a separate pinned 120s step; preceding frozen checks unchanged. Uncompiled/unexecuted at publication, local Rust absent and Git DNS failed. Next obtain source-bound execution receipt and actual lift maxima before capped integer principal minors. Independent review, quotient linearization, target theta evaluation and general genus-130 Jacobian realization open. No standing promotion.

### Actual target PLU execution (2026-12-04)

[Execution receipt](session-logs/2026-12-04-jacobian-target-plu-execution-receipt.md) (PR #405, report commit 94e893bc1ec35d35b1e9bd51ef176773aaa88b60, blob 3e887229c97d8bb66252c8761ad1793bb0d370f3) and [full factors](session-logs/2026-12-04-jacobian-target-plu-factors.txt) (commit 04916f2461c60ca81900b4f70a83b59d2d48b8e9, blob 5fb2189b9aad13b00097581d334a7239df468954). Pinned Rust 1.85.1 hosted run 47408865752 job 145306756766 passed compile and execution, all 512 exhaustive binary 3x3 controls (168 invertible, 344 singular), actual target PLU and CRT identities and matched negative controls. Source/input/stdout SHA256 matched; 399-line exact stdout remote readback, SHA256 c8a9cf17b4c9173ca9fa64f8fd91b1bc8b97ae17c160149f7b13d24f246a637c. Actual determinant-one lift weight 476 vs direct lift 3, theoretical bound 25480. Do not infer smaller principal minors from unimodularity. Next compare both exact integer Hermitian frames by capped fraction-free principal-minor elimination and total diagonal-degree product. Aggregate CI not green; independent geometric review, actual minors, quotient linearization, theta evaluation and general genus-130 Jacobian realization remain open. No standing promotion or target verdict.


### Primitive flag frame and reusable Bareiss extraction (2026-12-04)

[Written proof](session-logs/2026-12-04-jacobian-target-primitive-frame.md) (PR #407, proof commit 6b370efbecbf5d1578f059275910cffafce06e7b, blob adc7fe55346d1e9c6b5511530fbd149f1b34f8a5) proves that on either archived lift, dividing each raw adjugate column by its full R=Z[alpha] content generator g_j preserves odd etale transport and yields the minimum integral orthogonal-frame degree for that fixed coordinate flag: d_j=Delta_(j-1)Delta_j/Norm(g_j). The primitive total degree is the raw product divided by product_j Norm(g_j). The ring is norm-Euclidean by coordinate rounding with tie correction; integer gcd alone misses non-rational content (matched norm-seven control). One Bareiss elimination supplies the bordered-minor rows for triangular exact backsolves of all raw columns, with O(n^3) ring operations excluding bit cost and gcd. Retain raw comparison as originally specified; add primitive comparison before selecting either lift. Written proof and matched hand controls only; no new target minors, Rust execution, aggregate CI, independent review or target verdict. Next reconstruct exact H and qualify capped two-arm Rust elimination, content and degree checks; general genus-130 realization open.


### Exact target Hermitian reconstruction qualification (2026-12-04)

[Run report](session-logs/2026-12-04-jacobian-target-exact-h.md) (PR #409, report commit 655a66f1d5bc6852add5ebaae5650e66b89b81b6, blob 5481e8408ca31533d571a6b48cce151764331692) and [Rust source](session-logs/2026-12-04-jacobian-target-exact-h.rs) cdc2768d5d5277024f633b6c77432963901d6021, blob 0bf0e11af7aec7b736e0e3e8b527edfef31d56c6. Source-bound reconstruction computes H=G L(u*mnum)/131, dividing only after Cartan application. For H=A+B alpha, the original alternating form is Omega=[[B,A-B],[-A,2B]]. Replacing the pivot column and row by the exact cyclic-overlattice mixed pairing reproduces the archived principal-matrix decimal-row SHA256 criterion (4ab7dd31504657e5ad4f180a96dbd9e5838d4cfaeb9c7fe7fccde26b988b94a4), a stronger whole-integer regression than CRT parity. Dependency-free 18-limb signed bounded reconstruction; exact divisions, both CRT reductions, conjugate symmetry, alternating pairing, matched off-kernel generator and residue determinant controls at 3,5,13 specified. The inherited norm/index proof, not these residues, supplies exact determinant; positive diagonal does not certify positive definiteness. Append-only hosted gate 96b8e69332e61af2d847dd3e477f92ce9524c395, 120s and 512 MiB caps, pinned Rust 1.85.1. **Uncompiled/unexecuted** at publication; no target H values, principal minors, aggregate CI or independent review claimed. Next obtain source-bound receipt, archive H and hashes, then capped two-arm raw/primitive frame comparison. General genus-130 realization open.

### Exact H hosted negative result and pivot-diagonal correction (2026-12-04)

[Failure receipt and proof](session-logs/2026-12-04-jacobian-target-exact-h-diagonal-audit.md) (PR #413, report commit d73e5dbfc1416b277fcbf457cb296622c96040cf, blob fde7a07031bc4be52c6c2774b8dec49484a178c5). Hosted Rust 1.85.1 run 47439669371 job 145415488154 compiled v1 and passed 16,900 integral H entries, 33,800 CRT checks, maximum 119 decimal digits, determinant residues at 3,5,13; then failed the incorrect mixed[0]=0 assertion. This is a verifier defect: with m=Omega*v/a the required invariant is v^t*m=0, while the replaced pivot diagonal is zero independently of m[0]. The 2D matched example Omega=[[0,7],[-7,0]], v=(1,1), a=7 gives m=(1,-1) and principal [[0,1],[-1,0]]. The archived constructor explicitly zeros the diagonal. [v2 source](session-logs/2026-12-04-jacobian-target-exact-h-v2.rs) commit 9c2dfdbc0623ee498fb1fed8fd36014fbacd285d, blob e7333c0a18fe38f1cd424ba74988ba7bf5dd6e3b; gate f31a3179fb2ac4b06526f18a8a184c090f69523c retains v1 as specific negative replay and unchanged prior controls; v2 requires original principal digest and same caps. v2 uncompiled/unexecuted at checkpoint. No complete target H archive, aggregate CI, independent review or verdict. Next obtain v2 qualification and digest, archive H before raw/primitive minor comparison. General genus-130 realization open; standing unchanged.

### Exact H v2 qualified and downloaded matrix receipt (2026-12-04)

[Receipt and custody manifest](session-logs/2026-12-04-jacobian-target-exact-h-v2-receipt.md) (PR #414, receipt commit f99db6b2b0216de51f9415d9e058b0fa2c4c21eb) confirms frozen Rust 1.85.1 run 47448133305 job 145442759620 passed v2 and original principal digest. Actual ZIP artifact 15900367453 downloaded and independently SHA256 checked abbad4d96e3d0b97a66dd6ddff325cb0a996019ab89a11e9c02f0f0076a62fb9; unzip -t passed. H output 4052012 bytes/130 lines SHA256 e01ecb571710b79dff8ee11033ad5c3218b5aaebe0b24c3131ed4b3655f6a452; principal output 8106130 bytes/260 lines SHA256 4ab7dd31504657e5ad4f180a96dbd9e5838d4cfaeb9c7fe7fccde26b988b94a4 matches archived original. Both status files 0; v1 negative exit 101 retained. 16900 integral entries, 33800 CRT comparisons, maximum 119 digits, residues 3/5/13, nonzero mixed pivot and zero self-pair. Full matrix downloaded and verified, not permanently committed as raw bytes; artifact expires 2027-03-04, immutable replay inputs and hashes preserved. No new Rust computation, aggregate CI, independent geometric review or target verdict. Next pinned capped raw/primitive degree comparison of direct and unimodular lifts using this H hash; permanent Git archive open. General realization open; standing unchanged.


### Original-lattice saturation of primitive flag frames (2026-12-04)

[Written proof and matched direct-lift control](session-logs/2026-12-04-jacobian-original-lattice-content.md) (PR #415, proof commit b8aacb5d4bd6764c51ff48dd6a84b1b3ca7ba077, blob 233356a1c47fa5e241d32826a1b3aef7fc7c0b50). The #407 primitive theorem optimizes within B R^n, which equals the original lattice only for unimodular B. For primitive coordinate column w_j, divide B w_j by its full original-lattice content h_j: the resulting frame is primitive and minimizes each degree for the original transported flag. All corrections are odd; h_j divides det B by adjugate and Bezout, hence PLU has unit corrections while the direct lift may not. D_orig=D_coord/product N(h_j)=det(H) N(det Z). Matched n=2 actual direct-lift form with H=[[2,1],[1,2]], C=swap gives K=[[5,-2],[-2,5]], D_coord=525 versus D_orig=75; this is a hand-checked synthetic control, not target data. Preserve frozen raw and coordinate-primitive products; add original-lattice primitive as third output before selecting a flag. Actual H artifact ZIP and both matrix hashes rechecked. No new Rust execution, aggregate CI, independent review or target verdict. Next capped Rust comparison of all three outcomes with exact content and determinant certificates. General genus-130 realization open; standing unchanged.


### Bounded exact frame arithmetic and streaming verification (2026-12-04)

[Written preflight](session-logs/2026-12-04-jacobian-frame-arithmetic-preflight.md) (PR #420, proof commit c3d6eb1381f7d22cdf322284817a207eeef93e74, blob 61a9ad1319a669fd61615f29823d1bcbf3d0393e) uses the archived 119-digit H and lift weight <=476 to bound complex entries of K by 2^432. Positive Gram exterior products bound every order-k mixed minor by 2^(432k), not only principal minors. The 131072-bit core cap covers fraction-free numerators/backsolve and independent per-column norm checks; the raw degree accumulator requires a distinct 8388608-bit cap (log2 D <7300800). These are proposed preflight caps, not execution results or changed 120s/512 MiB limits; extended gcd and allocator overhead remain monitored. Independent original-K multiplication verifies zero prefix and pivot Delta_j for each reconstructed v_j, implying mutual orthogonality without retaining prior columns; a corrupted-row hand control passes division but fails this check. Original-lattice norms and triangular determinant certificate preserve all three outcomes. ZIP, H, principal and PLU SHA256 rechecked. Written proof only, no new Rust/CI, target minors, independent review or target verdict. Next pinned multiprecision backend and matched control qualification, then sequential capped two-arm three-outcome comparison. General realization open; standing unchanged.


### Locked multiprecision ring and three-outcome small-frame qualification (2026-12-05)

[Execution receipt](session-logs/2026-12-05-jacobian-frame-ring-controls.md) (PR #422, report commit fea980736f5873ddb19fec298a40a8c457cd5bb9, blob 948a6730b05e576152b6ea3723fb435846e46965). [Rust library](session-logs/2026-12-05-jacobian-frame-ring/src/lib.rs) at source-bound head 0e7f6276069adf7f23929182d2f1bcf876531a24, blob e021b5b0a0560bfe4c15afb2a447c35f95810e1e, exact registry lock accepted by cargo 1.85.1. Norm-Euclidean quotient contraction <=11/16, certified ring gcd/Bezout, capped Bareiss and independent column checks, three products and original-H norm/determinant consistency. Hosted push 47479803392 job 145547795365 and PR 47479807430 job 145547808309 each passed 5/5 deterministic control tests including 2352 quotient/gcd pairs and matched synthetic degree triples (1,1,1), (135,15,15), (525,525,75). Corrupt row, wrong determinant, even pivot, inexact division and forced cap negatives. Push artifact 15915741013 downloaded, SHA256 876dbf4fa63cd5af4f7724ce79ebf29810e9ae100c9720a361eb64f38d03ead1 and 8/8 CRC checked; build/test statuses 0. Original H/principal/PLU archive hashes also rechecked. Tiny controls only, no target minors or independent review, no aggregate CI pass. Next exact target input/determinant driver, per-column evidence and typed prefix censor, full earlier nonrational frame fixture, sequential 120s/512 MiB two-arm execution. General realization open; standing unchanged.


### Independent exact archived-lift determinants (2026-12-05)

[Run receipt and complete residues](session-logs/2026-12-05-jacobian-lift-determinants.md) (PR #422, receipt commit 6bf97d10742482b8b6f7ed2675927e1fb12b0886, blob 00b4c3fd2dca69ac720c0a84e19124e675e4f663). Independent inert-prime Gaussian determinant and signed CRT reconstruction is exact once M^2>16 product of row squared norms. Pinned Rust 1.85.1 hosted run 47484153617/job 145561799114: all three invocations passed (six matched determinant fixtures, actual direct lift with 15 primes, actual PLU with 34 primes); archived input hashes and downloaded artifact 15916609922 SHA256/13 CRC verified. Direct det norm is odd and has 205 digits (~2.920245e204); PLU det independently equals one. Conditional on inherited det H=a, terminal minor is a times the respective norm; not a total primitive-frame comparison. Isolated determinant times 0.21/0.34s, RSS 4080/4132 kB, not frame performance. Next hash-bound H driver, exact det H or explicit lattice-index premise, per-column/censor certificates and full nonrational frame fixture, then capped sequential three-outcome comparison. No target principal minors, aggregate CI, independent review, theta verdict or standing promotion. General realization open.


### Independent exact target Hermitian determinant qualification (2026-12-05)

[Full execution and CRT receipt](session-logs/2026-12-05-jacobian-hermitian-determinant-receipt.md) (PR #427, receipt commit 609f506aee7b4fb8b01e03f451190d745e44e655) confirms #423/#425 frozen source and replay at cf6fb4d8d034f6a27a4ecaca9c8f1cf7f6fb1691: hosted Rust 1.85.1 run 47489722797/job 145579441525, matched controls and target test both passed; five exit-status files zero. H SHA256 e01ecb571710b79dff8ee11033ad5c3218b5aaebe0b24c3131ed4b3655f6a452 and principal digest reverified in downloaded ZIP 15920480004 (19 CRC checks and SHA256). Exact determinant 38531015900842053623 independently matches the inherited index proof, 1669 inert-prime residues, Hadamard bound 103417 bits, CRT modulus 51739 bits, M^2>4P. Full residue table preserved in Git, receipt consistency checked; no independent rerun of Gaussian elimination in this iteration. Target determinant-only time 22.55s/RSS 11452 kB, not frame runtime. No positivity proof from determinant alone, no new target principal minors or frame products, aggregate CI or independent scientific review. Next pinned Rust target driver with per-column certificates, full earlier nonrational fixture and typed censored-prefix reports, then sequential capped three-outcome comparison. General genus-130 realization open; standing unchanged.


### Exact streamed frame receipt and nonrational fixture qualification (2026-12-05)

[Run report and full scalar receipts](session-logs/2026-12-05-jacobian-frame-column-receipts.md) (PR #429, receipt commit 9440558580506c2e6045b459f1d4b879a874963b) adds an append-only test comparator preserving the qualified library prefix and frozen controls. Hosted Rust 1.85.1 push run 47504744379/job 145626373198 at source 1677d1908fb013613889335ee250553892487bf9, 8/8 tests passed, build and execution statuses zero, downloaded ZIP 15926435785 SHA256/7 CRCs verified. Restored #407 nonrational content fixture: exact raw/coordinate/original degrees 343/49/49, norm-seven gcd; #415 matched direct-lift control 525/525/75. Forced 7-bit accumulator cap commits only first row, typed Cap with no COMPLETE; wrong determinant and broken pipe negatives pass. Exact per-column scalars flushed only after independent original-K and H norms, content and prospective products verify. Full target hash-bound loader, phase meters and torn-line/exit-status parser not implemented; internal cap control does not qualify external timeout recovery. Synthetic only; no target frame products, aggregate CI, independent scientific review or Jacobian verdict. Next bind certified H and lift inputs and qualify recovery, then sequential 120s/512 MiB target arms. General realization open, standing unchanged.


### Independent scalar receipt recovery controls (2026-12-05)

[Run report](session-logs/2026-12-05-jacobian-target-receipt-recovery.md) (PR #432, receipt commit 349e68003cf0bb11e92a9e5c527cbf5d89bd2ed7) adds an independent test-only receipt consumer, preserving the earlier producer. Hosted Rust 1.85.1 run 47509722871/job 145642011899 at source 6ea3c02263e4ff69faef3c265d482c73fbc0ffa7 passed 11/11 including every strict byte-prefix of the archived matched direct-lift fixture, terminal/status checks and deterministic corruption/STOP controls. Downloaded artifact 15928620715 SHA256 and 7 CRCs verified; both statuses zero. Scalar consistency, not independent vector/Bezout proof. Simulated torn suffix only, not actual external kill/durability qualification. Full target source binding, producer-to-consumer integration, phase meters and actual capped arms remain open. No target minors or frame products, independent review, aggregate CI or general Jacobian verdict. Standing unchanged.


### Actual target input binding receipt recovery (2026-12-05)

[Durable execution receipt](session-logs/2026-12-05-jacobian-target-binding-receipt.md) (PR #438, receipt commit d162b5285f12792b478a6273e8ccd431b80fc895, blob 7644015eca9b25e189255ad0f4af4fb699515c59). Hosted binding run 47520757636/job 145676365385 succeeded at #434 head 9164640220c856594c8f03cb6dc192b386e448fc; both actual inputs accepted, matched one-byte corruption rejected with exit 101. Recovered ZIP 15933660140 SHA256 matched remote digest and 23 CRCs passed; all three matrix digests and exact one-byte mutation verified locally. Binding only, not target frame computation. Next actual external termination qualification and phase meters, then sequential 120s/512 MiB target arms. No independent scientific review, aggregate CI or general Jacobian verdict; standing unchanged.


### Matched external process termination qualification (2026-12-05)

[Executed receipt](session-logs/2026-12-05-jacobian-external-termination-receipt.md) (PR #438, report commit 6c3c0d51b1606814ed989b72e900a0e6201129e0) records hosted Rust 1.85.1 run 47530959170/job 145707800752: 12/12 regression and 1/1 parent test passed, four actual matched child controls. Normal completion 525/525/75; actual SIGKILL after first synced column preserves one column, injected torn suffix preserves one plus eight torn bytes, SIGKILL after full terminal preserves two but remains unqualified. Downloaded artifact 15937650086 SHA256 and 33 ZIP entries verified, exact prefix and full terminal equality checked. Separate monotonic phase boundary logs on matched fixture only; no power-loss durability or target performance claim. Actual target writer/harness integration and sequential direct/PLU execution under frozen 120s/512 MiB caps next. No target minors, frame products, independent scientific review, aggregate CI or general Jacobian verdict. Standing unchanged.


### Metered target harness qualification (2026-12-05)

[Run report](session-logs/2026-12-05-jacobian-metered-target-harness.md) (PR #438, report commit f1cea790f09dfd48251f3802a53b0da5065a7a34, blob 7d24232126cf349e3cfd9d9a10a8cc3e2edfeb8a). Separate bounded 80-byte-prefix meter syncs original scalar receipt then monotonic event, without changing producer arithmetic, consumer or frozen caps. Pinned Rust 1.85.1 workflow 5050b14a858a75ca987b412409f891dcbdcecfd5, hosted run 47536710469/job 145725657775 passed 12 regression and one matched meter test, actual H binding both arms and exact one-byte negative (exit 101). Downloaded artifact 15940055568 SHA256/31 ZIP CRCs checked; 350-byte receipt identical to prior external-kill baseline, all eight record counts and monotone timestamps verified, H/principal digests matched. No target producer/consumer execution: push qualification_only; reviewed dispatch path implemented but unexecuted. Next review exact harness and enable authorized sequential direct/PLU with unchanged per-invocation 120s/512 MiB limits; preserve complete or censored prefixes and statuses. Independent vector/Bezout review, aggregate CI, target frame products, quotient theta geometry and general realization remain open. No standing promotion.


### Source-bound target harness review (2026-12-05)

[Review and local wrapper control](session-logs/2026-12-05-jacobian-target-harness-review.md) (PR #438, report commit ad89fd97b80ab6e1d0f1bd80f3115b5949448784, blob 8fc9f94cbeca07527907e24fa96a1d5c521ae3e0). Coordinator review of pinned lib/workflow finds that ten 120s invocations allow 1200s before overhead, exceeding the 900s outer job limit; hence both actual attempts and artifact custody are not guaranteed. Local GNU coreutils 9.7 TERM-resistant shell fixture: bare timeout 0.1s returned 124 after 355ms; KILL variant returned 137 after 102ms. Not target timing or pinned hosted qualification. Require remaining-budget admission, hard-deadline wrapper controls, exact selected test counts and full-frame receipt summaries; keep all caps unchanged pending independent review. Existing artifact 15940055568 SHA256/31 CRCs and qualification_only confirmed; no target run, no independent review, no dispatch tool, no aggregate CI or realization verdict. Next correct/review deadline and completion gates under existing budget, then admitted sequential actual arms; standing unchanged.


### Deadline and full-frame acceptance gate qualification (2026-12-05)

[Execution receipt](session-logs/2026-12-05-jacobian-deadline-acceptance-receipt.md) (PR #438, receipt commit adc2829ccb82556e96235bb3c2306176171eaaa2, blob 6fbbba204ad4a614962d338325fe264a327640c8). Frozen 120s/512 MiB invocation and 900s job caps preserved; admit paired target only at <=239s monotonic elapsed from first step (480s paired invocations, proposed 180s startup/custody reserve, 1s rounding). Not a formal upload/platform latency bound. Hard KILL timeout and exact selected-test, input digest and consumer receipt acceptance gates. Two earlier qualification failures preserved (47548644085, 47548687101: malformed synthetic libtest summary; also corrected errexit-negation weakness). Hosted final push 47548766397/job 145763347999 at 756d1c4585c0c18c081480d1ee9eb55e5be62f9d, 12 regression + one meter test, both input bindings, corrupted input exit 101, deterministic deadline/acceptance controls passed. GNU 9.4 TERM-resistant 1s timeout returned 137 in 1010ms with missing time telemetry; 44 CRCs and SHA256 of artifact 15944068949 verified, H/principal digests match. Qualification only; no target arithmetic. Next independent review of corrected workflow then authorized sequential target dispatch; dispatch tool not exposed. No aggregate CI, independent vector/Bezout proof or general realization verdict; standing unchanged.


### Arbitrary odd-frame canonical deck multipliers (2026-12-05)

[Written construction](session-logs/2026-12-05-jacobian-arbitrary-odd-deck-lifts.md) (PR #438, proof commit 3df655b32cf5bdd2e97036e9ca41516e766f8cd1, blob 17f86a787d02e8f0692058ff22a020b2947a8caf) generalizes the recovered order-three control to every odd diagonal degree d and R in E[d]. On O(d[P]), use a Miller function with divisor d[-R]-d[O] translated by P, normalized at b=[(d-1)/2]R, the regular midpoint of z -> -z-R. Divisor and inversion checks give the unique inversion-compatible lift without extra scalar roots; product lifts agree with actual deck action on the isotropic composite kernel of a certified frame. Averaging gives a rank-one projector by descent/RR; conjugacy to the old d=3/15 model, d=1 and nonisotropic negative checked in writing. This is conditional on the frame and fixed-form bundle; no actual d_i, kernel coordinates, nonzero projected seed, efficient evaluation or F2 twist descent supplied. Prior qualification ZIP SHA256 and unzip integrity rechecked; no new Rust, target run, independent review or aggregate CI. Next independent corrected-harness review and authorized sequential target dispatch under unchanged caps; then qualify arbitrary-order lifts on matched controls. General realization open, standing unchanged.

### Explicit nonzero product-Lagrangian theta seed (2026-12-05)

[Written proof](session-logs/2026-12-05-jacobian-lagrangian-seed.md) (PR #438, proof commit f2a8b79d54e734984005fd528c38ed3a2653c668, blob 00920288d6649426009875fff2abbf3045706207) proves conditional on the odd frame and principal quotient: choose a product maximal isotropic C of cyclic groups C_i of order d_i. The section q_i=product over nonzero pairs {T,-T} in C_i of (x(z-P)-x(T)) has zero divisor P+C_i and is inversion-invariant, hence fixed by the canonical lifts of C_i in characteristic two. For B=K intersect C, the projected q=product q_i is the sum over K/B of nonzero vectors with distinct C-characters, hence nonzero. This deterministically supplies a generator of the pulled-back principal theta line and reduces formal summands to |K/B| without trial of arbitrary seeds. The archived d=3/15 graph gives a written three-term versus nine-term control, with rank five unchanged; transverse and wrong-character negatives delimit the result. No efficient actual C selection, torsion computation, compact evaluation, twist descent, new Rust execution, target frame products, aggregate CI or independent scientific review. Next independent corrected-harness review and authorized sequential target execution under unchanged caps; then qualify multiplier and seed/coset identities on frozen controls. General realization open; standing unchanged.


### Certified product-Lagrangian intersection selection (2026-12-05)

[Written proof](session-logs/2026-12-05-jacobian-lagrangian-selection.md) (PR #438, proof commit cea935b4417a2fdcebca40bc3cd8c588bb880c3a, blob 2cbbeefd04411036a52ea09a5a2f28d99f0302c6) shows that any element of the odd composite kernel K extends coordinatewise to a product Lagrangian C, hence one can choose C with |K intersect C| >= exp(K) and the prior nonzero seed projector needs at most |K|/exp(K) formal terms. Exact optimum splits into primary subgroup problems: maximize a subgroup of K_p whose coordinate projections are cyclic; for elementary p-parts this is equivalent to minimizing the rank of stacked projective coordinate functionals. Uniform cyclic choices yield an exact reference containment probability 1/[p^(b-1)(p+1)] for a nonzero coordinate of order p^b, including mixed exponents. Frozen d=3/15 graph optimum three terms, expected intersection size 3/2 under uniform lines, mixed Z/9 and transverse controls checked in writing. No actual K presentation/exponent, target reduction, new Rust, randomized sampling, aggregate CI or independent review. Next independent harness review and authorized sequential target arms under unchanged caps, then matched seed/multiplier controls and actual primary presentation/exponent and intersection certificate. General realization open; standing unchanged.


### Exact theta tensor cut rank and lattice certificate (2026-12-05)

[Written proof](session-logs/2026-12-05-jacobian-tensor-cut-rank.md) (PR #438, proof commit d5cb802825a0a96cc4fc7e929297fdfcac9c6ea8, blob 46285e295af0f5e9419864b3bd1ee3a21af807a3) establishes for a principal odd-frame quotient that the theta line generator has exact cut rank r=D_S/|K_S|=D_T/|K_T|. Character-space dimensions and algebraic partial trace work in characteristic two without positivity. Rank one certifies polarized product splitting for that cut and excludes that ppav as a smooth Jacobian; nontrivial rank does not prove general indecomposability. For a block of frame columns M, |K_S|=Norm(c_S)*|im M intersect ker phi|, with c_S the full-minors ideal generator over R. Original-lattice primitive singleton gives r_i>=d_i/gcd(d_i,a), a=38531015900842053623. Matched principal graph/product, four-factor cuts, nonprincipal frozen d=3/15 scope negative and joint-saturation negative checked in writing. No actual target degree, cut rank, Rust execution, independent review or aggregate CI. Next independent harness review and authorized paired target execution under unchanged caps, then certify singleton bounds and selected cut saturation/intersection; matched multiplier/seed controls remain pending. General realization open, standing unchanged.


### Prefix-cut discriminant and fixed-form local line counts (2026-12-05)

[Written certificate](session-logs/2026-12-05-jacobian-prefix-cut-discriminant.md) (PR #438, proof commit 41df116451c55ce6a2137c28f2d4b2a683568b35, blob 39778aa9cb70616998a00ce1c9edfab334049150) cancels the frame determinant in the exact theta cut rank: for the saturated PLU prefix U_j, r_j=Delta_j/t_j, Delta_j=det(U_j^* H U_j), t_j=gcd(a, integer tail coordinates of U^-1 v), with archived cyclic numerator v and a=38531015900842053623. No need to finish primitive frame degrees or enumerate torsion. For the fixed-form squarefree local plane family, each prime p contributes c=(p^e-1)/(p-1) lines meeting the prefix, e the dimension of radical intersect prefix mod p; rank-one counts follow by multiplying local choices, and the inert prime has e=0 or 2 only. If Delta_j does not divide a, no fixed-form line choice splits at that cut. Matched inert/split and nonsaturation hand controls; no actual target minor, rank, new Rust, independent review or aggregate CI. Next reviewed paired target execution under unchanged caps, then qualify modular tail/radical certificates for a certified prefix, including censored outcomes. General realization open; standing unchanged.


### Class-wide geometric indecomposability: prefix rank-one scope correction (2026-12-05)

[Written re-derivation](session-logs/2026-12-05-jacobian-cut-scope-reconciliation.md) (PR #438, proof commit e57a5da4fe78584963a202f4d0e8738eb807a4d1, blob 180205229e97d0bbd9d72e66661ccaaa2ab36709) reconciles the earlier Round 2 N2 report (blob 34315f553356a9ea3586488a7e1404bf031fe30b) with recent prefix/tensor ranks. Integral symmetric idempotents commute: efe is a positive self-adjoint contraction with integral characteristic polynomial, hence its eigenvalues are 0 or 1, and ((1-e)fe)^*((1-e)fe)=0. This proves uniqueness of the embedded indecomposable polarized factors. Irreducible Frobenius polynomial and trace 1 force a single orbit and rule out a nontrivial orbit (trace zero). Thus every F2-ppav in this class is geometrically indecomposable, as already asserted in Round 2. For actual descended odd frame quotients every proper nonempty cut has odd rank >=3, so all rank-one prefix family counts must be zero for valid F2-descended members; nonzero is a certificate inconsistency, not a new obstruction. Exact cut ranks remain useful for compression/consistency only. Hand controls separate the simplicity and trace hypotheses; no target minor, Rust, aggregate CI or independent external review. Abandon rank-one modular sieve as a Jacobian-discriminating test; next reviewed paired execution under unchanged caps, then frozen multiplier/seed and componentwise theta-dual geometry, not redundant whole-intersection tests. General realization open; standing unchanged.


### Rational component-curve theta-degree gap (2026-12-05)

[Written degree criterion](session-logs/2026-12-05-jacobian-component-degree-gap.md) (PR #438, proof commit f537b91bb11f3d8bbfa0a1a58f494cc94f9498a8, blob de53023dbb63d081478d85d580127f54b8c4e113) uses F2-simplicity and the classical Abel trace-degree identity. For any nonconstant F2-map from a smooth geometrically connected curve with rational basepoint, let alpha=phi phi^dagger on A, d=deg f^*Theta. Tr(alpha)=2d. If alpha=1, the integral adjoint idempotent splits the source Jacobian as a polarized product, hence indecomposability forces an F2-polarized isomorphism and d=130. Otherwise alpha and alpha-1 are isogenies; summing x-log(x)-(1/2)log|x-1| >= 2-log 2 over positive Tate eigenvalues gives d>=170 (exact rational log bound). Thus d=130 is sufficient for realization, degrees 131..169 and <130 impossible, d>=170 excludes only the canonical Abel-map role, not arbitrary Jacobian realization. A rational component dual with globally certified curve and normalization basepoint can be tested by its exact numerical theta-degree; finite normal ranks alone do not suffice. Hand controls on Abel, [3] map, scalar 2 and nonsimple diagonal; no target degree, Rust, aggregate CI or independent review. Next reviewed paired target execution under unchanged caps and complete cycle/intersection degree certificate on any actual rational component dual. General realization open; standing unchanged.


### Rational effective 1-cycle theta-degree certificate (2026-12-05)

[Written proof](session-logs/2026-12-05-jacobian-rational-cycle-degree.md) (PR #442, commit 244ac4ff7ecbbf7d8d5c72682a03cf1c8836e4c4, blob ec29866f49661e05d63f219d079a6b4741454f54) extends the preceding map-degree result to any nonzero F2-defined effective 1-cycle, including Frobenius-conjugate geometric curves and multiplicities. Normalize geometrically and sum the integral positive adjoint products with cycle coefficients; basepoint independence makes the total F2-defined. Its Tate trace is twice the complete numerical theta-degree. F2-simplicity and the prior determinant inequality give d>=170 unless the sum is identity. Then each positive summand is an integral contraction, hence an idempotent, and geometric polarized indecomposability forces one component with multiplicity one; its normalization Jacobian is F2-polarized isomorphic to A when d=130. No rational basepoint or preliminary geometric component splitting required. A degree>=170 on a union does not exclude an Abel subcycle. Written controls include doubled cycle and split product; no new Rust, actual target cycle, aggregate CI or independent review. Next reviewed authorized paired target run under unchanged caps, then full numerical cycle-degree certificate including multiplicities and boundary. General realization open; standing unchanged.


### Complete cycle degree via finite odd-frame pullback (2026-12-05)

[Written certificate](session-logs/2026-12-05-jacobian-cycle-degree-pullback.md) (PR #445, proof commit 3518a387dd2951f60808e232fe7f82fded338ec3, blob 7edcf1bede7dbadee804de620b07f84e0e27bee4) shows for a component W of the preimage of a geometric integral V under the certified odd étale quotient q:E^g->A, with N=deg q=product d_i and h=|Stab_K(W)|, that h*(Theta.V)=sum_i d_i e_i, where e_i are total coordinate-map degrees on the proper normalization (zero for constants, including inseparable degree otherwise). The full inverse image has N/h translated components; summing m_j/h_j times the weighted degrees accounts for every geometric component and cycle multiplicity. No affine chart count is accepted without boundary completeness. For an Abel curve its pullback is geometrically connected by character bundles and Abel Pic^0 autoduality; h=N, normalization genus 1+129N on target, and the coordinate norm matrix is exactly N*diag(d_i)^(-1), hence d_i e_i=N and off-diagonal correspondences zero. The degree-130 rational-cycle criterion applies to the full global degree; a disconnected pullback excludes only that candidate's Abel role. Matched genus-one and product/diagonal, inseparability and constant-projection hand controls; no new Rust, actual frame/cycle evaluation, independent review or aggregate CI. Next independent corrected-harness review and authorized paired target arms under unchanged caps, then qualify proper normalization/coordinate degree and stabilizer certificate on frozen controls. General realization open; standing unchanged.


### Proper pullback degree and connectedness on the frozen surface (2026-12-05)

[Written control certificate](session-logs/2026-12-05-jacobian-proper-pullback-control.md) (PR #446, commit 3fb3cfe2c815c888595693aeae4b9ad50381f612, blob 3f3ac867eb9af150f19881798fbb761096466bde) applies #445 to the nonprincipal archived #337 surface: the degree-nine etale graph pullback of each geometrically integral preferred divisor has numerical bidegree (3,15). The component count divides 9, 3 and 15; the three-component alternative would force each prime component to have exterior-product class (1,5), whose sections all factor by elliptic RR and Pic^0 product decomposition, contradicting integrality. Thus one component, stabilizer 9, proper separable projection degrees (15,3), weighted N-degree 10, arithmetic genus 46, normalization genus 19, total delta 27 (nine cusps and eighteen nodes). Nonprincipal quotient degree is 9, not product 45; the latter gives incorrect degree/genus. Hand-derived expectations only from archived certificates, not fresh Rust, explicit normalization maps, target evaluation, independent review or aggregate CI. Next independent corrected-harness review and authorized paired target execution under unchanged caps, then scheme-level or explicit normalization-map degree certificate against these frozen expectations. General realization open; standing unchanged.


### Saturated Gauss map and wild different control (2026-12-05)

[Written certificate](session-logs/2026-12-05-jacobian-normalized-gauss-control.md) (PR #448, proof commit 15357b1bb207282d9b6d290b6fea21fc8a850540, blob 40db4110e697a1453d685383e52a2f43b89749a6) reconciles #446 with the older explicit-map arithmetic and membership certificates. Common differential zero divisor at an ordinary cusp has order 2 in characteristic two, nodes order 0; the archived genus-three normalization has separable degree-two Gauss map by saturation and Cartier. On the explicit connected etale nine-cover, the exact normalized ratio is 1+r*(u-r²)/(u-r), degree 18 separable, common divisor degree 18, both coordinate different degrees 36 with disjoint residual degree-18 divisors, four branch values infinity,1,0,1+r, total different 72. At the cusp the differential ratio 1+r differs from the quadratic tangent-cone slope 1/r; a necessary matched negative. Nonconstant ratio also independently proves birationality of the explicit map onto its image, without archive label matching. For a genuine nonhyperelliptic genus-130 Abel curve the Gauss map is the canonical embedding of degree 258; on its connected etale N-cover the Gauss image has degree 258 and map degree N, common divisor zero. Necessary only, not a realization or exclusion of the isogeny class. Hand derivations, no fresh Rust, target evaluation, independent review or aggregate CI. Next independent corrected-harness review and authorized paired target execution under unchanged limits; retain explicit noncircular archive membership gate and qualify saturated differential and branch certificates on frozen controls. General realization open; standing unchanged.


### Exact noncircular control norm and pole degree (2026-12-05)

[Written certificate](session-logs/2026-12-05-jacobian-noncircular-norm-degree.md) (PR #453, proof commit 660b85a7b9b84bbf494c71d252895252e270fece, blob 00d9bbb167b0f4c4232aec9478989d25a218ee58) recovers the earlier executed 271-per-conjugate regular-lift receipt and archive fidelity audit; these already give a conditional global label bridge and should not be repeated. New proof from explicit map identities, not archive matching: cross norm B=x y^dagger has trace 3 and norm <=9 in Z[alpha], leaving 1-alpha and 2+alpha. The degree-three function-field trace of omega_y/omega_x vanishes, selecting B=1-alpha=-eta by the zero differential of its adjoint. Thus exact proper pullback degrees (15,3) and pole divisor degree 90; 91 distinct regular zeros suffice mathematically without unordered archive matching, but the frozen 271 gate remains unchanged and already passed in older CI. Wrong cross orientation gives degree 36 and pole degree 153; missing correction gives 27. Written derivation and matched negatives only, no fresh Rust/target execution or independent reviewer. Next independent corrected-harness review and authorized paired target execution under unchanged limits; retain independent review of assembled geometry. General realization open; standing unchanged.

### Exact prefix frame witness and scalar-recovery scope audit (2026-12-06 UTC)

[Written proof and matched controls](session-logs/2026-12-06-jacobian-frame-witness-audit.md) (PR #455, proof commit 5ba791955485e2dda3c3d944902a278b8ddfa300, blob 7ce5dade3d33219f408edff2e088d07994d10cce) reviews the pinned producer, scalar consumer and corrected metered workflow. A prefix vector with last coordinate Delta_(j-1) and K_j v_j=Delta_j e_j certifies the exact leading minor by Schur induction; two integral Bezout rows certify primitive coordinate and original-lattice vectors after exact content divisions (second row redundant for certified unimodular B). Two explicit hand counterexamples pass the scalar predicates while claiming respectively a wrong leading minor or a nonprimitive vector, even with correct final determinant and complete status. Frozen nonrational positive has Bezout row (alpha,-1). These are scope controls, not failures of the honest producer or executed tests. No target run, independent reviewer, Rust execution, aggregate CI, witness size/runtime bound or standing promotion. Next separate candidate witness checker and output/resource qualification under unchanged caps, independent review and authorized paired target dispatch; no repeat of executed global membership controls. General realization open.


### Separate candidate frame witness replay (2026-12-06 UTC)

[Implementation and run report](session-logs/2026-12-06-jacobian-frame-witness-checker.md) (PR #457, report commit 8db97846eae2374ae7206a305ef238a2d1fb66ce, blob 0d0e56d76981ab69b9487fb9ff5a27c775b3242e; Rust source commit be127658f888599b437110d48c379cf95ff9a149, blob cb8950aa23c695e75da91802ad1bed3a9847e553). Separate integration test with independently implemented bounded ring operations, exact prefix equations computed from H/B, two ordinary Bezout rows and direct original norm. Four deterministic controls prepared, uncompiled/unexecuted: wrong scalar minor and content, nonrational sign, direct nonunimodular content, degree/shape/cap. Prefix only, not target acceptance; no parser, input binding, determinant or aggregate product gate, resource qualification or independent review yet. Frozen --lib producer, lock and limits unchanged. Local Rust absent and Git DNS failed; connector publication used. Next qualify separately on Rust 1.85.1, bound receipt serialization and generation, independent review and admitted paired target execution. No target arithmetic or general realization verdict; standing unchanged.


### Pinned separate witness replay qualification (2026-12-06 UTC)

[Execution receipt](session-logs/2026-12-06-jacobian-frame-witness-execution.md) (PR #457, receipt commit b8fee25bd40092625097975028b817f7f11412c4) qualifies the four unchanged candidate Rust tests at workflow source df24890560dc4d0e7abf052acc281973c9f37f61. Hosted run 47639118355/job 146049167778 passed 4/4, build/test exit zero, downloaded artifact 15983087249 verified SHA256 57edcac48c7afcdca7358bb10856939623aa9c6af500af0da532e0ddb8f12cf5 and eight CRCs. Both scalar false positives rejected; nonrational and nonunimodular positives, malformed degree/shape/cap and valid prefix controls pass. Frozen producer and admission unchanged. Tiny test RSS 3216 kB, sub-resolution time, no target performance claim. No independent scientific review, aggregate CI, wire/resource qualification, target dispatch or Jacobian verdict. Next bounded column serialization/generation and binding, independent review and authorized paired target execution under unchanged limits. General realization open; standing unchanged.

### Bounded witness wire controls (2026-12-06 UTC)

[Executed report](session-logs/2026-12-06-jacobian-frame-wire-controls.md) (PR #457, receipt 1efd76b5bbd9139b8c1639fee5d883f3b0f34b94, source f3ffcc292ffa1e8ee4f9eac8e2262ab24964660b blob ae3b0f0344ee13fce3c88b27a03cf900e0af153f). Separate JFWIRE01 per-column encoder/decoder preflights canonical signed integer lengths and fixed vector shapes, compares four expected digest fields, has typed censor/Interrupted and syntax-only complete, rejects malformed ordinal/length/trailing bytes. Exact row payload upper bound 21404036 bytes at n=130, below proposed 24 MiB row cap; worst full stream 1957994879 bytes exceeds proposed 128 MiB stream cap, so full fit is not established. Hosted Rust 1.85.1 run 47644835190/job 146067257227 passed 4/4 small controls, all proper truncations and four censor tags, four binding mutations, signed bit-boundary and malformed negatives; build/test statuses zero, RSS 3200 kB; ZIP 15985463271 SHA256 4d8504ba5848fa715a0cb9c82af1ab7755261e6130ab38c603877724eb078e8e and eight CRCs checked. Frozen checker/producer unchanged. Codec is not witness generation, actual digest recomputation/authentication, incremental arithmetic replay or target acceptance. No new target, independent review or aggregate CI. Next incremental replay, bounded generation, external-kill and actual input binding controls, then independently reviewed admitted target execution under unchanged limits. General realization open; standing unchanged.

### Incremental arithmetic replay controls (2026-12-06 UTC)

[Executed report](session-logs/2026-12-06-jacobian-frame-incremental-controls.md) (PR #457, receipt 342baa1f4299f096ba07717eaf2446e73b8b2c7e, blob b41d1a33b30c3784c55d9a663938a8a0f7359dc3; source 1ece4dc834c1a0141c3870ada9f9a83ba49afb7b blob 52e57bc09a6f93727263e846dcbb653448a989cc). Separate incremental checker validates each wire row against H/B, retains only count and previous certified minor, and drops the row before decoding the next. Syntax-only completion is not enough: invalid arithmetic or trailing input returns an error and verified prefix only. Pinned Rust 1.85.1 hosted run 47649980414/job 146083554249 passed 4/4 deterministic controls (all truncations, both scalar false positives, signed/nonunimodular controls, binding/cap negatives); build/test status zero, 3352 kB small-control RSS, ZIP 15987677036 SHA256 4367033463beaca85d41ab670e568d5a110c2d50e536e18ae0186bf58616adda and eight CRCs verified. Prior run 47649962062 passed tests but missed artifact upload; directory fix retained. Two arbitrary full-cap dense inputs alone could exceed the invocation memory cap; no target memory-fit claim. Frozen producer and admission unchanged. No witness generator, actual digest authentication, aggregate acceptance, independent review, target dispatch or aggregate CI. Next bounded witness generation and input binding, independent review and authorized paired target execution under unchanged limits. General realization open; standing unchanged.


### Bounded candidate witness generation (2026-12-06 UTC)

[Executed report](session-logs/2026-12-06-jacobian-frame-generation-controls.md) (PR #457, receipt commit 27a948b43a554c88eb47a0b2408859f1ae156403 blob f8311efe3b6e982f39126fd41437e08ae2cfd24f; workflow/source c9c4a410f737672df5cc2a8df3c73b62e3ef23b2, generator blob 8f4f7d2b5d8faba224ce6a67c52e4eb91338b73e). Separate generator forms upper Gram triangle, retains Bareiss backsolve data and folds exact gcd/Bezout coefficients twice to certify coordinate and original-lattice primitivity. Emits full row before suffix update; byte cap reserves terminal, candidate matrix coefficient payload cap 24 MiB (not RSS). Pinned Rust 1.85.1 hosted run 47661929648/job 146121182646 passed 6/6 small deterministic tests (two new generator groups, four replay); nonrational/nonunimodular positives, one-row byte censor, zero-row payload/bit censors and even-pivot rejection. Build/test status zero, 3496 kB small-control RSS, downloaded ZIP 15992462819 SHA256 a22c801b4ed39453de226ae443cb9abf188ed7d547beb48c4c3f082474f38aa5 and eight CRCs checked. Intermediate prior pin-gate failure 47661866032 preserved; old replay source restored exactly, rerun 47661893280 succeeded. Frozen target producer and old replay unchanged. No actual target fit, actual input digest authentication, external kill proof, independent review, aggregate CI or target dispatch. Next n>=3 multi-step control and suffix-update censor, actual binding and custody, independently reviewed admitted paired target execution. General realization open; standing unchanged.


### Multi-step witness and trailing-update censor controls (2026-12-06 UTC)

Substantive source [frame_witness_multistep.rs](session-logs/2026-12-05-jacobian-frame-ring/tests/frame_witness_multistep.rs) in externally merged PR #461, commit 5568e6b28696974bf1232c19e0b3b1aa81a80497, blob 2f48367263e46e2d7d4f99362dd15060e18d00. Exact hand controls: real symmetric H=((3,2,0),(2,5,2),(0,2,3)), B=I, minors 3,11,21; primitive supported cofactor vectors (1),(-2,3),(4,-6,11), degrees 3,33,231. Upper-unitriangular nonrational B=((1,alpha,1),(0,1,alpha),(0,0,1)) on H=diag(3,5,7) has minors 3,15,105 and primitive orthogonal axes with degrees 3,5,7. Matched suffix censors: diag(3,5,7) at 3-bit cap, diag(1,3,15) at 4-bit cap, diag(3,87,1) at 3-byte retained Gram payload cap, respectively expected verified prefix counts 1,2,1 and typed reasons 1,1,4. Direct phase checks require constructor/witness success, advance failure, and byte equality with uncensored full stream before terminal. Code 4 denotes payload, not observed OOM. No RNG. Previous #457 froze/merged after claim 04308bc3982c47b08c51ddd921f8059f95bc1b34; #459 merged tracking-only; #461 merged after actual source commit, before report/workflow. Workspace #432 preserves the hand proof and custody, head 261ca85a480a916f5c471f9f9db15cd4d2385cec. Separate qualification workflow in #463 source 3b4ca4d1496d7ea6b34630c63e92dce7f717167c pins Rust 1.85.1, old support and lock, ten deterministic tests, 120s/512 MiB invocation and single thread. At writing no completed execution verified; no target dispatch or independent reviewer, aggregate CI or standing change. Next retrieve actual hosted logs and ZIP, preserve failures, then actual input authentication and independent review before admitted target arms. General realization open.


### Multi-step qualification pin diagnosis (2026-12-06 UTC)

PR #464, successor to merged #463. Run [47668025794](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47668025794), job 146140387486 checked out 3b4ca4d1496d7ea6b34630c63e92dce7f717167c, installed Rust 1.85.1, exited 1 before compilation; uploaded two-file artifact 15995318451, reported SHA256 ad9e2d20403415497f5f2bd2e16ece892fe1e42aa401a2f91e5a3c113191bab9 (not independently downloaded this run). The second comparison used a **38-character** literal `2f48367263e46e2d7d4f99362dd15060e18d00` (missing d4), not the 40-character Git SHA-1 blob ID `2f48367263e46e2d7d4d4f99362dd15060e18d00`. Connector reads at original #461 source commit 5568e6b28696974bf1232c19e0b3b1aa81a80497, failed workflow commit and successor branch all report the latter; original and successor source text identical. Other two expected IDs match failed commit connector metadata. Workflow commit 4e2066e821f3d1ae14cb947922d74bd7e8d07820 corrects only this malformed transcription and branch trigger; records each expected, tree and worktree ID and demands all match, including length 40. No Rust source, lock, test acceptance or target contract changes. Ten deterministic small tests remain unqualified until actual hosted receipt; same Rust 1.85.1, 120s/512 MiB, 10-minute job, single test thread. No RNG, target run, independent review, aggregate CI or standing promotion. Next inspect new hosted job and verify artifact; if another mismatch, retain failure and resolve custody before execution. General realization open.


### Executed multi-step witness qualification (2026-12-06 UTC)

Corrected workflow source 4e2066e821f3d1ae14cb947922d74bd7e8d07820 (blob 7ce2c292e8e4ec6f21c58fcaf7916e5a56da4e5c), [run 47673250470](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47673250470), job 146157071821, passed all ten deterministic Rust controls, zero failures/ignored, locked release build 4.07s, test elapsed 0.00s (below resolution), 3504 kB peak RSS, both build and controls statuses 0. Exact replay: cargo +1.85.1 test --release --locked --test frame_witness_multistep --no-run; single executable frame_witness_multistep-* with (ulimit -v 524288; timeout 120s /usr/bin/time -v binary --test-threads=1 --nocapture). All three expected/tree/worktree pins match. New four groups dense_three_step_exact_control, nonrational_three_step_exact_control, suffix_arithmetic_caps_after_one_and_two_rows, suffix_matrix_payload_cap_after_one_row all passed, including prior matched uncensored byte prefixes and typed censors. Six prior controls passed. No random seeds required.

Downloaded success ZIP 15997069072 SHA256 5bc30f53c9e5d72122fb5219c186915face1b64fd0ab90902f11c0a3a657cc07, nine CRCs checked via Python zipfile.testzip(), build/controls.status both 0; downloaded failure ZIP 15995318451 SHA256 ad9e2d20403415497f5f2bd2e16ece892fe1e42aa401a2f91e5a3c113191bab9, two CRCs checked; both match published digests. inputs.sha256 byte-identical across failed and successful invocations (Cargo.toml, Cargo.lock, src/lib.rs, multi-step test, generator), correcting prior claim that all advertised pins matched: second expected string was malformed 38-character transcription; no test or source input changed. Input test SHA256 a52ec024927f8d5950abc6469a68678a4289badbbc312e675a4dbda08c7c5d6a, generator a0907fc08544054cea080fc425179d47e861e95a1c0e57c5cd74af172d611462. Artifact 4056 bytes; failed 569 bytes. These are small controls, not target performance or proof of a Jacobian. No aggregate CI, independent external scientific review, authenticated target witness binding or target dispatch. Next implement actual digest recomputation and custody binding for generated witness stream, then independent review and authorized paired target execution under existing limits. Standing unchanged. GPT-6.2; exact build/effort/session/cap unknown, one coordinator zero delegates; dedicated KB/atlas tools not exposed (workspace search surfaced prior recovery note). Writer release after checkpoint.


### Exact ordered-lift custody gap (2026-12-06 UTC)

[Written proof and matched control](session-logs/2026-12-06-jacobian-witness-input-custody.md) (PR #466, proof commit 539e9e118057863931ea8f41d9e918d7233d3b08, blob 81ee889a14d85caa9f6684efe0bf885f3a431968). For H=diag(3,5), B=I and B'=((1,0),(2,1)), both lifts have identical mod-2 reductions, determinant 1, same H and terminal Gram determinant 15, but exact ordered frame degrees (3,5) versus (23,345), products 15 versus 7935. Both satisfy exact row equations and Bezout certificates for their respective supplied matrices; shared arbitrary caller binding is accepted by the present candidate replay boundary. Therefore header equality, arithmetic, residues and determinant do not authenticate the selected ordered lift. This is a hand-proven scope gap, not an executed failure of the existing hash-bound target driver. Reuse #438 binding semantics (same bounded H bytes parsed and hashed; archived CRT/PLU reconstruction), add canonical actual ordered B digest, trusted determinant receipt and treatment manifest pins, immutable parse-to-replay custody, and separately owned stream digest/process status. Next separate Rust adapter and same-header actual-B substitution control (reject before first row), then binding-only reconstruction of both actual B digests and independent review. No RNG, compilation, target frame execution, aggregate CI or independent reviewer. Existing caps and standing unchanged; general realization open.


### Candidate ordered-input custody adapter (2026-12-06 UTC)

PR #467, successor to merged #466 (main base 2a5398525b6695b22c32754c8c4ca74c181b945a). [Separate Rust candidate](session-logs/2026-12-05-jacobian-frame-ring/tests/frame_witness_auth.rs), source commit d75c8283c9bb283703fed27cfb447f0825d43556, blob a3a3a2aa57e2863fa2d448912c82bc561db795ec. Copies the previously qualified multistep harness unchanged and adds three deterministic custody groups. Hash exact bounded H bytes, parse that immutable slice, stream ordered B decimal pairs from the very same borrowed matrix supplied to replay, compare four externally trusted pins (H, B, determinant-receipt bytes, treatment-manifest bytes) before reading any wire byte. Candidate canonical B cap 8 MiB, per metadata cap 4 MiB; H cap 4052012 bytes, 400-bit parsed H/B coefficients (consistent with existing target driver and B weighted bound 476); no target memory or fit claim. SHA256 via GNU sha256sum as existing target driver, trusted executable/PATH required; hash output and status checked, pipe closed and child reaped on write failure. Control literal pins independently computed locally using printf exact bytes piped to sha256sum: H 9199001282bafc981123d1f7651720d586e9a5a5e9832efaacfef3f1335444e7, B identity 56281afe2cc68fe682bf31a7c48e5361479bc4cd7865c5352aa35d948a39e8ec, B alternative 6469abef8c225c9fcdc9e0bd1365cda0ef45ffc21328ab5986e98ced6741be6a. Synthetic receipt and manifests pinned in test; not determinant evidence. Same-header exact alternate witness expected to pass raw replay but fail authenticated wrapper at digest field 1 before first read (panic-on-read control); separate trusted alternate arm expected to pass, wrong rows with original B expected arithmetic rejection; actual H/receipt/manifest mutations, torn terminal, canonical signed pairs and cap/shape controls. No random seeds. Separate workflow commit 0fe3af8c82f4105a5a5db475f3ff2cf4dba36984 pins Rust 1.85.1, lock and candidate/support blobs, records hash tool version/executable digest, uses locked release build and 120s/512 MiB invocation, single test thread, 10 minute job, expects 13 tests. No compilation or completed hosted receipt verified at this checkpoint. Frozen producer, lock and target admission unchanged. No target digest reconstruction, trusted manifest parser/provenance, determinant arithmetic binding, externally owned process status, stream artifact digest, independent scientific review, aggregate CI or target execution claimed. Next inspect hosted run and recover evidence; qualify both actual ordered B digests in binding-only mode, then bind determinant/status receipts under independently reviewed contract before any target dispatch. General realization open; standing unchanged. Run report: GPT-6.2; exact build/effort/session/run hash and concurrency cap unknown, one coordinator zero delegates, no controls exposed. GitHub connector read/write available; local Git DNS failure and rustc/cargo absent; no local Rust tests. AGENTS root read, docs/session/crate/tests/support scoped files 404; prior #165/#168/#173/#466 merged; same-lead search no open before #467; live canonical and workspace #432 reviewed, dedicated KB/atlas interface not exposed. Writer release recorded separately.


### Executed custody-adapter qualification (2026-12-06 UTC)

Hosted [run 47686058397](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47686058397), job 146197715203, source 0fe3af8c82f4105a5a5db475f3ff2cf4dba36984, all three source pins matched tree/worktree, Rust 1.85.1 locked release build 4.85s, 13/13 deterministic tests passed (0 failed/ignored), 0.03s wall, 3788 kB peak test RSS (not total child-tree RSS), build and controls statuses 0. New actual_ordered_lift_substitution, actual_input_bytes_and_torn_terminal, canonical_and_cap_controls passed along with ten previous controls. This executes the exact #466 counterexample: same-header substitute passes raw arithmetic for B' but fails authentication field 1 before reader access; independent alternate pin set passes; wrong rows on original B fail at prefix zero. H, receipt and manifest mutations rejected before reading; two valid rows with torn terminal remain Interrupted. No random seeds.

Downloaded artifact 16003475065 (4385 bytes), SHA256 2d5693d835bf544e2ef5f0957697e961814ed58b1445933cc9e60fd5f7681e65 matches published digest; Python zipfile.testzip returned None (nine CRCs), head.txt matches workflow commit, both status files zero. Candidate SHA256 b7246c95d58529357a1b0b72c4b5c196734e09fbd8bc84974017faca0838516e; generator a0907fc08544054cea080fc425179d47e861e95a1c0e57c5cd74af172d611462; binary digest b40ecf44a9e5c4000c3690465b498f012c67ac9ae4642a99ccea0ddb701d8944. GNU coreutils sha256sum 9.4, recorded executable digest 4d2db56c867e5324e0084c9e897f6360d37517de77ac96f2bd31494223d69a60 (recorded, not independently pinned). Replay command cargo +1.85.1 test --release --locked --test frame_witness_auth --no-run; (ulimit -v 524288; timeout 120s /usr/bin/time -v executable --test-threads=1 --nocapture). No claim of target dimension resource fit, determinant receipt semantics, trusted external pin selection, process status or stream custody, independent review or aggregate CI. Next actual ordered B digest reconstruction in binding-only mode for both arms, trusted manifest/receipt pins and independently reviewed status/stream integration before target dispatch. General Jacobian realization open; standing unchanged. Run hash rh1-ff81d94ea8f923bf from frozen run-hash/v1 with model=gpt-6.2, version=unknown, thinking=unknown; provider session/cap unavailable, one coordinator zero delegates. No merge requested.


### Actual ordered target lift candidate digest reconstruction (2026-12-06 UTC)

[Binding-only archive custody and run report](session-logs/2026-12-06-jacobian-target-ordered-binding.md) (PR #469, report commit 9f30db4a2f97b0b1e4c71010ea3872569fd498bc) and [separate Rust replay control](session-logs/2026-12-05-jacobian-frame-ring/tests/frame_target_ordered_binding.rs) (source commit 3f4ea7720f2ec95aae55aaea2791e6921c91a0cb). Rehashed both immutable CRT/PLU archive byte strings against frozen driver pins using deterministic connector-side SHA256 byte processing, four known-answer checks; normalized exact row-major decimal pairs, checked all 16900 PLU pair residues, shape and maximum weighted coefficient 476. Direct canonical 67786 bytes SHA256 `248ff212ab681eb8bf52da4241e5ed378bc95048a174edc26133ff2781910e82`; PLU canonical 111285 bytes SHA256 `d636e5ec0825cdfed3b6257495639f931079cf324c6813362a88f6ad8ec479c9`. Distinct actual candidate digests; two direct encodings byte-identical, normalized PLU equals archived ordered rows. No fresh H reconstruction, determinant semantics verification, independent trusted pin selection, target execution, aggregate CI or independent scientific review. Rust replay test prepared, uncompiled/unexecuted (local toolchain absent); no new scientific computation. Frozen contracts unchanged. Next pinned Rust binding-only replay, review receipt/manifest and external process/stream custody then authorized paired target execution under unchanged caps. General realization open; standing unchanged.


### Executed actual ordered target binding-only replay (2026-12-06 UTC)

PR #470, successor to merged #469. [Execution receipt](session-logs/2026-12-06-jacobian-target-binding-execution.md), commit 9b318dec86dd8caa1cdfc5b33a305e5a1dff4ceb; branch-specific workflow 48d75467a74cab4963a4d95273ee72239a3ec167; [hosted run 47698539796](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47698539796), job 146237004897 succeeded. Unchanged Rust test blob 5a645d2c1ea58a93a0d6e63a04fe1ce654a10eba; all six expected/tree/worktree pins and pre/post input SHA256 checks passed. Rust 1.85.1 locked release build 3.35s, 1/1 deterministic actual_archive_ordered_b_pins passed (0 failures/ignored), 0.01s elapsed, 4020 kB test RSS, both statuses 0. Both actual archive-derived B candidate digests confirmed using GNU sha256sum 9.4, direct 67786 bytes 248ff212ab681eb8bf52da4241e5ed378bc95048a174edc26133ff2781910e82, PLU 111285 bytes d636e5ec0825cdfed3b6257495639f931079cf324c6813362a88f6ad8ec479c9; all 16900 cell residues per arm, coefficient bound, exact PLU row equality and cross-arm rejection. Downloaded ZIP 16007821893 (4299 bytes) SHA256 e7726c8cb5b0200f2c1914ddf53326a7f9fea90c5bfdd5b297d184c33ad945f9 independently matched; all nine CRCs, head and two zero status files checked. No RNG, no frozen producer change. No fresh H reconstruction, trusted determinant/manifest semantics, external producer-status/stream custody, independent scientific review, aggregate CI or target frame dispatch. Next audit trusted receipt and manifest provenance then qualify external stream/process custody before reviewed admitted paired target execution. Binding-only performance not target arithmetic. General realization open; standing unchanged.


### Determinant provenance and candidate arm-specific manifest binding (2026-12-06 UTC)

PR #471, successor to merged #470. [Receipt provenance report](session-logs/2026-12-06-jacobian-target-receipt-provenance.md) commit 822f86c436b3423deb1e31f151243482f12e57eb, blob 93b96a53f92218020fccac4a412e3f2484defa13. Immutable H/B determinant receipts at 609f506aee7b4fb8b01e03f451190d745e44e655 and 6bf97d10742482b8b6f7ed2675927e1fb12b0886 match current branch bytes and Git blobs. Live Actions jobs 145579441525, 145561799114 and 146237004897 success, published archive digests match prior reports; artifacts unexpired. Driver determinant literals match archived exact lines. Candidate JFDREC01 length-delimited exact pair of receipts: 115538 bytes SHA256 8dc0bd9f4b802b4dd52560dcb24fa3f754fdd9a5206d4aa2a0b263f692e941dd, proposed field 2 shared across arms. Separate exact JFTREAT01 candidate manifest bytes in report, direct 1840 bytes SHA256 5b43dd33cb3221189f00dd3db97f14b5a3076a9677756b451f47b7b2e36b29c2, PLU 1430 bytes SHA256 90d642500c921f557e32de059c43387747befc82fe0b933b02eebf8f5f1eec79, proposed field 3. Deterministic connector-side byte integrity checks (empty/abc SHA256 known answers); no new scientific computation. Written adjugate induction certifies full determinant from valid nonzero prefix chain; independent terminal comparison det H times N(det B) only at full dimension, never at censored prefix. Same-determinant substitution and nonzero/missing status remain distinct failures. Candidate manifests explicitly do not authorize execution. No fresh ZIP download/H reconstruction/modular determinant rerun, no Rust compile, independent reviewer, aggregate CI or target frame execution. Next qualify exact manifest/bundle reconstruction in pinned Rust with mutation/cross-arm controls, then external process status and immutable stream custody before reviewed admitted paired target execution. No frozen changes; general realization open and scientific standing unchanged.


### Executed receipt and manifest qualification (2026-12-06 UTC)

PR #472, successor to merged #471. [Execution receipt](session-logs/2026-12-06-jacobian-receipt-manifest-execution.md), commit 7b27373e9781e9f66e8b82c508a4a326f23a5232. Separate Rust source e54c89088fee775f0308e1a4eb996666d62db961 blob 68e21e3a1f124fbad8884795224d9bbca49458f9. [Hosted run 47710938502](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47710938502), job 146276196522 completed success, workflow b131271bc9d8517ce9a459561b27d670e55ac2b4. Rust 1.85.1 locked build 3.18s, four deterministic tests passed, 0 failed/ignored, 0.03s test wall, 3708 kB peak test RSS, both statuses zero. All seven source pins and pre/post hashes matched. Actual immutable receipt pair and JFDREC01 115538-byte bundle, direct 1840-byte and PLU 1430-byte JFTREAT01 candidate manifests reproduced all #471 SHA256 pins. Strict framing, EOF, swapped order, mutated receipts, cross-arm manifests and self-consistent rehashed mutation controls passed. Downloaded ZIP 16012694451, 4662 bytes, SHA256 22e20eae10870f66b35c99f1c67ea6d7c2046d7ff4790ce6bd51e9e4e81ceeeb verified locally, nine CRCs and head/status verified. Initial mismatched workflow branch trigger fixed without source change. No RNG, frozen contract change, full semantic manifest parser, fresh determinant computation, independent review, aggregate CI or target dispatch. Next separate parent-owned stream digest/length/arm/executable and exit/signal/timeout custody controls, then independent review and authorized paired target execution. Byte pins are not admission or proof of determinant truth. Scientific standing unchanged; general realization open.


### Missing parent-custody checkpoint and integrated terminal-minor boundary (2026-12-07 UTC)

[Recovery and written integration audit](session-logs/2026-12-07-jacobian-parent-custody-recovery.md), actual #473 recovery branch, report commit b96dc76ee08a1d1ea6e82eef5d6a06b2f03a1853. Live main at start 1413a76f726568d6944d1e1509ca3582529bcd36; #472 last retrievable executed checkpoint. Earlier reported #473/head 2c2ea71903e49c60b093673dd641cc1ca5330ba0/run 47723564438 were inaccessible (PR/source/jobs/artifacts 404; commit 422); the current #473 number was assigned on creating a new recovery draft. Prior 20/20 parent-custody tests are not verified or promoted. Workspace #432 remained at #472 checkpoint. Live authenticated replay Report drops the last accepted principal minor; exact diagonal controls (3,5) versus (3,7), B=I, produce identical complete/count reports with distinct final determinants 15 versus 21. Retain prev from same accepted arithmetic state for independently pinned full determinant check, not a second unbound parse. Full row count plus censor terminal is not execution completion; full stream digest must include unconsumed suffix even on rejection. Written source audit/hand controls only; no Rust execution or new geometric claim. Next recover original source/receipt if available, otherwise explicitly label replacement Rust implementation and qualify integrated custody/terminal-minor controls under unchanged limits, independent review and authorized paired execution. Standing unchanged, general realization open.


### Replacement integrated retained-minor controls (2026-12-07 UTC)

[Run report](session-logs/2026-12-07-jacobian-integrated-custody.md), PR #475 after externally merged tracking-only #474. Earlier parent-custody source/commit still unavailable (404/422); previous 20/20 not reverified. Explicit replacement source [frame_integrated_custody.rs](session-logs/2026-12-05-jacobian-frame-ring/tests/frame_integrated_custody.rs), commit 478fb30b63742698fecf44adc314bf8008592ac2, blob 8aa73545488ab197efdf437423350518733e4b58; original auth blob unchanged. Same accepted state returns last minor; full immutable byte slice hashed before replay, H/B/receipt/manifest authenticated, independent expected full determinant checked, complete terminal and observed successful exit needed. Three added deterministic test groups include wrong determinant, full-row censor, nonzero/signal status, timeout prefix, failed second witness, trailing bytes and suffix mutation, cross-arm/executable/input pins. Parent status is synthetic; no actual OS supervision. Workflow a2a294fcee5241ea4a76416ce4e313c3e1c9ad8c pins Rust 1.85.1, lock, five source blobs, 120s/512 MiB and one test thread, expected 16 tests. No compilation or execution observed at report time; no independent review, aggregate CI or target dispatch. Next retrieve hosted logs and archive, preserve any failure, then actual parent supervision/finalized target stream custody and reviewed authorized paired target execution. General realization open; standing unchanged.


### Executed integrated retained-minor controls (2026-12-07 UTC)

PR #476, successor to merged #475. [Recovered execution receipt](session-logs/2026-12-07-jacobian-integrated-custody-execution.md), commit d80f82a8fa844c71d52883b33ee797eabaf7b569. Push run [47729968111](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47729968111), job 146336844293 success, head a2a294fcee5241ea4a76416ce4e313c3e1c9ad8c; all five source pins matched and post-build hashes passed. Rust 1.85.1 locked release build 3.05s, 16/16 deterministic synthetic controls, 0 failed/ignored, wall 0.08s, peak test RSS 3668 kB, statuses 0. Downloaded artifact 16021586225, 4525 bytes, SHA256 3c3c639f430f6c9e08786650aa3b078289f18ac936484b9368d550f4982287ed and nine CRCs independently verified; logs and head agree. Retained-minor, full-stream hash, determinant and synthetic status predicates qualified only. Aggregate #475 CI 47730103308 failed Python saved-hashes/audit/metadata step; no aggregate pass. No fresh execution, actual parent supervision, independent scientific review or target dispatch. Earlier missing 20/20 unverified. Next actual bounded OS parent/descendant termination and finalized immutable stream qualification; then reviewed authorized paired target execution. No frozen source or standing change; general realization open.


### Actual OS parent and stream custody controls (2026-12-07 UTC)

PR #477, successor to merged #476. [Execution report](session-logs/2026-12-07-jacobian-os-custody-execution.md), commit 8def1c2e0085029afbeb49d93daabdd59a7831a7. Separate [Rust controls](session-logs/2026-12-05-jacobian-frame-ring/tests/frame_os_custody.rs), commit bd78559be7e0330d17a53fbc80b1d21204712ca3, blob c8a097b038d3c9ba601abcba8ab5d10b28820319; push run 47750218263/job 146401102147 at workflow commit 22464c517371fadfac5734556f18e4f41785dff4 success. Rust 1.85.1, 4/4 tests, 1.22s wall, 3136 kB test RSS, both statuses zero. Downloaded artifact 16029576763, 2114 bytes, SHA256 979f0887556eb625996d86cd51189d2781d60c70dfa7c783b3ef5049ccfd5af3, all eight CRCs independently verified. Actual direct exit/signal, delayed descendant suffix after leader exit, same-group timeout prefix with EOF and cap refusal tested. Leader success is insufficient for stream closure. Group signal and EOF do not certify complete descendant containment; escaped and closed-stdout descendants, actual executable/stream hash/replay integration and aggregate accounting remain open. No target run, independent review or aggregate CI pass claimed. Next qualify containment countercontrols and applicable containment mechanism, then integrate immutable finalized bytes with existing verifier under review and authorization. No frozen source change or scientific standing change; general realization open.


### Descendant containment and exact-cap stream composition audit (2026-12-07 UTC)

PR #478, successor to merged #477. [Written source audit and run report](session-logs/2026-12-07-jacobian-containment-boundary.md), commit 96cf2aba44b0c4db7f166cd66af8a257512f315b. New deductive counterexample: valid complete fixture S followed by a byte, cap |S|, overflow retains exactly S; direct exit 0 is feasible, but integrated Parent has no EOF/overflow field. Mapping retained bytes and direct exit alone would yield Complete despite omitted trailing byte. This refutes naive composition, not the separate qualified tests. Require actual EOF, no dropped bytes/overflow/IO error, capture cause distinct from wait status, containment closure and same finalized parent bytes for hash/replay. Partial arithmetic rows remain separately certifiable. Conditional cgroup v2 boundary requires pre-workload placement, no outward migration or descriptor transfer, no repopulation, independently observed recursive empty membership, direct reaping and EOF; on cancellation subtree kill followed by empty observation. Local read-only capability probe found cgroup2 mounted ro, ambient memory.max 4294967296, populated 1, no writable delegation; rustc/cargo absent and Git DNS failed. No new Rust or OS fixture execution, independent review, aggregate CI or target dispatch. Next exact-cap/suffix matched qualification and closed-output descendant test on an authorized delegated runner, under unchanged caps; unsupported runner is a blocker, not a reason to weaken acceptance. General realization open; standing unchanged.


### Capture-to-replay gate qualification (2026-12-07 UTC)

PR #479, successor to merged #478. [Executed receipt and audit](session-logs/2026-12-07-jacobian-capture-gate-execution.md), commit 43a35b95ceb851a7350af333648c9f271b5f7440. Separate Rust inclusion candidate blob 34e9b06837c4f6a4f655e8d1649a01cffeddb1d2, workflow head 622555bd993e4b937fb46a08cdd7d9bf9de55f54, push run 47772750172/job 146472768531 success: 19/19 tests (three new groups), all six pins and generated source SHA256 verified by runner, build 5.19s, wall 0.13s, RSS 3728 kB, both statuses zero. Downloaded ZIP 16039560287, 4893 bytes, SHA256 a6512e8789ae667c8b67e1bc7fc42b42c3bdc00d7936a26f43cf80ee0facb221 and ten CRCs independently verified. Exact-cap valid S completes; lost suffix yields false legacy Complete but new gate refuses; full suffix retained rejected by wire replay. Source audit: existing OS cleanup can overwrite timeout with overflow/I/O failure, so separate sticky flags required; candidate uses independent evidence and natural closure but is synthetic, not a repair of actual OS collector. No delegated cgroup/closed-output descendant control, target dispatch, independent review or aggregate CI pass. Next qualify real sticky parent observations and closed-output descendant control on authorized delegated runner and connect actual finalized bytes; partial evidence separate. General realization open, standing unchanged.


### Sticky OS custody execution qualification (2026-12-07 UTC)

[Receipt and limits](session-logs/2026-12-07-jacobian-sticky-os-custody-execution.md), #481, report commit c6f156ba4e3ee3340e109a25250dab37113f7d22. Recovered hosted #480 run 47780993068, head 0fb8310286a47fed94ccc8c4256043dd86f54ac7, Rust 1.85.1, seven deterministic tests passed, 2.26 s, 2964 kB nonaggregate RSS. ZIP SHA256 c9f5abcf5dc310ae97b9796a96251b55076e3961185b133ca515c5342100ad8d independently recomputed; eight CRCs checked, both statuses zero, exact head and source blob pins matched. Closed-stdout descendant marker observed only after collector return despite clean stream; EOF and direct successful exit insufficient for containment. Sticky timeout plus cleanup faults transition is synthetic; actual timeout and exact-cap/extra-byte controls passed. No new target arithmetic, cgroup closure, independent review, official aggregate validation or geometric verdict. Next: actual authorized delegated containment and persistent capture-to-replay integration, or admissible focused proof obligation if runner unavailable. Preserve frozen contracts and scoped closures; general realization open.

### Target-specific rational cycle trace-degree gap (2026-12-07 UTC)

[Written proof](session-logs/2026-12-07-jacobian-positive-trace-gap.md), PR #483, commit e18d073ca6189d295d6174a5787536a7349f8f65, blob 10c4ae8e9ab76f1d1c1690b97f5a1a84fcbfa529, externally merged defc232fad8567d36b9d6e448467f40caebae148 before checkpoint; successor #484. For any nonzero F2-defined effective 1-cycle under #442 premises, D=Theta.Z=Tr_{K^+/Q}(T). If T!=1, let m=[Q(T):Q] divide 130. Liang–Wu 2011 Theorem 1.1 gives normalized trace >1.79193 outside four explicit exceptional polynomials: degrees 3 and 4 cannot divide 130, and the quadratic exception generates Q(sqrt(5)), excluded by ramification of K inside Q(zeta_917). Rational scalar T>=2 separately. Thus D=130 (the prior sufficient polarized Jacobian criterion) or D>=233; excludes 131..232, strengthens old 170 cutoff by 63. For m=2, unique real quadratic subfield Q(sqrt(917)) yields trace >=31 and D>=2015; for m=5,10,13,26,65,130 necessary lower D respectively 234,234,240,235,234,233. D=233 forces full real CM field. Published theorem and exception list read from publisher PDF; exact hand checks, no Rust, target cycle, independent scientific review or aggregate validation. Local cgroup2 read-only, no authorized delegated runner identified. No frozen contract or scientific standing change, general realization open. Next independent review of cycle trace/equality and complete global rational cycle degree, plus actual authorized containment and persistent capture-to-replay before paired target dispatch.


### Rational cycle Frobenius orbit degree gap (2026-12-07 UTC)

[Written proof and trace/equality review](session-logs/2026-12-07-jacobian-cycle-orbit-gap.md), PR #485, commit f5199204d22aa6fa0e1508715f91d62a39be62e6, blob f766b03fb096aa2270babcb5f97b18a556a892f6. Under #442/#483 premises a rational nonzero effective cycle of degree D<260 necessarily consists of one geometrically integral F2-defined curve with multiplicity one. For orbit length r coprime to 131, Q(pi^r)=K by distinct conjugate eigenvalues; End^0 stays K and integral endomorphisms descend by torsion-freeness, so the individual positive adjoint product has degree d=130 or >=233 even if its component is not rational. Orbit contributes rd>=130r. If 131 divides r, the reduced orbit has degree divisible by 131 and the prior rational gap excludes 131, giving >=262. Multiple orbits or repeated components cost >=260. Hence the global cycle certificate below 260 can infer geometric integrality and multiplicity one from complete rational numerical degree; only D=130 proves polarized realization. Rechecked publisher theorem and equality proof; exact hand controls only, no Rust, target computation, independent scientific review or aggregate validation. Next complete certified rational cycle degree and authorized delegated containment plus actual capture/replay and independent review before target execution. General realization open; standing unchanged.


### Rational cycle local norm congruence (2026-12-07 UTC)

[Written proof and matched controls](session-logs/2026-12-07-jacobian-cycle-local-norm.md), PR #486, commit ca33d91c96003318eca8aab6c63847818420a2ba, blob 5ded826bcd1a7bb60ec6571467e7f282ca448583. For T the integral totally positive rational-cycle operator, F=K^+, D=Tr_F(T), M=N_F(T): 2 is inert in F (order 130 and split quadratic factor), 131 totally ramified and 7 has inertia 2. Thus M odd for D<260; if M even then D=260 or >=466 by applying #483 to T/2 in O_F, not asserting T/2 in End(A). M mod 131 is 0 iff 131 divides D and 1 otherwise; M mod 7 is a square including zero. With #483/#485, D<260 forces M=1 or >=263, odd and prime to 131. If the unique rational geometric component has normalization genus 130, its induced isogeny has degree M and is therefore etale in this interval. Degree one need not preserve the chosen polarization; higher genus has no such degree identification. Written exact field and hand boundary checks only; no Rust, target geometry, independent scientific review or aggregate validation. Next independent review and application to a complete globally certified rational theta-dual cycle; actual authorized descendant containment and capture/replay before paired target execution. General realization open; standing unchanged.

### Rational cycle strict norm ceiling (2026-12-07 UTC)

[Written proof and matched controls](session-logs/2026-12-07-jacobian-cycle-norm-upper.md), PR #487, commit b1799850baac478a5dd991d968261897d4f16875, blob b3a0a7576a9a2215cc3f7a98ece2e9bf24a8bc2c. Under #442/#483/#486, D<260 implies M<2^121, strengthening the plain AM-GM bound. For T!=1 set U=(T-2)^2, integral totally positive and !=1, hence S=Tr_F(U)>=233. Total ramification at 131 gives S congruent to -(D-260)^2 mod 131, improving S>=258 at D=258 and S>=261 at D=259. If M>=2^121, the sum of f(t_i/2)=t_i/2-1-log(t_i/2) is <5.8, so all t_i/2<9; the exact integral formula bounds that sum below by 29 S/1280, contradicting the three rational comparisons. For normalization genus 130, phi has odd degree M<r, so its F2 rational kernel is trivial and phi bijective on rational points; the two rational points of C have distinct images and the map has injective differential at every geometric point. Not a global injectivity claim, nor a genus bound or realization construction. Publisher theorem and exact written controls checked; no Rust, target dispatch, external independent review or aggregate validation. Next complete global rational cycle certificate and independently review shifted-square proof; authorized delegated containment and actual replay remain prerequisites for paired target execution. General realization open; standing unchanged.


### Rational cycle prime support and genus-130 Frobenius layers (2026-12-07 UTC)

[Written proof and norm-ceiling recheck](session-logs/2026-12-07-jacobian-cycle-prime-support.md), PR #488, proof commit 859a10dc66a4b8441452307a849d82ef0790f49c, blob 428f75ad9866712ae21797714df61649d5b6dc62. Under #442/#483/#486/#487, D<260 implies every prime divisor p of M is unramified in F with residue degree in {1,2,5,10,13}, p mod131 in H_10 union H_26 (34 residues), no p<=31 except 19, and v_19(M) in {0,13,26}. For genus-130 normalization, Frobenius-stable etale kernel filtration and global mod131 norm congruence imply each full prime power p^v_p(M)=1 mod131, including the exceptional colliding prime ell=146505763881528721. Thus v_19=0 or 26; if ell divides M then M=ell^2. Distinct from the earlier odd ell-adic change from the non-ppav representative; no construction or nonexistence claim. Same-coordinator exact hand review only, no Rust, target computation, independent scientific review or aggregate validation. Next complete global rational cycle certificate and obtain independent review/authorized containment and actual replay before paired target arithmetic. General realization open; standing unchanged.


### Relative ramification norm bound for rational cycles (2026-12-07 UTC)

[Written proof and Frobenius-kernel review](session-logs/2026-12-07-jacobian-cycle-relative-norm.md), PR #489, report commit 97cb39380dae22adcae5c9af98fda8cd3a042a94, blob 4ea50503806ae022503d6c56caa6e68ca54cd1c0. Under #442/#483/#486/#487/#488, put F=K^+, L=Q(zeta_131)^+ (degree 65), sigma the involution of F/L. If T is fixed, D=2 Tr_L(T) even and M=N_L(T)^2. Otherwise U=(T-sigma(T))^2/7 is totally positive integral in L by relative ramification at 7 and N_L(U)>=131 by relative ramification at 131. Pairing conjugates and applying AM-GM and superadditivity of geometric mean gives (D/130)^2 >= M^(1/65)+(7/4)*131^(1/65). D<260 thus implies M<2^72 in the nonfixed branch (all odd D and all even-degree generated fields); D=233 implies M<2^33. For genus-130 normalization, #488 excludes 19 and exceptional ell as factors of M in this branch. No restriction of this kind on the fixed branch; no construction or nonexistence claim. Exact written hand controls including quadratic t=(31+sqrt(917))/2 with U=131, and same-coordinator Frobenius kernel review; no Rust, target computation, independent scientific review or aggregate validation. Next complete globally certified rational theta-dual cycle and independent review/actual authorized containment and capture-replay before paired target execution. General realization open; standing unchanged.


### Fixed cyclotomic-field root-lattice classification (2026-12-07 UTC)

[Written proof and controls](session-logs/2026-12-07-jacobian-cycle-fixed-root-lattice.md), PR #490, proof commit 93c57cf638d9508661cd17b366cb6769001087ca, blob 84996c0417e6826a7d4d7f282a97c4365da34688. For every totally positive algebraic integer T in L=Q(zeta_131)^+ with D=Tr_F(T)<260, the integral symmetric circulant lift with row sum 1..131 has diagonal 2 unless T=1. Prime cyclic connectivity and ADE classification force D_131 (A_131 determinant 132 incompatible with even row sum and square norm), hence D=258,M=1. The order-131 basis shift on D_131 is conjugate to unsigned coordinate shift (shortest dual vectors), so its root orbit gives exactly T=2+zeta^k+zeta^-k (65 values). Otherwise T=1,D=130,M=1. Under #442/#485, a complete rational effective cycle with D=258 and T in L is a second sufficient polarized Jacobian certificate: u=zeta^(66k)+zeta^(-66k) is an integral polynomial in T, u^2=T, and a self-adjoint unit in actual End(A); u^-1 phi has adjoint product 1, so Jacobian indecomposability forces polarized isomorphism and genus 130. No genus assumption, no assertion zeta itself preserves the actual lattice. Nonfixed branch remains open and D=258 alone is insufficient. Exact written controls and ADE source verification only, no new Rust, target cycle, independent review or aggregate validation. Next independently review and incorporate into globally certified theta-dual cycle, with actual T membership; authorized containment and capture-replay before paired target execution. General realization open; standing unchanged.


### Full low-degree Hermitian circulant obstruction (2026-12-07 UTC)

[Written proof and controls](session-logs/2026-12-07-jacobian-cycle-hermitian-obstruction.md), PR #491, proof commit 7ec4574fcaf41ac72808169c292b866268da85d2, blob 01acb9a7dae4b8aec72590fa6908460fc766a5cb. For EVERY totally positive integer T in F=Q(zeta_131,sqrt(-7))^+ with trace D<260, T lies in L=Q(zeta_131)^+. Coprime discriminants give O_K=O_{-7}[zeta]; subtract common coefficient to normalize conjugate symmetry, then row sum s in 1..131. For 130<D<260 the Hermitian circulant lift has diagonal 2. Nonreal coefficient forces no norm-one vectors (prime cyclic orbit would give orthonormal basis with real norm-two autocorrelations); a three-vertex principal minor along that coefficient has determinant exactly one, forcing integral rank-three orthogonal splitting incompatible with connected norm-two basis. Hence all coefficients real. Combined with #490, only T=1 (D=130) or T=2+zeta^k+zeta^-k (D=258, 65 values), all norm one. Under #442/#485 rational-cycle premises, any nonzero complete rational effective cycle with D<260 now suffices for polarized Jacobian realization, without a separate fixed-field membership check or genus premise. In particular 131..257 and 259 impossible. This supersedes the nonfixed low-degree bounds of #489; does not exclude D>=260 or prove target existence/nonexistence. Same-coordinator exact proof and boundary controls, ADE source checked, no Rust/target execution, independent review or aggregate validation. Next external review and complete global rational theta-dual cycle degree certificate; authorized containment and integrated replay before paired target execution. Standing unchanged.


### Boundary degree 260/261 classification and ordinary realization (2026-12-07 UTC)

[Written proof and controls](session-logs/2026-12-07-jacobian-cycle-boundary-260.md), PR #492, proof commit 91bcc31ae1921200cacdb7d6d19eade93f10241e, blob ab821dbcd96a5f6740e33db280884797a1546de1. Same-coordinator re-derivation extends #491 to c0=2 through D=261. At 261 real symmetric row sum would be 1, impossible; at 260 s=2 and any nonzero offdiagonal forces ADE determinant 132 or 4, inconsistent with 2 times a square. Thus T=2 is unique at D=260, D=261 impossible; below 260 prior classification unchanged. Under #442/#485, a complete single rational geometric integral cycle of D=260 with normalization genus 130 yields phi phi^dagger=[2], deg phi=2^130 and kernel in J(C)[2]. Ordinary etale Frobenius polynomial Phi_131 mod2 is irreducible (ord_131(2)=130), and Cartier dual connected part equally simple, forcing kernel equal to all connected or all etale 2-torsion. Factoring by Frobenius or Verschiebung over F2 gives an actual polarized isomorphism J(C)->A. Genus >130 and conjugate-pair descent not settled; a rational degree-130 component still suffices. Hand proof and controls, ADE source pages visually verified; no Rust, target cycle, independent review or aggregate validation. Next independent review and complete global degree and, at 260, genus certificate; authorized containment and replay before paired target execution. General realization open; scientific standing unchanged.


### Degree-260 normalization genus gap and complementary polarization (2026-12-07 UTC)

[Written proof and controls](session-logs/2026-12-07-jacobian-cycle-degree260-genus.md), PR #493, proof commit f659a703b1bc6fdb35421686d39efc8ed20f985e, blob c7350f2cfaada00a30ba5e5d07d8be98b48b6689. Under #442/#485/#492, for a single complete geometrically integral F2-defined multiplicity-one curve of D=260, phi:J(C)->A and i=phi^dagger satisfy phi i=2. Irreducible ordinary etale and multiplicative halves of A[2] imply ker i is zero, a half, or all. Full kernel violates polarization degree integrality; half kernel gives principal induced polarization on i(A), hence Jacobian indecomposability and genus 130, with polarized realization by #492. If genus>130 then i is an embedding, its orthogonal complement B has polarization kernel exactly i(A[2]) by dual quotient exactness, and f(B)>=130; hence f(C)>=260 and genus>=260. Debarre 1994 Theorem 5.1 gives g<=1044, exact Castelnuovo inequality in proof pp.351–352 gives g<=786 (n=130,d=260,m=4). Thus no genus 131..259, and high-genus branch restricted to 260..786, p-rank>=260. No assertion of a double cover or involution, nor elimination of high-genus or conjugate-pair branches. Exact written proof/hand controls, source PDF scan inspected; no Rust, target arithmetic, independent scientific review or aggregate validation. Next inspect complement etale module and point counts, actual global rational cycle certificate, independent review and authorized containment/replay before paired target execution. General realization open; standing unchanged.


### Degree-260 higher-genus Prym reduction (2026-12-07 UTC)

[Written proof and controls](session-logs/2026-12-07-jacobian-cycle-degree260-prym.md), PR #494, proof commit 713c55803e081ec2661398fa9b9b6af5228697cf, blob c7371bb4f087e4983addc4b5f7413d203c387cba. Under #442/#485/#492/#493 and a single rational geometric integral multiplicity-one degree-260 cycle with normalization genus >130, N=i phi satisfies N^2=2N and s=1-N is a rational polarized involution. Strong Torelli lifts s up to sign. The invariant-A sign is impossible: f(sigma(P))-f(P) is a rational constant killed by two, hence zero by odd #A(F2), contradicting the normalization map's birationality. This also excludes hyperelliptic C. Therefore A is the anti-invariant Prym and the quotient genus is g-130. Riemann–Hurwitz and prior p-rank >=260 force (g,g_Q)=(260,130) with one rational ramification point of different exponent 2, or (261,131) with etale double cover. Deuring–Shafarevich forces both curves ordinary. Complement etale mod-2 Frobenius is Phi_131 or (x+1)Phi_131 respectively, and the rational point-count parity checks agree, not contradictions. Both configurations remain open; no new generic Jacobian obstruction claimed. Exact hand derivation and controls, Serre original PDF inspected, DS publisher text verified (screenshot unavailable). No Rust, actual target cycle, independent review or aggregate validation. Next examine the prescribed anti-invariant zeta function for these two Artin–Schreier configurations, global cycle existence/degree, independent review, and authorized containment/replay before paired target execution. General realization open; standing unchanged.


### Exact Prym closed-place gate (2026-12-07 UTC)

[Written proof and controls](session-logs/2026-12-07-jacobian-prym-closed-place.md), PR #495, proof commit a46d7ac5f3f7feb170db5e430e442ccf1653a2cb, blob 057f106bd198ea2a14e765c6ef42ad4c92c02c11. Under #494, r=1 for the ramified genus pair 260/130 and r=0 for the etale pair 261/131. With delta_n=N_C(n)-N_Q(n) fixed by A, the extension-fiber inequality is N_Q(2m)>=2N_Q(m)-r-delta_(2m). For each d, the exact degree-d inert/split counts are forced by the base zeta function: D_d=Mobius inversion of delta/d, I_d=(a_d(Q)-R_d+I_(d/2)-D_d)/2, S_d=a_d(Q)-R_d-I_d, R_1=r and R_d=0 otherwise, odd d lower term zero. Both counts must be nonnegative integers. In particular N_Q(2)>=2N_Q(1)+3-r and N_Q(2)=1+r mod4; N_Q(1)>=r+1 and N_Q(1)=1+r mod2. Excludes ramified Q with J(Q) isogenous to A or its constant quadratic twist, and three of four etale base types A^(sign) x E_t (ordinary elliptic trace t=+/-1); only A x E_(+1) survives first two degrees and degree-3/4/5 hand checks, not a construction. Exact written proof and matched ramified P1 / etale elliptic controls; no Rust, target computation, independent scientific review or aggregate validation. General realization and both Prym configurations remain open; no assumption on arbitrary complement Weil polynomial. Next candidate-specific rational character/class-field certificate or general obstruction on possible base zeta polynomials, global cycle existence/degree, independent review and authorized containment/replay. No frozen-contract changes, no target dispatch; standing unchanged.


### Prym class-field uniqueness and finite trace gate (2026-12-07 local)

[Written proof and controls](session-logs/2026-12-07-jacobian-prym-character-gate.md), PR #497, proof commit 07ba05e0660d635a1a7f8ccc599409f824d49302, blob 3d8e838d4b51116fe9cfd85e5766c97b5c248655. Under #494/#495, for each fixed admissible base Q the ramified ray group at 2P has exactly one nontrivial degree-zero quadratic character (G odd, local kernel C2); the etale degree-zero group has unique nontrivial character by simple x+1 mod-2 Frobenius. Both give two constant twists, at most one matches delta_1=-1. Thus at most N_Q(1) ramified covers or one etale cover per fixed Q, not a bound on Q. Exact signed place sums delta_n for n=1..130 suffice for equality of reciprocal degree-260 anti-invariant Weil polynomial; any discrepancy rejects that cover. For hypothetical surviving Q with J(Q)~A x E_(+1), optimal elliptic quotient f based at unique rational P0 gives chi(v)=(-1)^deg(v) eta(Tr f(v)), where eta is unique nontrivial character of E'(F2)=C2; only candidate is twisted pullback of elliptic Lang isogeny. No actual Q or cover constructed. Exact written proof and hand controls; no Rust, target dispatch, independent review or aggregate CI. Next concrete Q or general integral Weil-polynomial obstruction, exact normalized character/trace gate, global cycle and authorized containment/replay. General realization and both Prym branches remain open; scientific standing unchanged.


### Degree-260 conjugate-component descent (2026-12-07 local)

[Written proof and controls](session-logs/2026-12-07-jacobian-degree260-orbit-descent.md), PR #499, proof commit 33cf47713f0e1e3c644edcc551f4e5453e785fc9, blob 6d1ab48010a48719816fe0ef8a089f8d8118f854. Combine #485/#492 with the already-known canonical Serre twist obstruction: target traces 1,3 give virtual counts 2,2, while the constant [-1] twist gives 4,2, impossible by point inclusion. Strong Torelli descent thus makes geometric polarized Jacobian realization equivalent to rational polarized realization for this target. At D=260 all nonsingle cases (double rational component, two rational components, or conjugate pair) contain a degree-130 minimal component. For a conjugate pair the F4 adjoint product is 1 by #485, hence a geometric polarized Jacobian; twist exclusion now proves rational realization. This closes the explicit conjugate-pair gap in #492, not a new proof of the previously known twist exclusion. Under #442/#485/#491/#492/#493/#494 every complete nonzero rational effective cycle D<=260 certifies realization except possibly the single reduced geometrically integral rational D=260 curve of normalization genus 260 or 261 (the two Prym configurations). D=261 still impossible. Exact written checks and Torelli source visually verified; no Rust, actual target cycle, independent scientific review or aggregate validation. Next general Prym base Weil-polynomial obstruction or concrete base for #497, global cycle and authorized containment/replay. General realization open; standing unchanged.


### Uniform finite Prym closed-place gate (2026-12-07 local)

[Written proof and controls](session-logs/2026-12-07-jacobian-prym-finite-closed-place-gate.md), PR #500, proof commit 762ca46e45254821770dcf451e004c1c5cacdc6b, blob 02e55fd381d2e3315126fe4f951982e04c11320d. Under #494/#495, for every candidate integral weight-two base Weil numerator with the prescribed mod-2 Frobenius polynomial L_Q=(1-T)^(1-r)L_A mod2, the full inert/split recursion is automatically integer-valued: the formal series H=L_Q/((1-T)^(1-r)(1-2T)L_A) is 1 mod2 and uniquely expands in integer powers of (1+T^d)/(1-T^d). Möbius inversion over the odd divisors of n=2^k m gives 2n I_n=sum_(e|m) mu(m/e)(N_Q(2^k e)-r-delta_(2^k e)). In particular all higher 2-adic trace congruences of this gate are redundant. Exact uniform Weil bounds imply I_n,S_n>0 for every n>=20; only degrees 1..19 require positivity checks. This is a finite necessary polynomial screen, not a construction, optimal cutoff or a replacement for the concrete 130-trace character test #497. Written proof, exact rational inequality and matched hand controls; no Rust, actual curve, independent reviewer or aggregate CI. Next screen remaining explicit virtual base through degrees 6..19 or seek divisor-class/geometry constraints outside this gate; actual global cycle and authorized containment/replay still pending. General realization and both Prym branches open, standing unchanged.


### Surviving virtual Prym base: full closed-place screen (2026-12-07 local)

[Written proof and exact hand table](session-logs/2026-12-07-jacobian-prym-virtual-base-screen.md), PR #502, proof e783dbd3d10e41d57b3b4b2446529bc6f73cf96c, blob c2559d1dd08fc22a68e59f25fb02c609ce4db6f8. For hypothetical etale base J(Q)~A x E_(+1), #500 inert Euler product H=Z_(E+) identically, so all I_n match an actual separable elliptic Lang double cover and are nonnegative including multiples of 131. Exact hand table 1..19 gives all S_n>=0; #500 gives S_n>0 for n>=20. Thus this candidate passes the complete formal gate. S_1=S_2=S_5=0 forces every degree 1,2,5 place inert in an actual compatible cover. Negative result for further formal screening, not a construction or general obstruction. Matched Lang and ramified rejection hand controls; no Rust, actual geometry, independent review or aggregate CI. Next optimal elliptic quotient degree/ramification or actual divisor-class character constraints, general base obstruction, global cycle and authorized containment/replay. Both Prym branches and general realization open; standing unchanged.


### Optimal elliptic quotient and automorphism restriction (2026-12-08 UTC)

[Written proof and hand controls](session-logs/2026-12-08-jacobian-prym-elliptic-quotient.md), PR #503, proof commit b0784a9e807f94ba35950a72877e7d88d9d6c2c6, blob 3f14c837fd8dae16e2737b62e1b4d47448183168. Under the hypothetical surviving genus-131 base J(Q)~A x E_(+1), the optimal elliptic quotient degree d>1 divides h_A(1)=-s_131=22283658519494248867 by the F+V annihilator on the scheme-theoretic intersection E'[d]. Each prime divisor has order-131 ratio -beta/alpha in its residue field, hence is +/-1 mod131; 263 excluded by the nonsquare -2 in F263, so every prime divisor >=523. Thus the map is odd, separable, with trivial geometric deck group by RH (260<522). The same holds for C -> source of the Lang isogeny in the conditional genus-261 pullback (520<522). Uniqueness of rational elliptic quotient gives Aut_F2(Q) inside +/-1; an involution would have quotient genus 130 (RH impossible) or 0 (N_Q(3)=19>18 impossible). Hence Aut_F2(Q)=1. This excludes rational automorphism routes for this base, not arbitrary base existence or either Prym branch. Written proof only, no Rust/actual target geometry/independent review/aggregate CI. Next use degree and divisor-class geometry or base-independent obstruction; actual global cycle and authorized containment/replay pending. Scientific standing unchanged.


### Geometric automorphism rigidity of the virtual Prym pair (2026-12-08 UTC)

[Written proof and hand controls](session-logs/2026-12-08-jacobian-prym-geometric-rigidity.md), PR #504, proof commit 7418a72c34ced8a2de67960393d68ca12ffa7478, blob 83b60d0b3c281417dd69be81b0cf50a85c0127c6. Conditional on #502/#503 and the compatible #497 etale Lang pullback: Aut(Q over algebraic closure)=1 and Aut(C over algebraic closure)=C2, generated by the cover involution. Elliptic quotient uniqueness gives the fixed subgroups over F2, F4 and F_(2^131); all geometric automorphisms descend to F_(2^262) via the ordinary elliptic-power Jacobian. Fixed-point-free Frobenius involution forces an odd abelian group on Q and each primary has order 1 mod262. Elementary tame RH bounds reduce it to C263, contradicted by the tangent character at a fixed point of odd Frobenius orbit. On C the cover involution is self-normalizing, Sylow 2 has order two, and the regular sign character gives a characteristic odd complement with the same primary constraints; C263 is excluded by RH divisibility. No base or cover constructed, no general nonexistence claim. Same-coordinator exact written controls, no Rust, independent reviewer or aggregate validation. Next base-independent obstruction or divisor-class geometry not requiring automorphisms; actual global theta-dual cycle and authorized containment/replay still open. Scientific standing unchanged.


### Characteristic-two low-gonality Prym realization certificate (2026-12-08 UTC)

[Written proof and controls](session-logs/2026-12-08-jacobian-prym-trigonal-certificate.md), PR #505, proof commit 9a0874372be96c9d68e3d45c32b47990a9ea80d6, blob 80577f205ca7d3b5d861843adf3d483176a83c10. Under #494's etale branch (C genus 261, Q genus 131, P=i(A), restricted polarization 2lambda_A), if geometric gonality(Q)<=3 then (A,lambda_A) is a polarized Jacobian over F2. For a cubic pencil, etaleness makes the parity character of signed monodromy unramified even at wild inertia, hence trivial geometrically; each four-choice component is connected by six-sheet transitivity. The incidence map u:J(X)->J(C) for the smooth tetragonal normalization has adjoint composites v u=2 and u v=1-tau, and image A. Cancelling integer 2 in Hom against the inherited restriction gives a polarized isomorphism J(X)->A. For a hyperelliptic Q (distinct from the already excluded hyperelliptic C), the hyperelliptic involution lifts to commuting involutions over F4; the two anti-invariant quotient Jacobians have dimensions summing to 130, and F4-simplicity forces one to be zero, the other principal-isomorphic to A by norm adjunction. #499 supplies rational descent in both cases. Thus any non-Jacobian etale exception must have geometric gonality Q>=4, for any base Weil polynomial. No actual Q/cycle or nonexistence conclusion; ramified branch unchanged. Same-coordinator exact fiber and polarization controls only, no Rust/target dispatch, independent review or aggregate CI. Next independent review of wild inertia and H^1/quotient steps; seek base-independent gonality or ramified-branch certificate; global theta-dual cycle and authorized containment/replay pending. Standing unchanged.


### Ramified bigonal exclusion (2026-12-08 UTC)

[Written proof and controls](session-logs/2026-12-08-jacobian-prym-ramified-bigonal.md), PR #507, proof commit e499ee1ca129b1e3dbf17e1d804370c6fce6688e, blob 86926add32c2333cba0d338150ca7e93858003c3. Under #494's ramified branch, geometric hyperellipticity of Q is impossible, independent of its Weil polynomial. Ordinarity gives 131 hyperelliptic branch points; independent 2-torsion differences and odd J(Q)(F2) exclude any rational hyperelliptic ramification point. The unique rational branch P of C/Q thus lies in an unramified split hyperelliptic fiber. Signed monodromy on four choices has parity cover B of genus zero (one wild branch, different 2); the choice curve X is connected and double covers B. Integral incidence identities v u=1-kappa=[2], u v=1-tau and inherited restricted polarization 2lambda_A yield a principal polarized isomorphism J(X)~A over F2. But a quadratic cover of P1 has at least three F4 points, whereas the target has two. Thus ramified Q requires geometric gonality >=3; #505's etale non-Jacobian exception requires >=4. Same-coordinator written checks only; no actual curve, Rust, independent reviewer or aggregate validation. Next review parity and ramified trigonal case or global cycle certificate; general realization, authorized containment/replay and both remaining high-gonality branches open; standing unchanged.


### Ramified trigonal local parity dichotomy (2026-12-08 UTC)

[Written proof and controls](session-logs/2026-12-08-jacobian-prym-ramified-trigonal.md), PR #508, proof commit a9048cf771e4a9ddc48048908779bf43ac154a7f, blob 79fbbe8bf6525b4e4b84b7bda0b8608b73fb10a0. Under #494 ramified Prym premises, a geometric cubic pencil f on Q ramified at the sole branch P of C/Q forces polarized Jacobian realization of A. Parity is the Artin-Schreier trace: local reduced simple pole at P traces into the inverse-different integral trace lattice if e>=2, including wild e=2, so parity is geometrically trivial; four-choice incidence identities and #499 descent then apply. If e=1 the parity extension instead has one branch of different 2 and genus zero; eight-choice incidence gives 2(1-tau), not the required four-choice identity. Non-Jacobian ramified trigonal exceptions must have P unramified in every geometric trigonal pencil. Exact written tame, wild and unramified local controls and incidence checks only; no actual target curve, Rust, independent review or aggregate CI. Next analyze connected parity genus-zero base change and its incidence factor; global cycle and authorized containment/replay pending. General realization open, standing unchanged.


### Connected parity: genus-gap obstruction and tetragonal Prym transport (2026-12-08 UTC)

[Written proof and controls](session-logs/2026-12-08-jacobian-prym-connected-parity.md), PR #508, proof commit d66aacfd67d0e0fef0aeb2401fa935eb43d2de3b, blob 6f3343bd518bad6af9f8f8b7bc2457225bce00b0. Under #494/#493/#508, the geometric trigonal pencil on Q descends uniquely over F2 (genus >4); in the unramified-at-P branch let b=Tr(a), B the genus-zero parity cover, D/Q the AS twist a+f^*b. Local cancellation at P; residual two distinct points contribute different 4, independent residual ramified quadratic extension contributes different 2 by conductor-discriminant and the tower formula, equal local extensions contribute zero. For geometrically connected D, the eight-choice X and complement quotient Y are connected, and signed permutation modules of weights 0,1,2,3 give g(X)=g(D)=259+r, g(Y)=g(D)-130. Integral incidence uv=2(1-tau) gives ww^dagger=2 on A; the rational irreducible 2-torsion halves and Jacobian indecomposability force embedding of A with complement dimension >=130. Thus g(X)=259 impossible (also odd J(Q)(F2) excludes connected etale D). If D geometrically split, trace zero forces rational splitting, so equal residual local fields imply C=Q x_(P1) B after normalization. Otherwise A is principally polarized-isomorphic to the Prym of X/Y with a separable degree-four pencil on Y: etale genera (261,131) for distinct residual points, ramified (260,130) for independent residual quadratic. This is not Jacobian realization; rational pullback and tetragonal alternatives remain. Exact written local, module and incidence/polarization controls only, no Rust/actual target geometry/independent reviewer/aggregate CI. Next rational parity pullback constraints or tetragonal geometry, global target cycle and authorized containment/replay. Scientific standing unchanged.

### Rational parity pullback small-field fiber gate (2026-12-08 UTC)

[Written proof and controls](session-logs/2026-12-08-jacobian-prym-parity-pullback-fibers.md), PR #508, proof commit 5acb141621f28f8c9a6797b557acafa78fd347b4, blob 9dc6fe52594dc6570a1826509e39d822c12184ce. Conditional on the rational pullback alternative of #508, three necessary F2/F4 cubic fiber profiles remain: both nonbranch rational fibers irreducible with degree-two base fiber ramified 2+1; both triple with degree-two fiber fully split; or split-parity rational fiber irreducible and inert-parity fiber ramified 2+1 with degree-two fiber fully split. Respectively (N_Q(1),N_Q(2))=(2,6),(4,10),(4,10); N_Q(3) in {14,20},{10,16},{10,16,22}. In all profiles N_C(2)=2N_Q(1)-1 and all degree-two Q places inert. Derived from exact rational base counts and inherited delta_1,delta_2,delta_3, independent of the complement's integral Weil polynomial. No actual curve or whole-branch exclusion; formal profiles only. Same-coordinator written fiber checks; no Rust, independent review or aggregate CI. Next higher-degree fibers/discriminant resolvent or geometric obstruction; both general Prym branches, actual global cycle and authorized containment/replay remain open. Standing unchanged.


### Rational parity pullback: mod-3 cubic resolvent obstruction (2026-12-08 UTC)

[Written proof and controls](session-logs/2026-12-08-jacobian-prym-cubic-resolvent-mod3.md), PR #508, parent tracking 1a6dd5a54c279c3b10b71093d7c22b80f0ebcb82. Conditional on the preceding rational parity pullback premises, the cubic discriminant sign character s and parity character chi give L_A mod 3 = L(s chi) times the missing inverse Euler factors (1-chi(Frob)T^d)(1-s(Frob)chi(Frob)T^d) at totally ramified cubic places. The reduction of the standard augmentation lattice has trivial and sign factors, with exact inertia invariants away from C3. All L_A roots mod 3 have order 1048; total cubic different 264 bounds any such place degree by 132. No missing factor can divide L_A; the possible constant s chi is separately excluded by clearing its two denominator factors. Hence no totally ramified cubic fibers, and case II of the prior three-profile gate is impossible. The connected quadratic resolvent twist H' has different 262 and genus 130, with L_H'=L_A mod 3 only (not an isogeny). Cases I/III remain; formal H' point counts (2,8)/(5,5) over F2/F4 satisfy the congruence. Same-coordinator written proof and controls only; no new computation, actual curve, independent review or aggregate CI. Next review local factor proof and test remaining cases using H' and 3-torsion. General realization, global cycle and authorized containment/replay remain open, standing unchanged.


### Resolvent 3-torsion descent and inverse cubic boundary (2026-12-08 UTC)

[Written proof and controls](session-logs/2026-12-08-jacobian-prym-resolvent-torsion.md), PR #508, proof commit 4df43e9062dc2fa890fd4d09d4eebbfd01d66a12, blob a6629be917cd6d405e9ad1ec2d479b238f9a6c27. Under the preceding conditional rational parity pullback premises, F on J(H')[3] has exact order 1048, F^524=-1; Frobenius-stable order-three lines exist over F_(2^n) iff 524|n, rational nonzero 3-torsion iff 1048|n. Thus no geometrically connected cyclic etale cubic cover of H' descends to F2 or F4 even with nonconstant deck group. A cubic pencil with discriminant H' has genus 129+r for total-ramification degree sum r, so r>=1; genus 130 requires one inert rational total value. Case III has no inert rational value and admits no such inverse cubic of genus <=130 (not an exclusion of original Q). In case I each of its two inert rational values conditionally yields a genus-130 cubic via anti-invariant cyclic tame cover of H' (localization residue lift and S3 quotient), and its numerator is congruent to A mod 3; no actual H', X, isogeny, or principal polarization established. Same-coordinator written controls only; no Rust, independent review or aggregate CI. Next review cohomological descent and check integral trace/point-count constraints for these inverse cubics; case III requires studying H itself. General realization, global cycle and authorized containment/replay remain open; standing unchanged.


### Inverse cubic integral point-count exclusion (2026-12-08 UTC)

[Written proof and controls](session-logs/2026-12-08-jacobian-prym-inverse-cubic-integral-gate.md), PR #508, proof commit de19e8e6f8425a0516d2584bddf23ab3af94a7b4, blob 4f62ef896d91186e21b2c2d35e50399215aa5212. Under the preceding case I and inverse cubic certificates, every genus-130 separable cubic X with the specified discriminant H' has exactly (N_X(1),N_X(2))=(2,8) or (5,11): one inert rational total fiber gives (1,1), the other inert rational fiber a transposition (1,3), the split rational value (0,0) or (3,3), and the ramified degree-two value contributes (0,4). Both pairs pass mod 3 but force three degree-two places, versus target zero. Thus neither conditional inverse cubic can realize A even up to isogeny. Case III already excludes genus-130 inverse cubics. This does not exclude original Q, whose discriminant is H, not H', or arbitrary trigonal Jacobians. Same-coordinator written exact controls only; no Rust, actual curve, independent review or aggregate CI. Next study the original cyclic etale cubic over genus-131 H and exact twisted Artin traces, or tetragonal Prym transport; global cycle and authorized containment/replay remain open. Standing unchanged.


### Cyclic cubic closure: integral polarized 3-gluing (2026-12-08 UTC)

[Written proof and controls](session-logs/2026-12-08-jacobian-prym-cyclic-closure-gluing.md), PR #508, proof commit 66062351752ea0386b6c7db47cdf32bbeddcb20e, blob d3a2e11230460b6f55372cb22bf2ac95e68ff547. Under the original rational parity pullback and no-total-fiber premises, the S3 closure M of Q has genus 391, and N=M times_P1 B after normalization is geometrically connected etale double over M, genus 781 (equal geometric local quadratic extensions at t0). Its principal Prym P has dimension 390. Pullback from H' and two conjugate copies of A gives an exact F2 isogeny J(H') x A^2 -> P of degree 3^260 with polarization matrix blocks 3lambda_H' and [[2,-1],[-1,2]] tensor lambda_A. The latter follows from the three conjugate embeddings summing to zero and norm adjunction. The kernel is a graph on the full A[3], identified with (x,-x), and J(H')[3]: S3 abelianization excludes a cyclic degree-three pullback kernel on H'; maximal isotropy forces both projections bijective. The A2 block pairing on its kernel is e_3^2 by pullback of 6lambda_A, so the graph is symplectic for the ordinary principal pairings, not anti-symplectic. Stronger geometric certificate than polynomial congruence, not claimed a stricter abstract finite-field spectral gate, not an exclusion or construction of A as a Jacobian. Same-coordinator written matrix, genus, Kummer and pairing controls; characteristic-two Prym theorem source page visually checked; no Rust, actual geometry, independent review or aggregate CI. Next independent review of graph/pairing and local etaleness, then theta/equivariant norm constraints on the glued Prym; cases I/III, global cycle and authorized containment/replay remain open. Scientific standing unchanged.


### Equivariant norm and fixed theta slice (2026-12-08 UTC)

[Written proof and controls](session-logs/2026-12-08-jacobian-prym-equivariant-theta.md), PR #508, proof commit e51091832c9194ba00f31a39694ad23b2886ea8b, blob e452225f096efda9fdace05a0177336c92f20eaf. Under the prior cyclic-closure gluing premises, the 3-cycle r has scheme-theoretic fixed locus exactly J(H') in P (connected), and the norm sum is v v^dagger with connected kernel im(r-1)=A^2. This follows from R-I kernel (x,-x) and full graph gluing, not abstract spectral information alone. On the intermediate D=N/<r> of genus 261, D/H is etale double, D/H' degree two of different 4, N/D etale cyclic cubic with nontrivial eta pulled from H. For norm-canonical L0 on D and L_x=L0 tensor p^*x (x in J(H')), h0(N,c^*L_x)=h0(D,L_x)+2h0(D,L_x tensor eta) by projection formula and Serre duality. On a noncontained slice the ordinary Jacobian theta divisor of N restricts as E0+2E+, each E_i class 2Theta_H'; the two nontrivial character determinant divisors coincide including multiplicities. If any factor vanishes identically, the slice is contained instead. No unproved characteristic-two scheme theta-square assertion used. Same-coordinator written fixed-scheme, norm, pairing, etaleness and determinant controls only, no Rust, actual curve, independent review or aggregate CI. Next determine containment/properness and compare proper divisor to justified characteristic-two Prym theta geometry; cases I/III, global cycle and authorized containment/replay open. No new general exclusion or construction; standing unchanged.


### Explicit fixed theta slices in characteristic two (2026-12-08 UTC)

[Written proof and controls](session-logs/2026-12-08-jacobian-prym-theta-slice-branches.md), PR #508, proof 0276324863606ff430a35ca72d1d32ecb7a57b8b, blob 671360cee11677cfc825c0723b4d601e4fc8a628. Under cyclic closure premises, the geometric norm-canonical fixed translate from L0=p^*G^65 is contained in ordinary theta_N (degree 130 on H' forces a section). Shift by R1-R2 at the two p-ramification points to a distinct component; rewrite as p^*(T tensor x)(R1+R2) with deg T=129. The simple-pole AS generator gives p_*O(R1+R2)=O^2 exactly, so E0=2Theta_T as Cartier divisors. The other constituent is the degree-zero determinant-trivial semistable rank-two W=p_*(O(R1+R2) tensor eta). If its generalized theta exists, theta_N on the second slice is 2(Theta_T+Theta_W); if not, this slice is contained too. Full second-slice properness remains open (Raynaud rank-two theorem char-2 applicability not yet verified; original PDF inaccessible). No odd-multiplicity obstruction from this restriction alone. Written local basis, norm descent, degree, semistability and negative controls; no Rust, actual curve, independent review or aggregate CI. Next verify characteristic-two generic vanishing for W or explicit section-free twist, then seek genuinely restrictive equivariant geometry. Cases I/III, general realization, global cycle and authorized containment/replay open; standing unchanged.


### Characteristic-two generic vanishing on both fixed theta slices (2026-12-08 UTC)

[Written proof and controls](session-logs/2026-12-08-jacobian-prym-theta-generic-vanishing.md), PR #508, proof 4f877e47eb57aec21c357534575d2d547accc534, blob e2ca7ad80f90afc4c38ca7ce7985e65e20e532ab. Recovered and visually checked Raynaud BSMF 110 (1982), pp.103,104,107–109, Prop.1.6.2 and 1.8.1: arbitrary algebraically closed characteristic, rank-two semistable generic vanishing at slope g-1. Applied to W tensor T (degree 258, rank 2, slope 129) on H': shifted slice is genuinely proper and ordinary theta_N restriction is exactly 2(Theta_T+Theta_W), class 6Theta_H'. Additional p_*O_D=O plus O(-b1-b2) lattice check and semistability of V=p_*eta (degree -2, slope -1) by adjunction and sigma-inversion give generic h0=1 on first contained slice and h0=0 on shifted slice; first is generically in the smooth locus of ordinary theta_N by cup-product differential. No Prym theta-square assumption, no F2-rational avoiding twist or actual target curve claimed. Retire the odd-multiplicity obstruction on these slices; this is a missing theorem certificate, not an exclusion of cases I/III. Written arithmetic and semistability controls, primary-source verification, no Rust, independent scientific reviewer or aggregate CI. Next study equivariant normal derivative/Gauss map of contained slice or base-independent Prym obstruction; general realization, global cycle and authorized containment/replay open; standing unchanged.

### Contained theta slice: equivariant Gauss map (2026-12-08 UTC)

[Written proof and controls](session-logs/2026-12-08-jacobian-prym-gauss-map.md), PR #508, proof e0fec08ce02440f7b518525d04e4efdffa09239e, blob 8773b8872f062fec95240347dfbb19c6306ea45d. Under inherited cyclic closure and generic-vanishing premises, f=N->H' is the degree-six composite and the ambient theta Gauss map on the contained degree-130 slice is the symmetric-power projection of the hyperelliptic pencil: image P^130 inside P(H^0(omega_N)), generically separable degree 2^130 (each distinct unramified base value permits exactly two points). The product of the unique section and its dual is the differential pullback from H^0(omega_H'(b1+b2))=H^0(G^130), dimension 131. All such forms descend under the etale N/M involution by faithfully flat descent, so the ambient theta derivative annihilates the full Prym tangent, not merely the fixed slice; no characteristic-two eigenspace argument used. The first-order obstruction is automatic, not a new exclusion or construction. Exact written RR, differential valuation, etale choice, kernel and negative controls; no Rust, actual geometry, independent review or aggregate CI. Next analyze quadratic leading term of the restricted determinant equation on the Prym normal directions and its polar form, or return to base-independent Prym obstruction. Cases I/III, general realization, global cycle and authorized containment/replay remain open; standing unchanged.


### Norm-canonical Prym quadratic residue parity (2026-12-08 UTC)

[Written proof and controls](session-logs/2026-12-08-jacobian-prym-quadratic-residue-parity.md), PR #508, proof e54571f78fe359877afb080bb511b599d7a2b2f8, blob 55a98c3d77684b311e52e9f1d76615349d1779cf. For an etale double cover in any characteristic, the norm-canonical line bundle pushes forward to a rank-two bundle with a nondegenerate canonical-valued quadratic norm. The quadratic residue space gives two maximal totally isotropic subbundles whose intersection computes sections. The determinant theta equation is locally the determinant of an alternating block of size r=h0 at the reference point, including characteristic two. Odd r forces identically zero restriction, even r a Pfaffian square up to a unit. Thus the entire dimension-390 odd Prym translate containing the first fixed slice lies in ordinary theta_N scheme-theoretically: the quadratic term and polar form on the 260-dimensional quotient vanish, indeed all restricted jets vanish. The shifted slice belongs to a proper even component. No target exclusion or construction; retire all restricted ambient theta-jet obstructions on the odd translate. Written residue, graph, determinant and matched controls only; no Rust, actual geometry, independent review or aggregate CI. Next examine the even half-divisor's equivariant linearization/singular locus or base-independent Prym geometry. Cases I/III, actual global cycle and authorized containment/replay, general realization remain open; standing unchanged.


### Even Prym half-divisor: fixed singular scheme and normal rank gate (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-even-theta-fixed-singularities.md), successor PR #509 to merged #508, proof aa46f3628ce1162942c37f7f6b31fa0089ba527e, blob a75ac9027a0b1f4b77f15ca2c6df955175635801. Under inherited cyclic-closure and even half-divisor premises, the order-three canonical theta linearization is trivial on the connected proper fixed slice B=J(H'); invariant formal parameters give exact scheme equality Sing(Xi) intersect B=Sing(Theta_T+Theta_W). The common support of both ample constituent divisors is nonempty and has dimension at least 128, hence lies in the singular scheme. At a transverse common smooth point only, h0(N,L)=4, and the 4x4 alternating Pfaffian gives a nonzero quadratic tangent cone of polar rank <=6; fixed polar rank exactly 2, normal polar rank <=4, cross matrix rank <=2 on two 130-dimensional nontrivial character spaces. Normal radical dimension >=256. This is stricter than invariance alone; no transverse point or actual target geometry established. Written controls only, no Rust, independent review or aggregate CI. Next determine shared components or transverse intersection for this particular W; then independently derive the geometric cup-product cross matrix if transverse. Cases I/III, general realization, global cycle and authorized containment/replay open, standing unchanged.


### Fixed theta incidence: strong stability of the pushed-forward bundle (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-theta-incidence-segre-bound.md), successor PR #510 to merged #509, proof d21882b8df0b167056a378ca2e357e47ca7d12e7, blob dfebf588c1478061ad8d834c6c3c3d7b60c44238. Conditional on inherited rational parity pullback and cyclic closure, any line subbundle K of W has degree <= -43: an adjoint section for deg K=-d pushes to an effective divisor E_H on genus-131 H with O(E_H)=eta_H^2((2+2d)R0), so 3E_H belongs to |6(d+1)R0|. For -1<=d<=42 all sections of this linear system are hyperelliptic pullbacks (characteristic-independent rank-two pushforward splitting), forcing E_H invariant and eta_H^2=eta_H^-2, impossible for exact order three. Thus W is geometrically stable, Segre invariant >=86, and no sections after any line twist of degree <=42. d=43 outside the proof. Shared component Theta_T of Theta_W would force Theta_W=2Theta_T by determinant linear equivalence and h0=1 of the principal theta line; split/strictly semistable explanation excluded, stable doubled theta in characteristic two not ruled out. No transverse point or cross-rank test executed. Written controls only, no actual curve, Rust, independent review or aggregate CI. Next determine whether this W has doubled theta by a char-2 fiber theorem or explicit effective degree-129 twist without sections; then transversality if disjoint components. Cases I/III, general realization, global cycle and authorized containment/replay remain open; standing unchanged.


### Effective branch-point twist interpolation (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-branch-twist-interpolation.md), PR #512 (successor to externally merged tracking-only #511), proof 4db6130160fe12170887a66d647cf43a4ecbd89e, blob 58e95d9e0ff5441fa293dd787ea503b1161db5aa. Under inherited rational parity pullback premises, f_*(eta_H(R0))=O(-a)+O(-b), 44<=a<=65, a+b=131. For its upper section E, remove distinct common ramification zeros Z; O(E-Z-i(E-Z))=eta_H^2. The noncomposite function of degree <=3 deg(E-Z) and P1 x P1 genus bound force deg(E-Z)>=44, so z<=2a-43. If r>=88 common branch values, at least d=131-2a good distinct points are available. Modify there; upper line remains saturated and splitting balances to O(-a)^2. Effective L=G^(a-1)(S') has degree129 and H0(W tensor L)=0 by projection and etale C2 trace filtration. Thus shared ordinary theta component (doubled theta) requires p-rank(H)<=87, p-rank(H')<=86. No transverse point or case exclusion; r unknown for actual cases I/III. Written controls only, no Rust, actual geometry, independent review or aggregate CI. Next bound r from cubic ramification or actual z, then transversality; general realization, global cycle and authorized containment/replay open; standing unchanged.


### Generic effective theta-twist interpolation (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-generic-twist-interpolation.md), PR #513, proof 2a92209f9aa3f7df4b9387093727de4ee63b585b, blob 5af67cb54ef0a62567a417f52288e80365988c1d. Under the inherited #512 premises, no p-rank lower bound is needed for a geometric effective L of degree 129 with H0(W tensor L)=0. Write d=131-2a; V=H0(W tensor G^(130-a)) has dimension 2d and pullback subspace U dimension d. The rational projection along the upper section s has kernel exactly U: a collinear section ratio descends to H' with poles bounded by Z'+(d-1)G, since E contains no full fibers and at t0 p has index two. The pushforward of O(Z') splits O+O(z-131); z+d-1<=87, so only base polynomials occur. The d-dimensional quotient admits d independent point evaluations with distinct base values; the d pullback polynomials then interpolate independently. Serre duality and RR give the section-free effective twist L=G^(a-1)(sum P_i). Thus ordinary and generalized theta share no component for any p-rank, strengthening #512, but their codimension-two intersection need not be transverse. Written checks only, no Rust, actual geometry, independent review or aggregate CI. Next simple vanishing/transversality and geometric cross-matrix rank; cases I/III, general realization, global cycle and authorized containment/replay open, standing unchanged.


### Smooth ordinary-theta Abel slice (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-abel-slice.md), PR #515, proof df228c3a47bb0d2475b1d46765c87054f39cecc1, blob 5430df094a762b32ca07da0c01f89fffa90e2a2b. Conditional on #513, choose general degree-128 reduced nonconjugate D0 on X=H'. Its Abel curve P -> O(D0+P) meets generalized theta in the exact degree-260 determinant divisor of evaluation H0(E) -> E_P for E=W tensor K(-D0), h0(E)=2,h1(E)=0. The earlier avoiding witness contains full fibers, so each of the 128 conjugate-collision points is avoided generically. All determinant zeros are ordinary-theta smooth; at each, h0(W(D0+P))=1 or 2. A simple zero implies both divisors smooth and transverse, hence #509 cross-rank <=2 applies. Multiple zeros on a chosen slice do not decide full transversality. Correction: varying the #513 interpolation points with G^(a-1) fixed always stays in Sing(Theta) (h0>=a>=44); that proposed test cannot establish transverse smooth intersection. Written degree, duality, determinant, saturation and DVR controls only, no actual curve, Rust, independent review or aggregate CI. Next prove a simple zero or rigorously identify forced multiplicities on this new slice. #514 externally frozen/merged tracking-only; focused #515. Cases I/III, general realization, global cycle and authorized containment/replay remain open; standing unchanged.


### Hyperelliptic norm-polynomial conormal criterion (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-evaluation-incidence.md), PR #516, proof b3a00030f1a888a91c6bbd177e156bf975cf4aa2, blob 77cfada1298ee314494d66c199e50711996d3505. Conditional on #515 and inherited geometry, at a corank-one L=O(S_X) on smooth ordinary theta let S be the unique degree-260 section divisor on D of eta(R1+R2) tensor p^*L. The hyperelliptic norm polynomial q(y) of k_*S on genus-zero B decomposes q=a(t)+y b(t), t=y^2+y, deg a<=130, deg b<=129. The generalized-theta conormal is b(t) omega by Serre duality trace of the section product; ordinary conormal is R(t) omega with R defining f'_*S_X. Intrinsic transversality iff b is not a scalar multiple of R, simple Abel determinant zero iff b does not vanish at the moving base value (homogeneous at infinity). At a finite value exactly one B-fiber meeting S suffices; unequal nonzero evaluations also suffice. Corank two cannot give simple zeros. Formal degree-260 controls show trace zero, parallel and nonparallel cases possible algebraically, not actual section divisors. No existence of a passing point, case exclusion, Rust, target geometry, independent review or aggregate CI. Next rule out support of all incidence on trace equality or corank >=2, or prove forced equality and revise the route. General realization, global cycle and authorized containment/replay remain open; cases I/III survive; standing unchanged.


### Recovered polynomial interpolation incidence (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-incidence-polynomial.md), PR #518, head db6e6661d409165deb6c8e225e5803f61150cdbd, blob cc0870d5999f30cb4bfbb728663dd4f59854f865 verified on main. Conditional on #513, a simple zero anywhere on a smooth ordered effective-divisor family transfers to smooth transverse ordinary/generalized theta and a general #515 Abel slice via multiplicity-one components of the pulled-back divisor; this corrects the scope of #515's warning. On the special interpolation family the direct-sum determinant is proportional to the pullback of P0^2 C0, residual degree 2a, away from equality diagonals (jet correction required there). If the residual basepoint-free series Bcal/A of dimension d is separable with degree e>d-1, or A has a simple unramified root, a simple noncollision zero exists. No actual passing point or case exclusion in #518. Externally merged with proof but without canonical/index checkpoint; this entry recovers it, not a duplicate new result.

### Artin–Schreier residual series degree and separability (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-residual-series.md), PR #519, proof 24ae8e3be7bb36925364d3e335ad89fa04ea68d2, blob a2eae3006264c971f30e067d7e157e0ab7477740. Under inherited #512/#513/#518 geometry, write d=131-2a and E=div(s) on H. For d>=3 the wedge series contains n H0(O(d-2)), n of degree 2a+1 defining f_*E; ratios include t, hence residual separability. If R0 not in E, a trace lift of t^(d-1) yields v/S=y t^(d-1)+r with r on H having odd pole order 2d-1 at R0. If gcd loses only one degree from n, the finite trace poles contribute <=1 at unramified values plus <=z at common ramification, giving deg(r)<=219-2a<=131, contradicting noncomposite bidegree genus bound >=132. Thus e>=d and #518 implies a transverse common smooth point conditionally. If R0 in E, exact Bcal=n0 H0(O(d-1)), deg n0=2a and e=d-1; simple unramified root of n0 remains sufficient but not established. d=1 with R0 absent remains open. Local norm basis, valuation, trace and degree checks written only; no Rust, actual curve, independent review, target dispatch or aggregate CI. Next resolve R0 membership/a=65 or derive geometric cross matrix for the passing branch. Cases I/III, general realization, global cycle and authorized containment/replay remain open, standing unchanged.


### Transverse geometric cup-product rank scope audit (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-cup-product-rank.md), PR #520, proof 18e90d3e3f6dd242eb8709974851759a12459abd, blob 51cafa6017c0e67c7353ce15619cb6c7e927e018. Independently of #509's polar-rank subtraction, the geometric first-order obstruction for the norm-canonical L is the alternating pairing a_v(s,t)=<v,s tau^*t> on ker dNm. The four sections of weights 0,0,1,2 give normal cross matrix beta1 alpha0^t + beta0 alpha1^t, hence rank <=2 automatically; rank exactly two iff both pairs are independent. For fixed sections s0,y s0 and u/s0=C+yD over k(M), the trace conormals are D omega0,C omega0; independence iff C,D are k-linearly independent. Same for w. This retires the proposed geometric cross-rank comparison as a discriminator within the assumed cyclic closure, while retaining a consistency check for independently specified ppav equations. No case exclusion or actual geometric point; #519 conditional transversality retained. Written same-coordinator Cech, trace, weights and matched matrix controls only, no Rust, independent review, target dispatch or aggregate CI. Next audit cyclic closure/gluing against an independently specified polarization invariant; do not seek rank>2 from this same cup pairing. Cases I/III, general realization, independent review, global cycle and authorized containment/replay open; standing unchanged.


### Polarized gluing local/global orbit audit (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-gluing-local-global.md), PR #521, proof 7db02e9d842171ab2bb6f7d5156c702c45bb224f, blob 7ff2498bc318c98a0cd56b6fcddd5748b6173759. For fixed hypothetical polarized A and V=J(H') of #508, P_A mod 3 has two distinct reciprocal (multiplier 2) irreducible factors of degree 130. Frobenius-equivariant symplectic graph choices form a torsor under F_(3^130)^*, exactly 3^130-1 maps. Every graph is invariant under the marked S3 (r acts trivially, s as -1 on both kernels), and yields an abstract ppav quotient. All choices are isomorphic as Frobenius/S3-equivariant polarized integral Tate modules at every prime ell !=2 by lifting the mod-3 symplectic centralizer to norm-one units of the unramified Z3[F] factors; other primes unchanged. However at least ceil((3^130-1)/3144) marked F2-isomorphism classes exist for fixed hypothetical factors: any marked isomorphism preserves the r-fixed V and im(r-1)=A^2, the latter's commuting polarized automorphisms are scalar Aut(A,lambda), of order <=262, and strong Torelli gives |Aut(V)|<=12. Not a count of unmarked ppav, actual Pryms or Jacobians, no existence assertion for H'. Retire prime-to-2 local graph comparison as an independent discriminator; next global integral Deligne/order or geometric graph condition. Written modular, pairing, lattice and matrix controls only, no Rust, independent review, target geometry or aggregate CI. Cases I/III, general realization, global cycle and authorized containment/replay remain open, standing unchanged.

### Global unpolarized gluing and endomorphism-order audit (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-global-order.md), continuation PR #521, proof 2ea104254480dbebbc3bba24b35f84c049dcefc5, blob f2d4b4a77e3297b5291fd87c45c82c6780ea24e6. For fixed hypothetical #521 factors, every two graph quotients are F2-isomorphic as unpolarized abelian varieties: lift diag(c,c^-1) on A[3]^2 in the (x,-x) kernel basis by six elementary matrices over End(A), using surjectivity of Z[F] onto the commutative mod-3 centralizer. No global unit lifting assumed. Thus in the ordinary subcase there is only one unpolarized integral Deligne module. In the inherited H' profiles (2,8)/(5,5), V is not isogenous to A with (2,2), so the full integral endomorphism order in the common rational algebra consists exactly of (a,B) with B21=0 and B11=h0^-1 a3 h0 modulo 3, in the kernel basis. It has index 3^520 in End(V) x M2(End(A)), independent of h; Rosati is the same by common pullback polarization. The marked S3 centralizer is the graph-independent fiber product of End(V) and End(A) over the mod-3 centralizer, index 3^260, without nonisogeny needed. No polarized isomorphism implied by elementary lifts. Retire unpolarized global module and common order-with-Rosati comparisons as graph discriminators. Next classify image of Q-unitary automorphisms of A^2 on K to bound unmarked polarized graph orbits, or geometric condition not determined by the common order. Written same-coordinator controls only, no Rust, actual geometry, independent review, target dispatch or aggregate CI. Cases I/III, general realization, global cycle and authorized containment/replay remain open; standing unchanged.


### Exact unmarked polarized gluing orbit count (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-unitary-orbits.md), continuation PR #521, proof f50150c8e5196357b1ae6aa77aa489eb8ff0a50d, blob b3fdc5db109242ee22bfb7a3fb5e9b2af57e6532. For fixed hypothetical factors and any integral CM endomorphism order R of A, every Q-unitary matrix on A^2 is zW with z in mu(R), W in O(Q,Z) of order 12: the diagonal equation is the sum of three conjugate-square norms, and the mean of each nonzero integral term is at least one, forcing one of x,y,x-y to vanish. Independent root directions then force common scalar up to sign. On the mod-3 kernel every W acts by sign, so the entire Q-unitary group has the same kernel action as the marked scalar group. Under the inherited nonisogeny profiles, marked and unmarked graph orbit sets coincide. Faithful reduction of finite automorphisms modulo 3 (1+3 End(T3) torsionfree) and the cyclic Frobenius symplectic centralizer imply |Aut(V)|=2 or 4, |Aut(A)|=2 or 262, with common image intersection exactly the signs. Exact number of fixed-factor abstract dimension-390 polarized F2 classes is 2(3^130-1)/(|Aut(V)||Aut(A)|), at least (3^130-1)/524. Not a count of actual Pryms, genus-130 Jacobians, or unpolarized classes. Written same-coordinator norm, Gram, mod-3 and valuation controls only; no Rust, actual geometry, independent review or aggregate CI. Next recover geometric cover or an incidence invariant varying with graph, separately verify inherited premises; cases I/III, general realization, actual global cycle and authorized containment/replay remain open, standing unchanged.

### Geometric cover-count obstruction for fixed gluing factors (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-geometric-cover-count.md), continuation PR #521, proof f38859ce6b62ef8db6cbc6d91c1bdf9d2fec059c, blob ecf340360c08087b818c39cf892d3f19b872cadc. Under #508 cyclic closure and #521 fixed-factor orbit premises, fix the genus-130 hyperelliptic resolvent H' and polarized A. For any admissible genus-131 hyperelliptic H over F2, the degree-two fiber cap through m=16 and Weil tail at T=1/2 give ln #J(H)(F2)<132 ln 2+15/4<87 ln 3, so rational 3-torsion rank <=86. Hochschild-Serre counts geometrically connected constant cyclic cubic covers over H as (3^(r+1)-3)/2, including all arithmetic twists. There are at most six parity covers B over the fixed H' pencil, each determining H by quadratic-character product; each cyclic cover then determines N/M and its unmarked polarized Prym. Thus fewer than 3^88 of the >=(3^130-1)/524 abstract fixed-factor polarized graph classes can admit this rational parity-pullback presentation, fraction <6*10^-18. Deterministic finite-set bound, not a random-model count, not a membership test for any specified graph and not a general Jacobian/Prym nonexistence result. No case exclusion. Written same-coordinator exact log, rank, torsor and character-product controls only; no Rust, actual geometry, independent review, target dispatch or aggregate CI. Next extract explicit membership or small-degree forced-splitting constraints for this torsor parameterization; review inherited premises. Cases I/III, general realization, actual global cycle and authorized containment/replay open, standing unchanged.


### Fixed-H anti-invariant cubic torsor trace filter (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-torsor-trace-filter.md), continuation PR #521, proof 8e4078e0d1a13ebd7adf353e5db73aa1b088a45a, blob 03442800786a24f181990e395d5d502b7a8fd578. Under inherited rational parity-pullback and fixed-factor premises, the rational S3 action forces the constant cubic torsor class into the minus eigenspace of the hyperelliptic involution; each geometric invariant class has exactly one anti-invariant arithmetic lift. Linear Frobenius evaluations on this r-dimensional space give exact weighted zero-indicator trace equations for a fixed H,B, with n=1,2,3 explicit forced zero/nonzero constraints in cases I/III and n<=260 sufficient for the quotient numerator given inherited genus profiles. No independence assumption: vanishing/proportional evaluation maps may reject a fixed H or weaken the rank bound. Conditional H point profiles sharpen r<=85 and fixed X permits at most two parity B; required nonzero evaluation at t+ yields <=2*3^84 fixed-factor polarized classes with this presentation, fraction <2*10^-19 of the abstract family. Deterministic conditional count, not arbitrary graph membership or general Jacobian exclusion. Same-coordinator written controls only; no Rust, target geometry, independent review or aggregate CI. Next obtain rational divisor-class evaluation rank/dependence certificate or additional exact trace equations for n>=4. Cases I/III, general realization, global cycle and authorized containment/replay remain open, standing unchanged.


### Degree-four/five torsor constraints and rational divisor-rank certificate (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-divisor-rank-filter.md), continuation PR #521, proof c850119c937b1463f643022fef90f5a43a7ee308, blob 45721da680148d51e7401a12157d836b7aede294. Under inherited rational parity-pullback and fixed-H,B premises, the one split and two inert degree-four B places require x-y-z=-1 in case I, -2 in III; three split and three inert degree-five B places require signed count difference -2 in both. Complete degree-four fixed-H table includes the both-negative split row requiring exactly one zero evaluation: proportional nonzero restrictions (or both zero) on the earlier forced-zero space reject that H even when the mod-3 trace congruence passes. Unramified class field theory identifies the normalized evaluations with [P-deg(P)R0] in J(H)(F2)/3J(H)(F2); inclusion-exclusion of column-span ranks counts exact zero patterns without independence. First 130 traces suffice by reciprocity for the specified genus/different profiles. No actual H, rank measurement, individual graph membership, or case exclusion. Written hand controls only, no Rust, independent scientific review, target dispatch or aggregate CI. Next construct a concrete H or exhibit a rational divisor relation modulo 3 forcing inconsistent zero statuses, or derive a uniform higher-degree restriction. Cases I/III, general realization, actual global cycle and authorized containment/replay remain open, standing unchanged.


### Quadratic-twist rational 3-rank ceiling (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-quadratic-twist-rank.md), continuation PR #521, proof b9cda4acdea6569f7c6893c73f6eb3c94b1a71bb, blob 67a000065176d18a4305c8ff002b9872da9dae16. Under inherited parity-pullback and local trace premises, hyperelliptic quadratic twist has the same rational 3-rank: F on J(H)[3] is a multiplier-2 similitude, so dimensions of kernels F-1 and F-2 coincide without semisimplicity; twist replaces F by -F. Odd-degree required H points give twist point-cap deficits. In case III worst degree-three row (R,I), lower degree contributions to delta_6 sum to 15, so degree-six signed difference must be -1; at least one of nine degree-six H places is nonsplit and N_H(6)<=119. Earlier degree-four/five constraints yield N_H(4)<=28 and N_H(5)>=14 in III. Exact rational zeta-series bounds give ln #J(H^tw)(F2)<92.2824<84 ln 3 in both cases, hence r<=83 rather than 85. For fixed H', A at most 2*3^82 graph classes admit this specified geometry, fraction <2*10^-20 (ninefold tighter count ceiling), not an individual membership or nonexistence result. Same-coordinator written controls only, no Rust, actual H or rank measurement, independent review, target dispatch or aggregate CI. Next concrete H or rational divisor relation modulo 3 conflicting with forced statuses; independent review, actual global cycle, authorized containment/replay, cases I/III and general realization remain open, standing unchanged.


### Exact one-point divisor 3-division certificate (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-divisor-division-certificate.md), continuation PR #521, proof f650791c21bd9342e9bb24918b500fb39dc1e585, blob 4d8632e6b174b24c2124b999e14b5758d405e8e5. Under inherited rational parity-pullback geometry, a nontrivial signed relation among distinct split-place columns is represented by effective D of degree d, replacing negative signs by conjugates. It holds modulo 3 iff div(G)=3E+i(D)-(3e+d)R0 for rational effective E away from R0 of degree e<=131. Unequal conjugate valuations mod 3 force G noncomposite; L(262R0) consists entirely of base polynomials by Riemann-Roch. Hence 3e+d>=263. In particular e>=88 for a rational split column alone, e>=87 (I) or 86 (III) for the required nonzero column modulo earlier forced zeros, and e>=84 for the degree-four both-negative rejection relation modulo earlier zeros. Exact polynomial norm A^2+hAB+fB^2=n_E^3 n_D with deg B<=floor((3e+d-263)/2), plus finite local valuation residues, gives a concrete H certificate; norm alone insufficient (conjugate control). This excludes only low-degree witnesses, not the relations themselves or either case. Same-coordinator written checks only; no actual H, executable computation, independent review, target dispatch or aggregate CI. Next obtain concrete H and exact divisor-class images or seek a uniform restriction on high-degree witnesses; cases I/III, general realization, global cycle and authorized containment/replay remain open, standing unchanged.


### Reduced norm-witness content and local certificate (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-reduced-norm-content.md), continuation PR #521, proof af8e757b0a44b4d66ba4b4157506e0f6f3152010, blob ef2b27dcb8fc753b20d629c613d6d823c3582d5e. Conditional on inherited parity-pullback geometry and the one-point 3-division criterion, remove full finite hyperelliptic fibers from E without changing its class or the relation. For the resulting reduced witness G=A+By with norm N=n_E^3 n_D, the exact monic content C=gcd(A,B)=gcd(B,N) is squarefree, the product of ramified base places in E and selected split places where E meets D (opposite i(D)); gcd(C,B/C)=1. Thus e>=ceil((263-d+2 deg C)/3), and the degree of the unramified part of E is >=ceil((132-d)/2) (60 for d=13, 66 for d=1). At the shortest previously surviving degrees e=84 for d=13 or e=88 for d=1, deg C<=1, rejecting any such witness with degree-two ramified/overlap content. Exact reduced certificate: norm and pole checks, base factorization (no inert primes, ramified exponents <=1), prescribed squarefree content and selected D orientation checks suffice; no separate local residue tests outside D. Conjugation control still prevents norm/content-only certification. Written same-coordinator proof only, no actual H, executable science, independent reviewer or aggregate CI. No relation or case exclusion; next seek forced ramified/overlap support or concrete H. Cases I/III, general realization, actual global cycle and authorized containment/replay remain open, standing unchanged.


### Ramified norm-residue support filter (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-norm-residue-filter.md), continuation PR #521, proof 05e07f869b32acbfb3fe4c2fc933003bc3c2576d, blob 7946a4011ef6e7b9372117678369d11fae35a3a7. Conditional on the preceding reduced witness, set a=f/h^2 and let s_v(b)=Tr res_v(a db/b) at all closed ramified base places including infinity. The norm of G/n is n n_D, hence s(n)=s(n_D), an exact binary linear constraint on parity of base prime multiplicities. For fixed unramified part u, finite ramified support x must solve Mx=s(n_D)+s(u); inconsistency rejects that u, and weighted minimum ramified degree combines with the previous content and e<=131 bounds. Global residue theorem leaves at most |S|-1 rows; one-branch case automatic. Hand genus-one matched support controls distinguish passing and failing same-degree candidates; no actual H or uniform case exclusion. Primary source Thomas (2005), pp.690,696 visually checked; no executable science, Rust, independent review, target dispatch or aggregate CI. Next obtain concrete H or a curve-independent restriction on actual norm-residue columns, not infer forced support from the abstract rank alone. Cases I/III, general realization, global cycle and authorized containment/replay remain open; standing unchanged.

### Exact norm-residue quotient and ramified matrix rank (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-norm-residue-scope.md), continuation PR #521, proof 8bb045d53ba3382a6d3fd204a53b4ab1777b2750, blob b104f4e49220075b94f6f2846c34a82d8cbc8d0d. Conditional on the inherited separable hyperelliptic H/F2 with rational ramified R0, the residue vector induces an isomorphism J(H)(F2)/2J(H)(F2) onto the even-sum binary hyperplane on closed ramified places S. Hasse norm theorem and the split divisor pushforward kernel prove injectivity; Hilbert 90 and invariant rational divisors give a basis of J[2] from the finite ramified primes, dimension |S|-1. Thus previous ramified matrix M has rank equal to the number of cyclic 2-primary factors of order exactly two, nullity log2(|J[4]|/|J[2]|). Matched genus-one quadratic twists with identical branch degrees realize rank zero and one. The prior support test is precisely parity-class equality, independent of unrestricted J/3J by CRT; fixed support rejection remains valid but rank alone cannot force a cubic contradiction. No new case exclusion or target geometry; retire rank-only extrapolation. Written same-coordinator proof, matched controls and primary-source Hasse norm check only; no Rust, independent review or aggregate CI. Next obtain concrete H or a genuinely cubic forced dependency, or independently review original ppav premises. Cases I/III, general realization, global cycle and authorized containment/replay open; standing unchanged.


### Exact cubic pairing evaluation via quadratic twist (2026-12-09 UTC)

[Written proof and controls](session-logs/2026-12-09-jacobian-prym-cubic-pairing-certificate.md), continuation PR #521, proof e0d57b336a13c01fc3395c42635e4928f300caf8, blob 00fde32eca3f5591c50197464ee4c6d31b9ba2a4. For the conditional genus-131 discriminant H, Kummer/Lang identifies J(H)(F2)/3 with V/(F-1)V, whose perfect Weil-pairing dual is ker(F+1) on V=J(H)[3], without semisimplicity. Reduced F4 Tate pairing on rational classes and this anti-invariant subspace is twice the normalized cubic character (additive exponents), whereas pairing with F-fixed torsion is trivial. Rational 3-torsion on H^tw gives a concrete matrix via normalized functions of divisor 3E-3eR0, 88<=e<=131, with twist norm polynomial a^2+hab+(f+h^2)b^2=n_E^3. At odd-degree split H places there is no support overlap; even-degree evaluations must include both base-changed places and unit parts if necessary. Full certified basis yields exact column dependence tests; partial basis gives only one-sided negative tests. Matched genus-one anti-invariant vs fixed torsion controls written by hand; Frey Theorem 5.14 and evaluation section page images checked. No actual H, torsion basis, rank measurement, executable science, independent review or aggregate CI. Next concrete H and certified twist torsion basis, or independent ppav review. Cases I/III, general realization, global cycle and authorized containment/replay remain open; standing unchanged.


### Fixed-form unpolarized unit orbits and polarization ambiguity (2026-12-09 UTC)

[Written audit](session-logs/2026-12-09-jacobian-fixed-form-unit-orbits.md), continuation #521, proof 70397fba984cc84bc60ad5d842bd1fbe8410c448, blob 374346750a2392917aa6b82026026f45266ddb91. Under the archived explicit positive trace form and local/saturation certificates, K has Hasse unit index two: the unit u=product_{a=1,2,4}(1-zeta_7^a*zeta_131) has u/bar(u)=-zeta_131^3, generating mu_262. The full unit ratio action is free on the inert local lines; norm-one units give the index-two subgroup. Hence the fixed-form family has exactly 147624128491311384 unpolarized F2 classes, half the 295248256982622768 polarized classes, with exactly two represented polarized classes over each unpolarized class. End(I)^*=O_{K+}^*, and the full principal-polarization quotient on each fixed I is O_{K+}^{*,+}/(O_{K+}^*)^2 under the usual Rosati criterion; the explicit u bar(u) is a nonsquare totally positive unit. Full signature quotient not computed. No assertion of exhaustive isogeny-class count, geometric inequivalence, Jacobian realization or exclusion. Same-coordinator written unit, local action and matched controls only, no Rust, actual geometry, independent reviewer or aggregate CI. Next independent unit-signature quotient certificate or polarization-sensitive geometric distinction of the pair. Cases I/III, actual H and cubic basis, global cycle, authorized containment/replay and general realization remain open, standing unchanged.

### Real-unit signature constituent decomposition (2026-12-10 UTC)

[Written proof and controls](session-logs/2026-12-10-jacobian-real-unit-signature-decomposition.md), continuation #521, proof 8cc11f0ee6026ccafe868286993c709a2d81dcf6, blob 07e3e4f08bcdb0a9f11993f4b5891db341cc8e8d. For L=K^+, M=Q(sqrt(917)), the positive-unit square quotient D_L has exactly one-dimensional C65-invariants by odd-degree norm descent and the mod-7 obstruction to norm -1 in M. The earlier nonsquare u bar(u) is invariant modulo real squares under all Galois automorphisms, hence equals the fundamental positive quadratic unit's class. Maschke and ord_5(2)=4, ord_13(2)=ord_65(2)=12 imply delta_L=dim D_L=1 mod 4. Under inherited fixed-form polarization certificates the full count per represented F2 variety is 2^delta_L, either two or at least 32, excluding 4,8,16. More exactly delta_L=delta_L10+delta_L26-1+12c (0<=c<=8), lower deficiencies in {1,5,9} and {1,13,25}. If both lower deficiencies are one, any excess forces at least 8192 polarizations. Exact integer sign formula for normed circular units from Q(zeta_917)^+ to L specified; rank 129 suffices to prove delta_L=1, smaller rank only a lower bound on full signature rank. Written norm, field, representation and matched controls, not an executed rank computation. No Rust (not installed), independent reviewer, geometry, aggregate CI or target dispatch. Next pinned Rust signature-minor check; full signature quotient, general realization, cases I/III, independent review, global cycle and authorized containment/replay remain open; no standing change.


### Cyclic signature certificate and proper-subfield ranks (2026-12-10 UTC)

[Written proof and hand controls](session-logs/2026-12-10-jacobian-unit-signature-cyclic-reduction.md), successor draft #522, proof 56b0cce808d05857ce032b56ce05d6e9a92085c1, blob fe90ffe275d16899500bb71ebf9d3f185cc8e9bb; [unexecuted Rust checker](session-logs/2026-12-10-jacobian-unit-signature-check.rs), commit 29d4eead0dc8784c75ac112b06534b7e344bcaa9. Normed circular signature span is exactly the cyclic ideal generated by (X+1)H and S, rank 129-deg gcd(H,Q^2), Q=(X^65+1)/(X+1). Rank 129 iff gcd(H mod (X^65+1),Q)=1. Exact hand interval/fold certificate gives nonzero remainders modulo irreducible Phi_5 and Phi_13; odd norm projection then proves delta_L10=delta_L26=1 (pending independent and executable reproduction). Thus delta_L=1+12c, 0<=c<=8, and conditional fixed-form principal-polarization count is two or at least 8192. Full Phi_65 gcd/rank not computed, no independent reviewer, no compiler/aggregate CI/target geometry. Next run Rust 1.85.1 checker and localize any residual Phi_65 factors; no general realization or case exclusion, standing unchanged. Cases I/III, independent review, global cycle and authorized containment/replay remain open.


### Explicit hand Euclidean signature certificate (2026-12-10 UTC)

[Written transcript](session-logs/2026-12-10-jacobian-unit-signature-hand-gcd.md), focused successor #523 to merged #522, proof commit 54478db77284ece0fa1ce6e7b07653bc167ae044, blob 37c1a06663329924bc0581aeab8a90bf38040cab. Frozen folded W=c16c9b2534559a30 and Q=1ffffffffffffffff yield a 31-step hand polynomial Euclidean transcript ending in 1. Initial erroneous scratch gcd divisible by X+1 rejected by Q(1)=1; corrected transcript checked by same coordinator. Conditional on reproduction and inherited Rosati/order premises, circular signature rank 129 implies full deficiency one, exactly two principal polarizations per represented fixed-form F2 variety. No executable rank or gcd receipt; pinned Rust absent, direct matrix and independent proof review pending. No standing change, general Jacobian realization, Cases I/III, actual geometry, global cycle and authorized containment/replay remain open. Next reproduce unchanged Rust 1.85.1 checker and transcript; then distinguish arithmetic from geometric polarization equivalence. No target dispatch.


### Prime-degree geometric polarization descent (2026-12-10 UTC)

[Written proof and controls](session-logs/2026-12-10-jacobian-geometric-polarization-descent.md), draft #523, proof 52bc4cc4d3434cee9f7d2cd86a0b4be1c09d08a1, blob 8cecf326a2a32a01268000725ffd028179b3a942. Over F_(2^131), every A in this isogeny class is isogenous to E^130 and the ordinary E has all geometric endomorphisms defined over F2. Thus all geometric Hom groups between these varieties descend to F_(2^131). The finite polarized geometric automorphism group of a represented fixed-form ppav has cardinality congruent to |Aut_F2|=2 mod131 by orbit counting; any nonempty geometric polarized isomorphism torsor has that same cardinality and hence a rational fixed point. Conditional on the inherited unit-orbit certificate, all 295248256982622768 represented arithmetic polarized classes remain geometrically distinct, including the two polarizations on each represented unpolarized class. No reliance on the still-unreproduced hand signature rank, no geometric unpolarized classification, no Jacobian exclusion or new standing. Written same-coordinator proof, prime-degree positive and necessity/composite-degree negative controls only; no Rust, independent reviewer, actual geometry or aggregate CI. Next execute unchanged Rust 1.85.1 checker and seek an actual geometric Torelli discriminator; original trace-form/local saturation independent review, cases I/III, global cycle and authorized containment/replay remain open.


### Executed full unit-signature certificate (2026-12-10 UTC)

[Execution receipt](session-logs/2026-12-10-jacobian-unit-signature-execution-receipt.md), #523, receipt 345e15f89916623f0a2041f9bfb475864f0c88c6, blob dcec781d26676607dc21d4dceb373e7efb9130d5; hosted [run 48505874703](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/48505874703), job 149011494913, head 7a45303c9790cb3d9b49fab823204b291947be7e. Unchanged Rust 1.85.1 checker blob 00a3d9f19bf1096999604580ae7cf15011ee4192, compile/run both zero; folded gcd=1, direct/cyclic rank=129, proper subfield and parity controls passed. Downloaded ZIP SHA256 034d330e1dca15ee936624d276c0f4219d7bc81de54c32b13100eb86e1e63f4e and nine CRCs verified; stdout SHA256 c33a0cd770a03c0b33bec7a692ae822b7a95b6fbbc4aab0ae8cbd663e2ea974c. Full signature deficiency exactly one by inherited upper bound; exactly two principal polarizations per represented fixed-form F2 variety conditional on inherited endomorphism-order/Rosati premises. This reproduces final gcd, not every hand transcript row, and direct/cyclic ranks share elimination. Independent scientific review, actual global cycle, authorized containment/replay, Cases I/III and general realization remain open; no target execution or aggregate CI. Next audit original local saturation and positive trace-form certificates and seek individual geometric Torelli discriminator. Standing unchanged.

### Positive trace-form existence and choice independence (2026-12-10 UTC)

[Written audit](session-logs/2026-12-10-jacobian-positive-form-choice-audit.md), draft #523, proof 7f82a03a3cd6077534d60e15383e0ce221dcc30c, blob 91e799f33b941975f35b5fd4f331fcef6483c066. A short rational Taylor bracket places arctan(sqrt(7)) strictly between 50*pi/131 and 51*pi/131, giving exactly the 80 negative indices 26..65 and 91..130. The executed rank-129 even signature span is identified with the original CM embeddings by the column permutation b -> -7b mod131, so a correcting real unit exists without trusting the archived 69-factor list, 260 expanded coefficients or high-precision signs. The same dual lattice and split/inert line family result for every correcting unit; the three saturation classes remain distinguished by the quadratic norm obstruction. Any two correcting units differ by a positive unit that is a CM unit norm (full signature quotient order two and explicit nonsquare norm); multiplication by that CM unit gives a bijection of the entire polarized families, not an equivalence of the two polarizations on an individual I. Thus abstract family existence/count no longer requires the archived choice of correcting unit, conditional on inherited Lucas/prime, CM type, rank receipt and Hasse norm premises. Does not independently bind the original matrix bytes. Written producer proof and boundary/square/nonsquare controls only; no new Rust, target geometry, independent review or aggregate CI. Next audit Lucas/prime and concrete matrix-literal binding; seek an individual geometric Torelli discriminator. Cases I/III, actual global cycle, authorized containment/replay and general realization remain open; standing unchanged.


### Exact Lucas, primality and archived local line binding (2026-12-10 UTC)

[Executed receipt and proof](session-logs/2026-12-10-jacobian-local-arithmetic-receipt.md), draft #523, proof 816a40af46b4d5426041a9c6f7970f5c3103a4e9, blob 9cadab725a10f8ba96c33a5779e855e769c7f7f0. Pinned Rust 1.85.1 source 7a89f1ce45c97ff39b6fa32642c765beb30deede replays complete N-1 factor/witness proof, trial division of 263 and 131, exact U131=38531015900842053623 and s131=-22283658519494248867. Direct cyclotomic geometric-sum idempotent, independent of producer spectral polynomial, gives exact scalars 110 and 14975904886999252 and matches all 260 archived generator residues at each prime; pivot/range and CRT give literal equality. Altered factor/witness, composite and changed-coordinate controls passed. First run 48547638477 passed arithmetic but artifact path wrong; corrected workflow only, second run 48547769213 successful, artifact 16405864905 service SHA256 f90501474a16fc5f8aa750d9bc18a4c6607ec8ba8344fd8fc9f8ea60bb9a6768, ZIP not independently checked. No new geometry or case exclusion. Lucas/N-1 and generator numerical gaps resolved; actual chosen unit expansion, m numerator and full decimal principal matrix digest binding remain next, then individual geometric Torelli discriminator. Independent scientific review, aggregate CI, actual global cycle and authorized containment/replay pending; cases I/III and general realization open, standing unchanged.


### Exact chosen-unit and trace-numerator binding (2026-12-10 UTC)

[Executed certificate and reconciliation](session-logs/2026-12-10-jacobian-unit-binding-receipt.md), draft #523, receipt adbc08470af9d9c282857fa64da344ba4b0c1f02, blob 650ab9e7c5e0163ee06c925d6b3fabde7ff69442. Independent pinned Rust 1.85.1 source c9c5708f84e567d36aa84c0a2ba50bc6fa28c139 checks the exact denominator-cleared chosen-unit product in Z[C_917] reduced to the independent 6x130 tensor basis. Each reduced coefficient difference has absolute value <2^618, so zero mod 2^640 implies exact equality. Hosted run [48570265284](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/48570265284), job 149236066291, passed 69 chosen factors, 80 signs, 260 unit coefficients, 260 m numerator coefficients by closed formula, and matched positive/negative controls. Compile/run 0; artifact 16415189503 service SHA256 2ba7b42897cf94b0fb4f2bac5ae8bfdac57316e1f2e011a53a6a127a473bab26, ZIP not independently downloaded. Reconciliation: earlier exact-H v2 receipt already binds full principal matrix SHA256 4ab7dd31504657e5ad4f180a96dbd9e5838d4cfaeb9c7fe7fccde26b988b94a4 using the identical archive blob 8b81c7415eafe7dc98d05ba4b84bd616a13b5333; no fresh matrix execution or artifact review claimed. Concrete arithmetic provenance chain strengthened. No geometric verdict, case exclusion, independent reviewer, aggregate CI or target dispatch. Next polarization-sensitive geometric Torelli discriminator or independent review of remaining Deligne/geometry premises; general realization, cases I/III, global cycle and authorized containment/replay remain open; standing unchanged.


### Geometric Jacobian automorphism rigidity by Sylow descent (2026-12-10 UTC)

[Written theorem and controls](session-logs/2026-12-10-jacobian-geometric-sylow-rigidity.md), draft #523, proof 1c362a4282afa2edeb136156083ac774cc246390, blob d340bca5d91b09b83bbce730df39969b37ab0445. For a ppav B in this ordinary class with rational polarized group {+1,-1}, all geometric endomorphisms descend over F_(2^131). Frobenius on H=Aut_geom(B,lambda)/{+1,-1} has order dividing 131 and trivial fixed subgroup (odd-order sign lifting); any Sylow has a Frobenius-stable conjugate and hence order 1 mod131. If B is a geometric nonhyperelliptic Jacobian, strong Torelli identifies H with its curve automorphism group, even for a central Serre twist. Deuring-Shafarevich bounds a 2-Sylow by 516, tame RH bounds a 3-Sylow by 1161 and larger prime Sylows by 645; none has nontrivial admissible prime-power order (263 fails the refined genus bound, 525 not prime power). Therefore H=1. Conditional class-wide obstruction by inherited lead-1 parity; in particular applies to both represented polarizations. Any noncentral exact geometric isometry, including u=1-i i^dagger from a norm-two elliptic map or 1-2e for a proper symmetric idempotent with 2e integral, rejects the individual candidate as a nonhyperelliptic Jacobian. No actual target witness, no new case exclusion or realization verdict. Primary DS and Torelli page images checked; written hand residues and matched controls only, no Rust, independent reviewer, aggregate CI or target dispatch. Next find or rule out specific integral noncentral isometry witnesses on actual quotient lattice; preserve general realization, cases I/III, actual global cycle and authorized containment/replay as open. Standing unchanged.


### Rational-source elliptic norm-two orbit obstruction (2026-12-10 UTC)

[Written theorem and controls](session-logs/2026-12-10-jacobian-elliptic-norm-two-orbit.md), #523, proof 40c1f4f3eca7b97b5a5ac22637e0604a2a85ef7c, blob dcce5543c12a08d08f6b3cf986d3ee3ae6801155. Conditional on inherited #438 geometric indecomposability, no F2-ppav B in this class admits a geometric i:E->B with i^dagger i=[2] for the original E/F2. Frobenius conjugates span the irreducible Phi_131 module; their circulant Gram has rank130, sole all-ones relation, and positive proper minors. Nonreal coefficient forces a unimodular triple and a forbidden geometric product splitting. Real Gram generates A_130 or D_130; order131 excludes D_130. A_130 determinant131 forces a descended isogeny W/E_diag->B of degree131, whose kernel must be a Frobenius-invariant line in E[131] since shift acts trivially on the one-dimensional discriminant radical. Discriminant -7 is nonsquare mod131, impossible. No assumption of maximal R-order stability or geometric freeness of B. Retire original-source norm-two witness search, not arbitrary elliptic sources or higher-rank reflections; universal negative, no individual Torelli rejection. Same-coordinator written proof and matched controls only, no new Rust, actual target witness, independent reviewer or aggregate CI. Next classify other elliptic-source isomorphism orbits or seek higher-rank integral reflection. General realization, Cases I/III, global cycle and authorized containment/replay open; standing unchanged.


### All elliptic norm-two sources and rank-one involution obstruction (2026-12-10 UTC)

[Written theorem and controls](session-logs/2026-12-10-jacobian-all-elliptic-reflections.md), draft #523, proof b6850d56d0e8e5c98bd213cc329a066a45eea515, blob d3997d2ab9d05f42ec46251a58175a0568ee3c52. Under inherited #438 geometric indecomposability and preceding original-E norm-two theorem, every elliptic map of norm two must embed its source D, descended to F_(2^131) by the geometric projector. Its conductor divides U131 (prime to 3). Ordinary j=1 is already excluded; otherwise 131 distinct j-conjugates. Composing with conjugate isogenies E->D gives an irreducible Phi131 orbit, so every proper Gram submatrix is positive definite. Offdiagonal elliptic pairings have degree <4, not 1 (distinct j) or 3 (inert prime, equal prime-to-3 order). Degree 2 forces neighboring Frobenius j-values. At least one nonzero pairing forces the consecutive triple to have diagonal 2d and adjacent squared moduli 2d^2, outer edge zero; determinant zero contradicts strict positivity. Hence all geometric elliptic norm-two maps excluded. A polarized involution with elliptic eigenspace forces restricted polarization m|2 by factoring 1-u through the inclusion and connected-kernel adjoint, so all rank-one sign involutions also excluded. No assumption of maximal order stability of B, no Jacobian exclusion or target witness. Same-coordinator written checks and matched controls only; no new Rust, independent review, target dispatch or aggregate CI. Next proper symmetric idempotents rank >=2 with twice projector integral: derive rank-two polarization-type and Galois-orbit restrictions, or other exact noncentral isometry. General realization, Cases I/III, actual global cycle and authorized containment/replay open, standing unchanged.


### Finite group algebra rigidity: all extra geometric isometries excluded (2026-12-10 UTC)

[Written theorem and matched controls](session-logs/2026-12-10-jacobian-finite-group-algebra-rigidity.md), draft #523, proof 15bf931f7a8ab4af44e9e1e8cdffe2725be636a8, blob 449455dcf071ad9ef88c0bfdac212926e44ffb87. For any target F2-ppav with rational polarized group exactly signs, geometric polarized group is also exactly signs WITHOUT assuming Jacobian realization or geometric indecomposability. On V=Hom^0_geom(E,B), a faithful 130-dimensional K0=Q(sqrt(-7))-space, Galois T has irreducible Phi131 and normalizes finite G. |G|=2 mod131 gives stable Sylows. The image algebra of a stable Sylow has at most 130 complex simple factors; T fixes each central idempotent, hence the center pointwise. An odd Sylow has nontrivial center, contradicting rational signs. For the remaining 2-group, its occurring complex character types form one Gal(K0(zeta_(2^a))/K0)-orbit by T irreducibility; orbit size t and common degree d are powers of two, with 130=t*d*m. Consequently the image algebra has K0-dimension t*d^2<=4; an order-131 action needs dimension at least 130, so T fixes the whole group. All proper rational symmetric idempotents with 2e integral (all ranks), all norm-two elliptic maps, and all extra geometric polarized isometries are impossible under rational-sign premises. The previous geometric Sylow Torelli criterion is automatic and not a discriminator; retire this witness direction. Class-wide extension remains conditional on inherited lead-1 parity, and applies to represented polarizations under rational-sign certificate. Same-coordinator written proof and controls only; no Rust, independent reviewer, actual geometry, aggregate CI or target dispatch. Next independent rational-sign/image-algebra review, then a genuinely non-automorphism theta/Abel-incidence discriminator, checking prior theta records. General realization, Cases I/III, global cycle and authorized containment/replay open, standing unchanged.


### Direct maximal-order reciprocity and rational-sign audit (2026-12-10 UTC)

[Written proof and controls](session-logs/2026-12-10-jacobian-rational-sign-reciprocity.md), draft #523, proof cfb5492c6e37e1ab11fdb24456aab8b98bf18be9, blob 8b894183d0ab51ba16eacb495156682f1a29b6f7. Alternative derivation avoids the full inherited local-order parity theorem: K/K+ unramified at all finite places by separate inertia at 7 and 131; unique inert place over 131, absolute different exponent 129, delta=sqrt(-7) valuation 0 there. For any maximal-order fractional ideal I with principal positive trace form b=delta*r, (b) I conjugate(I)=D_K^-1 forces r to have odd valuation at that one inert place and even at every other inert place (at 7 the delta valuation cancels different parity). CM-type positivity gives uniform signs at 130 real places; Hilbert reciprocity then contradicts the single finite negative norm symbol. No maximal-order ppav, and roots of unity in K are exactly mu_262 by ramification; any nonsign endomorphism unitary for Rosati would generate zeta_131, hence O_K with pi. Rational signs thus established directly for every ppav on standard Deligne/Howe premises, without Lucas/local saturation or full Bass-order theorem. Rechecked preceding finite group image-algebra argument; geometric signs follow without relying on inherited broad parity theorem. Matched ell=11 split and ell=3 inert controls, mixed-sign control, same-coordinator written review only; no new Rust, independent external reviewer, actual theta evaluation or aggregate CI. Extra-isometry discriminator remains retired; no Jacobian verdict, no standing change. Next revisit #372 theta-dual/Abel-incidence representation and seek an independent non-automorphism geometric discriminator; general realization, Cases I/III, global cycle and authorized containment/replay remain open.


### Exact pointed component Gauss degree (2026-12-10 UTC)

[Written proof and controls](session-logs/2026-12-10-jacobian-component-gauss-fiber.md), #523, proof ab13a065dc58f26e5ca0cb917bdaa6d014c772d7, blob f9e0d1124dd8fe610fb1b3555e61c6db9d72d4f2. For a smooth nonhyperelliptic genus-g>=5 curve in characteristic two, the SINGLE theta normal map on Q+W_(g-2) (and on K-P-W_(g-2)) has image the corresponding canonical hyperplane and exact separable degree binom(2g-3,g-2). Basepoint-free |K-Q| separates generic tangent vectors by uniqueness of a trigonal pencil; the residual canonical divisor is generically simple even for fixed Q. The special-subset incidence has dimension <=g-3 by Martens, separately when Q is or is not a basepoint of the moving divisor; hence every (g-2)-subset of the 2g-3 residual zeros gives a distinct smooth theta point over the good open. The subset scheme is finite etale, not merely a set count. At g=130 the degree is binom(257,128), with v_2=1; good rational fibers have exact cardinality [T^128] product(1+T^ell_j) for residual Frobenius orbit lengths ell_j, with explicit extension splitting rule. This is a componentwise degree gate, distinct from the universal combined normal criterion and the intrinsic conormal plane. Genus-three quartic, hyperelliptic, product and formal orbit controls checked in writing; Martens statement p.3 visually checked. No actual target Gauss map, degree or good fiber, Rust execution, independent reviewer or aggregate CI. Next certify single-shift generic degree or a good fiber on the actual quotient theta model with complete boundary and existing authorized containment/replay gates. General realization, cases I/III, actual global cycle and independent review remain open; standing unchanged.


### Rational Gauss-fiber ceiling including degenerate normals (2026-12-10 UTC)

[Written proof and controls](session-logs/2026-12-10-jacobian-gauss-rational-fiber-ceiling.md), draft #523, proof bdf59933652129315b3c51967700373cd35dc724, blob aa84f273542c351f612a82055c9646e3e1956314. Conditional on nonhyperelliptic rational Jacobian realization (and inherited #499 descent), EVERY F2-rational single-normal smooth-theta fiber on either pointed component has strictly fewer than 2^48 distinct rational points, even with nonreduced residual canonical divisors and special subsets. Inject into degree-128 subdivisors of degree-257 residual R; the exact multiplicity enumerator is palindromic so the central coefficient is at most half product(m_v+1). Virtual target place caps (2,0,4,4,4,10,20,26) for degrees 1..8 and a=2^(1/8) yield the hand-certified bound 2^(307/8)*3^6<2^48. Good reduced residual avoiding Q has <=44 orbits, hence <=binom(44,22) rational points by antichain counting; unique 44-orbit formal profile specified. Full distinct geometric fiber cardinality forces reduced residual and nonspecial subsets, not avoidance of Q; even with Q the 44-orbit bound holds. No fully split full-cardinality fiber over extension degrees 1..8. A certified rational smooth-domain lower bound >=2^48 suffices for rejection without boundary completion, unlike a generic degree mismatch. Written matched controls only; no actual fiber, Rust, independent review, aggregate CI or target dispatch. Next actual quotient single-normal rational fiber lower bound or full-boundary degree certificate under existing containment/replay gates. General realization, cases I/III, actual global cycle and independent review remain open; standing unchanged.

### Pointwise Frobenius orbit-degree obstruction (2026-12-10 UTC)

[Written proof and controls](session-logs/2026-12-10-jacobian-gauss-orbit-degree-obstruction.md), draft #523, proof f93c4acffe13e0ce86255a5e93e18161421fde95, blob 3d92dcbf01b7cf82e5ee4e40f14b069065764e24. Conditional on Jacobian realization and inherited rational descent, for ANY rational single-normal smooth-theta fiber on a pointed component, over k=F_(2^m), the unique effective divisor gives a Frobenius-equivariant injection into degree-128 subdivisors of a degree-257 residual divisor, even at bad normals. Any observed exact point periods r_i have prime-power weight w(lcm r_i)=sum_(p) p^v_p <=257; a certified prime power >257 or incompatible collection rejects without boundary completion. Over F2 equality w=257 with required factor 2 is impossible since there are no degree-two places. If one observed point has period divisible by a prime 129<p<=257, all smooth-domain points have periods divisible by p, since the unique p-cycle must be partially selected; for p=257 all exact periods are 257. Thus e.g. one rational and one degree-131 point sharing a rational normal suffice for individual rejection. Field-degree certificates can use F^e L=L and F^(e/p)L!=L, with no full fiber or good-open requirement; actual quotient coordinate, component and smoothness binding still required. Written matched controls only; no new scientific computation, actual point, independent reviewer or aggregate CI. Next certify actual quotient Frobenius point/normal interface and seek one or two witnesses under existing containment/replay gates. General realization, cases I/III, global cycle and independent review open, standing unchanged.


### Full-theta prime-power witness and exact odd-frame Frobenius interface (2026-12-11 UTC)

[Written proof and controls](session-logs/2026-12-11-jacobian-full-theta-frobenius-interface.md), draft #523, proof bb014b054d7a22b4f56d81ff35ade3a2ae4a0318, blob 6d75fac42dfa546f038a752cd4bf1632ce6be3c2. Under inherited #499 rational descent, a smooth FULL-theta rational normal fiber injects equivariantly into degree-129 subdivisors of a degree-258 canonical divisor. No component, rational shift or complete boundary needed. The previous prime-power weight bound becomes <=258. If one point has a prime-power period factor q=p^a>129 (q<=258), the residual support contains a unique q-cycle; every other period r requires a multiple of q/gcd(q,r) in [q-129,129]. In particular p divides every period, and q=243 forces 27|r; q=256 need not force 256|r. A rational point and a point with any prime-power factor >129 in the same full smooth-theta normal fiber suffice for rejection. On the actual odd etale frame f, set n=lcm d_i, h=diag(n/d_i) f^dagger, N_e=h f^(sigma^e). For [n]v=sigma^e u, descended equality iff N_e v-u in ker f, independent of division lift; normal rationality iff [sigma(alpha)]=[alpha dN_1] in a fixed invariant coframe. These are exact conditional interfaces, not actual evaluated target maps; applying h alone can lose torsion. Written matched nonrational frame, kernel loss, jet and prime-power controls only; no new scientific computation, actual point, independent reviewer, aggregate CI or target dispatch. Next bind actual frame/kernel/section and N_e from accepted inputs, qualify nonrational descent and normal checks on a matched small control before authorized target execution. General realization, Cases I/III, global cycle and containment/replay remain open; standing unchanged.


### Division-free trace-frame Frobenius binding (2026-12-11 UTC)

[Written source audit and controls](session-logs/2026-12-11-jacobian-trace-frame-descent-binding.md), draft #523, corrected proof b04bc06b111e8a99134e15596833fc491d6be36d, blob f8f50720a45ebd49626e09e400748234e97b3885. For the represented rational principal quotient b=phi q in archived split consecutive-difference trace coordinates, the literal Frobenius block of constructor fa31f60ac18861703c82733c260043c218a03c09 is alpha C, so b^(sigma)=b C. With accepted odd frame Z over R and K0=ker b, descended equality is equivalent to C^e Z sigma^e(u)-Zu in K0, without n-division, adjoints or large frame kernel. Rational descent gives C sigma(K0)=K0, not separate C-stability (initial draft corrected). For U=dZ (alpha maps to 0), dN_1=U^-1 C_2 U; converted invariant normal row a U^-1 is rational iff [sigma(a U^-1)]=[a U^-1 C_2]. No actual accepted complete Z, elliptic-coordinate subgroup implementation, theta section/linearization or first jet established; prior H/B arithmetic receipts do not suffice. Written matched degree-three trace and coframe controls, no new scientific Rust execution, actual target witness, independent reviewer or aggregate CI. Next small actual nonrational trace-zero control and bind K0/Z/section subject to existing containment/replay gates. General realization, cases I/III and actual global cycle open, standing unchanged.


### Exact small trace quotient point controls (2026-12-11 UTC)

[Written hand qualification](session-logs/2026-12-11-jacobian-small-trace-point-control.md), draft #523, proof e7e67607a7de7635b293735eeb7126803294acf1, blob ac01ff037ed19b921004e1195803f09ef2b5ba99. Degree-three trace kernel of E: y^2+xy=x^3+x^2+1 over F2 with t^3+t+1=0, Q=(t+1,t+1) of order seven, s(Q)=4Q. Two distinct semilinear-stable kernels K=<(Q,3Q)> and K'=<(Q,5Q)> have identical order; for odd unimodular coordinate frame Z and u=(Q,Q), C Z s(u)-Zu=(Q,3Q). Nonzero quotient coset is rational for K, not K'; inverse shift swaps the outcome, and annihilation is insufficient. Direct tuple rotation matches forward shift. Rational source point (T,0) has exact descended period three for either kernel. Explicit F8 covector passes binary normal transport and matched F2 covector fails. No principal polarization claimed on these toy quotients; frame is a coordinate control, not accepted orthogonal frame; no theta first jet, executable Rust, independent reviewer, target witness or aggregate CI. Next pinned Rust replay of fixed hand instance and exact subgroup tests, then actual accepted Z/K0/section binding under inherited containment/replay gates. General realization, cases I/III and actual global cycle open; standing unchanged.

### Executed small trace quotient replay (2026-12-11 UTC)

[Executed Rust receipt](session-logs/2026-12-11-jacobian-small-trace-replay.md), draft #523, receipt 3bd6fa7550746236eee5a49e16ad971c8a052540 blob 5bd0e69b357a9b5cdc7c907c02b4136bc42864b3, source 3a56ccb11df66a842fe43411f065af7b6274fc63 blob 515141272bca102da2c1bee92f430799e3f26d38. Fixed hand F8 inputs unchanged. Pinned Rust 1.85.1 runner [48706372035](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/48706372035) completed success; archive 16484142115 digest sha256:61725b9ba30f74f5f085ffde1bdc94da676e1e7a8c3915e1d5304659907eeb48. All 196 split point pairs, literal seven-element subgroups, group-law triples and matched forward/inverse, wrong-kernel, source-rationality and covector checks passed. New exact count control in finite split-point images: 28 cosets each, K gives 7 fixed / 21 period-three, K' gives 1 fixed / 27 period-three; agrees with 2-primary irreducible and 7-primary eigenline argument. No claim about all geometric quotient points or ppav, accepted orthogonal Z, theta first jet, target witness, independent reviewer or aggregate CI. Artifact metadata and job logs verified, archive bytes not downloaded. Next bind actual archived K0/Z/section or identify missing serialization under existing containment/replay gates. No target dispatch; general realization, cases I/III and global cycle open, standing unchanged.


### Source-bound primary kernel coordinate certificate (2026-12-11 UTC)

[Written proof and calibration audit](session-logs/2026-12-11-jacobian-target-kernel-coordinate-certificate.md), draft #523, proof 0a5444927478237658b385940fcaceb8d6b95ea4 blob 7dd73b0638145709ebf018144c0b7abd40aae221. On the archived original quotient a=263*146505763881528721, test [a]w=0, w_p=[a/p]w and alpha C w_p=s_p w_p. With rho=alpha/s_p, every spectral tuple is uniquely determined by x_0 via x_j=(1+rho+...+rho^j)x_0. The actual selected split 263-primary line is then exactly alpha(x_0)=139 x_0; the inert primary requires e_ell(Q_ell,x_0)=1 for one nonzero calibrated Q_ell spanning the archived line, no subgroup enumeration or DLP. Actual constructor/JSON source bound; c_0=1 and d_0=3384608474162159834 extracted as exact decimal strings. At the inert place an arbitrary local R-linear comparison rotates the F_ell line even with identical scalar Frobenius, so reproducing the arithmetic numerator does not authenticate the original geometric line. One may choose a different explicitly labeled fixed-form representative, not silently substitute it for the archived one. Matched written toy recurrence and same-scalar inert wrong-line controls; no new Rust, actual calibrated point, accepted Z, theta section/jet, independent reviewer or aggregate CI. Next authenticate inert first-coordinate line (or explicitly label a new member) and qualify small inert pairing control, then bind actual accepted Z/K0/section under unchanged containment/replay. No target dispatch, general realization and standing unchanged.
