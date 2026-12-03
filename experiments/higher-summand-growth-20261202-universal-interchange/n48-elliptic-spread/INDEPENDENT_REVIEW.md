# Independent review: actual prime-field elliptic spread and FEI

Reviewer: `/root/interchange_review`, independent of the root source author and sole compiler owner. **Disposition: pass for the exact actual spread and FEI endpoints.** The final source discharges the prior analytic spread/height obligations for the stated original prime-field objects; it does not retain a replacement curve model or assume independence after extending constants.

## Exact source and final qualification

| Item | Binding |
| --- | --- |
| Source | `formal/ICFallDegrees/GrowthEllipticSpread.lean` |
| SHA256 | `c52fff451da118ed9919c064421b74e5511c26620cf4a23c8acf91e7367adcb6` |
| Git blob | `d99872b406649888224fc519395b4b342a29d4ea` |
| Compile-log SHA256 | `3da6f4db79b21e5490d599a7120c7396d4ffab05630eca38f2e0ddb0ed981a04` |
| Command | `lake env lean -o .lake/build/lib/lean/ICFallDegrees/GrowthEllipticSpread.olean ICFallDegrees/GrowthEllipticSpread.lean` |
| Result | Exit 0 in 21.091 seconds, 14 distinct audited declarations, no errors or warnings |
| Lean / Mathlib | 4.19.0, commit `6caaee842e94` / `c44e0c8ee63ca166450922a373c7409c5d26b00b` |

I read the complete final source, six-field gate and final log, and checked the exact existing circuit enumeration/replacement, N35 Wronskian transport, pole-arithmetic and spread-to-FEI theorem signatures. I recomputed source/blob/log/manifest hashes and the six direct project dependencies, checked equality of the actual and recorded import sets, reconstructed the compiler command, and matched every source/log/summary axiom answer. All answers use only the three permitted foundational axioms. The source contains no placeholder, new axiom, native evaluation or resource-limit override.

The final source bytes equal the preserved clean attempt-6 source. The explicit `include hp` retains the original hypothesis 2<p in the prime-field spread section, and the existing Multiplicative scope supplies the intended ordered value type. These are the gated assumptions and normalization, not omitted characteristic guards. No Lean or scientific control was run by this reviewer, and no source was changed.

## Original field, coefficients and transport

The final carrier is the original standard short-curve function field over ZMod p, the coefficient field is its existing `frobeniusField`, and the monomials use N27's literal coordinate vector. The ring map into the function field of the mapped curve over an algebraic closure of the constants is exactly N35's actual `fieldMap`. The proof does not take an algebraic closure of the original function field as a substitute curve model.

A coefficient in the original Frobenius intermediate field comes with an actual p-th-power witness. Mapping that witness gives a p-th power in the target field; no claim about all target differential constants or target Frobenius independence is needed. Nonzero coefficients remain nonzero by the field map's injectivity. Their actual derivative is zero by N29 in the original field followed by N35's differential compatibility.

The coefficient-map identity preserves the actual discriminant, and field injectivity preserves its nonzero guard. The target square equation maps literally, and the nonzero ordinate, nonzero abscissa and 2≠0 guards are transferred explicitly. The genuine replacement relation maps through a finite ring-homomorphism sum/product adapter and the exact `fieldMap_mono` identities. No geometric zero correspondence, alternate relation or extra scalar factor is introduced.

Most critically, original Frobenius-linear independence feeds N35's already qualified nonzero Wronskian transport. The proof transports the determinant after proving it nonzero in the original field. It does not assert that the monomial family remains independent over the enlarged field of p-th powers. The actual mapped determinant is precisely the one required by N47.

## Replacement-height and exponent signs

For an original independent family f_j, replacement monomial g and selected nonzero c_i, N47 bounds the sum of the two absolute exponents of the actual ratio c_i*f_i/g by 6n(n−1). The mapped coefficients satisfy its differential-constant premises, the mapped relation is exact, and the transported determinant discharges its only Wronskian nonzero input.

At either actual point, a mapped coefficient has exponent p times an integer. The proof obtains this from its p-th-power witness and N46's guarded power law, proving that witness nonzero first. The remaining monomial ratio has exponent 2(e_i,0−e_new,0) at infinity and 2(e_i,1−e_new,1) at the actual target, by the exact N27 values and N46 uniqueness.

Consequently the two full exponents have the form

```text
−2*(e_new,0−e_i,0) + p*z_0,
−2*(e_new,1−e_i,1) + p*z_R.
```

These are the exact orientations expected by `spread_from_two_pole_orders`. Its output takes the negatives inside absolute values, with the same witnesses z_0 and z_R, so the height bound becomes the required distance-to-pZ bound without a reciprocal or factor-of-two mistake. The coefficient factor remains in the bounded ratio throughout. The actual target valuation is identified with the existing nonbranch target valuation using the explicit point-not-opposite guard; no unrelated place is substituted.

## Minimal circuits and cardinality

For a distinct pair x,y in a circuit J, the source erases x and uses the existing finite equivalence to enumerate J.erase x. Minimality gives linear independence over exactly the original Frobenius field. The existing replacement theorem gives an exact relation for mono(x), with every coefficient nonzero. The enumeration-containment theorem locates y as a selected column, and its index equation is used to recover precisely the desired exponent differences.

There are n=|J|−1 enumerated columns. The source separately uses x∈J to justify the natural-cardinality subtraction before casting to integers, so the bound becomes exactly 6(|J|−1)(|J|−2). No implicit natural-number truncation or omitted count remains. A selected distinct y supplies an actual Fin index; no empty-family element is invented.

For equal pairs, both integer witnesses are zero and the left side is zero. The source treats the singleton cardinality explicitly, then uses |J|≥2 for the remaining nonnegative right side. Empty circuits require no separate invented case because selected membership is impossible. The n=1 height-zero boundary is retained. No characteristic-greater-than-family-size assumption is inserted; the original-field Wronskian theorem handles the algebraic input.

Thus `actual_spread_bound` is the existing SpreadBound predicate for all finite circuits of the original literal monomial family. Its premises are the actual prime p with 2<p, nonzero discriminant, literal target equation, Y≠0 and t≠0. There is no spread, height, valuation-model or differential-model premise remaining.

## Exact FEI endpoints

`actual_fei` applies the existing `GrowthSpread.fei_of_spread` to that actual SpreadBound. The kernel is definitionally N27's `sourceKernel`, the kernel of the actual two-variable evaluation map over ZMod p. The characteristic-size condition remains 2·2^k+1≤p. The combinatorial conditions remain LambdaBound(w,lam), lam≥1, and w+lam+1≤k.

The explicit linear wrapper sets w=D−1 and lam=13(D−1)+23. With D≥1, its depth requirement is exactly implied by 14D+10≤k: w+lam+1=14D+10 after the justified predecessor arithmetic. It retains the same prime-size condition and every curve/point guard. It does not silently replace the actual kernel with a chosen prime ideal or a surrogate function-field instance.

## Remaining boundary

These source-bound results close the actual circuit-spread and FEI inputs for the guarded prime-field curve. They do not themselves assemble the literal higher-summand raw input, parity specialization, root-grid unit and prime/target choice into the final LFD lower bound or growing-prime sequence. That final assembly is a separate consumer. Nor do they prove native Rust interpolation/DFT refinement or a performance claim. Earlier frozen sources and evidence were left unchanged.
