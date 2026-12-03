# N27 actual function-field data: kernel checkpoint

Parent PR #365. Source
`formal/ICFallDegrees/HigherSummandFunctionField.lean` is qualified by Lean
4.19.0, exit 0 in 8.919 seconds. All eleven exact printed audits use only
propext, Classical.choice and Quot.sound. The source, imports, pinned
Mathlib, compiler, manifest and log are bound by `summary.json`.

Source SHA256:
`5158565cfd3b2845dbfea9709c7aece4afa4b3a1bdcfafded255712321f874c5`.
Git blob: `19c3814796d6aa32ad3199e6924209896a691c57`.

## Exact concrete data

For every field K and a,b,t,Y in K, use the existing standard function
field of `shortCurve a b`. The definition `coordinates a b t Y` is the
Fin2 vector consisting of its existing `fieldX` and `companionX`. There
is no abstract field parameter or assumed curve model replacing it.

The module proves both coordinates nonzero from t≠0 and proves
`GrowthSpread.S3at a b t coordinates=0` from `Y²=t³+a*t+b`. These are
instances of the existing standard-field algebraic laws. The only scalar
adapter identifies the older explicit constants RingHom with the same
field's canonical K-algebra map by its actual scalar tower.

`sourceKernel a b t Y` is the actual kernel of multivariate evaluation at
that coordinate vector. It is prime, excludes both coordinate variables
when t≠0, and contains exactly `GrowthReduction.S3poly a b t` under the
target curve equation. These ideal facts reuse the existing GrowthMain
kernel laws.

## Exact valuation adapters

For each exponent vector e, `GrowthSpread.mono coordinates e` is proved
equal to the already-defined standard-field monomial with exponents
`e 0,e 1`. The two ratio valuations therefore inherit exactly

    infinity: ofAdd(2*(e 0−e' 0)),
    target:   ofAdd(2*(e 1−e' 1)).

The first uses t≠0. The second additionally uses the target equation,
2≠0 and Y≠0. These are the same previously constructed valuations on the
same standard function field; there is no isomorphism detour, valuation
reconstruction or new genus/height premise.

## Both parity targets

`e0_even_kernel_data` uses the original E0 target t,Y and supplies the
coordinate-exclusion and S3-membership pair for its actual kernel.
`e0_odd_kernel_data` uses N26's exact translated point

    t'=(t+2)/(t−1),    Y'=−3Y/(t−1)^2

over ZMod p with p>5, Y≠0, t≠1 and t≠−2. It gives the corresponding
kernel obligations for the odd N23 slice. Primality is inherited by the
kernel instance in both cases. N25 supplies those target/prime guards.

## Verification and remaining boundary

The focused NonTorsion prerequisite build succeeded and its log is
retained. `attempt-1.log` and its JSON bind the first candidate's three
local elaboration errors: the polynomial algebra-map coercion, map_ofNat
normalization, and subtraction versus addition of negative one. The
repairs preserve every statement. The final receipt produces an
importable olean, and independent review owns its separate final source
and log checks.

No source nonvanishing, source-unit or algebraic coordinate-model
hypothesis remains in these constructed objects. This component does
not establish `SpreadBound` or FEI, or construct a structure that carries
either as an implicit field. N23's final last-fall-degree adapter still
requires FEI for the selected actual kernel. The next analytic work is
separate from the already-qualified source and algebraic data.
