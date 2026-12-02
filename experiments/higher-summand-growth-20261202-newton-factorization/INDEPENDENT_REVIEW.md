# Independent review of the corrected Newton factorization

Date: 2026-12-02. Lead: `LFD-HIGHER-SUMMAND-GROWTH`.
Parent tracking record: [PR #331](https://github.com/isogeny-labs/lfd-summation-systems/pull/331).
Reviewer: parallel assistant worker `/root/research_state`, separate from the
formal implementation worker. This is an independent derivation and bounded
arithmetic review, not an external specialist review.

## Verdict and evidence boundary

The corrected identity `U * M = H * T` and the ensuing prescribed-degree
root-product formula are mathematically sound over an arbitrary commutative
ring **provided the explicit polynomial identity `P = C(a) * B_d` is retained**.
The proof below needs neither distinct roots nor cancellation, division, a
field, a domain, or an invertible leading coefficient. It includes zero
divisors and the zero ring.

This review first inspected the definitions and existing adapters in
`formal/N8PaddedResultantProbe.lean`, source blob
`1316d2d8689686aadeec4ca11fb4af62bab62ba2`, at parent tracking commit
`b89b0db8e075df709a6d2024feac55eaa921d713`. The reviewer subsequently inspected
all nine declarations in the final `formal/N9PaddedRootProduct.lean`, Git blob
`9ab5d30baa5d85e1d709e1dcfa9dd1af376a2619`, SHA256
`ee9dfd2a7457ed74ee90702c8fe8cf45e8c2cdd33c804757f458795bd89b5e4d`.
The final component has a successful local kernel/build record, whose source
and logs this reviewer inspected separately from the mathematical derivation.
The precise distinction is recorded below. A later edit requires its own
exact-source check. No Lean command was run by this reviewer, and no formal
source was modified by this reviewer.

The six shifted-row component declarations had already been qualified in
[PR #329](https://github.com/isogeny-labs/lfd-summation-systems/pull/329),
[CI run 46984451851](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46984451851).
The prior receipt is
`experiments/higher-summand-growth-20261201/shifted-newton-qualification/CHECKPOINT.md`.
This reviewer independently inspected the live successful run and job status,
and the Lean job log reporting 1,046 audited declarations with
`other_axioms: []`; the archive hashes and six individual axiom lists remain
attributed to that existing receipt. The prior theorem
`paddedResultant_of_shifted_newton_factorization` assumes `U*M=H*T`.
It is not evidence that the factorization had previously been proved.

The new arithmetic review executed 1,920 deterministic small cases with no
matrix or determinant mismatch. Those checks support implementation review;
the written proof, not the finite panel, supplies the universal argument.

## Exact statement and conventions

Let `R` be a commutative ring, `d,e` natural numbers, `N=d+e`,
`a` an element of `R`, and `alpha : ℕ → R` a sequence indexed by natural
numbers. Put

\[
 B_j(X)=\prod_{r=0}^{j-1}(X-\alpha_r),\qquad
 D_s(X)=\prod_{r=0}^{s-1}(X-\alpha_{d+r}),
\]

\[
 P(X)=\sum_{r=0}^{d}F_rX^r,\qquad
 Q(X)=\sum_{r=0}^{e}G_rX^r,
 \qquad P(X)=aB_d(X).
\]

The last equality is a hypothesis. The integers `d,e` are prescribed
coefficient bounds and are not replaced by actual degrees. Coefficients of
the input functions beyond these bounds are unused. No existence of a root
factorization in `R` is asserted.

All matrix rows and columns are indexed by `0,...,N-1`; column `c` extracts
the coefficient of `X^(N-1-c)`. The source's Sylvester matrix `M` has rows

\[
 M_{ic}=
 \begin{cases}
 [X^{N-1-c}]\bigl(X^{e-1-i}P\bigr),&i<e,\\
 [X^{N-1-c}]\bigl(X^{N-1-i}Q\bigr),&i\ge e.
 \end{cases}
\]

These are the qualified `paddedMatrix_top_coeff` and
`paddedMatrix_bottom_coeff` conventions. In the bottom block,
`d-1-(i-e)=N-1-i`; the equality is used only under `e<=i<N`.

The Newton coefficient matrix and corrected row matrix are

\[
 T_{ic}=[X^{N-1-c}]B_{N-1-i},
\]

\[
 U_{ik}=
 \begin{cases}
 [X^{e-1-k}]D_{e-1-i},&i<e,\ k<e,\\
 [X^{N-1-k}]B_{N-1-i},&i\ge e,\ k\ge e,\\
 0,&\text{otherwise}.
 \end{cases}
\]

Write `w(j,t)` for `weightedNewtonCoeff alpha G e j t`. The already
qualified weighted expansion gives

\[
 B_jQ=\sum_{t=0}^{e}w(j,t)B_{j+t},\qquad w(j,0)=Q(\alpha_j).
\]

Consequently `H` is the matrix with top rows `H_ik=a` if `i=k<e` and zero
otherwise, and bottom entries

\[
 H_{ik}=
 \begin{cases}
 w(N-1-i,i-k),&k\le i\ \text{and}\ i-k\le e,\\
 0,&\text{otherwise}.
 \end{cases}
\]

The guarded subtraction matters: an arbitrary natural subtraction must not
silently identify a column above the diagonal with relative index zero.

## Reconstruction and exact finite reindexing

For any polynomial `p`, assume `[X^u]p=0` for every `u>=n`. Coefficient
extensionality gives

\[
 p=\sum_{u=0}^{n-1}([X^u]p)X^u.
\]

At a coefficient below `n`, only its matching term contributes. At a
coefficient at least `n`, every summand and the assumed coefficient of `p`
vanish. This proof works when `p=0` and when `n=0`. It does not infer a
positive bound for `B_0=1` without a premise.

Multiplying this equality by any `Q` and extracting coefficient `L` gives

\[
 [X^L](pQ)=\sum_{u=0}^{n-1}([X^u]p)[X^L](X^uQ).
\]

No multiplication cancellation or degree equality occurs. The support facts
needed below are only `[X^u]B_j=0` for `u>j` and the same statement for
shifted prefixes. They remain valid in the zero ring.

### Top row of `U*M`

Fix `i<e` and `c<N`, and write `s=e-1-i`, `L=N-1-c`. In particular `e>0`
and `s<e`. Since the off-block entries vanish,

\[
 (UM)_{ic}=\sum_{k=0}^{e-1}
 [X^{e-1-k}]D_s\;[X^L](X^{e-1-k}P).
\]

The map `u=e-1-k` is a bijection from `{0,...,e-1}` to itself, with inverse
`k=e-1-u`. Every subtraction has its stated nonnegative range. Reconstruction
with bound `n=e` therefore gives

\[
 (UM)_{ic}=[X^L](D_sP)
 =a[X^L](D_sB_d)
 =a[X^L]B_{d+s}
 =aT_{ic}.
\]

Here prefix concatenation is exactly `B_d D_s=B_(d+s)`, with commutativity
permitting the displayed order. The identity `d+s=N-1-i` follows from
`i<e`. The top row of `H*T` also equals `aT_ic` by its single diagonal term.

This derivation explains why the old identity top block fails: monomial
multipliers of `P` must be converted to prefixes starting at `alpha_d`, not
left unchanged and not converted with prefixes starting at `alpha_0`.

### Bottom row of `U*M`

Fix `e<=i<N` and put `j=N-1-i`. Then `d>0` and `j<d`. The left product is

\[
 (UM)_{ic}=\sum_{k=e}^{N-1}
 [X^{N-1-k}]B_j\;[X^L](X^{N-1-k}Q).
\]

The map `u=N-1-k` is a bijection from `{e,...,N-1}` to `{0,...,d-1}`.
Its inverse is `k=N-1-u=e+(d-1-u)`. Thus reconstruction with bound `n=d`
gives `(UM)_ic=[X^L](B_jQ)`.

### Bottom row of `H*T`

The nonzero index range in this row is exactly

\[
 \{k:0\le k<N,\ k\le i,\ i-k\le e\}=\{i-e,\ldots,i\}.
\]

Use `t=i-k`. This is a bijection onto `{0,...,e}` with inverse `k=i-t`:
`t<=e<=i` ensures nonnegative subtraction, while `k<=i<N` ensures a valid
matrix index. Conversely, the two guards on `H` give `0<=t<=e`. Moreover

\[
 N-1-k=N-1-(i-t)=j+t.
\]

The weighted expansion now yields

\[
 (HT)_{ic}=\sum_{t=0}^{e}w(j,t)[X^L]B_{j+t}
 =[X^L](B_jQ)=(UM)_{ic}.
\]

All necessary Newton basis indices satisfy `j+t<=N-1`, because `t<=e<=i`.
Terms outside the guarded index set contribute zero, not additional basis
vectors. This proves every matrix entry; `N=0` is vacuous.

## Determinant and root product

Both `U` and `T` are upper triangular with diagonal entries `1`. This uses
coefficient support and the diagonal coefficient of each prefix, without a
distinct-root or Vandermonde argument. The qualified lemmas consequently give
`det U=det T=1`. The matrix `H` is lower triangular, with diagonal

\[
 H_{ii}=\begin{cases}
 a,&i<e,\\
 Q(\alpha_{N-1-i}),&i\ge e.
 \end{cases}
\]

Take determinants in `UM=HT` and use determinant multiplicativity. Since the
two auxiliary determinants equal `1`, this is substitution by `1`, not
cancellation of a possibly nonunit:

\[
 \operatorname{paddedResultant}_{d,e}(F,G)
 =a^e\prod_{i=e}^{N-1}Q(\alpha_{N-1-i})
 =a^e\prod_{j=0}^{d-1}Q(\alpha_j).
\]

For the last equality, the reversal `j=N-1-i` is the same bottom-block
bijection used above. Reordering a product in a commutative ring adds no
determinant sign. No matrix row permutation is performed at this step.

## Edge-case audit

| Case | Consequence and required care |
| --- | --- |
| `d=e=0` | The matrices have no entries. Their determinants and the empty product equal `1`; `a^0=1`, including when `a=0`. |
| `d=0,e>0` | `P=a`, `M=aI`, corrected `U=T`, and `H=aI`. The result is `a^e`. There are no bottom rows and no assertion about roots of `P`. The historical old-`U` comment saying `U` is identity must not be applied to corrected `U`. |
| `e=0,d>0` | `Q=G_0`, `M=G_0 I`, `U=T`, and `H=G_0 I`. The result is `G_0^d`, independent of `a`; there are no top rows. |
| `a=0` | The premise forces `P=0`. When `e>0` a top row is zero and the result is zero. When `e=0`, the preceding `G_0^d` case still applies. |
| `Q=0` | For `d>0` a bottom row is zero and the product is zero. For `d=0`, the result remains `a^e`, since `Q` has no matrix rows. |
| Repeated roots | Multiplicities are retained in prefixes and the product. No denominators `alpha_i-alpha_j` occur. |
| Characteristic two or another finite characteristic | All identities use integral addition and multiplication and specialize directly. The negative signs in prefixes are ring negation. |
| Zero divisors or nonunit `a` | No inverse of `a`, a root difference, or a coefficient is taken. The determinant formula still holds. |
| Zero ring | Coefficient support and all polynomial/matrix equalities remain meaningful; avoid claiming exact actual degree `j` for `B_j`. |
| Coefficient padding | Preserve `d,e` throughout. An actual-degree resultant may be a different value after a specialization. |

In particular, the formula does **not** imply that a vanishing resultant over
an arbitrary ring supplies a common root. In `Z/6Z`, use prescribed degrees
`d=e=1`, `P=2(X-1)` and `Q=3`. The formula gives zero, but the constant
polynomial `Q` has no root in `Z/6Z`.

## Executed independent arithmetic controls

Run from the repository root:

```bash
python3 experiments/higher-summand-growth-20261202-newton-factorization/review_controls.py
```

The standard-library program writes `review_controls.json`. It uses seed
`20261202`, every pair `0<=d,e<=3`, and 12 cases per degree pair in each of
`Z`, `Z/1Z`, `Z/2Z`, `Z/3Z`, `Z/4Z`, `Z/5Z`, `Z/6Z`, `Z/8Z`, `Z/9Z`,
and `Z/12Z`: **1,920 cases, all passed**. Each degree/ring cell deliberately
includes `a=0`, `Q=0`, repeated roots, and a constant `Q` with padding.

Every case compares the full two matrix products, checks the determinant
formula and both unit determinants, and checks the finite reindexing ranges.
The determinant uses its signed permutation sum without division. The
recurrence-backed bottom rows of `H` are independently compared with monic
descending Newton-basis elimination of `B_j Q`; that comparison does not use
the `newtonCoeff` recurrence.

The following controls also passed:

- The historical old top identity gives entry `(0,1)=-2`, while the required
  product gives `-5`, for `d=1,e=2`, roots `2,3`, `P=X-2`, padded `Q=1`.
- Replacing the shifted top prefix by an unshifted prefix is rejected on the
  same fixture.
- Transposing `H` is rejected for `d=2,e=1`, roots `2,3`, `P=(X-2)(X-3)`,
  `Q=7-X`.
- Changing `P` without preserving the factorization premise is rejected.
- The odd-degree sign is fixed by `P=X-2`, `Q=X-3`, `d=e=1`, whose determinant
  is `-1`.
- Padding `P=Q=1` to `d=e=2` gives determinant `0`, while the `0,0` empty
  matrix gives determinant `1`. This is a padding control, not an instance
  of the root-product premise with `d=2`.
- The `Z/6Z` vanishing-resultant/no-common-root example above is checked by
  enumerating all six possible inputs to `Q`.

These are exact bounded regressions. They establish no asymptotic claim,
benchmark improvement, general finite-field construction, or Lean proof.

## Lean statement and implementation review

The inspected `N9PaddedRootProduct.lean` has the intended proof chain:

1. `polynomial_descending_reconstruction` assumes only coefficient support;
   `descending_product_coeff` transports it through multiplication and
   coefficient extraction.
2. `shiftedNewton_mul_top_coeff` and `shiftedNewton_mul_bottom_coeff` prove the
   left-product row identities from the actual corrected `U` and padded `M`.
3. `newtonProduct_mul_top_coeff` and `newtonProduct_mul_bottom_coeff` prove the
   right-product rows, including a guarded `Finset.sum_bij` using `t=i-k`.
4. `shifted_newton_factorization` assumes the literal equality
   `paddedPolynomial d F = Polynomial.C a * newtonPrefix alpha d` and supplies
   the matrix equality. It does not assume that matrix equality under another
   name.
5. `paddedResultant_split_indexed` applies the existing conditional determinant
   reduction to that proved identity. `paddedResultant_split_root_product`
   splits and reverses the finite product, retaining the explicit exponent
   `e` and product over `Fin d`.

All statements use `[CommRing R]`; no `Nontrivial R`, domain, field,
distinct-root, `a != 0`, or invertibility assumption is introduced.

The implementation uses a different valid bottom-row reconstruction from the
written proof above: it reconstructs with bound `n=N`, then proves the omitted
`k<e` terms zero. Indeed `k<e<=i<N` implies `N-1-k>N-1-i=j`, so the qualified
prefix support lemma applies. This avoids a bottom-block cast while preserving
the same identity. The entrywise index inequalities and the `t=i-k` inverse
checks match the written derivation. No mathematical or statement-fidelity
blocker was found in the reviewed final snapshot. Tactic elaboration and
trusted kernel acceptance are separately supported by the following record.

### Observed final qualification

The implementation worker and parent reported exit status zero for
`lake env lean N9PaddedRootProduct.lean` and the registered
`lake build PaddedResultantProof` target. This reviewer did not rerun Lean.
Instead, the reviewer personally read the final source and both complete
qualification outputs and independently parsed the nine individual axiom
lists against the nine theorem names in that source.

Every new declaration has exactly `propext`, `Classical.choice`, and
`Quot.sound`. The source contains no `sorry`, `admit`, or `unsafe`; the build
output names `N9PaddedRootProduct` and ends in `Build completed successfully.`
The final source's only differences from the initially reviewed candidate
are namespace opening and explicit arguments to finite-sum/product rewrites;
the theorem statements and mathematical premises are unchanged.

Inspected outputs:

| Output | SHA256 |
| --- | --- |
| `/tmp/lfd-n9-third.log` | `daec9c7c61cda7163a0e8a742c98745668b303cba87b887abc1429ce5008feaf` |
| `/tmp/lfd-padded-resultant-build.log` | `bfaaad1c29f90b6d2821dbfbfede3b514fe1dec37f4e988fbbc4eba2c7221d7c` |

The parent preserves the qualification outputs and exact toolchain metadata
with the task artifacts. This review therefore supports both statement
fidelity and the observed qualification of this exact component, while
keeping the independent written proof, execution by another worker, and
reviewer's read-only log inspection distinguishable. It does not report an
independently repeated Lean invocation or a completed whole-repository CI run.

## Review of the parent's Rust control implementation

The reviewer inspected `check.rs`, including the final support assertion,
SHA256 `4f2dee9dca266720ee4d809aca4244a51a69df0694702061088ba77d5e5aff72`, and
`experiment.yaml`, SHA256
`ba245fcd2b4a5824c3430ea3c1d3c7538135d45d5fc2382d47cca218ef7f100a`.
The observed `controls-summary.json` records 1,500 integer fixtures, 6,000
residue-ring checks, three rejected negative controls, and zero failures.
The parent performed that execution; the independent Python execution above
was performed by this reviewer.

The Rust panel uses `0<=d,e<=4`, three leading coefficients, four root
patterns, and five `Q` patterns. The 6,000 residue checks are the reductions
of those same 1,500 integer fixtures modulo `1,2,6,7`, not independently
sampled fixtures. It computes each residue-matrix determinant as an integer
determinant of representatives before reducing the answer, which is valid
because the determinant is an integral polynomial in matrix entries.

The matrix product check, recurrence comparison, and determinant comparison
are separate. `H` is first recovered by monic Newton subtraction, then compared
with the source recurrence. The Bareiss determinant has pivoting and an
assertion that every division is exact; it never divides inside a residue
ring. Its previous pivot is nonzero whenever division is reached. The recorded
compiler command enables overflow checks, so an `i128` overflow would fail
the run instead of silently wrapping. The independent Python checker uses
arbitrary-size integers and a signed permutation determinant, providing a
second determinant algorithm on its bounded panel.

One minor robustness issue was reported to the parent and fixed in the source
reviewed above: `coordinates()` formerly called `p.resize(bases.len(),0)`
without first checking that it would not truncate higher coefficients. Every
current call satisfies the support bound `len(B_j Q)<=N`, so the omission did
not affect the prior results. The final source now explicitly asserts
`p.len() <= bases.len()` before resizing. This is checker hardening, not a
counterexample to the matrix identity; the parent's final source-bound control
receipt records the frozen rerun after that assertion was added.

## Remaining scope limitations

This review clears the mathematical construction and its stated ring/index
hypotheses. The reviewed final Lean source has a successful component build,
nine allowed-axiom lists, and the statement-fidelity check above. A future
source change needs renewed exact-source qualification. Whole-repository CI
and publication status must be taken from the parent's current run report.

The component's kernel check does not discharge generic elimination interchange,
the actual arbitrary-summand source specialization, prime-field target
existence, and the complete higher-summand growth theorem are separate
obligations. The root-product lemma is a polynomial identity under a supplied
factorization; it constructs neither a factorization over the desired field
nor a curve point or target. No new LFD slope, sharp `1/4` theorem, ECDLP
complexity improvement, or paper-wide independent review follows from this
component.
