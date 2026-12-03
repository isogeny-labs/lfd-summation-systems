# N23 actual raw source and normalized slice: independent review

**Verdict: pass for the exact multivariate source binding, both parity
specializations, chain normal-form transport, and conditional actual-input
LFD adapters.** The source retains the outer target normal form and imposes
the strict exponent box only on the two surviving coordinates.

Reviewer: `/root/interchange_review`. Source author:
`/root/runtime_restore`. Sole Lean compiler owner:
`/root/interchange_proof`. Parent PR: #365. The complete final source was
read independently; no Lean process or additional scientific control was
run for this review.

## Exact source and qualification

- Source: `formal/ICFallDegrees/HigherSummandRaw.lean`.
- SHA256: `275a2174bb3458b4b84effb0fa804a2ef1001235902f133f4dd1e31bc9787ae4`.
- Git blob: `7683756fcdb41112241c9b5241d37cb0ea779488`.
- Command from `formal/`:
  `lake env lean -o .lake/build/lib/lean/ICFallDegrees/HigherSummandRaw.olean ICFallDegrees/HigherSummandRaw.lean`.
- Exit 0 in 14.385 seconds, Lean 4.19.0 and Mathlib
  `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Final log SHA256:
  `ac27fc48b2e49da3612212b72dcd32ebb141d3d8dc16d36b0943d53db809e4f6`.
- Summary SHA256:
  `6a6a0dd16cbff48ddfd992dad915774a85f59c3ae63bc362c46852a245d706e7`.

All 13 selected audit names match the source, final log, and summary
exactly, with no duplicates. Their transitive axiom lists contain only
`propext`, `Classical.choice`, and `Quot.sound`. The complete source was
compiled; the audit count is the number of selected endpoints, not the
number of definitions or helper declarations. The three direct project
dependency hashes and manifest hash match the receipt. No placeholder,
new axiom, native evaluation, resource-limit override, error, or warning
occurs in the accepted source/final log. Failed diagnostics are excluded
from this qualification.

## 1. Literal raw source and argument order

At stage j, `raw j a b t` lives in `MvPolynomial (Fin (j+2)) K` and is
defined directly by N12's polynomial recursion over this coefficient
ring, with inputs `X 0, ..., X (j+1)` and final evaluation at `C t`.
Thus m=j+2 and the recursive arity is m+1=j+3. No unspecified substitute
polynomial or unproved source-equality premise appears in the definition.

`map_raw` is polynomial-map naturality, and `eval_raw` specializes it to
an arbitrary prefix assignment. Its right side is exactly N22's

    (summationPolynomial a b (sequenceOfFin u) j).eval t.

The raw slice retains coordinate 0 and coordinate 1 and pins every later
summand coordinate to one. In `slice_raw`, the final target is read at
index j+2; N12 locality is used only at indices i<j+2. Consequently the
zero tail of `sequenceOfFin` is not confused with the ones tail of
`pairSourceSequence`, and the target is not silently moved into a prefix
position.

The final elaboration repairs explicitly type the coefficient ring and
normalize AlgHom/RingHom coercions. They do not alter these statements.

## 2. Parity factors, target positions, and coefficient rings

For j=2r, the exact slice is

    C(((a+3)^2)^(r*4^r)) * S3poly(a,-1-a,t)^(4^r).

For j=2r+1 and t≠1, it is

    C(((a+3)^4)^(r*4^r) * (t-1)^(4^(r+1)))
      * S3poly(a,-1-a,(t+a+2)/(t-1))^(2*4^r).

These agree with N21, including r=0, every leading scalar, the odd target
translate, and the power of t−1. The literal N12 S3 expression is bound
to the existing `GrowthReduction.S3poly` by a polynomial identity.

The odd argument is especially important: N21's field identity is first
mapped along a ring homomorphism K→R, then the arbitrary-commutative-ring
padded resultant evaluation is applied in R. The source does not install
a field structure on a multivariate polynomial ring and does not deduce
an identity from values on a finite field. The only division is performed
in K under t≠1 before its result is mapped.

For ideal membership, all exponents of S3 are positive. No nonzero
assumption on a+3 or on the displayed scalar is needed: multiplication
by any scalar preserves membership. Degenerate zero factors therefore
remain covered as identities and membership statements.

## 3. The surviving degree bound is strict at k≥m

S3 has coordinate degree at most two. Even parity gives the surviving
coordinate bound `2*4^r=2^(2r+1)`; odd parity gives
`4*4^r=2^(2r+2)`. Both are `2^(j+1)=2^(m-1)`.

`support_box_of_degree` uses `j+2≤k` to obtain

    e_i ≤ degreeOf_i ≤ 2^(j+1) < 2^k

for each monomial in the specialized polynomial. The inequality is
strict; k=j+1 would only give equality at the boundary and is not
silently admitted. The zero-polynomial case is vacuous and valid.

These are bounds on the two-coordinate slice. The file does not assume
or claim that every coordinate of the original m-variable raw polynomial
has already been proved below the no-wrap threshold.

## 4. Chain transport and the essential outer normal form

`chainSlice` retains rows 0 and 1 at their original chain depths and pins
all other chain variables to one. Each image has total degree at most
one. A retained source chain equation becomes the matching target chain
equation, including the last equation; a pinned equation becomes zero.
Thus the source chain ideal maps into the target chain ideal.

The raw embedding square is an identity of algebra maps:

    chainSlice(rawEmbed_m f) = rawEmbed_2(slice f).

Let q be the raw embedded slice and s the image of the normalized source.
The mapped source congruence gives q−s in the target ideal, while the
target normalization congruence gives q−NF(q) in that ideal. Their
difference is s−NF(q), with the correct sign. Uniqueness of the reduced
target representative therefore gives exactly

    NF_2(chainSlice(NF_m(rawEmbed_m f)))
      = NF_2(rawEmbed_2(slice f)).

The left outer `NF_2` is retained. This is the expression consumed by
`GrowthSlice`; no assertion that substitution automatically preserves
the chosen reduced representative is needed. The congruence theorem
requires no degree or no-wrap premise.

Only in the subsequent expansion theorem is the strict support box
used. Existing binary normalization replaces each exponent by its residue
modulo 2^k; the box makes that residue equal to the original exponent.
This recovers the actual two-variable raw slice after expansion.

A hand boundary check explains the separation: at k=1, raw X² embeds
and normalizes to 1, so expansion cannot recover X² as a polynomial.
Grid evaluation is still preserved. N23 explicitly excludes that
exponent from its strict-box recovery theorem.

## 5. The actual input set reaches the growth consumer

The input set is definitionally the source chain equations together with

    NF_m(rawEmbed_m(raw j a b t)).

For a normalized source input admitted by the degree-D cutoff, its target
normal form has degree at most D: `chainSlice` does not raise degree and
normal form does not raise degree. Reducedness is automatic. The
expansion identity and the appropriate scalar-times-S3-power identity
give membership in the chosen ideal. Source chain inputs have target
normal form zero, which is also in the ideal space.

This proves the actual `GrowthSlice` input hypothesis without a separate
global upper bound on the source generator's normalized degree. If that
generator has degree above D, it is simply outside the input-cutoff
premise, as required by the closure theorem.

The final even and odd LFD endpoints retain a prime ideal, exclusion of
both coordinate variables, the appropriate S3 membership, FEI at D−1,
and the actual source-unit premise. Odd parity also retains t≠1. They
are conditional growth theorems; they neither construct the analytic
model nor prove FEI. N22/N25 can supply the source unit separately.
Native interpolation or DFT execution is not refined by this file.
