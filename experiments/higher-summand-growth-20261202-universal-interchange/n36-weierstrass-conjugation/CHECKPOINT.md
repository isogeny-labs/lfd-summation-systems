# N36 qualified checkpoint

The actual standard Weierstrass conjugation and norm adapters passed
Lean4.19.0: final exit zero, 7.797 seconds, 16 exact permitted axiom
answers, no warnings. Independent review accepts the exact source and
its stated scope.

Source: `formal/ICFallDegrees/WeierstrassConjugation.lean`.
SHA256 `935864f0f0b494fa0d05b68ce861025633aeb16530d365a82bbbb463eafa2ecb`;
Git blob `fbdf500ad75e81f20e2c7a2bb074b9f57395eb15`.
Final log SHA256
`4d5044fa5ea7e60e11b4b8c33d525e02d6aef91e704a599809890393b825eeb8`.
The exact summary binds the pinned manifest and existing target-local
dependency; its source-bound custody is independently checked.

The construction uses the existing affine negation polynomial on the
existing coordinate quotient, proves actual involution/injectivity, and
extends it to the same standard function field. The product with a
conjugate is the embedded existing Algebra.norm, by Mathlib's already
proved basis norm theorem. Point evaluation swaps with the opposite point.
The exact norm identity is also available for arbitrary coordinate
fractions. No short-curve, characteristic, nonsingularity or nonbranch
restriction was added to these algebraic laws.

The retained first attempt exposed only a parenthesized subtraction
identity and two explicit applications of the proved involution; the
second passed. No mathematical interface changed. There is no new norm
determinant proof, substitute curve field, native evaluation, placeholder,
additional axiom or raised resource limit.

Next consumers are N39 actual conjugate-point valuation transport and N42
finite norm fibers. Finite support, the global product formula and the
height/spread/FEI argument remain separate. Continuation is PR #370.
