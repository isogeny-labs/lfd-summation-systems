# N39: exact finite-place conjugation transport

## Qualified endpoint

For every field K with2!=0, shortCurve a b, nonsingular point(t,Y),
and every f in the actual standard function field, the source proves

    finitePointValuation(t,Y)(fieldConjugation f)
      = finitePointValuation(t,-Y)(f).

The finitePointValuation family is defined from the maximal ideal of the
existing PointLocalRing using N37's proved all-point DVR instance. Its
branch and nonbranch equality lemmas are definitional equalities with
branchValuation and targetValuation. No replacement carrier, abstract
local model or assumed valuation correspondence is introduced.

## Exact-source qualification

- Source: formal/ICFallDegrees/GrowthEllipticConjugationValuation.lean.
- SHA256: 1ddcd430d9163f9798937998df9b4bd64e147a8e9e542244356929b0bccf0290.
- Git blob: c006a9774f5f9a5467d9ab2729a67e6ead7907a5.
- Lean4.19.0; Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
- Final focused -o compile: exit0,19.861s.
- Fourteen exact audited declarations, no warnings; all axiom lists are
  restricted to propext,Classical.choice,Quot.sound.
- Importable olean produced. summary.json binds exact source, imports,
  manifest, command and compile log.
- No placeholders, extra axioms, native_decide or resource-limit changes.

## Proof chain and exact normalization

1. The generic uniqueness adapter takes equivalent integer-valued
   valuations and a shared element of value ofAdd(-1). N33 factors each
   nonzero f as u*pi^n with v(u)=1. Pinned IsEquiv.eq_one_iff_eq_one gives
   w(u)=1, so the shared uniformizer value makes the valuations equal.
   Zero is checked separately.
2. On the actual coordinate ring, N36's conjugation and point-evaluation
   swap show that a denominator outside one point ideal remains outside
   the opposite ideal after conjugation. The explicit localization
   witness conjugate(u)/conjugate(s) gives local-image transport.
3. N38 identifies each actual adic valuation's integers with that local
   image. Transport in both directions via N36 involutivity discharges
   pinned Valuation.isEquiv_iff_val_le_one.
4. At Y!=0, x-t is fixed and is a uniformizer at both points. At Y=0,
   y is negated and is the branch uniformizer; valuation ignores the
   sign. No positive/negative-order convention is changed.
5. The exact valuation equality follows by generic uniqueness. Applying
   it to conjugate(f) and using involutivity gives the displayed final
   orientation. All f, including0, remain in scope.

Public interfaces include finitePointValuation, its equality to both
predecessors, its actual Integers witness, coordinate-unit value, the
branch/nonbranch uniformizer values, local-ring transport and final
conjugation equality. The opposite nonsingularity proof is the named
short_nonsingular_neg adapter.

## Probe history

attempt-1.log and its source receipt retain the first full-assembly
failures: dependent point-equation rewriting across double negation,
a redundant rfl after a closed rewrite, and explicit application of
Function.Involutive laws under local valuation aliases. Repairs use the
pointEval law at the original point plus coordinate involution, a tiny
ordinary equality-transport helper for localization images, and explicit
involutive rewrites. All statements are unchanged. attempt-2.log and
final qualification pass all14audits.

## Remaining boundary

This closes exact normalized valuation transport needed to pair norm
fibers. A global finite-place product formula, finite support, divisor
height, normalized cofactor pole sum, circuit spread and FEI remain
separate obligations. Independent exact-source review is recorded in
this evidence lane. The work stream now tracks successor PR#370; the
original gate's parentPR365 reference records its historical initiation.
