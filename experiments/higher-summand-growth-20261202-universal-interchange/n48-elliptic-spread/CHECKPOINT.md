# N48 checkpoint: actual prime-field circuit spread and FEI

**Status: exact-source local kernel qualification passed.** Root authored
the source; `/root/interchange_proof` executed every Lean check; the
independent reviewer is `/root/interchange_review`. The pre-edit gate is
`PROOF_MAP.md`. The final source has fourteen audited declarations, all
using only `propext`, `Classical.choice` and `Quot.sound`.

| Item | Exact binding |
| --- | --- |
| Source | `formal/ICFallDegrees/GrowthEllipticSpread.lean` |
| Source SHA256 | `c52fff451da118ed9919c064421b74e5511c26620cf4a23c8acf91e7367adcb6` |
| Git blob | `d99872b406649888224fc519395b4b342a29d4ea` |
| Command | `lake env lean -o .lake/build/lib/lean/ICFallDegrees/GrowthEllipticSpread.olean ICFallDegrees/GrowthEllipticSpread.lean` |
| Result | Exit 0, 21.091 seconds, 14 exact distinct axiom answers, no diagnostics |
| Compile-log SHA256 | `3da6f4db79b21e5490d599a7120c7396d4ffab05630eca38f2e0ddb0ed981a04` |
| Lean | 4.19.0, commit `6caaee842e94` |
| Mathlib | `c44e0c8ee63ca166450922a373c7409c5d26b00b` |
| Manifest SHA256 | `98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547` |

The companion receipt recomputes these bindings and the exact direct
project imports. The imported N47 source is the frozen
`82b46d3c01b869ec16241f11888ddd1460fa695773f24960259abb53fd2b5ac8`.
No placeholder, new axiom, native evaluation, dependency change or
resource-limit override is present.

## Actual objects and mathematical chain

Let p be prime with p>2, and let W be the existing standard short curve
over ZMod p with nonzero discriminant. Let R=(t,Y) satisfy the actual
curve equation with Y nonzero and t nonzero. The coordinate family is
exactly N27's `coordinates a b t Y`, and its coefficient field is N29's
`frobeniusField p W.FunctionField`. The final source kernel is the kernel
of the existing literal evaluation map. No alternate curve model,
valuation model, spread certificate or assumed FEI instance is introduced.

An actual minimal circuit supplies an erased independent family and its
replacement relation. The existing circuit laws give nonzero replacement
coefficients. Over an arbitrary embedding into an algebraically closed
field, N35 transports the original nonzero ordinary Wronskian. It does
not require or infer linear independence over a larger field of constants.
The actual relation, curve equation, discriminant and nonzero guards are
transported by the existing injective field maps.

Every original Frobenius coefficient has an actual p-th-power witness.
Its image therefore remains a differential constant and has valuation
exponent divisible by p at each actual place. N47 applies to the mapped
unweighted monomial families, the mapped genuine relation and the
transported Wronskian. It gives the sum of the absolute values at infinity
and R bounded by exactly 6*n*(n-1). No unit-value premise for the
replacement coefficient is used.

For the ratio c_i*f_i/g, N27's exact coordinate values and N46's exponent
laws give the two exponents

    -2*(e_new(0)-e_i(0)) + p*z_0,
    -2*(e_new(1)-e_i(1)) + p*z_R.

These signs match the existing `GrowthPoleArithmetic` theorem. Applying
that theorem gives the modular distance bound; setting n=card(J)-1
gives exactly 6*(card(J)-1)*(card(J)-2). Distinct circuit pairs come from
the erased-family enumeration. The diagonal pair uses the zero witnesses
and handles the singleton boundary explicitly, so no unwarranted
cardinality lower bound is inserted.

## Endpoint fidelity

All names below are in `ICFallDegrees.GrowthEllipticSpread`.

| Claim | Declaration | Exact scope |
| --- | --- | --- |
| Actual prime-field coordinate family satisfies circuit spread | `actual_spread_bound` | Prime p>2, actual nonzero discriminant, actual target equation, Y nonzero, t nonzero. No spread, height or independence premise remains. |
| The literal source kernel satisfies FEI | `actual_fei` | Same curve/point guards, p>=2*2^k+1, existing LambdaBound, lambda>=1 and w+lambda+1<=k. |
| Explicit linear depth implies FEI at weight D-1 | `actual_fei_linear` | Same guards, D>=1, p>=2*2^k+1, k>=14*D+10. |

The FEI proofs apply the existing spread-to-FEI theorem and the existing
linear Lambda bound as stated. With w=D-1 and lambda=13*(D-1)+23, the
depth condition is exactly 14*D+10. The source kernel is N27's actual
kernel throughout. This is a prime-field theorem; it does not claim the
arbitrary-characteristic-zero statement from the written manuscript.

N49 consumes this result together with the already proved canonical raw
source, parity specialization, actual prime/target selection and actual
source unit theorem. Those final source and LFD endpoints have their own
qualification and review; this checkpoint alone does not assert them.

## Attempts and final custody

The six-adapter prefix passed at attempt 4. Its earlier failures were a
missing focused prerequisite, a namespace omission, and an overly deep
typeclass instantiation of a finite-sum mapping simplification. The latter
was repaired by applying the same ring-homomorphism laws first over
generic commutative semirings, without raising a limit.

The full fourteen-declaration candidate's attempt 5 failed because the
existing Multiplicative instance scope and the original p>2 section
hypothesis were not included. Attempt 6 passed after those two scope
repairs. The final importable-artifact compilation is separately recorded
in `compile.log` and `summary.json` on the unchanged attempt-6 source.
All failed source bytes, diagnostics and their receipts are preserved.

This local continuation is tracked under PR #370 and is outside its first
N12--N40 hosted source snapshot. Hosted qualification and publication
consistency are separate pending integration steps.
