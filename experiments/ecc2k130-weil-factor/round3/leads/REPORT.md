# Round 3, remaining leads: the lead-1 proof, the `decide_ppav` re-audit, Lean, and the open-thread sweep

Session 2026-12-29, branch `claude/ecc2k130-nongalois-cover-20261229`.
Subagent slug `leads`; this is the "and all leads" half of the round-3 task.
The cover-of-`E` monodromy cases are **out of scope here** and are being handled
by a separate set of agents; nothing below touches them.

**Container constraints, recorded and not worked around.** PARI/GP, Sage and
Magma are not installed and installing them is blocked. No Lean toolchain is
present (section 3). Everything numerical below is exact integer or `Fraction`
arithmetic in pure Python, from three scripts in this directory that run to
completion:

| script | checks | output |
|---|---|---|
| `verify_lead1_arith.py` | 56 ok, 0 fail | `run_verify_lead1_arith.out` |
| `verify_places.py` | 101 ok, 0 fail | `run_verify_places.out` |
| `decide_ppav_py.py` | 55 ok, 0 fail | `run_decide_ppav_py.out` |

Shared helpers are in `arith_lib.py` (Miller–Rabin, Pollard rho, Pocklington,
Jacobi symbol, Lucas sequences, integer polynomial arithmetic).

**Status vocabulary used throughout.** *PROVED* = a complete argument is given
here or in a cited source and every step is either standard literature or
verified; *CONDITIONAL* = correct modulo a stated hypothesis or a cited result
not re-derived; *HEURISTIC* = a model estimate; *SKETCH* = an argument whose
steps are named but not carried out. Where I re-state another report's claim
without having checked it, it is marked **(recorded, not verified here)**.

---

# 1. Lead 1: the full proof of Theorems A and B

Lead 1 (`../../lead1_polarization/REPORT.md`) committed only a five-line proof
sketch; the round-2 red team's finding F2 was that no written proof exists.
This section writes it out. The derivation follows the same route as the red
team's section 3 and the `prediction-29-37` reduction, with every hypothesis
named and the numerical ingredients verified independently here.

## 1.0 Setting and standing hypotheses

* **(H1)** `ell` is an odd prime, `ell != 7`. `E/F_2 : y^2+xy = x^3+1`;
  `#E(F_2) = 4`, `t_1 = -1`, so the Frobenius `alpha` of `E` satisfies
  `alpha^2 + alpha + 2 = 0` and `Z[alpha] = O_{Q(sqrt-7)}`, `alpha*beta = 2`.
  *(verified: `verify_lead1_arith.py` §1 — the point count is done by direct
  enumeration, `#E(F_2) = 4`.)*
* **(H2)** `K = Q(zeta_ell, sqrt-7)`, degree `2(ell-1)`; `c` is complex
  conjugation; `K+ = K^c` is totally real, cyclic of degree `ell-1`, conductor
  `7*ell`. `disc K+ = 7^((ell-1)/2) * ell^(ell-2)`.
* **(H3)** `pi = alpha*zeta`, `pibar = c(pi) = beta*zeta^-1`, `pi*pibar = 2`.
  `Q(pi) = K`: indeed `pi^ell = alpha^ell` generates `Q(sqrt-7)`, hence
  `zeta = pi/alpha in Q(pi)`. So `P_A`, the characteristic polynomial of
  Frobenius on `A`, is the minimal polynomial of `pi` and is **irreducible**;
  `A` is simple of dimension `g = ell-1`.
* **(H4)** `A` is **ordinary**: the 2-adic Newton polygon of `x^2+x+2` has
  slopes 0 and 1, so of the `2(ell-1)` roots `alpha zeta^j, beta zeta^j`
  exactly half are 2-adic units. *(verified: `verify_lead1_arith.py` §6, by
  Hensel-lifting the unit root to 2-adic precision 2^199 and checking that the
  other root has valuation exactly 1.)*
* **(H5)** `v_p(U_ell) = 1` for every inert-type `p | U_ell`, where
  `U_ell = (alpha^ell - beta^ell)/(alpha - beta)` is the Lucas sequence
  `U_0=0, U_1=1, U_{k+1} = -U_k - 2U_{k-1}`. **This hypothesis is required and
  was missing from lead 1's statement** (red-team finding F3). At `ell = 131`:
  `U_131 = 38531015900842053623 = 263 * p2`, `p2 = 146505763881528721`, both
  prime and to the first power. *(verified: `verify_lead1_arith.py` §2, §3 —
  full factorisation plus recursive Pocklington certificates for 263, `p2` and
  `N = #A(F_2)`.)*

Numerical anchors verified here, independently of every earlier session:

```
#A(F_2) = P_A(1) = 680564733841876926932320129493409985129   (130 bits, prime)
U_131   = 263 * 146505763881528721                            (squarefree)
eps     = (-7/131) = -1
263 = 1 mod 131 and (-7/263) = +1      -> split type
p2  = -1 mod 131 and (-7/p2)  = -1     -> inert type
```

`P_A` was recomputed from scratch as the exact quotient
`(1 - t_131 T^131 + 2^131 T^262)/(1 + T + 2T^2)` in `Z[T]`, checked against the
Weil functional equation and against the committed `P_A.json` (261 coefficients,
identical). **PROVED / verified.**

## 1.1 The Deligne-module dictionary

**Theorem (Deligne 1969).** The category of ordinary abelian varieties over
`F_q` (`q = p^a`) is equivalent to the category of *Deligne modules*: finitely
generated free `Z`-modules `T` with an endomorphism `F` whose characteristic
polynomial is an ordinary `q`-Weil polynomial, together with `V` with `FV = q`.
The equivalence is covariant; `dim = rank/2`; `End(A_T) = End(T, F, V)`.

Specialised to our isogeny class (`K = Q(pi)` a field, `A` ordinary and simple):

> **Dictionary.** The abelian varieties in the isogeny class of `A` are, up to
> isomorphism, the lattices `T` of full rank in `K` with `pi T subseteq T` and
> `pibar T subseteq T`, i.e. the fractional `R_0`-ideals for
> `R_0 = Z[pi, pibar]`. For such a `T`,
> `End(A_T) = (T : T) = {x in K : xT subseteq T}`, an order `R` with
> `R_0 subseteq R subseteq O_K`.

*Cited, not re-derived* (Deligne, *Variétés abéliennes ordinaires sur un corps
fini*, Invent. Math. 8 (1969); the `F_p`-case suffices here, `q = 2`).

`A` itself corresponds to `T = O_K`, i.e. `End(A) = O_K` (taken from the
PR #57 / `docs/ecc2k130-weil-factor-A.md` argument — **recorded, not verified
here**).

## 1.2 Howe's polarization criterion

**Theorem (Howe 1995, Trans. AMS 347, §4).** Let `A_T` be ordinary over `F_q`
with Deligne module `T subset K`, `K` the CM algebra, and let `Phi` be the CM
type of the canonical lift. Then the polarizations of `A_T` are in bijection
with the elements `lambda in K^*` such that

1. `c(lambda) = -lambda` (`lambda` is totally imaginary),
2. `Im phi(lambda) > 0` for every `phi in Phi`,
3. the pairing `b(x,y) = Tr_{K/Q}(lambda * x * c(y))` takes integer values
   on `T`, i.e. `lambda * c(T) subseteq T^dual`, where
   `T^dual = {x in K : Tr_{K/Q}(x T) subseteq Z}`.

The degree of the polarization is `[T^dual : lambda*c(T)]`; the polarization is
**principal** iff

> **(P)**  `lambda * c(T) = T^dual`.

Condition (1) makes `b` alternating; (2) is positivity of the Riemann form;
(3)+(P) is unimodularity, equivalently `det Gram(b) = 1` on any `Z`-basis of
`T`. *Cited, not re-derived.*

Two standard reductions, both used below:

* **L1 (the CM type is induced from `Q(sqrt-7)`).** For the canonical lift,
  `Phi = {phi : v_2(phi(pi)) > 0}` for a fixed embedding `Qbar -> Qbar_2`.
  Since `phi(pi) = phi(alpha) phi(zeta)` and `zeta` is a 2-adic unit, and since
  the two 2-adic roots of `x^2+x+2` have valuations 0 and 1 (H4), membership in
  `Phi` depends only on `phi(sqrt-7)`. So
  `Phi = {phi : phi(sqrt-7) = s_0 * i*sqrt7}` for one sign `s_0`, and `Phi` is
  the CM type induced from `Q(sqrt-7)`. **PROVED** given (H4).
* **L2 (positivity is a total-definiteness condition on `K+`).** The
  `c`-antisymmetric elements of `K` are exactly `K^- = sqrt(-7) * K+`. Writing
  `lambda = sqrt(-7) * r` with `r in K+`, `Im phi(lambda) = s_0 sqrt7 * phi(r)`
  for `phi in Phi`. Hence condition (2) holds iff **`r` is totally positive
  (if `s_0 = +1`) or totally negative (if `s_0 = -1`)** — in either case `r` is
  *totally definite*. **PROVED.**
  *Note (red-team F5):* `lambda -> -lambda` exchanges the two cases, so
  "both signs were run" is not an independent check; it is the same
  computation twice.

## 1.3 The different, and the ideal that `r` must generate

Because `disc Q(zeta_ell) = ±ell^(ell-2)` and `disc Q(sqrt-7) = -7` are coprime
(`ell != 7`), `O_K = Z[zeta_ell] (x)_Z Z[alpha]` and the different is the
product of the two relative differents:

> `d_K = (sqrt-7) * (zeta - zeta^-1)^(ell-2)`,  generated by
> `dgen = sqrt-7 * (zeta - zeta^-1)^(ell-2)`, which is **totally real**
> (`c` negates each of `sqrt-7` and `zeta - zeta^-1`, and `ell-2` is odd).

*(verified at `ell = 3` exactly in `decide_ppav_py.py` §A1: `N(dgen) = 441 =
|disc K|`, `c(dgen) = dgen`, `dgen^2 = 21`, and `dgen` equals the GP formula.
The coprimality of the two discriminants, and hence the product formula, is
verified for `ell = 11,17,19,29,37,131` in `verify_places.py`.)*

Let `delta = zeta - zeta^-1`, so `delta^2 = c^2 - 4` with `c = zeta + zeta^-1 in K+`,
and `(delta) = q O_K` where `q` is the unique (totally ramified) prime of `K+`
above `ell`.

Take `T = S`, a fractional `O_K`-ideal (so `End(T) = O_K`). Then
`T^dual = (S d_K)^-1`, and **(P)** becomes

> `lambda * S * c(S) = d_K^-1`.

Substituting `lambda = sqrt-7 * r` and `d_K = (sqrt-7)(delta^(ell-2))`, and
using `(sqrt-7)^2 = (7)` and `S c(S) = N_{K/K+}(S) O_K`:

> **(P')**  `(r) = 7^-1 * (c^2-4)^(-(ell-3)/2) * q^-1 * N_{K/K+}(S)^-1`
> as ideals of `K+`.

(The exponent bookkeeping: `delta^(ell-2) = delta * (c^2-4)^((ell-3)/2)` and
`(delta) = q O_K`, so `v_q(r) = -(ell-3) - 1 = -(ell-2)`, which is **odd**.
That is exactly the statement `v_q(d_{K+}) = ell-2` is odd, verified for every
`ell` tested in `verify_lead1_arith.py` §5.)

Two consequences worth separating, because lead 1's report conflated them:

* `7` is totally positive and `c^2 - 4 < 0` at *every* real place of `K+`, so
  the factor `7^-1 (c^2-4)^(-(ell-3)/2)` is totally definite. Hence for
  `T = O_K` (i.e. `S = O_K`, the module of `A_ell` itself):
  > **`A_ell` itself is principally polarizable iff `[q] = 0` in the *narrow*
  > class group `Cl^+(K+)`.**
  This is the `prediction-29-37` refinement; it is **not** the same as "some
  module with `End = O_K` is principally polarizable", and at `ell = 29, 37`
  the two answers differ (**recorded, not verified here**).
* For general `S` the question is whether the narrow class of
  `q * N_{K/K+}(S)` can be made trivial, i.e. whether `[q]` lies in the image
  of `N_{K/K+} : Cl(K) -> Cl^+(K+)`.

## 1.4 The orders, and the local structure above `p | U_ell`

`R_0 = Z[pi,pibar]` and `O_K` differ only at the primes dividing `U_ell`. The
following classification is the one I verified combinatorially.

**L5 (prime types).** Let `p | U_ell`, `p != ell`. Then `alpha^ell = beta^ell`
in `Fbar_p`, so `beta/alpha in mu_ell`. Exactly two cases occur:

* **split type:** `p = 1 mod ell` and `(-7/p) = +1`. Then `p` splits completely
  in `K`; all `2(ell-1)` places have residue degree 1 and **every place of `K+`
  above `p` splits in `K/K+`**.
* **inert type:** `p = -1 mod ell` and `(-7/p) = -1`. Then Frobenius at `p`
  acts on `K` as complex conjugation; there are `ell-1` places of `K`, each of
  residue degree 2, each fixed by `c`; equivalently `p` splits completely in
  `K+` into `ell-1` places, **all of which are inert in `K/K+`**.

*(The dichotomy is verified exhaustively for every prime factor of `U_ell`,
`ell <= 61` and `ell = 131`: no prime of a third type occurs, and every `U_ell`
tested is squarefree — `verify_lead1_arith.py` §8. It is **not proved in
general here**; see the gap list in §1.7.)*

**L5' (gluing at an inert-type `p`).** Index the `ell-1` places of `K` above an
inert-type `p` by `i in (Z/ell)^x` (the place sending `zeta -> zeta_0^i`,
`alpha -> alpha`; the Frobenius identification is `(i,+) ~ (-i,-)`). Write
`beta/alpha = zeta_0^j`. Two places lie over the same maximal ideal of `R_0`
iff their labels are exchanged by the involution `i -> -i + j` of `Z/ell`.
Hence:

* exactly **one self-glued place `v_0`** (the fixed point `i = j/2`), at which
  `pi = pibar` and the common residue lies in `F_p` — so `R_0/m = F_p` while
  `O_K/v_0 = F_{p^2}`, local index `p`;
* exactly **one free place** (`i = j`, whose partner `0` is not a place);
* the remaining `ell-3` places in `(ell-3)/2` **glued pairs**, local index `p^2`
  each;
* total local index `p^(1 + 2*(ell-3)/2) = p^(ell-2)`.

**PROVED** (the argument above is complete) and **verified computationally** for
`(ell,p) = (17,271), (29,8641), (37,73), (37,2663), (131,p2)` in
`verify_places.py`, each time by constructing `F_{p^2} = F_p[x]/(x^2+x+2)` by
hand. At `ell = 131, p = p2`: `j = 59`, `v_0` is the place `i = 95`, the free
place is `i = 59`, and there are 64 glued pairs; the common residue of `pi` and
`pibar` at `v_0` is `lambda = 14975904886999252`, with `lambda^2 = 2 mod p2` —
this reproduces the value recorded independently in
`../round2/isogeny-evaluation/REPORT.md`.

**L5'' (local shape of the orders).** Under (H5), the local components of an
order `R_0 subseteq R subseteq O_K` at `p` are: `Z_p + p O_{v_0}` or `O_{v_0}`
at the self-glued place; `{(x,y) : x = psi(y) mod p}` or the maximal order at
each glued pair; the maximal order at the free place. All components are
monogenic, hence Gorenstein, so every such `R` is **Bass** and every Deligne
module is invertible over its own endomorphism ring. *(Taken from lead 2 and
the red team's L5 — **recorded, not verified here**. The impossibility half of
Theorem A does not use invertibility.)*

**L6 (local duality / the parity of `v(r)`).** At a place `w` of `K+` where `R`
is non-maximal with local conductor exponent 1, `R_w^dual = delta_w R_w` with
`v_w(delta_w) = -1`; at a place where `R` is maximal, `v_w` of the dual
generator is even. Consequently, for a ppav `(T, lambda = sqrt-7 r)`:

| place `w` of `K+` | `v_w(r)` | `(r, -7)_w` |
|---|---|---|
| real (`ell-1` of them) | — | `+1` if `r > 0` at `w`, `-1` if `r < 0` |
| above 2 (split in `K/K+`, since `-7 = 1 mod 8`) | any | `+1` |
| above 7 (`e = 2` in `K+`; `v_w(r)` even) | even | `+1` |
| `q` above `ell` | `-(ell-2)`, **odd** | `+1` if `q` splits, `-1` if `q` inert |
| self-glued `v_0`, `End` non-maximal there | **odd** | `-1` |
| self-glued `v_0`, `End` maximal there | even | `+1` |
| each place of a glued pair (both inert) | odd at each | `(-1)(-1) = +1` per pair |
| every place above a split-type `p` | any | `+1` (split in `K/K+`) |
| every other place, `End` maximal | even | `+1` |

*Cited from the red team's L6, with the arithmetic of the `q`-row and the
real-place row verified here.* The local symbol identity used in the inert rows
is `(r, -7)_w = (-1)^{v_w(r)}` for `w` inert (unramified quadratic) in `K/K+`
with odd residue characteristic.

## 1.5 Theorem A

> **Theorem A.** Assume (H1)–(H5). Let `(T, lambda)` be a principally polarized
> abelian variety in the isogeny class of `A_ell`, let `eps = (-7/ell)`, and let
> `n(T)` be the number of self-glued places `v_0` (one for each inert-type prime
> `p | U_ell`) at which `End(T)` is non-maximal. Then
>
> `eps * (-1)^{n(T)} = +1.`

**Proof.** By Howe (§1.2) and L2, write `lambda = sqrt(-7) * r` with `r in K+^*`
totally definite. Apply **Hilbert reciprocity** to the pair `(r, -7)` over the
totally real field `K+`:

`prod_{w of K+} (r, -7)_w = +1`,

the product being over all places of `K+`, finite and infinite (all but finitely
many factors are `+1`). Note that `K = K+(sqrt-7)`, so the symbol `(r,-7)_w`
detects exactly whether `r` is a local norm from `K`.

Now read off the factors from the table of L6:

1. **Real places.** `K` is totally imaginary and `K+` totally real, so every
   real place of `K+` ramifies in `K/K+` and `(r,-7)_w = -1` iff `r < 0` at `w`.
   Since `r` is totally definite, either all `ell-1` factors are `+1`, or all
   `ell-1` are `-1`. As `ell` is odd, `ell-1` is even, so **the real places
   contribute `+1` in total** in both cases. *(verified for every `ell` tested:
   `verify_places.py`.)*
2. **Places split in `K/K+`.** Every element is a local norm, so the factor is
   `+1`. This covers all places above `2`, all places above any split-type
   prime `p | U_ell`, and `q` when `eps = +1`.
3. **Places above 7.** `v_w(r)` is even there (L6), so the factor is `+1`.
   *(This row was omitted from lead 1's bookkeeping — red-team F4.)*
4. **The place `q` above `ell`.** `q` is inert in `K/K+` iff `(-7/ell) = -1`.
   If split, the factor is `+1 = eps`. If inert, `v_q(r) = -(ell-2)` is odd, so
   the factor is `-1 = eps`. In both cases **the factor at `q` equals `eps`**.
5. **Self-glued places `v_0` above inert-type primes.** These are inert in
   `K/K+` (L5). The factor is `-1` exactly when `End(T)` is non-maximal there,
   and `+1` when it is maximal. Total contribution `(-1)^{n(T)}`.
6. **Glued pairs above inert-type primes.** Both places of a pair are inert in
   `K/K+` and the conductor exponent is 1 at each, so each pair contributes
   `(-1)(-1) = +1`. *(This row was also omitted from lead 1's list — F4.)*
7. **Every remaining place.** `End(T)` is maximal and `v_w(r)` is even, factor
   `+1`.

Multiplying: `1 * 1 * 1 * eps * (-1)^{n(T)} * 1 * 1 = +1`. ∎

**Status: PROVED, conditional on** (a) Deligne's equivalence and Howe's
criterion as cited; (b) L5''/L6, the local duality computation, which I have
*cited* from lead 2 and the red team and verified only in the degenerate case
`ell = 3` (where there is no `U_ell` prime at all); (c) hypothesis (H5).

### Corollaries at `ell = 131`

`eps = -1` and there is exactly one inert-type prime (`p2`), hence exactly one
self-glued place `v_0`. So `n(T) in {0,1}` and Theorem A forces `n(T) = 1`:

* **(C1) No ppav in the class has `zeta_131` in its endomorphism ring.**
  If `zeta in End(T)` then `End(T) contains Z[pi, pibar, zeta]`. Since
  `pi = alpha zeta`, this ring contains `alpha`, hence contains
  `Z[zeta_131] * Z[alpha] = O_K` (the two discriminants are coprime —
  verified in `verify_places.py`). So `End(T) = O_K` is maximal everywhere,
  `n(T) = 0`, contradicting `n(T) = 1`. **PROVED** (given Theorem A).
* **(C2) `A` itself is not principally polarizable**, since `End(A) = O_K`
  gives `n = 0`. **PROVED** (given Theorem A and `End(A) = O_K`, the latter
  recorded, not verified here).
* **(C3) Every ppav in the class has `p2 | [O_K : End]`.** Immediate from
  `n(T) = 1`.
* **Consequence for the window question.** `Aut` of a ppav in the class is
  `{±1}` (lead 3), and no ppav admits an `F_2`-rational automorphism of order
  131. So the Torelli → cyclic-cover-of-`P^1` reduction, and the cover-trace
  evidence of PR #70, apply to no Jacobian in this class.

## 1.6 Theorem B, and where it is still a sketch

> **Theorem B (as asserted).** Every conjugation-stable order `R` with
> `R_0 subseteq R subseteq O_K` whose non-maximality parity satisfies
> `eps*(-1)^{n} = +1` occurs as `End(T)` of a ppav. Orders not stable under
> `c` never occur.

The *necessity* direction (non-stable orders never occur) is immediate: for a
polarized `(T,lambda)` the Rosati involution is `c`, and `End(T)` is stable
under it.

The *sufficiency* direction has three steps. The first two I can write out; the
third is the genuine remaining gap.

* **(B1) Reduction to a class-group statement.** By §1.3, a ppav with
  `End = R` exists iff some ideal class produces a totally definite `r`
  satisfying (P'); i.e. iff the narrow class of the fixed ideal
  `q * prod_{v_0 : R non-maximal} v_0` lies in the image of
  `N_{K/K+} : Cl(K) -> Cl^+(K+)`. **PROVED** modulo L5''/L6.
* **(B2) Class field theory identifies the image.** `K/K+` is unramified at
  every finite place — verified directly: the relative different is trivial,
  because `disc K / (disc K+)^2 = 1` for every `ell` tested
  (`verify_lead1_arith.py` §5, exact integer identity
  `disc K = (±ell^{ell-2})^2 * (-7)^{ell-1}` versus
  `disc K+ = 7^{(ell-1)/2} ell^{ell-2}`). It is ramified at every infinite
  place. Hence `K` is contained in the narrow Hilbert class field of `K+`, and
  by Artin reciprocity `N_{K/K+}(Cl K)` is precisely the index-2 kernel of the
  Artin map `Cl^+(K+) -> Gal(K/K+) = {±1}`. The Artin symbol of the class above
  is `eps * (-1)^n` by the same local computation as in Theorem A. So the
  parity condition is also **sufficient at the level of ideal classes**.
  **PROVED** modulo L5''/L6 and the (standard, cited) Artin reciprocity.
* **(B3) Realising the prescribed order exactly — THE GAP.** (B1)+(B2) produce
  an `S` and a totally definite `r` with the right *ideal*; one must still
  exhibit a lattice `T` whose multiplier ring is exactly `R` (not a larger
  order) and for which `lambda c(T) = T^dual` holds on the nose. The sources
  say only: *"the local unit condition can always be met. At `v_0` it is
  automatic. At a glued pair, twist the local generator by an element whose
  norm fixes a ratio in `F_p^x`. At a split pair, choose the generator at the
  conjugate component freely."* That is a **SKETCH**. I cannot fill it: it
  needs the local units of `R_w` and their norms to `K+_w` at each component
  type, and I have no way to carry out or check that computation in this
  container.
  What *is* recorded, and is strong evidence that (B3) is true: explicit
  `det Gram = 1` lattices at `ell = 11, 17, 29, 37` for every order the rule
  allows (`../round2/redteam-lead1/rt_run_3_17.out`, `rt29.out`,
  `../round2/prediction-29-37/run_construct.out`), the exhaustive
  `rt_twist.out` check that the rule agrees with method B in 256/256 orders at
  `ell = 17`, and the PR #57 explicit module at `ell = 131`. **(recorded, not
  verified here.)**

**Status of Theorem B: CONDITIONAL, with step (B3) a named sketch.**

## 1.7 Everything this proof assumes, in one list

| # | assumption | status here |
|---|---|---|
| 1 | Deligne's equivalence for ordinary AVs over `F_p` | cited literature |
| 2 | Howe 1995 §4 (polarizations ↔ `lambda`; principal ↔ `lambda c(T) = T^dual`) | cited literature |
| 3 | Hilbert reciprocity and Artin reciprocity over `K+` | cited literature |
| 4 | `End(A) = O_K` for the Weil-restriction factor `A` | recorded (PR #57 / main doc), not verified here |
| 5 | L5'' (Bass/Gorenstein local shape of the intermediate orders) | recorded (lead 2, red team), not verified here |
| 6 | L6 (local duality: `v_w(r)` parity at each component type) | recorded (red team), arithmetic of the `q` and real rows verified here |
| 7 | (H5) `v_p(U_ell) = 1` for inert-type `p` | **verified at `ell = 131` and for all `ell <= 61`**; not proved in general |
| 8 | L5 dichotomy (only split and inert types occur) | **verified** for all `ell <= 61` and `ell = 131`; not proved in general |
| 9 | the gluing count L5' | **PROVED here** and verified computationally |
| 10 | (B3) local realisation of a prescribed order | **GAP — sketch only** |

Two further remarks that the earlier reports get wrong or blur:

* The heading "every ppav is non-maximal at **one** place" in lead 1's report is
  misleading (red-team F6): Theorem A constrains only the **parity** of the
  number of non-maximal *self-glued* places. `End` may additionally be
  non-maximal at glued pairs above `p2` or at places above 263, and `n(T)`
  does not see that.
* "`End = O_K` admits a ppav" and "`A_ell` itself admits a ppav" are different
  statements (§1.3 and `prediction-29-37`). At `ell = 131` the distinction is
  moot (`A` is excluded by parity anyway), but the rule as written in lead 1
  does not decide the second question at other `ell`.

---

# 2. Re-audit of the `decide_ppav.gp` corrections

**What was claimed.** `../../lead1_polarization/decide_ppav.gp` lines 68 and 76
contain `if (sol == 0, next)` and `if (x == 0, next)`. In GP a zero column
vector compares equal to the integer `0`, so a valid all-zero solution from
`matsolvemod` is discarded. Correcting it to `type(...) == "t_INT"` changed the
counts `4/5 -> 5/5` (`ell = 11`), `43/45 -> 45/45` (`ell = 17`) and
`146/148 -> 148/148` (`ell = 19`) **without changing any existence verdict**.

GP is not available here, so I reimplemented the decision procedure in pure
Python at the smallest `ell`, and bounded what the bug could have done
everywhere else. Script: `decide_ppav_py.py`, output `run_decide_ppav_py.out`.

## 2.1 `ell = 3`: reproduced completely, by two independent routes

`ell = 3` is the sharpest available test of the bug, because `h(K) = 1`: a
single wrongly discarded zero-vector solution would have flipped the verdict
outright. The recorded corrected GP line is
`classes=1, principal=1, antisym=1, Phi-positive=0` — no ppav.

**Route A1, the Howe criterion worked out exactly in `K = Q(zeta_3, sqrt-7)`.**
Exact `Fraction` arithmetic on the `Z`-basis `1, zeta, w, zeta*w` with
`w = (1+sqrt-7)/2`:

* `O_K = Z[zeta_3] (x) Z[w]` (coprime discriminants), `disc K = 441`;
* Minkowski bound `3.1916 < 4`, and the primes of `K` above 2 and 3 have norms
  4 and 9, so **no ideal has norm 2 or 3** and `h(K) = 1` **unconditionally**
  (no GRH, unlike the GP run);
* `U_3 = -1`, so `Z[pi,pibar] = O_K` is the *only* order: at `ell = 3`,
  "`End = O_K`" is the whole isogeny class;
* `d_K = (dgen)` with `dgen = sqrt(-3)*sqrt(-7)`, `N(dgen) = 441`,
  `c(dgen) = dgen`, `dgen^2 = 21`;
* `u = (sqrt-7 - sqrt-3)/2 = w - zeta - 1` is an algebraic integer with
  `N(u) = 1` and `c(u) = -u`: so `lam0 = u/dgen` is an antisymmetric generator
  of `d_K^{-1}` — this reproduces **`antisym = 1 of 1`**, i.e. the corrected
  value, not a discarded zero vector;
* every antisymmetric generator is `lam0 * (±eps^n)` with `eps = (5+sqrt21)/2`
  the fundamental unit of `K+ = Q(sqrt21)` (fundamentality checked by exhaustive
  search over `a^2 - 21b^2 = ±4`), and `eps` is **totally positive**;
* `r = lam0/sqrt(-7)` is real, equals `(sqrt21 - 3)/42` up to sign, and has
  embeddings `-0.0376803737` and `+0.1805375165` — **mixed signs**, which
  `±eps^n` cannot repair.

> Therefore `Phi`-positive count `= 0` for `Phi_+` and for `Phi_-`:
> **no ppav at `ell = 3`**. The corrected GP line is reproduced exactly.

**Route A2, exhaustive genus-2 curves over `F_2`** (completely independent of
the number-field computation). `P_A` at `ell = 3` is `[1,-1,-1,-2,4]`; Newton's
identities give the required point counts `N_1(C) = 2`, `N_2(C) = 2`. Every
2-dimensional ppav over a field is a Jacobian or a product of elliptic curves,
and `P_A` is irreducible over `Q` (checked: no rational root, no factorisation
into two integer quadratics), so `A_3` is simple and the product case is out.
Enumerating every model `y^2 + h(x) y = f(x)` with `deg h <= 3`, `deg f <= 6`
and testing smoothness in **both** charts of `P(1,3,1)`:

```
smooth models                     : 768
distinct (N_1, N_2) realised      : 20
models with (N_1, N_2) = (2, 2)   : 0
```

768 is exactly the count recorded in lead 1's control row. The detector is
non-vacuous (20 distinct pairs realised, all obeying the Weil bound).
**Unconditional, PROVED: there is no ppav in the isogeny class at `ell = 3`,
and the zero-vector bug hid nothing there.**

## 2.2 `ell = 11, 17, 19`: **not** independently recomputed — say this loudly

**I could not reproduce the corrected counts at `ell >= 5`.** Deciding those
rows requires the class group and unit group of a number field of degree 20, 32
or 36. Computing those from scratch needs number-field index calculus; it is not
something I can write and validate in pure Python in this container, and GP is
blocked. So the corrected values `5/5`, `45/45`, `148/148` **remain GP output
that I have checked for consistency, not recomputed**.

What I *can* establish, exactly:

**(a) The recorded buggy counts are arithmetically impossible.** The set `W` of
ideal classes that work is, when non-empty, a coset of
`ker(N_{K/K+} : Cl(K) -> Cl^+(K+))` (this is the §1.6 (B2) structure). So `|W|`
is `0` or the order of a subgroup of `Cl(K)`, hence divides `h(K)`:

| `ell` | `h(K)` | recorded (buggy) | divides `h`? | corrected | divides `h`? |
|---|---|---|---|---|---|
| 11 | 5 | 4 | **no** | 5 | yes |
| 17 | 45 | 43 (also 42, 44 on reruns) | **no** | 45 | yes |
| 19 | 148 | 146 | **no** | 148 | yes |

**(b) Sharper: at `ell = 11` and `ell = 17` the corrected value is forced.**
`h(K+) = 1` (recorded, `../round2/jacobian-obstructions`), so `Cl^+(K+)` is a
2-group (`1 -> O^x/O^{x,+} -> Cl^+(K+) -> Cl(K+) -> 1`, the left term elementary
abelian 2). A homomorphism from the odd part of `Cl(K)` to a 2-group is trivial,
so `ker N` contains the whole odd part of `Cl(K)`. Since `|Cl(K)| = 5` and `45`
are **odd**, `ker N = Cl(K)` and `|W| in {0, h}`:

```
ell=11  Cl = Z/5         possible |W| : {0, 5}
ell=17  Cl = Z/15 x Z/3  possible |W| : {0, 45}
ell=19  Cl = Z/74 x Z/2  possible |W| : {0, 37, 74, 148}
```

So `5` and `45` are the **only** non-zero values the corrected code could have
produced, and the buggy `4`, `42`, `43`, `44`, `146` are all impossible.
*(This uses the GP-reported `h(K)` and `cyc`, and the recorded `h(K+) = 1`, both
GRH-conditional PARI output — a consistency argument on recorded inputs.)*

**(c) The bug mechanism, modelled exactly.** `decide_ppav_py.py` Part C
reimplements `matsolvemod` for the `1 x n` systems the script actually solves
and reproduces GP's `== 0` semantics:

```
tt = 0   -> matsolvemod = [0, 0, 0]    GP 'sol == 0' : True    solution exists : True
tt = 1   -> matsolvemod = [0, 15, 0]   GP 'sol == 0' : False   solution exists : True
```

So the discarded cases are **exactly** those where the required unit twist is
trivial:

* **antisymmetry step**: discarded iff `bnfisprincipal` happened to return a
  generator `g` that already satisfies `c(g) = -g`. Which classes those are
  depends on GP's generator choice — which is why the unfixed code returned 43,
  42 and 44 on different runs at `ell = 17` (`bugcheck_decide.out`). An
  undercount here is harmless for the verdict.
* **positivity step**: discarded iff `lambda` is **already** `Phi`-positive.
  Those cases are genuine ppavs. **So this half of the bug could in principle
  have turned a positive verdict into "none".** `bugcheck_decide.out` records
  `sign step 0` for every order at `ell = 11` and `ell = 17`, i.e. it never
  fired — but that is **recorded evidence I did not reproduce**. At `ell = 3`,
  §2.1 settles it independently and unconditionally.

## 2.3 Verdict of the re-audit

* The bug is real, and its mechanism is exactly as described. **Confirmed.**
* The corrected counts are the only values consistent with the coset structure
  at `ell = 11, 17`, and are consistent at `ell = 19`. **Confirmed structurally.**
* The verdict at `ell = 3` is confirmed **twice over, unconditionally and
  independently of GP**. The zero-vector bug hid nothing there.
* The verdicts at `ell = 5, 11, 13, 17, 19` are **not independently reproduced
  here.** The claim "no existence verdict changes" rests, for those `ell`, on
  the recorded `sign step 0` lines in `bugcheck_decide.out` plus the independent
  method-A/method-B agreement in `../round2/redteam-lead1/`. If the committed
  `.out` files in `lead1_polarization/` are ever used as evidence, note that
  **they are the pre-correction runs**; the corrected outputs live in
  `../round2/prediction-29-37/rerun_fixed_*.out`.

---

# 3. Lean formalization: status and the right first targets

## 3.1 Status in this container

```
lean  : NOT FOUND        lake : NOT FOUND
elan  : NOT FOUND        ~/.elan, /root/.elan : absent
Mathlib: no toolchain, no cache
```

`../round2/loose-ends/summary.json` records that the `elan` installer was
downloaded successfully but that running it was **DENIED by the session's
permission classifier** ("Undermining Oversight"), and that the agent did not
retry or work around it. That remains the state. **I did not attempt an
install, and did not try to work around the refusal.** Note that the sibling
`/home/user/crypto` checkout has `lakefile` files, so the *organisation* uses
Lean; this container simply has no toolchain. A future session needs the
install authorised explicitly before any of §3.2 can start.

## 3.2 Ranked formalization targets

Ranked by (value if formalized) / (effort). "Effort" assumes Mathlib as of now:
it has `ZMod`, cyclotomic polynomials, `NumberField`, `Ideal` and class groups,
quadratic reciprocity over `Z`; it does **not** have the Hilbert symbol over a
general number field, Hasse's norm theorem, Artin reciprocity, Deligne's
equivalence, Howe's criterion, or the Weil conjectures.

| rank | target | value | effort | why |
|---|---|---|---|---|
| **1** | **Round-3 Theorem 1, the point-count signature**: for `131 ∤ k`, `tr(Frob^k \| A) = -t_k` and hence `N_k(C) = 2^k+1`; `N_131 = 2^131+1-131 t_131`. | high | low | The statement is pure algebra over `Z` plus the geometric sum `Σ_{j=1}^{ell-1} zeta^{jk}` (`= -1` if `ell ∤ k`, `= ell-1` otherwise). Mathlib has everything needed. It is the engine of round-3's Theorems 2 and 3 and of filter (2e), so a machine-checked version would carry several downstream results. **Start here.** |
| **2** | **L5', the gluing count** (§1.4): the involution `i ↦ -i+j` on `ZMod ell`, restricted to the units, has exactly one fixed point, exactly one point mapping to `0`, and `(ell-3)/2` free pairs; total index exponent `ell-2`. | high | low | Pure finite group theory in `ZMod ell`; no analysis, no field theory. It is the definition of `n(T)` and the reason `n = 1` at `ell = 131`. Almost self-contained. |
| **3** | **Theorem A's reciprocity bookkeeping**, with the local symbol values of L6 taken as *hypotheses*: given a finite family of places with the stated symbols and `∏ = +1`, conclude `eps·(-1)^n = +1`. | high | low–medium | This is where the committed sketch was actually wrong-by-omission (red-team F4: the places above 7 and the maximal inert places were missing). Formalizing the finite product forces the list of places to be complete. Does **not** require Hilbert reciprocity in Mathlib — that becomes an explicit hypothesis, which is honest and is itself the right "named Lean gap". |
| **4** | **The `U_ell` prime-type dichotomy (L5)**: `p \| U_ell`, `p ≠ ell` ⟹ (`p ≡ 1 mod ell` and `(-7/p) = 1`) or (`p ≡ -1 mod ell` and `(-7/p) = -1`). | medium–high | medium | Currently only verified experimentally (all `ell ≤ 61`, and `ell = 131`). Needs `beta/alpha ∈ mu_ell` in `Fbar_p` plus a Frobenius argument; Mathlib has finite fields and cyclotomic extensions. Closing this removes a "checked, not proved" from the chain. |
| **5** | **`P_A` closed form and functional equation**: `(1 - t_ell T^ell + 2^ell T^{2ell})/(1+T+2T^2) ∈ Z[T]`, `deg = 2(ell-1)`, `a_{2(ell-1)-i} = 2^{(ell-1)-i} a_i`, `a_i = U_{i+1}` for `i ≤ ell-1`; irreducibility of `P_A` over `Q`. | medium | low (identities) / medium (irreducibility) | Foundational and used by almost everything. The polynomial identity is a clean general-`ell` induction. Irreducibility follows from `Q(pi) = K` and needs the degree computation. |
| **6** | **The `ell = 3` genus-2 exclusion** (§2.1 route A2): no smooth `y^2+hy=f` over `F_2` has `(N_1,N_2) = (2,2)`. | medium | medium | A finite decidable computation (768 models). `native_decide` makes it cheap; a kernel-checked `decide` is heavier but possible. Its value is that it is the *only* completely unconditional non-existence statement in the whole programme, so it is the natural end-to-end smoke test for the formalized pipeline. |
| **7** | **Theorem B (B2), the class-field-theory step**. | high | very high | Needs Artin reciprocity for the narrow Hilbert class field. Not in Mathlib. Do not start. |
| **8** | **Deligne's equivalence and Howe's criterion.** | highest | prohibitive | Multi-year. Formalize them as *axioms with precise statements* instead, and let targets 1–5 sit on top of those axioms. That is the realistic architecture. |

**Recommended first PR for an authorized session**: targets 1 and 2 together —
both are statements about `ZMod ell` and integer recurrences, both are the
load-bearing combinatorics of two different theorems, and neither needs any
part of Mathlib that does not exist. Target 3 next, with Hilbert reciprocity as
a stated hypothesis; that gives the project its first *named Lean gap*, which
red-team finding F2 explicitly asked for.

---

# 4. Open-threads sweep of the round-2 reports

Scope: `../round2/*/REPORT.md`. **Excluded** — anything the round-3 report has
since closed (geometrically cyclic and AGL-`U_d` monodromy at degree 131,
inertia of orders 5/10/13/26/65/130, `d = 2` types 1–2, the Artin-constituent
step (g)), and all cover-of-`E` monodromy cases (`A_131`/`S_131`, degree 263 and
other `n | 131·263·p2`, `d` even type 3, `d ∈ {10,26,130}` types 1–2), which
another set of agents owns.

| # | open thread (source) | why it is still open | cheapest next experiment |
|---|---|---|---|
| 1 | **Theorem A/B have no independently reviewed written proof** (redteam F2) | §1 above is the first full write-up, but it is this session's own work and unreviewed; (B3) is still a sketch | a separate skeptic session reads §1.5 line by line against Howe 1995 §4 and reports on step (B3) alone |
| 2 | **(B3): realising a prescribed order exactly** (lead 1 Thm B; §1.6) | the local-unit twist at glued pairs is asserted, never carried out | at `ell = 11` write out the local units of `{(x,y) : x ≡ ψ(y) mod 23}` and their norms to `K+_w` by hand — a finite `F_23`-computation, pure Python |
| 3 | **(H5) `v_p(U_ell) = 1` for inert-type `p`** (redteam F3) | no counterexample found and no proof; the rule as stated is false without it | extend the `U_ell` factorisation scan past `ell = 61` looking for a square inert-type factor; if one is found, test the refined rule (count self-glued places of *odd* conductor exponent) there |
| 4 | **The L5 type dichotomy is experimental only** (§1.4) | verified for `ell ≤ 61` and `131`, not proved | see Lean target 4; or a two-paragraph Frobenius proof reviewed by a second agent |
| 5 | **All small-`ell` class groups are GRH-conditional** (redteam caveats) | `bnfinit` was never certified | `bnfcertify` at `ell = 11, 17` — but GP is unavailable here, so this needs a session with a CAS |
| 6 | **The corrected `decide_ppav` counts at `ell ≥ 5` are GP-only** (new, §2.2) | pure Python cannot do degree-20/32/36 class groups | rerun `decide_ppav_fixed.gp` in a CAS-equipped session and commit the fresh `.out` files over the stale pre-correction ones in `lead1_polarization/` |
| 7 | **`ell = 17`, `v_0 + 3` glued pairs: no explicit lattice** (redteam caveat) | method A/B agree `W = 45`, but the lattice search hit the 28-minute cap | rerun that single case with a longer cap, or with an LLL-reduced starting basis |
| 8 | **N8: the geometric automorphism bound** (jacobian-obstructions) | the *only* remaining computable necessary condition for the window question; `Aut(A'_F̄2, λ)` is the centralizer of `δ = π^131 − π̄^131` in `O(T,Q)`, rank 260, `det = 7^130 U^260`; Plesken–Souvignier was out of budget | do not run the full automorphism group: compute the *minimum* of `Q` by LLL in dimension 260 first. If `min(Q) > 2`, `Aut = {±1}` follows cheaply and N8 is settled negatively |
| 9 | **`d_min` at `ell = 131` is only a Blichfeldt upper bound ≤ 58** (isogeny-evaluation) | no LLL was run in dimension 260 | run LLL on `L = sqrt(-7)(Z[alpha]T)^dual` with the recorded Gram; a `d_min = 1` outcome would *prove* "not a Jacobian". Same lattice as #8 — one computation serves both |
| 10 | **"changing `u` avoids `N \| deg Φ`"** (isogeny-evaluation (b)3) | argued, not proved; it is the last caveat on the transfer proposition | at `ell = 11, 17`, enumerate `u ∈ Hom(J,E)` in the recorded lattices and check whether `N ∤ deg Φ` is achievable — a finite check that would make the argument a theorem or kill it |
| 11 | **`A` as a factor of a larger Jacobian with no map to `E`** (extension-and-factor-routes (b)) | no decision procedure at all | apply round-3 Theorem 1's method to the factor case: a curve `C` with `A \| Jac(C)` has `N_k(C) = 2^k + 1 + t_k + (contribution of the complement)`; for small complements this is already a sharp sieve. Cheap, and nothing has tried it |
| 12 | **Ordinary completely decomposable Jacobians in genus 130** (jacobian-obstructions N7) | `A'` over `F_2^131` is `E_1×…×E_130`; whether an ordinary genus-130 curve can have such a Jacobian is not known to the round-2 agent | a literature pass (Ekedahl–Serre; Moonen; Oort) rather than a computation — but record the answer, because a negative result would close the window question outright |
| 13 | **The `-3697` heuristic's `#M_g(F_2)` factor** (jacobian-obstructions §2) | Lang–Weil at `q = 2, g = 130` is unjustified; `\|χ(M_130)\| ≈ 2^1000` | no cheap fix; instead calibrate the model at `g = 2,3,4` where `#M_g(F_2)` is computable exactly and report the error, which bounds how much trust the `g = 130` figure deserves |
| 14 | **`ell = 29, 37`: ideal classes `S` not enumerated** (prediction-29-37 §4) | only one working `S` was constructed per case | enumerate `Cl(K)` at `ell = 29` and count `\|W\|`; the §2.2(b) parity argument predicts `\|W\|` is `0` or a multiple of the odd part of `h(K)` — a cheap falsifiable prediction |
| 15 | **No Lean proof and no named Lean gap** (redteam F2) | no toolchain here (§3.1) | §3.2 targets 1 and 2, in an authorized session |

Two round-2 items I judge **closed** and therefore left out: red-team F7 (lead 3's
"`p2`-power degree" wording — corrected by `isogeny-evaluation` to "degree
divisible by `p2`"), and `extension-and-factor-routes` (a), the
automorphisms-over-extensions lemma, which is proved there.

---

## Caveats (agent)

* `#A(F_2)`, `U_131`, `p2` and 263 carry **recursive Pocklington certificates**
  computed here; every other primality statement in the cited reports is taken
  as recorded.
* §1.5's proof of Theorem A is **my own write-up** and is unreviewed. It depends
  on L5''/L6, which I cite from lead 2 and the round-2 red team and did **not**
  verify (I verified the place/gluing combinatorics L5' and the `q` and
  real-place rows, not the local duality computation).
* §1.6 (B3) is a **named gap**. Theorem B is CONDITIONAL on it.
* §2.2: the corrected counts at `ell = 5, 11, 13, 17, 19` are **not reproduced
  here**. Only the `ell = 3` row is independently settled, and it is settled
  unconditionally.
* The `h(K)`, `cyc` and `h(K+) = 1` inputs to §2.2(b) are GRH-conditional PARI
  output from earlier sessions.
* `End(A) = O_K` is recorded, not verified here; corollary (C2) depends on it.
* No Lean toolchain was installed and no install was attempted; the earlier
  refusal was not worked around.
* No `git` or `gh` command was run in this session. Files were written only
  under `experiments/ecc2k130-weil-factor/round3/leads/`.
* Nothing here touches the cover-of-`E` monodromy cases.
