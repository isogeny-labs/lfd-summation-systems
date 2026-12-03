# Independent review: N33 differential valuation estimates

## Verdict and exact source

**Pass for the generic local implications with their explicit hypotheses.** I independently read the full qualified source and checked the recorded compilation without running Lean. The source is `formal/ICFallDegrees/DifferentialValuation.lean`, SHA256 `cc8a36e4dc8669dbf972790df7a7d9814ed39dcec522d431223dd4e358ccfdfb`, Git blob `a417e01a06c21964d084298a7cbaa3030ad91405`. The final command exited zero in 2.74 seconds and printed exactly seven permitted axiom lists. The source, log, manifest, project-import set, command, declaration names, and axiom maps agree with the final receipt.

## Semantic checks

The general-value-group section first bounds the derivative of π^n using the existing integer-power derivative rule, for every integer n. The coefficient n lies in the valuation integer subring, so its value is at most one. The explicit premise `v(Dπ)≤1` is sufficient. The statement does not require a nonzero π; the derivative formula and total integer powers also cover π=0. Negative exponents and n=0 are not dropped.

The regularity premise is exactly `∀f, v f≤1 → v(Df)≤1`, so it concerns the entire valuation ring in the field. Induction proves every iterate of an integral function remains integral. For a valuation unit `v f=1`, division by f does not alter that bound. These unit-entry statements are valid for an arbitrary linearly ordered commutative value group with zero, and need no uniformizer.

For the discrete section, the actual normalization is `v π=ofAdd(-1)`. A nonzero field element with value `ofAdd(g)` is written as `u*π^(-g)`, where u has value one. This sign is correct and gives a factorization for every nonzero f, not merely coordinate-ring elements or elements already integral. Nonvanishing of π and the denominator power is derived from its specified value before cancellation.

Regularity gives integral derivatives of u and π. The integer-power rule and Leibniz therefore imply

```text
v(Df) ≤ ofAdd(1)*v(f).
```

The unit-derivative summand uses `1≤ofAdd(1)`, and the π-power summand uses `(vπ)^(-1)=ofAdd(1)`. Both directions are consistent with ordinary order decreasing by at most one. The f=0 branch is explicit. Iteration adds the exponent n, including n=0. For normalized entries, f=0 is handled separately and a nonzero f gives a strictly positive value, justifying division of the inequality. The resulting bound is `v(D^[n]f/f)≤ofAdd(n)`.

## Scope and inheritance

Every geometric obligation remains explicit: this module supplies no concrete point, local ring, DVR, derivation-preservation proof, or actual uniformizer. In particular it does not assert regularity of the normalized elliptic derivation at points where y=0. The intended finite-place application uses the unscaled δ after its concrete regularity is separately proved. The source also supplies no valuation transport under conjugation, global finite support, product formula, common pole divisor, height, spread, or FEI theorem.

The proof uses no characteristic assumption, division by factorials, or assumed residue-field description. The seven selected declarations have only the permitted foundational axioms. This is a review of the exact generic local laws and their source-bound qualification, not a new global or hosted build.
