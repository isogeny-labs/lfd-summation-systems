# N44: finite-sum cofactor height adapters

## Qualified endpoint

For a finite set T and integer exponent families alpha,beta with both
sums zero, any common pointwise upper bound b gives

    sum_T |alpha-beta| <= 2 * sum_T b.

With b equal to n on S subset T and zero elsewhere, the right side is
exactly 2 * card(S) * n. The corresponding two-term bound applies to
any distinct p,q in T. The inequality uses the multiplicative valuation
exponent convention, so these are upper pole bounds. No nonnegativity
premise on b is needed for the general arithmetic result; its intended
local-budget instance will independently supply a nonnegative n.

The module also proves that a finite product of exp(alpha) equal to 1
gives sum alpha = 0, supplies valuation-product wrappers, and transports
exact cofactor ratios while retaining coefficient exponents. In
particular, if A = (c*f/g)*B with B != 0 and the displayed valuation
exponents of A,B,c,f/g are alpha,beta,gamma,eta, then

    alpha-beta = gamma+eta.

A final theorem binds this ratio directly to N32's actual normalized
Wronskian matrices and its differential-constant column replacement.

## Exact-source qualification

- Source: formal/ICFallDegrees/FiniteCofactorHeight.lean.
- SHA256: f5ab12e77897ab11ca8acf4fc889c45a129c88f47feacf1575d6aba74233e2f9.
- Git blob: 0ad27b45ece07555fc239453cf68e08568cebd75.
- Lean 4.19.0; Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
- Final focused -o compile: exit 0, 4.464 seconds.
- Twelve exact audited declarations; no warnings or errors. All axioms
  are restricted to propext, Classical.choice and Quot.sound.
- Importable olean produced; summary.json binds source, imports,
  manifest, command, compiler and log.
- No placeholders, new axioms, native_decide or resource-limit changes.

## Proof chain

1. abs_sub_le_iff reduces the pointwise estimate to two linear integer
   inequalities from alpha <= b and beta <= b. Sum the estimate and
   cancel the two zero sums.
2. Finset.sum_le_sum_of_subset_of_nonneg restricts to the two-element
   set {p,q}. The explicit distinctness premise gives the sum of two
   terms rather than silently counting a coincident index twice.
3. Finset.sum_ite_mem computes the support budget on T intersect S;
   S subset T gives exactly card(S)*n.
4. N41's already-proved prod_exp_eq_exp_sum on the subtype T gives the
   exponential of the integer sum. WithZero.coe_inj and ofAdd_eq_one
   recover that the sum is zero. This reuses the product law rather
   than rebuilding it by induction.
5. Exact valuation values and product equalities supply the zero sums;
   WithZero.coe_le_coe transports the common value bounds to integers.
6. Division of a nonzero reference cofactor gives the exact ratio.
   map_div/ofAdd_sub transport it to exponent subtraction. Multiplying
   by the coefficient contributes its displayed exponent unchanged.
7. N32's det_normalizedMatrix_ne_zero and det_normalizedMatrix_update
   discharge the algebraic cofactor prerequisites for actual normalized
   matrices. No determinant algebra is copied here.

## Probe history

attempt-1.log and its exact source/receipt retain only two API failures:
the generic simplifier did not instantiate the subtype product theorem
inside a coercion, and the injection theorem is WithZero.coe_inj rather
than a coe_injective name. The repair explicitly instantiates the named
finite-product law and uses its actual injection API. All statements
remain unchanged. attempt-2.log and final qualification are clean.

## Remaining boundary

This is a generic finite-sum and exact-ratio component, not a proof of
an actual geometric product formula or support bound. N46 supplies
nonzero-fraction product/support data; N45 supplies coordinate support;
N41 supplies common local normalized-cofactor bounds. Their concrete
assembly, support cardinality six, circuit spread and FEI remain
separate obligations. No abstract structure stores those conclusions
as assumed fields. Independent review is recorded in this lane.
Tracking PR #370.
