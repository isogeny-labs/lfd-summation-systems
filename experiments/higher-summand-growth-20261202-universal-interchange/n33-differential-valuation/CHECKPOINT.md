# N33: local differential valuation qualification

## Qualified statements

For a derivation D on a field F, an integer-valued multiplicative
valuation v, and an actual uniformizer pi with v(pi)=ofAdd(-1), the
explicit hypothesis that D preserves the valuation ring implies

    v(D f) <= ofAdd(1) * v(f),
    v(D^n f) <= ofAdd(n) * v(f),
    v(D^n f/f) <= ofAdd(n).

All f are included, including zero. Separately, for an arbitrary linearly
ordered commutative value group with zero, preservation of the valuation
ring gives v(D^n f)<=1 whenever v(f)<=1. If v(f)=1, the normalized entries
D^n(f)/f also have value at most1. No uniformizer is needed for that
stronger unit-input statement.

## Exact-source qualification

- Source: formal/ICFallDegrees/DifferentialValuation.lean.
- SHA256: cc8a36e4dc8669dbf972790df7a7d9814ed39dcec522d431223dd4e358ccfdfb.
- Git blob: a417e01a06c21964d084298a7cbaa3030ad91405.
- Lean4.19.0; Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
- Final focused -o compile: exit0,2.74s.
- Seven exact audits, all using only propext,Classical.choice,Quot.sound.
- No warnings, placeholders, new axioms, native_decide or limit overrides.
- Importable olean produced. summary.json binds the source, imports,
  manifest and complete compile log.

The audited declarations in DifferentialValuation are:

1. derivation_zpow_le
2. iterate_le_one
3. normalized_iterate_le_one
4. exists_unit_mul_zpow
5. derivation_le
6. iterate_le
7. normalized_iterate_le

## Proof and fidelity

The generic zpow derivative law writes D(pi^n) as the integer coefficient
n times pi^(n-1) times D(pi). Integer-cast membership in v.integer bounds
the coefficient by1. For any f!=0, its value is represented by an integer
exponent; dividing by the matching pi power gives u with v(u)=1. Thus
f=u*pi^n with arbitrary integer n, including negative n. The Leibniz law,
valuation maximum inequality and v(Du)<=1 then give the one-step loss.
Zero is handled before factorization. Simple iteration yields the
higher derivative bound. Division by v(f) is cancelled only when f!=0;
the zero quotient case is handled separately.

The normalization sign is explicit: pi is a zero with value ofAdd(-1),
so its inverse has value ofAdd(1), the allowed one-order pole factor.
No ring-preservation or uniformizer premise is hidden in a model record.

## Probe history

attempt-1.log and its source receipt preserve the initial API failures:
intCast_mem is a generic global subring law rather than a Subring field
method, and inequalities against1 needed explicit WithZero coe order
laws before changing to additive integer inequalities. Those repairs did
not change statements. attempt-2.log and the final compile both pass.

## Remaining scope

This module proves generic local implications. It does not instantiate
regularity at every curve point, transport conjugate point valuations,
prove a global norm/product formula or height bound, or close circuit
spread/FEI. Those genuine instance obligations remain separate. Exact
source semantic review is recorded independently in this directory.
