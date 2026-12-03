# N40 polynomial root multiplicity and actual point valuations

Parent task PR #365; root authors source, proof worker alone executes
Lean. This gate precedes source.

## Exact missing adapter

For a polynomial ring hom phi : K[X] -> F and a valuation v on F,
suppose every q with q(t)!=0 maps to a valuation unit. For p!=0,

    v(phi(p)) = v(phi(X-C(t)))^(p.rootMultiplicity(t)).

This is an application of the existing exact factorization
`Polynomial.exists_eq_pow_rootMultiplicity_mul_and_not_dvd`, not a
new root multiplicity construction. The residual factor is a unit by
`Polynomial.dvd_iff_isRoot` and the explicit unit hypothesis.

At the existing nonbranch target valuation, phi is the actual
K[X] -> CoordinateRing -> FunctionField map and v(phi(X-C(t)))=exp(-1).
At the N37 branch valuation, the same element has value exp(-2).
Thus the resulting polynomial values are respectively exp(-m) and
exp(-2m), where m is the actual polynomial root multiplicity. These
are the factors needed by the norm-fiber product formula, which remains
a subsequent obligation.

## Six fields and inheritance

1. **Structure above:** Polynomial, RingHom, Valuation, rootMultiplicity,
   the actual standard coordinate ring and its point evaluation.
2. **Theorem used as stated:** the exact factorization above, its
   residual nondivisibility, `dvd_iff_isRoot`, ring-hom and valuation
   multiplication/power laws. Actual point unit and uniformizer laws are
   N8 `targetValuation_unit` / `targetValuation_parameter` and N37
   `branchValuation_unit` / `branchValuation_X_sub`.
3. **Object as instance:** the existing composed polynomial inclusion,
   with residual evaluation inherited from AdjoinRoot.lift_of. Neither
   a new valuation nor a new curve is defined.
4. **Assembly probe:** compile and print every theorem using pinned Lean;
   final exact-source receipt and independent review are required.
5. **Missing components only:** one generic factorization/valuation law,
   the polynomial point-evaluation adapter, and its two actual point
   instances. No independence, global support, degree sum, or product
   formula is assumed or claimed.
6. **Inheritance table:**

| Operation | Existing law | Use |
| --- | --- | --- |
| Extract exact root power | exists_eq_pow_rootMultiplicity_mul_and_not_dvd | Preserve multiplicity and residual nondivisibility |
| Residual unit | dvd_iff_isRoot | Nondivisibility means evaluation nonzero |
| Valuation of product/power | map_mul, map_pow | Apply exact factorization |
| Coordinate polynomial evaluation | AdjoinRoot.lift_of | Equal to ordinary p.eval(t) |
| Nonbranch instance | targetValuation_unit / parameter | Exponent multiplier one |
| Branch instance | branchValuation_unit / X_sub | Exponent multiplier two |

## Statements and fidelity

The first law is generic over an arbitrary linearly ordered value group
with zero. Its unit premise is a residue-map property and its polynomial
nonzero premise is necessary: rootMultiplicity(0)=0 by convention, while
v(phi(0))=0. No injectivity or perfect-field assumption is silently added.
The nonbranch instance keeps exactly the existing equation, nonsingular,
and point-not-opposite hypotheses. The branch instance keeps the actual
cubic-root and nonzero derivative hypotheses from N37. No algebraic
closure is needed for this local calculation.

Each proof is the factorization -> mapping -> residual unit chain, or one
application of that generic law. The global algebraically closed instance
will later sum the polynomial multiplicities using existing roots laws.

## Verification contract

Lean4.19.0, Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b; standard
axioms only, no placeholders in qualified source, no raised limits,
native evaluation, alternate Lean owner, or paid compute. Preserve failed
candidate diagnostics and pin source/log/dependencies in final receipt.
