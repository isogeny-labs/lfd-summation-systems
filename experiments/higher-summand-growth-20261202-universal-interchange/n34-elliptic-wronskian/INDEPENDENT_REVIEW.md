# N34 actual elliptic Wronskians: independent review

**Verdict: pass for the actual standard-field Wronskian instances,
including the unscaled tangent derivation and literal source-coordinate
monomials.** Linear independence remains explicit; it is the correct
independence over the pth-power field. This module does not assert a
height, circuit-spread, or FEI conclusion.

Reviewer: `/root/interchange_review`, independent of source author and
sole Lean compiler owner `/root/interchange_proof`. Parent PR: #365.
The complete final source and its N29/N30 composition were inspected.
No Lean process or additional scientific control was run for this review.

## Exact qualification

- Source: `formal/ICFallDegrees/GrowthEllipticWronskian.lean`.
- SHA256:
  `337e143cfbc1508671426cec5fb639cf9870e5583aad2e1cccbb78ff002a8ced`.
- Git blob: `8074f307980403f706004af8aea516d426e7dda1`.
- Command from `formal/`:
  `lake env lean -o .lake/build/lib/lean/ICFallDegrees/GrowthEllipticWronskian.olean ICFallDegrees/GrowthEllipticWronskian.lean`.
- Exit 0 in 8.397 seconds, Lean 4.19.0 and Mathlib
  `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
- Log SHA256:
  `61cd977d9d9feb7809123cd874133285c7e8ec87b27116c0231345c8e20a71f7`.

All five exact printed audits match source, final log and summary,
without duplicates and with only `propext`, `Classical.choice` and
`Quot.sound`. Source/blob, both direct project dependency hashes,
manifest and log match the receipt. The final source/log contain no
placeholder, new axiom, native evaluation, resource-limit override,
error or warning. The companion review receipt pins the summary hash.

## Actual coefficient field and exact derivation instances

For prime p>2 and a,b in ZMod p, every carrier is literally
`(shortCurve a b).FunctionField`. The coefficient field is N29's actual
`frobeniusField p` inside that same carrier. The generic local endpoint
takes D!=0 and an explicit F^p-linearly independent family f.

It invokes N30's generic criterion once. The constant-image premise is
discharged by N29's proved `standard_derivation_eq_zero_iff_mem`: a
D-constant z is packaged as the actual subtype element of F^p, whose
algebra-map image is definitionally z. Thus neither the kernel equality
nor the extension degree is reintroduced as an assumption. The proof
does not replace F^p-independence with independence over ZMod p.

`fieldDerivation_ne_zero` works over any field with 2!=0: if the
unscaled tangent derivation were zero, its scalar multiple defining the
normalized derivation would also be zero, contradicting N28. The
prime-field helper proves 2!=0 from p>2. The named unscaled and
normalized Wronskian endpoints then instantiate the same generic law
with their corresponding actual derivation and nonzero proof.

Both use the same N30 matrix, with derivative orders in rows and
function indices in columns. They retain all natural family sizes,
including the empty determinant. No unproved equality between the two
Wronskians, no change-of-derivation formula, and no new characteristic
restriction is used.

## Literal monomial consumer and remaining boundary

`monomial_det_ne_zero` substitutes exactly

    i |-> GrowthSpread.mono (coordinates a b t Y) (e i)

into the unscaled endpoint. The coordinate vector is N27's literal
fieldX/secant-companion vector. The order and multiplicities of the
family e are unchanged. If duplicates or a zero function would violate
independence, the stated independence premise excludes that case; the
theorem does not silently assume it for arbitrary e.

The monomial theorem needs no additional equation or nonzero guard on
t,Y because the Wronskian law applies to every explicitly independent
family of functions. The geometric height application must separately
use the actual target equation and its guards. Erased circuit
independence comes from the already-proved generic circuit adapter and
has not yet been bundled into this module.

The result is suitable for the proposed algebraically closed-constant
height route: first obtain determinant nonvanishing over F/F^p, then
transport it through an injective map compatible with the derivations.
Neither that field embedding nor the local/global height proof is
provided or assumed here. The unscaled derivation remains the intended
consumer for the later local order-loss bounds.
