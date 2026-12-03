# Independent review of N44: finite cofactor height arithmetic

**Disposition: pass at the exact generic finite-sum and valuation scope.**
Root reviewed the complete source, gate, successful log/summary, retained
first diagnostics, and the N32/N41 dependencies. Source author and sole
executor are `/root/interchange_proof`; root made no source edit and ran
no additional Lean process.

The final source is `formal/ICFallDegrees/FiniteCofactorHeight.lean`,
SHA256 `f5ab12e77897ab11ca8acf4fc889c45a129c88f47feacf1575d6aba74233e2f9`,
Git blob `0ad27b45ece07555fc239453cf68e08568cebd75`. The final pinned
Lean 4.19.0 run exited zero in 4.464 seconds with twelve distinct exact
allowed-axiom answers and no diagnostics. Log SHA256:
`7916d5bb387252adc1c05d73ba84a0529c8421b23da34867ae7cc0790ca928cc`.
The accompanying receipt independently recomputes source, blob, command,
log, axiom map, direct imports and pinned manifest bindings.

## Finite arithmetic and sharp factor

For alpha and beta each bounded above by b, the pointwise inequality
`|alpha-beta| <= 2b-alpha-beta` follows from the two upper bounds, using
the existing absolute-value characterization. Summing and using both
zero-sum hypotheses gives exactly twice the sum of the *same* b. This
is the needed common-pole estimate, without incorrectly adding separate
positive and negative divisor bounds. The generic proof does not need
b nonnegative: the stated hypotheses already imply the required
nonnegativity of the total upper bound.

For two selected indices the proof inserts the two-element set into the
full finite set and uses nonnegativity of all absolute values. The explicit
distinctness guard is necessary and retained. The support-budget law uses
S subset T and the actual indicator of S to obtain exactly
`2 * card(S) * n`. It does not silently assume T=S, discard points outside
S, or omit the outside-S upper bound zero. Empty finite sets, zero budgets
and all integer exponents remain valid cases.

## Valuation and cofactor adapters

The exponent convention is multiplicative: a value is `ofAdd(alpha)`,
with poles having positive alpha. The existing exponential product law
on the subtype of T, followed by injectivity of the WithZero inclusion,
converts an actual product equal to one into a zero sum. The valuation
wrappers retain both exact exponent identities and both product-one
premises; they do not assume these geometric facts implicitly. Order
comparison of the embedded exponents preserves the inequality direction.

For A=rB with B nonzero, the ratio is A/B and its valuation exponent is
alpha-beta. For r=c*f/g the exact identity retains the coefficient
exponent gamma, giving alpha-beta=gamma+eta when eta is the exponent of
f/g. No unit-value or support restriction on c is asserted or used.
The final wrapper is a direct application to N32's actual normalized
matrices, with its explicit differential-constant, family nonzero,
replacement relation and ordinary Wronskian nonvanishing hypotheses.
The denominator cofactor is proved nonzero by N32 before division.

The source does not infer original-field independence from a base change,
postulate a divisor model, or assume the target geometric height theorem
in a new structure. Its generic arithmetic and ratio laws are appropriate
components for N47, which must supply actual finite support, product
formulas and local upper bounds. The first diagnostics concern only a
finite-subtype product instantiation and the pinned coercion lemma name;
their repairs change no statement or hypothesis.

The qualified source uses no placeholder, new axiom, native evaluation or
resource-limit override. Actual elliptic support, global height, circuit
spread, FEI and the higher-summand endpoint are outside this bounded
review. N44 continues under PR #370 and is not part of the first N12–N40
hosted source snapshot.
