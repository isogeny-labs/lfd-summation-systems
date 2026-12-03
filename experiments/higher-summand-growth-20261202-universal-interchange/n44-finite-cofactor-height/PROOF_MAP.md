# N44: finite-sum cofactor height adapters

Tracking PR #370. Owner: /root/interchange_proof.
Source: formal/ICFallDegrees/FiniteCofactorHeight.lean.
This six-field gate precedes source creation.

## Exact target and sign convention

The integers below are exponents of multiplicative valuations: v(f) =
ofAdd(alpha), so alpha is the negative of the usual vanishing order.
For a finite set T and integer functions alpha,beta,b, if

    sum_T alpha = sum_T beta = 0,
    alpha(P) <= b(P), beta(P) <= b(P),

then sum_T |alpha-beta| <= 2*sum_T b. The proof does not require the
additional b >= 0 premise, so the general statement omits it. The
common support specialization uses b(P) = n on S and 0 elsewhere,
with S subset T, and concludes 2*card(S)*n. Its concrete consumer will
supply n >= 0 from the sum of derivative orders. Empty sets remain in
scope. For two distinct indices P,Q in T, retain the corresponding
two-term absolute-value bound; distinctness prevents double counting.

Also transport finite products of exp(integer) equal to 1 into integer
sums equal to zero, and transport exact valuation/cofactor ratios into
integer exponent differences. No height or product formula for an
actual geometric model is an assumption hidden in a new structure.

## Six-field instance gate

1. **Structure above:** finite sums in the ordered additive group Z;
   finite products in the ordered group-with-zero Z_m0; arbitrary
   field valuations for coefficient-scaled ratios; the existing exact
   normalized cofactor identity as an external input.
2. **Named laws reused:** abs_sub_le_iff, Finset.sum_le_sum,
   Finset.sum_sub_distrib, Finset.mul_sum,
   Finset.sum_le_sum_of_subset_of_nonneg, Finset.sum_pair,
   Finset.sum_ite_mem, Finset.inter_eq_right,
   N41 DifferentialWronskianValuation.prod_exp_eq_exp_sum,
   Finset.prod_coe_sort/sum_coe_sort, WithZero.coe_inj/coe_le_coe,
   ofAdd_eq_one, ofAdd_sub, Valuation.map_div/map_mul, and the exact
   N32 det_normalizedMatrix_update law when binding a cofactor ratio.
   Search of pinned ordered-group and finite-sum files found the
   triangle bound for absolute sums but no equivalent common-budget
   zero-sum estimate to reuse wholesale.
3. **Actual instance:** this module remains a generic arithmetic law.
   Its intended consumer supplies N43's actual point-valuations and
   product formula, N41's common local bound, and N32's actual cofactor
   relation. These are not declared proved by this generic component.
4. **Assembly:** pointwise |alpha-beta| <= 2*b-alpha-beta follows from
   the two upper bounds. Sum it and cancel the two zero sums. Restrict
   to a pair by nonnegativity of absolute values. Evaluate the finite
   indicator budget using the named finite-set sum law. Apply N41's
   exponential product identity on the subtype of T and use injectivity
   of exp to recover zero sums. A field ratio transports to exponent
   subtraction via map_div and ofAdd_sub.
5. **Missing generic law:** only the finite zero-sum/common-budget
   arithmetic and the exact adapters just described. No divisor,
   Wronskian algebra, local regularity, or geometric product theorem is
   rederived. No finite support or field-order fact is assumed without
   being visible in the public statement.
6. **Inheritance and boundaries:** coefficient poles remain inside the
   exact valuation of the coefficient-scaled ratio; they are not
   discarded. N41 separately proves constant-column cancellation in
   normalized matrices. The ratio adapter uses a nonzero reference
   cofactor and the actual equality supplied by N32. The two selected
   point indices must be distinct. All sums use a displayed finite T.

## Fidelity map

| Layer | Inputs | Output |
| --- | --- | --- |
| integer common budget | two zero sums, pointwise upper bounds | full absolute-difference sum |
| selected pair | both members, distinct indices | two-term bound with no repeated point |
| support budget | S subset T, constant budget on S | exact factor 2*card(S)*n |
| product-to-sum | actual finite exp product equals 1 | integer sum equals zero |
| valuation budget | exact exp values and valuation upper bounds | same integer estimate |
| coefficient/cofactor ratio | exact scalar ratio and nonzero reference cofactor | exponent difference with coefficient retained |

Global support and product-formula instances, a support-cardinality-six
bound, actual circuit assembly, spread and FEI remain separate tasks.

## Verification

Pinned Lean 4.19.0 and Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
Preserve candidate sources and diagnostics. Print selected declarations;
allow only propext, Classical.choice and Quot.sound. No placeholders,
added axioms, native_decide or resource-limit changes. Qualify final
source and importable olean, then request independent exact-source
review. Queue N43 and requested integration checks before this module's
own focused compiler iteration.
