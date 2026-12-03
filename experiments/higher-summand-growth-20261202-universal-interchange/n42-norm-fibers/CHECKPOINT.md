# N42: actual coordinate norm-fiber identities

## Qualified endpoint

For every field K with 2 != 0, W = shortCurve a b, a nonsingular point
(t,Y), and a nonzero element u of the actual coordinate ring, let
N = Algebra.norm K[X] u and m = N.rootMultiplicity t. The exact actual
finite-point valuations satisfy

- Y != 0: V(t,Y)(u) * V(t,-Y)(u) = ofAdd(-m).
- Y = 0: V(t,0)(u) = ofAdd(-m).

The embedding of the coordinate ring into W.FunctionField is explicit
in the Lean statements. The nonbranch formula uses both opposite
nonsingular points. The branch formula uses the single point, with no
division by 2 in K. All results are over arbitrary fields; algebraic
closure is not needed for these local identities.

## Exact-source qualification

- Source: formal/ICFallDegrees/GrowthEllipticNormFiber.lean.
- SHA256: a9ce4107d42f06de61b7c1c55c50b7b42a98350f4ea4ae6cde45f707c9e92904.
- Git blob: 9d4cd5cef12b0d25826a4c9c1b65fd3b92d9757e.
- Lean 4.19.0; Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
- Final focused -o compile: exit 0, 9.638 seconds.
- Eight exact selected declarations; no warnings or errors. Every axiom
  list is restricted to propext, Classical.choice and Quot.sound.
- Importable olean produced. summary.json binds the exact source,
  direct imports, manifest, compiler, command and compile log.
- No placeholders, added axioms, native_decide or resource-limit changes.

## Proof chain and source fidelity

1. N39's actual finitePointValuation equals the previous targetValuation
   or branchValuation definition. Transporting N40 therefore gives the
   exact polynomial value exp(-m) off the branch and exp(-2m) at it.
2. The Integers witness for the actual point localization gives
   V(u) <= 1 for every coordinate element, without a nonzero premise.
3. N36 proves u * conjugate(u) = embedded Algebra.norm K[X] u on the
   actual coordinate ring. Applying a valuation and using N39's
   conjugation transport gives the exact norm_product law, including
   u = 0. No norm-product premise is supplied by the caller.
4. The named Algebra.norm_ne_zero_iff_of_basis theorem applied to the
   actual CoordinateRing.basis derives N != 0 from u != 0. The
   nonbranch polynomial valuation then gives the two-point formula.
5. At the branch, negation fixes the point, so norm_product is V(u)^2
   = exp(-2m). The ordered group-with-zero square-injectivity theorem
   gives V(u) = exp(-m). This step uses value-group order, not a field
   characteristic cancellation or a geometric multiplicity assumption.
6. If N.eval(t) != 0, the embedded norm is a point-local unit and has
   value 1. The two conjugate coordinate values are both <= 1 and
   have product 1, forcing each to equal 1. Contraposition supplies
   the exact support restriction to roots of the actual norm.

The eight public audited laws are coordinate integrality, both unified
polynomial formulas, norm_product, norm_fiber_nonbranch,
norm_fiber_branch, norm-evaluation unit value, and support containment.
N43's actual place/fiber assembly consumes these names unchanged.

## Probe history

attempt-1.log records a broad map_mul rewrite selecting the outer
valuation and use of a private predecessor norm lemma. The repair uses
explicit congrArg of the inner algebra-map multiplication and the
public named basis-norm theorem. attempt-2.log records only a zero_le
elaboration mismatch between additive zero and the WithZero bottom;
explicitly typed bot_le supplies the order hypotheses unchanged.
attempt-3.log passes all eight audits. Both failed candidate source
files are retained with hashes verified against their source receipts.

## Remaining boundary

This module closes local coordinate norm-fiber identities and support
containment. The finite collection of all actual places, the global
coordinate and fraction product formulas, divisor height, global
normalized-cofactor estimate, circuit spread and FEI remain separate
obligations. It introduces no replacement function field, assumed norm,
abstract fiber formula, or global hypothesis that restates those goals.
Independent exact-source review is recorded in this lane. Work tracks
successor PR #370.
