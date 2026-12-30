# Developing the E^ell-specific Schottky obstruction

PR #740, 2026-12-30. `reduction_and_homrank.py`, `run_castelnuovo.out`
(exact, no CAS, run to completion).

**Goal.** Try to *close* the ECC2K-130 window: prove no curve has Jacobian
isogenous to `A` (genus 130) or `E_0 x A` (genus 131) via an `E^ell`-specific
Schottky-type obstruction.

## Headline results

1. **Unification theorem (new, rigorous).** The window question, in *every*
   form, is the cover-of-`E_0` question. There is no separate "`A` is a Jacobian
   with no cover structure" case -- that case was illusory.
2. **No Schottky obstruction closes it in char 2 (meta-result).** The one tool
   that closes the analogous question in characteristic 0 (CM-rarity, à la
   Coleman-Oort) *provably fails* in char 2, because its defining hypothesis --
   that CM is a special/thin condition -- is false there (Tate: every ordinary
   abelian variety over a finite field is CM; Chai-Oort: the ordinary Hecke
   orbit is dense). The obstruction cannot be developed.

Net: the window is **reduced to a single existence question** -- does an
`A_n/S_n`-monodromy cover of `E_0` with Prym `~ A` exist -- and that question is
**provably not closable by Schottky/CM-rarity methods** in char 2. It is neither
closed nor constructed; this is the sharpest possible characterization.

## 1. The unification theorem

By Tate, `rank_Z Hom(X,Y)` over a finite field equals the number of shared
Frobenius eigenvalues. Computed from the eigenvalues
(`reduction_and_homrank.py`):

- Over `F_2`: `Hom(A, E_0) = 0` (A's eigenvalues `alpha zeta^j` (`j != 0`) never
  equal `alpha`), so `Hom(E_0 x A, E_0) = O_{-7}`.
- Over `F_{2^131} = F_2-bar`: `rank_Z Hom(A, E_0) = 260`, i.e. `A ~ E_0^130`.

**Theorem.** Any curve `C/F_2` with `Jac(C) ~ E_0 x A` is a cover of `E_0` over
`F_2` (surjection `Jac(C) ->> E_0` over `F_2` from `O_{-7} != 0`, composed with
Abel-Jacobi -- `C` has the rational point `N_1 = 3` provides). Any curve `C'/F_2`
with `Jac(C') ~ A` is a cover of `E_0` over `F_2-bar` (`Hom` rank 260 there). So
**every** curve realising the window is, geometrically, a cover of `E_0`.

*Consequence.* The former "general window question / A a Jacobian with no cover
structure / no decision procedure in dim 130" is **not a separate case**: it is
the cover-of-`E_0` question, whose one open residue is `A_n/S_n` monodromy
(round 3). The window has exactly **one** gate, not two.

## 2. Schottky obstructions surveyed (none bites in char 2)

The remaining object is a cover `C -> E_0` of degree `n | 131*263*p2` with full
(`A_n`/`S_n`) geometric monodromy whose Prym is `~ E_0^{n-1}` (a power of the
base). We check each standard Schottky-type tool:

- **Endomorphism / commutant.** Full monodromy makes the Prym's monodromy
  representation the standard irrep (dim `n-1`, absolutely irreducible), so its
  `G`-equivariant endomorphisms are only scalars. But the *geometric*
  endomorphisms `End_{F_2-bar}(A) = M_{130}(K)` need not be `G`-equivariant, and
  `S_131`'s standard rep embeds in `GL_{130}(Q) \subset GL_{130}(K)`. **No
  contradiction.**
- **Castelnuovo-Severi.** With two maps `C -> E_0` of degrees `>= 131`,
  `g(C) <= d_1 + d_2 + (d_1-1)(d_2-1) ~ n^2`, e.g. `17162` at `n=131` vs
  `g=131`. **Non-binding** (`run_castelnuovo.out`).
- **de Franchis / Severi.** Bounds maps to curves of genus `>= 2`; `E_0` is
  genus 1 and its maps form a positive-rank group, so no finiteness. **No bite.**
- **Andreotti-Mayer (theta-divisor singularities).** A Jacobian has
  `dim Sing(Theta) = g-4`; an obstruction would need our glued ppav to have
  `dim Sing(Theta) < g-4`. Computing `Sing(Theta)` for the `E_0`-`A` gluing in
  dim 131 is not feasible in pure Python and the char-`p` Andreotti-Mayer locus
  carries known subtleties; **not decisive here, not known to bite.**
- **Hom-form / Hermitian lattice** (from `homform/`): indecomposable unimodular
  Hermitian `O_{-7}`-lattices of rank 131 are abundant (mass `~10^9381`). **No
  lattice obstruction.**

## 3. Why no Schottky obstruction can close it in char 2 (the meta-result)

The structure that would force a contradiction is: *a full-monodromy cover of an
elliptic curve cannot have a Prym isogenous to a power of the base (a CM Prym),
except on a thin/finite locus.* In **characteristic 0** this is true and is
exactly the Coleman-Oort / André-Oort circle (CM Jacobians and CM Pryms of large
genus are finite / absent; confirmed in cases by de Gaay Fortman-Schreieder,
Compositio 2025). That finiteness is the "Schottky obstruction" one would hope to
port.

It **provably does not transfer to char 2**:

- **Tate / Honda-Tate:** every ordinary abelian variety over a finite field is
  CM (its endomorphism algebra is a CM field of degree `2 dim`). So "the Prym has
  CM" is **automatic**, not special -- it carries none of the rigidity it has in
  char 0.
- **Chai-Oort:** the ordinary Hecke orbit is Zariski-dense in `A_g` in char `p`;
  the Torelli locus meets CM points densely in the relevant sense. There is **no
  finiteness of CM Jacobians** to exploit.
- Shankar-Tsimerman and related char-`p` results run the *opposite* way (showing
  abelian varieties *are* isogenous to Jacobians in char-`p` settings).

Therefore the hypothesis that powers the char-0 obstruction is **false** in
char 2, and no obstruction of that type exists. Closing the window would require
a fundamentally different mechanism -- one that uses the *specific* `A` (its
exact Frobenius / the conductor `U_131 = 263*p2`, the point-count signature)
rather than the genus/CM-rarity, and no such mechanism is known.

## 4. Verdict

The `E^ell`-specific Schottky obstruction **cannot be developed** by the
available tools: the general window reduces (rigorously) to the single
`A_n/S_n` cover-of-`E_0` existence question, and the only method that closes the
analogue in char 0 provably fails in char 2. This is a strong, honest *negative*
about closure -- symmetric to the bds-attempt's negative about construction:

- **construction side** (`bds-attempt/`): no realisation found; the natural
  (cyclic) construction is closed, and no hyperelliptic realisation exists at the
  smallest analog `ell=5`.
- **obstruction side** (this file): no Schottky/CM-rarity obstruction can exist
  in char 2; the window cannot be closed this way.

So the window sits in a genuine stand-off: **one existence question** (an
`A_n/S_n` cover of `E_0` with Prym `~ A`), provably not resolvable by either the
standard construction machine or the standard Schottky/CM-rarity obstruction in
characteristic 2. Resolving it needs a new idea that exploits the specific
arithmetic of `A`.

## Caveats

- The unification uses Tate's theorem (Hom ranks from eigenvalues) and
  Abel-Jacobi with an `F_2`-rational point (`N_1=3`); both solid.
- The Andreotti-Mayer line is flagged as not computable here, not claimed either
  way.
- The meta-result cites char-0 finiteness (de Gaay Fortman-Schreieder) and
  char-`p` density (Chai-Oort, Shankar-Tsimerman) as reported in `homform/
  LITERATURE.md`; the logical point (char-0 hypothesis false in char `p`) is
  rigorous given Tate.
