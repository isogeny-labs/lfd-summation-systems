# N27 concrete function-field data: independent review

**Verdict: pass for the actual standard function-field coordinates,
prime evaluation kernels, exact S3 membership, and the two existing
valuation adapters.** These are the algebraic and local valuation data
needed at both parity targets. Circuit spread and FEI remain separate.

Reviewer: `/root/interchange_review`. Author and sole Lean compiler owner:
`/root/interchange_proof`. Parent PR: #365. The complete frozen source,
the relevant standard-field secant laws, and the exact GrowthMain and
GrowthSpread consumers were read independently. No Lean process or
additional scientific control was run for this review.

## Exact source and qualification

- Source: `formal/ICFallDegrees/HigherSummandFunctionField.lean`.
- Source SHA256:
  `5158565cfd3b2845dbfea9709c7aece4afa4b3a1bdcfafded255712321f874c5`.
- Git blob: `19c3814796d6aa32ad3199e6924209896a691c57`.
- Command from `formal/`:
  `lake env lean -o .lake/build/lib/lean/ICFallDegrees/HigherSummandFunctionField.olean ICFallDegrees/HigherSummandFunctionField.lean`.
- Exit 0 in 8.919 seconds, Lean 4.19.0, Mathlib
  `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Final log SHA256:
  `cf8581d0da8978080483a2c6416bd7f59a8d3cd2a0c84aef8ce3fe0be2716252`.
- Summary SHA256:
  `a9d8c9bc054453ee0ccc8d49324cb9b493768774960afd1801b0cddf61196692`.

All eleven exact audit names match source, log, and summary in order,
with no duplicates. Each axiom list is contained in `propext`,
`Classical.choice`, and `Quot.sound`. Source, Git blob, all three direct
project dependencies, manifest, and log hashes match the receipt. The
accepted source and final log contain no placeholder, new axiom, native
evaluation, resource-limit override, error, or warning.

## One concrete field and one literal evaluation kernel

For any field K, the carrier is literally

    F = (GrowthNonTorsionInfinitySecant.shortCurve a b).FunctionField,
    xi = (fieldX, companionX a b t Y).

This is the existing standard Weierstrass coordinate-ring fraction
field. No replacement field, assumed model, or unproved isomorphism to
the separate RatFunc/AdjoinRoot construction is introduced.
`constants_eq_algebraMap` reconciles the older explicit constant
homomorphism with the existing scalar tower; the S3 coefficients thus
use the same K-algebra map as `GrowthSpread.S3at` and MvPolynomial.aeval.

Both coordinates are nonzero under t!=0. For fieldX this is the existing
`fieldX_ne_constant` at zero. For companionX it is the existing infinity
valuation calculation, whose value is one when t!=0. The on-curve
identity independently needs Y^2=t^3+a*t+b and is a literal instance of
`shortCurve_s3`. No Y!=0 or characteristic restriction is needed for
that algebraic identity.

`sourceKernel` is defined as the actual kernel of polynomial evaluation
at this xi. The prime-ideal instance follows from the target being a
field. `X_not_mem_sourceKernel` and `S3poly_mem_sourceKernel` invoke the
existing GrowthMain kernel laws with exactly the just-proved nonzero
and S3at premises. In particular no unproved spread field is smuggled
through a `CurveModel` structure.

## Monomial order, valuations, and signs

`mono_eq_monomial` identifies `GrowthSpread.mono xi e` with
`fieldX^(e 0)*companionX^(e 1)`, with no transposition. Both ratio
adapters put e in the numerator and e' in the denominator. They inherit
the existing multiplicative valuation identities

    infinityValue(m_e/m_e') = ofAdd(2*(e0-e0')),
    targetValue(m_e/m_e')   = ofAdd(2*(e1-e1')).

The exponent differences are in the integers, not truncated natural
subtractions. Ordinary orders are the negatives of these exponents:
the infinity order is -2*(e0-e0') and the target order is -2*(e1-e1').
This sign must be retained when adjoining pth-power coefficient
corrections in a future spread argument.

The infinity adapter only needs t!=0. The target valuation additionally
needs the exact curve equation, 2!=0 and Y!=0; these make the target a
nonsingular point with x-t a parameter, and make its secant numerator
4*Y^2 nonzero. No global nonsingularity assumption is inserted. The two
local pole identities do not imply the missing global support or height
estimate.

## Both actual parity kernels

`e0_even_kernel_data` uses a=0, b=-1 and the original t,Y with
Y^2=t^3-1 and t!=0. It returns coordinate exclusion and membership of
the exact `S3poly 0 (-1) t` in that same kernel.

`e0_odd_kernel_data` invokes the frozen N26 transport with p>5,
Y!=0, t!=1 and t!=-2. Its target is exactly `(t+2)/(t-1)` and its
ordinate is exactly `-3*Y/(t-1)^2`; N26's equation and nonzero abscissa
then instantiate the even kernel law at those two expressions. Prime
kernel status remains available from the general instance. N26 also
retains the nonzero transformed ordinate for later target valuation use,
although the kernel theorem itself does not need it.

This completes the concrete ideal and coordinate premises of N23's
two parity endpoints. It does not establish FEI, finite-box circuit
spread, a global genus-one divisor bound, or a completed lower-growth
theorem. Those boundaries agree with the source and gate.
