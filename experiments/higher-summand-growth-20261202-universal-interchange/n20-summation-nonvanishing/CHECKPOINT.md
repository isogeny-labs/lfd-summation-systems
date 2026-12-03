# N20: every canonical summation stage is a nonzero polynomial

Lead: **LFD-HIGHER-SUMMAND-GROWTH**, parent PR #365, 2026-12-02 Pacific.

**Status: all five declarations locally kernel-qualified, unchanged from the first candidate.** The final theorem concerns the actual N12 recursive family over every field, every prefix sequence, and every stage. Its only mathematical hypotheses beyond the field structure are `2≠0` and `4a³+27b²≠0`. Full source-bound independent review and grouped publication are tracked separately by root.

## Exact qualified endpoint

```lean
theorem HigherSummandRecursion.summationPolynomial_ne_zero
    {K : Type*} [Field K] (a b : K) (u : ℕ → K) (j : ℕ)
    (two_ne : (2 : K) ≠ 0) (disc : 4*a^3+27*b^2 ≠ 0) :
    summationPolynomial a b u j ≠ 0
```

`summationPolynomial a b u j` is the existing polynomial representing S_(j+3), consuming the first j+2 prefix coordinates and retaining the final argument as the polynomial variable. The theorem includes repeated and exceptional prefix values. It assumes neither distinct coordinates nor maximal actual degree.

The conclusion is **nonzero as a polynomial**. Such a polynomial can still vanish at particular scalar values, including curve-sum values. This endpoint does not assert nonvanishing at every root-grid point and does not by itself discharge N15's explicit all-grid nonvanishing hypothesis.

## Qualified declarations

| Declaration | What is proved |
| --- | --- |
| `HigherSummandPaddedProbe.map_newtonPrefix` | Existing Newton prefixes commute with every coefficient ring homomorphism. |
| `HigherSummandRecursion.s3Tensor_root_factor` | Evaluating the eliminated variable of the exact S3 tensor at a constant root gives the literal univariate `s3Polynomial`. |
| `HigherSummandRecursion.interchangeLeftInner_s3_ne_zero_of_splits` | A nonzero split polynomial of degree at most d gives a nonzero S3 successor at prescribed degree d, including every padding factor. |
| `HigherSummandRecursion.summationPolynomial_ne_zero_of_isAlgClosed` | The actual family is nonzero at every stage over an algebraically closed field under the two displayed assumptions. |
| `HigherSummandRecursion.summationPolynomial_ne_zero` | N12 coefficient naturality descends the family result to every field. |

The first two declarations hold over arbitrary commutative rings. The remaining three use fields; the final statement has no splitting or algebraic-closure premise.

## Proof chain and actual-degree fidelity

For the one-step theorem, let P be a nonzero polynomial in K[Z] with `P.natDegree≤d`, and let `r=P.natDegree`. Suppose P splits over K. N11 gives

\[
P=\operatorname{C}(\operatorname{lc}P)
   \prod_{i<r}(Z-\operatorname{C}(\alpha_i)),
\]

where repeated roots retain their multiplicity. Map this factorization by `C : K→K[T]`. The map adapter and the existing degree reconstruction theorem give the exact factorization of `P_C=P.map C` inside `(K[T])[Z]`.

Set `G_i=interchangeQw (s3Tensor a b x) i`. N17 supplies

\[
\operatorname{Res}^{\mathrm{pad}}_{d,2}(P_C,G)
=G_2^{d-r}\operatorname{Res}^{\mathrm{pad}}_{r,2}(P_C,G).
\]

The coefficient `G₂=(C x-T)²` is nonzero as a polynomial in T. The proof uses `Polynomial.X_ne_C x` and the fact that K[T] is a domain; no scalar inequality between x and a chosen value of T is assumed.

N9's split-root product then yields

\[
\operatorname{Res}^{\mathrm{pad}}_{r,2}(P_C,G)
=\operatorname{C}(\operatorname{lc}P)^2
  \prod_{i<r}s_3(a,b;x,\alpha_i,T).
\]

The new tensor-root adapter identifies each factor with the exact N18 `s3Polynomial a b x (alpha i)`. It uses the existing S3 tensor identity, S3 symmetry in the last two arguments, and evaluation at the polynomial variable X. It is an ordinary polynomial identity, not an inference from agreement at field points.

N18 proves each literal factor nonzero from `2≠0` and the nonzero discriminant. The amplitude is nonzero because P is nonzero. Products and powers of these nonzero polynomials are nonzero in K[T], including the N17 padding factor.

This proof handles `r=0` without selecting a witness root: the finite product is empty and equals 1, while the nonzero constant leading amplitude remains. It also handles `r=d`, where the padding exponent is zero. No exact-full-degree assumption is introduced anywhere.

Over an algebraically closed field, the family induction now has an immediate base from N18 and a successor from the one-step theorem, using N12's bound `P.natDegree≤2^(j+1)`. The degree bound remains an upper bound after specialization.

For an arbitrary field K, embed it into `AlgebraicClosure K`. Injectivity transports the two and discriminant inequalities. N12 `map_summationPolynomial` identifies the mapped original polynomial with the lifted recursive family. If the original polynomial were zero, its map would be zero, contradicting the algebraically closed-field result. All splitting hypotheses are thus confined to intermediate statements.

## Qualification receipt

The sole execution owner ran from `formal/`:

```text
lake env lean -o .lake/build/lib/lean/N20SummationNonvanishing.olean N20SummationNonvanishing.lean
```

The final command exited **0** in **4.440 seconds**. This is a compilation receipt, not a timing claim about the mathematical algorithms. The source passed unchanged on the first candidate compile and on the final receipt compile. Exactly five distinct declarations were audited, and each list contains only `propext`, `Classical.choice`, and `Quot.sound`.

| Binding | Value |
| --- | --- |
| Source | `formal/N20SummationNonvanishing.lean` |
| Source git blob | `62fe76abad837c7ba7b9e482dd4a648afc905194` |
| Source SHA256 | `62ad0a566c897d57ec757ca0b4f147747b0795bfa79e7f8fc7ba510a54c96a91` |
| Compiler | Lean 4.19.0, commit `6caaee842e94` |
| Mathlib revision | `c44e0c8ee63ca166450922a373c7409c5d26b00b` |
| Manifest SHA256 | `98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547` |
| N17 direct dependency SHA256 | `33177eb52181f68f2244e53e2c9f835e33e138a5f1f5ca892fc76552d6276864` |
| N18 direct dependency SHA256 | `76f9fa63a69e874ff06f5943440a8009e4454e9a830a63fdf7d9f4f9ad792ef3` |
| Compile log SHA256 | `d158bfd505ef33b6f65c118546d843d6dcc07e10082ab69e4d7fdc49e5e6dbf3` |

The source author re-read `summary.json` and `compile.log` and recomputed the source and compile-log hashes. The resulting artifact is importable as `N20SummationNonvanishing`. No placeholder, new axiom, resource-limit override, or predecessor source edit was required.

## Remaining application boundary

The algebraic family nonvanishing needed for a later root-count/target-choice argument is now proved. To obtain a specific root-grid unit instance through N15, one must still choose a target avoiding the roots for every relevant prefix tuple and establish all required target conditions. The canonical/native producer correspondence, any geometric target requirements, source slice membership, and FEI remain separate obligations.

`PROOF_MAP.md` records the pre-implementation six-field gate, exact assumptions, and source-fidelity checks. Source and author-owned evidence are frozen to the hashes above for independent review and the next grouped proof commit. Sole Lean/Lake execution remains with the proof worker.
