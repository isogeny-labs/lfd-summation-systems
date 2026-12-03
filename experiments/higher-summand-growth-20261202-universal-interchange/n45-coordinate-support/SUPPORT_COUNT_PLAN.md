# N45 support-count extension plan

Written after the exact local-pole stage qualified at source SHA256
`80de2055da9a519ff5bfad3863a733492e5a46f518da28143c723034a9445ffc`
with eighteen permitted-axiom audits, and before its arithmetic append.
The stage source/log receipt is preserved. The initial six-field gate
remains the source-fidelity contract; this document records the next
assembly details without claiming the final support theorem is proved.

## Elementary finite-integer law

Use a generic finite-set law over an index type, with no geometric object
or product-formula structure:

```text
S : Finset I, alpha : I -> Z, p : I, d : N
p in S
sum_{q in S} alpha(q) = 0
alpha(p) = d
for q in S, alpha(q) != 0
for q in S, q != p -> alpha(q) <= 0
------------------------------------------------
S.card <= d+1.
```

For every q in `S.erase p`, membership and the two final premises imply
`alpha(q)<=-1` by integer discreteness. The pinned generated theorem
`Finset.sum_erase_add S alpha hp` gives
`sum_{erase p} alpha + d = 0`. `Finset.sum_le_sum` bounds that sum above
by the sum of the constant -1, namely minus the cardinality. Integer
arithmetic gives `(S.erase p).card<=d`. The existing
`Finset.card_erase_add_one hp` gives the conclusion. The two actual
coordinate applications use d=2.

The six gate fields here are: finite integer sums above the target;
the exact finite-sum/cardinality laws just listed; the existing Finset
and integer-valued function; one kernel check in the combined N45
continuation; this small missing count adapter only; inheritance from
the actual N46 exponent/product/support laws in the later applications.

## Actual support API to consume

N46 owns the concrete fraction support and exponents on the existing
N43 Point family. Once those source signatures are available, append
the exact adapter here before using them. Required facts for f!=0 are:

* finite support membership is exactly `V_P(f)!=1`;
* each value is the exponential of its integer exponent;
* exponent zero is equivalent to value one;
* the exponent sum on the support is zero, proved from the actual
  product formula rather than assumed;
* value at most one implies exponent at most zero.

N45's qualified local-pole stage supplies the last premise away from
the unique pole and the pole value exp(2). Thus the count adapter gives
support cardinality at most three for each literal coordinate. Their
union is the requested pair support; `Finset.card_union_le` gives six.
The actual infinity point belongs to x's support because exp(2)!=1.
Outside the union both literal N27 coordinates have value one.

The N47 consumer will receive the same actual pair support, its
cardinality bound, infinity membership, and coordinate unit values;
there is no coefficient-dependent support enlargement.

## Agreed concrete N46 and N47 interfaces

Before the actual support append, the N46 author supplied the following
stable interfaces in `ICFallDegrees.GrowthEllipticProductFormula`, planned
source `GrowthEllipticProductFormula.lean`:

```text
valueExponent a b h2 P f : Z
pointValuation_eq_exp a b h2 P f hf
functionSupport a b hDelta h2 f : Finset W.Point
mem_functionSupport a b hDelta h2 f hf P
valueExponent_eq_zero_iff a b h2 P f hf
valueExponent_le_iff a b h2 P f hf n
sum_valueExponent_functionSupport a b hDelta h2 f hf
```

The exponent is total with exponent zero assigned to f=0, but its
valuation identity and support correctness require hf:f!=0. The last
sum law requires algebraically closed K and is obtained from the actual
product formula. The iff laws identify exact nonunit support, zero
exponents, and integer upper bounds with the corresponding valuation
statements. These remain an explicit dependency until the N46 exact
source and qualification receipt are available.

N45's actual support-cardinality adapter will apply the checked integer
lemma to this particular `functionSupport` and `valueExponent`, using
the N46 zero-sum law. It will not take an arbitrary product formula as a
geometric premise. The two applications use the qualified exact x/z
pole statements and their actual nonvanishing lemmas.

The agreed public N47 consumer interface, in
`ICFallDegrees.GrowthEllipticCoordinateSupport`, is:

```text
pairSupport a b hDelta h2 t Y
pairSupport_card_le_six a b hDelta h2 t Y hR hY ht
zero_mem_pairSupport a b hDelta h2 t Y
target_mem_pairSupport a b hDelta h2 t Y hR hY ht
coordinates_value_eq_one_of_not_mem a b hDelta h2 t Y ht P hP i
```

The last equality uses exactly
`HigherSummandFunctionField.coordinates a b t Y i`, with i:Fin 2 and
P outside pairSupport. The card bound alone requires algebraic closure.
Infinity membership needs no target guard; target membership and the
card bound retain hR:Y²=cubic(a,b,t), hY:Y!=0, and ht:t!=0. The unit
equality outside pairSupport retains ht for companion nonvanishing.

The initial nineteen-audit source, including the integer count lemma,
has independently returned compiler exit zero with no diagnostics at
SHA256 `3842da1ebbae7f923c5dc23976538b0cf7a3e95eb43c04a2ad3d14aad46aa86d`.
Its exact attempt-3 snapshot/log/receipt precede this dependency append.
