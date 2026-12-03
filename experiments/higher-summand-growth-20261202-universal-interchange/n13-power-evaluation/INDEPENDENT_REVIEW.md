# Independent review: padded even-power evaluation

Lead: LFD-HIGHER-SUMMAND-GROWTH, 2026-12-02 Pacific. Reviewer: the runtime/source-map worker, independent of the source author and of the sole Lean execution owner.

**Disposition: accept this bounded arbitrary-ring adapter.** I found no statement, orientation, sign, degeneracy, or dependency issue in the reviewed source. The local kernel receipt supports the five declarations below. This review does not claim that canonical grouping, S4-to-recursion binding, order-two removal for every summand count, or native source correctness has already been proved.

## 1. Exact source and qualification binding

| Item | Binding |
| --- | --- |
| Source | `formal/N13PaddedPowerEvaluation.lean` |
| Git blob | `1044cd41787d494ef303158a5b0b37a29c8d3f0d` |
| SHA256 | `fb2a4687c4ecac00b846584f3a79437bea4a5489d9c0920f9fd3a1c043b49dfb` |
| Gate inspected | `n13-power-evaluation/PROOF_MAP.md`, git blob `fdf07f282eb7133621b5750f6ec0b628a4184c72` |
| Compiler | Lean 4.19.0, commit `6caaee842e94` |
| Mathlib | `c44e0c8ee63ca166450922a373c7409c5d26b00b` |
| Manifest SHA256 | `98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547` |
| Direct N11 dependency SHA256 | `a93f3f07d87a6846550b7b48387466e485b9513fa705ec5dd09c70ecd44308da` |
| Receipt | `n13-power-evaluation/summary.json` and `compile.log` |
| Logged command | `lake env lean -o .lake/build/lib/lean/N13PaddedPowerEvaluation.olean N13PaddedPowerEvaluation.lean` |
| Result | Exit 0; 3.799 seconds; five distinct audited declarations |
| Compile-log SHA256 | `0ee18a117b47bf43a9c6fe600242bab82615fc55b6710c337f0b84ad44d93a86` |

The proof worker confirmed successful compilation of this exact source hash. I independently read the source, gate, existing dependency statements, local summary, and actual compiler log. I did not run Lean or Lake and did not modify the source. The five printed axiom lists contain only `propext`, `Classical.choice`, and `Quot.sound`; the source introduces no axiom, placeholder, or resource-limit override.

The audited declarations are `newtonPrefix_const`, `scalar_linear_power_natDegree_le`, `paddedResultant_even_linear_power`, `paddedResultant_quadratic_linear_power`, and `paddedResultant_quartic_linear_power`, all in `HigherSummandPaddedProbe`.

## 2. Statement fidelity

Write `P = paddedPolynomial d F` and let `A` denote the scalar amplitude, to distinguish it from a future elliptic-curve parameter. The central theorem states

\[
\operatorname{Res}^{\mathrm{pad}}_{d,2k}
\bigl(F,\operatorname{coeff}(A(X-t)^{2k})\bigr)
=A^d P(t)^{2k}.
\]

Its actual Lean context is only `{R : Type*} [CommRing R]`, natural `d,k`, `F : ℕ → R`, and `A,t : R`. There is no domain, field, nontriviality, characteristic, injectivity, nonzero amplitude, distinct-root, or exact-degree premise. Every coefficient beyond the prescribed first degree is intentionally ignored by `paddedPolynomial d F` and the padded matrix. The theorem does not claim to recover an arbitrary larger polynomial from such a truncated sequence.

The subsidiary degree theorem proves an upper bound for `C A * (X-C t)^n`. It uses `natDegree_C_mul_le`, `natDegree_pow_le_of_le`, and `natDegree_X_sub_C_le`, all valid in this context. It does not use `natDegree_mul` or a nonzero-leading-coefficient equality that would fail under degeneration.

`newtonPrefix_const` follows from N11 `newtonPrefix_eq_prod` and the finite product of a constant. Its exponent is the full prescribed `n`, including zero, and all roots may coincide.

## 3. Root-product orientation and sign

The dependency N9 proves, for a first polynomial with prescribed factorization
`paddedPolynomial e G = C A * newtonPrefix alpha e`,

\[
\operatorname{Res}^{\mathrm{pad}}_{e,d}(G,F)
=A^d\prod_{i<e} P(\alpha_i).
\]

N13 sets `e=2*k`, `alpha_i=t`, and reconstructs the scalar linear power at exactly that prescribed degree. The first block of the root-product theorem is therefore **G**, and the leading amplitude has exponent **d**, the prescribed degree of the other block. The source's argument order in `paddedResultant_split_root_product (fun _ => t) G.coeff F A (2*k) d hG` is correct.

Before applying that theorem, the source rewrites the original `Res_(d,2k)(F,G)` with the reverse direction of `paddedResultant_swap_even_right d k F G.coeff`. This gives `Res_(2k,d)(G,F)` with no sign, precisely because the swapped block has even prescribed size. The remaining product has `2*k` equal factors and simplifies to `P(t)^(2*k)`.

This is not an unrestricted signless formula. A hand check over the integers distinguishes the missing odd sign: `Res_(1,1)(X,X-1)=-1`, whereas the signless expression `1 * X(1)=1`. The even premise in the reviewed statement must remain explicit. For a positive even check, `d=1,k=1,F=coeff(X-2),A=3,t=5` gives 27 on both sides. These are algebraic hand checks, not an additional executable validation receipt.

## 4. Degenerate and boundary cases

| Case | Matrix-side interpretation | Formula-side interpretation |
| --- | --- | --- |
| `k=0` | There are no F rows; the d G rows form a diagonal matrix with entry `A`, so the determinant is `A^d`. | The evaluation factor has exponent 0 and is 1. |
| `d=0` | The `2*k` F rows are diagonal with entry `F 0`; no G rows occur. | `A^0=1`, and `paddedPolynomial 0 F` evaluates to `F 0`. |
| `d=k=0` | The empty determinant is 1. | Both powers have exponent 0, so the product is 1. |
| `A=0,d>0` | Every one of the d G rows is zero. | `0^d=0`. |
| `A=0,d=0` | The preceding d=0 case remains independent of G. | `0^0=1` by the ordinary natural-power convention; no cancellation is used. |
| `F` encodes a polynomial of degree below d | Its formal matrix width remains d+1. | Evaluation uses `paddedPolynomial d F`; the amplitude still has exponent d. |
| All roots equal `t` | Already covered by the repeated-root Newton factorization. | The full product becomes the indicated power. |
| Zero ring | Empty and nonempty determinants still have their usual ring interpretations, with `1=0`. | The same identities hold; no `Nontrivial R` was inferred. |

For a padding-sensitive check, take `F` to encode the constant 1 at prescribed degree `d=2`, with `A=3,k=1`. The theorem gives 9. Reducing the first prescribed degree to its actual value 0 would instead change the amplitude exponent to zero and give 1. The reviewed implementation retains the intended formal degree and cannot silently make that replacement.

The quadratic and quartic wrappers instantiate `k=1` and `k=2` respectively. Both preserve the amplitude exponent d. The simplification from `2*1` and `2*2` has no indexing or arity side condition.

## 5. How the quartic wrapper supplies order-two pair removal

The existing scalar identity `ICFallDegrees.SummandGrowthTransfer.order_two_pair_specialization` says, on the parameter substitution `b=-1-a`,

\[
s_4(a,-1-a;x,y,1,1)=(a+3)^4(x-y)^4.
\]

It is a universal commutative-ring formula in the explicit quadratic Sylvester expression. To use N13 with canonical summation polynomials, the remaining chain is:

1. Bind the newly defined S4 to `HigherSummandS4Probe.s4`, using `matrix_two_two` and `det_quadratic_padded`.
2. Instantiate the displayed order-two identity in `R[Z]`, with `x=Z` and `y=C r`. Coefficient-map simplification gives the **polynomial** identity
   `s₄(a,-1-a;Z,r,1,1) = C ((a+3)^4) * (Z-C r)^4`.
3. Obtain canonical grouping for `n≥5`, with `U` of length `n-3` and `d=2^(n-4)`:
   `S_n(U,r,1,1) = Res_(d,4)(S_(n-2)(U,Z),s₄(Z,r,1,1))`.
4. Rewrite the actual second coefficient sequence by that polynomial identity. Apply `paddedResultant_quartic_linear_power` with amplitude `A=(a+3)^4` and root `t=r`.
5. Reconstruct the first polynomial at degree d using its proved N12 degree bound. Its evaluation at r is `S_(n-2)(U,r)` by the canonical definition and finite-prefix locality.

The result is

\[
S_n(U,r,1,1)
=((a+3)^4)^d\,S_{n-2}(U,r)^4
=c^{2^{n-3}}S_{n-2}(U,r)^4,
\quad c=(a+3)^2.
\]

The exponent arithmetic is `4*d=2^(n-2)` and `2*d=2^(n-3)`. In the N12 stage convention, `n=j+5`, `d=2^(j+1)`, so the c exponent is `2^(j+2)`. Confusing the amplitude `(a+3)^4` with c would lose a factor of 2 in this exponent.

The case `n=4` is the already-existing explicit scalar S4 identity, with the separately stated S2 convention `(x-y)` if that notation is used. It must not be obtained by extending the N12 family below its S3 base. No inverse or division by `a+3` is needed, and the identity remains valid when `a+3=0`.

This chain explains the purpose of the quartic wrapper, but steps 1–3 and the exact recursion/source connection are additional obligations. N13 alone does not establish them. Repeated pair-removal and `pairIterate_closed` become applicable only after the actual canonical-family specialization has been bound.

## 6. Review conclusion and execution ownership

The reviewed proof is a small, correctly oriented application of existing arbitrary-ring APIs. Its degree reconstruction, even sign, repeated-root product, and zero-size behavior agree with the written gate and with the fixed matrix semantics. The exact final source hash matches the successful local compiler receipt and the five permitted axiom lists.

The source author retains ownership of the module; the proof worker retains sole Lean/Lake execution ownership. This review is frozen to the hashes above. Any semantic source change requires rebinding the review and its compiler receipt. The remaining canonical grouping and order-two summation statements are explicitly outside this bounded acceptance.
