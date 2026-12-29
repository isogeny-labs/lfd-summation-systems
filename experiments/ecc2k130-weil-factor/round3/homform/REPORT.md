# The E^131-Jacobian question via Hom-form and Oort constraints

PR #740, 2026-12-29. Foundations in `FOUNDATIONS.md`/`efield_collapse.py`
(verified, exit 0); literature in `LITERATURE.md` (web-sourced, labelled).

**Question.** Does a genus-131 curve `C` exist with `Jac(C) ~ E x A` over `F_2`
(equivalently `~ E^131` over `F_2-bar`), `E` the ordinary Koblitz curve
`y^2+xy=x^3+1` (CM by `O_{-7}`, maximal), `A` the 130-dim ECC2K-130 factor?
Such a `C` is a genus-131 DLP target for the challenge.

## Verdict: OPEN, and provably NOT obstructed by the tools applied. Leaning possible.

Neither the Hom-form (Hermitian-lattice) theory nor the char-2 geometry closes
the case; the char-0 finiteness theorems do not transfer; and the one family of
constructions that *does* build ordinary `E^g` Jacobians in char `p` misses our
exact parameters for a structural reason. Closing the window would require a
**new Schottky-type non-existence result specific to `E^131`**, which does not
exist in the literature. This is the same frontier rounds 1-2 reached ("no
decision procedure in dim 130/131"), now pinned precisely and shown to be a
genuine gap rather than an un-tried test.

## What the Hom-form establishes (verified)

- `Jac(C) ~ E^131` over `F_2-bar`, `E` ordinary, `End(E) = O_{-7}` maximal; the
  Frobenius order `Z[alpha^131]` has conductor exactly `U_131 = 263*p2` in
  `O_{-7}` -- the **same** `U_131` as the Kani gluing bound.
- ppavs on `E^131` <-> unimodular positive-definite Hermitian `O_{-7}`-lattices
  of rank 131 (Serre-Lauter; Kirschmer-Narbonne-Ritzenthaler-Robert
  arXiv:2004.08315). A Jacobian needs an **indecomposable** one.
- The genus of rank-131 unimodular `O_{-7}`-lattices has mass `~10^9381`, so
  indecomposable lattices are abundant: **no lattice/Hom-form obstruction.**
  Indecomposability is necessary but **not** sufficient -- the Torelli locus has
  codimension `~8000` in `A_131` (Schottky), so lattice theory cannot certify a
  Jacobian.

## Why the "bounds" do not close it

- **Char-0 CM-Jacobian finiteness (Coleman-Oort) does not transfer.** By
  Tate/Honda-Tate every ordinary abelian variety over a finite field is CM, so
  "CM Jacobian" carries none of its char-0 rigidity. de Gaay
  Fortman-Schreieder (Compositio 2025, arXiv:2401.06577) and Lu-Zuo are
  *char 0* and *very general*; our `E` is a *special CM* curve in *char 2* --
  the excluded regime. Chai-Oort: the ordinary Hecke orbit is Zariski-dense in
  char `p`. [LITERATURE.md Sub-Q2]
- **The Elkies-Howe-Ritzenthaler genus bounds are over a fixed base field.**
  "Jac `/F_2` isogenous to a product of ordinary elliptic curves `=>` genus `<=
  3`" (arXiv:1006.0822, Rem. 3.7) does **not** apply: over `F_2` our `Jac(C) ~
  E x A` has `A` **simple** of dim 130, *not* a product of elliptic curves. The
  product structure appears only over `F_{2^131}`, where EHR Cor 1.5
  (`g <= 510 q^{8 sqrt q + 3} log q`, `q = 2^131`) is astronomically
  non-binding. This base-field distinction is exactly why no genus bound bites.
  [LITERATURE.md Sub-Q1, CRITICAL]

## Ordinary E^g Jacobians exist -- but miss our parameters structurally

Bouw-Diem-Scholten, *Ordinary elliptic curves of high rank over `F_p-bar(x)`
with constant j-invariant*, arXiv:math/0305064 (2003) -- **abstract
independently verified** (authors, year, and the primitive-root statement):
a hyperelliptic curve over `F_p-bar` whose Jacobian is isogenous to a power of
one **ordinary** elliptic curve exists whenever `p` generates `(Z/ell)*/<-1>`
(conditional on Artin's primitive-root conjecture). The char-2 / Mersenne
genus-`r` pure-power form (genus 127 at `r = 127 = 2^7-1`) is [REPORTED] from
the paper body, not confirmed from the abstract.

**This mechanism is ours (Weil restriction of an elliptic curve in char 2), yet
it misses `E^131` for a structural reason:**

- BDS's primitive-root condition *does* hold for `p = 2, ell = 131` (`2` is a
  primitive root mod 131, so it generates `(Z/131)*/<-1>`, order 65). But that
  construction yields a **genus-`(ell-1)/2 = 65` curve with `Jac ~ E^65`** --
  it uses one of `alpha, beta`. Our `A` has dim `ell-1 = 130` (both), so our
  object is `E^131`, genus 131 -- a *different, larger* object.
- The char-2 *pure-power at genus `r`* form needs `r` **Mersenne** (small
  `ord_r(2)`). `131` is **not** Mersenne; the nearest is `127 = 2^7-1`
  (`ord=7`). `131` has `ord_131(2) = 130`, **maximal** -- the opposite extreme.

So `E^131` with the specific disc-`-7` `A` sits in a genuine gap between the
genus-127 Mersenne construction and the genus-65 primitive-root construction.

## Strategic reading (for the ECC2K-130 attacker)

ECC2K-130's resistance to this window attack is tied to **2 being a primitive
root mod 131**. Maximal `ord_131(2) = 130` is exactly what makes `A` a single
*simple* 130-dim factor (no decomposition to exploit) and puts the target
outside both BDS regimes. The parameter was, in effect, chosen to defeat the
cover/decomposition route. But "the known constructions miss it" is *not* "it
cannot exist": no obstruction is known, so the window remains a live -- if hard
-- research direction, not a closed door. A positive result (an explicit
genus-131 `C` with `Jac(C) ~ E x A`) would be an attack; a negative result
needs a new `E^131`-specific Schottky argument.

## Honest limits

- The BDS Mersenne/genus-127 specifics are [REPORTED] (body, one reader); the
  abstract-level primitive-root result is verified. The verdict does not depend
  on the Mersenne specifics -- only on "ordinary `E^g` Jacobians exist with no
  general obstruction," which the verified abstract supports.
- `LITERATURE.md` used WebSearch/WebFetch, not the `research-kb` MCP (absent
  from the worker's toolset); citations are to arXiv primary sources.
- Everything here is necessary-condition / existence analysis; none asserts an
  explicit `C`.
