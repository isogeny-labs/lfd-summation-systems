# N22 finite-field target existence: independent review

**Verdict: pass for the exact finite-family and canonical summation-family
target-existence statements.** The strict `+5` bound, nonzero ordinate,
three exceptional abscissas, and actual N12/N20 polynomial family are
preserved. No geometric characterization of Semaev zeros is assumed.

Reviewer: `/root/interchange_review`. Source author and sole Lean compiler
owner: `/root/interchange_proof`. Parent PR: #365. This reviewer read the
complete final source, checked the algebra and quantifiers, and verified
the source-bound qualification receipt; no Lean process or additional
scientific control was run for this review.

## Exact source and qualification

- Source: `formal/N22FiniteFieldTarget.lean`.
- Source SHA256:
  `87baafa59585409eb58abcd46c5eb8fc7e78e6d79c836ed839462d156ffbce10`.
- Git blob: `ed49ab3f5217d5f40d63d84c999bca76cd3249c9`.
- Focused command, from `formal/`:
  `lake env lean -o .lake/build/lib/lean/N22FiniteFieldTarget.olean N22FiniteFieldTarget.lean`.
- Receipt: exit 0 in 4.847 seconds, Lean 4.19.0 and Mathlib
  `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Compile log SHA256:
  `2f0e832417c8614aee732f086a7b49b8e9d4278d3dacff80e96e38345ee0854d`.
- Summary SHA256:
  `87f3a3f41d1bc1ebfb5f78f0f9fee221d61e00473d35f2a64a910b6309613eb0`.

All five source `#print axioms` names occur exactly once in the final log,
and agree with the summary. Every audit uses only `propext`,
`Classical.choice`, and `Quot.sound`. The final log has no error or warning.
The source, both direct project dependencies, and the pinned manifest
hashes match the receipt. The source has no placeholder, new axiom,
native evaluation, or resource-limit override. Failed attempt logs are
historical diagnostics and are not the qualification evidence.

## 1. Cube surjectivity has the exact finite-group premise

`cube_surjective_of_coprime_card` assumes a finite field K and
`(card K - 1).Coprime 3`. On nonzero inputs it instantiates
`Nat.Coprime.pow_left_bijective` on the actual finite group `Kˣ`, whose
cardinality is `card K - 1`. It extracts a unit preimage and then forgets
the unit wrapper. Zero is handled separately by the witness zero.

This supplies precisely the cube-surjectivity hypothesis used by the
next lemma. It does not rely on an exponent formula involving natural
division, and it does not omit the zero input.

## 2. Removing the known root gives the strict degree saving

For a nonzero A with A(1)=0, the proof forms

    Z = A.roots.toFinset.erase 1,
    B(Y) = Y * product over s in Z of (Y^2 + 1 - s^3).

The hypothesis A≠0 is present before every use of `Polynomial.mem_roots`.
In particular, the proof is not exposed to the empty root multiset that
the zero polynomial would otherwise produce. The known root gives
`|Z| + 1 ≤ natDegree A`, so `natDegree A ≥ 1`; this also justifies the
natural subtraction in `2*natDegree A - 1`.

Every quadratic factor is monic and nonzero. The polynomial ring over a
field is a domain, so B is nonzero, including when Z is empty and B=Y.
The bound is

    deg B ≤ 1 + 2|Z| ≤ 2 deg A - 1.

The strict cardinality comparison then yields y with B(y)≠0. Its leading
factor gives y≠0. Cube surjectivity gives t with t³=y²+1, hence the exact
curve equation y²=t³−1. If t=1 then y²=0, contradicting y≠0. If A(t)=0,
then t belongs to Z and its quadratic factor vanishes at y, contradicting
B(y)≠0.

Root multiplicities are discarded only in this exclusion count. No
polynomial identity is inferred from equality on a finite field.

## 3. The family bound is `5 + 2*|s|*D < |K|`

The family theorem applies the preceding result to the actual polynomial

    A(T) = T(T-1)(T+2) * product over i in s of P_i(T).

Each P_i is explicitly assumed nonzero and of degree at most D.
Consequently A is nonzero, A(1)=0, and its degree is at most `3+|s|D`.
Thus `2 deg A - 1 ≤ 5 + 2|s|D`. This is the exact origin of the `+5`;
there is no hidden `+6`, weak inequality, or assumption of distinct
exceptional roots. Repeated roots or coincidences among 0, 1, and −2 in
small characteristic do not invalidate the product or its degree bound.

The final family endpoint retains y≠0 as well as t≠0, t≠1, t≠−2 and all
P_i(t)≠0. The retained ordinate condition was a reviewer-requested
strengthening of the initial candidate, obtained directly from an
existing witness rather than from an added hypothesis. It is useful for
the already available non-two-torsion target valuation.

The empty family and D=0 remain covered. For the empty family the premise
is simply `5 < card K`. None of these boundary cases require division or
an exact degree assertion.

## 4. The concrete family is the source recursion

`exists_summation_target` has the following data and quantifiers:

- a natural prime p and a stage j;
- `p % 3 = 2`;
- an arbitrary finite set of prefixes `Fin (j+2) → ZMod p`;
- `5 + 2*(prefixes.card * 2^(j+1)) < p`.

It returns one common t,y in `ZMod p` with

    y^2 = t^3 - 1,  y != 0,  t != 0,  t != 1,  t != -2,

and, for every listed prefix u,

    (summationPolynomial 0 (-1) (sequenceOfFin u) j).eval t != 0.

The size premise implies p>5. Hence 2 and 3 are nonzero in `ZMod p`,
and the exact N20 discriminant for `(a,b)=(0,-1)` is 27=3³≠0. The
congruence gives `(p-1).Coprime 3`. N20 supplies the nonzero polynomial
for every prefix; N12 supplies its final-variable degree bound
`2^(j+1)`. The sequence extension is N16's `sequenceOfFin`; N12 locality
ensures this polynomial consumes exactly the `j+2` supplied entries.

Thus the endpoint requires no exact-degree, split-root, scalar
nonvanishing, or geometric zero-correspondence premise. The target is
chosen simultaneously for the finite prefix family; it is not asserted
to work for all possible targets or all fields at once.

For m raw summand inputs, the relevant stage is j=m−2 and m≥2. A full
N-element grid has N^m prefixes, so the displayed size term becomes

    5 + 2*N^m*2^(m-1) = 5 + (2*N)^m.

This is a checked indexing/algebra consequence of the statement, not a
claim that the full-grid or raw multivariate adapter is already part of
this file.

## 5. Negative guard and remaining scope

The fifth audited declaration uses kernel `decide` to prove that over
`ZMod 5` there is no E0 point with t outside {0,1,−2}. A direct hand check
agrees: the remaining candidates are t=2 and t=4, giving t³−1 equal to
2 and 3, neither a square in F5. This rejects replacing the empty-family
strict requirement `5 < p` by `5 ≤ p`. No external finite control was
rerun for this review.

The result supplies the required simultaneous scalar nonvanishing after
the field and prefix family are fixed. Prime progression, instantiation
of the complete root grid, binding to the raw multivariate source,
normalization, source-unit composition, and FEI/circuit spread remain
distinct components. Neither efficient construction nor last-fall-degree
growth follows from N22 alone.
