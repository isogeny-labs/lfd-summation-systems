# N22 finite-field target existence: kernel checkpoint

Parent PR #365; source `formal/N22FiniteFieldTarget.lean`. The focused
Lean 4.19.0 run exited 0 in 4.847 seconds. Its five printed declarations
match the source exactly and use only propext, Classical.choice and
Quot.sound. `summary.json` binds source, direct project imports, pinned
Mathlib, compiler, manifest and `compile.log`.

Source SHA256:
`87baafa59585409eb58abcd46c5eb8fc7e78e6d79c836ed839462d156ffbce10`.
Git blob: `ed49ab3f5217d5f40d63d84c999bca76cd3249c9`.

## Qualified endpoint

For every prime p, stage j and finite set
`prefixes : Finset (Fin (j+2) → ZMod p)`, assume

    p % 3 = 2
    5 + 2*(prefixes.card * 2^(j+1)) < p.

Then there exist t,y in ZMod p with

    y² = t³−1,  y≠0,  t≠0,  t≠1,  t≠−2,

and for every u in prefixes,

    (summationPolynomial 0 (-1) (sequenceOfFin u) j).eval t ≠ 0.

This is the actual N12 family, representing S_(j+3) with j+2 fixed prefix
coordinates and target t in the final coordinate. Its factors are proved
nonzero using N20; their final-coordinate degree is bounded by N12.
No source nonvanishing premise remains in this endpoint. The prefix set
is arbitrary and may be empty. No full-grid cardinality or raw-Mv adapter
is asserted here; these are subsequent exact instantiations.

## Proof inheritance

1. The finite-group coprime-power bijection on field units gives cube
   surjectivity; zero is handled separately. For p%3=2 the unit-group
   cardinality p−1 is coprime to three.
2. For nonzero A with A(1)=0, the distinct roots other than one form Z,
   with `Z.card+1 ≤ A.natDegree`. The explicit polynomial
   `B(Y)=Y*∏s∈Z,(Y²+1−s³)` is nonzero and has degree at most
   `2*A.natDegree−1`. This includes Z empty.
3. Mathlib's nonroot-existence theorem supplies y with B(y)≠0 when the
   degree is below the field size. Hence y≠0. A cube root t of y²+1 lies
   on E0. If A(t)=0, either t=1 contradicts y≠0 or one factor of B(y)
   vanishes, a contradiction.
4. Apply this to `A=T(T−1)(T+2)∏P_u(T)`. Its degree is at most
   `3+prefixes.card*2^(j+1)`, giving exactly the strict +5 threshold.
   Polynomial multiplication extracts every required exclusion.
5. The characteristic-five negative control is proved by ordinary kernel
   `decide`: no point of E0 over F5 avoids all three exceptional
   abscissas. Thus replacing the strict +5 bound by a non-strict bound
   already fails for an empty family.

## Failed candidates and review

`attempt-1.log` records the first candidate's local degree-simplification
and nested-tactic syntax errors. `attempt-2.log` records the remaining
Nat-to-Nat cast after sum normalization. Each has an accompanying JSON
source/log hash. Both repairs preserve statements and the proof route.
Before freezing, independent review requested retaining y≠0 in the family
and concrete endpoints; it was already established by the generic proof
and is now exposed without any extra premise.

Independent semantic review accepted the mathematics before qualification.
The reviewer owns the separate final exact-source review and receipt.
No additional axioms, placeholders, native evaluation, raised compiler
limits, or dependency changes were introduced. No algorithmic complexity,
prime supply, source unit ideal, last-fall-degree or FEI claim is made by
this component.
