# N40 qualified checkpoint

The generic polynomial valuation law and its actual nonbranch and branch
instances passed Lean 4.19.0: exit zero in 5.852 seconds, four exact
permitted-axiom answers, no warnings. Independent review accepts the exact
source and its stated hypotheses.

Source: `formal/ICFallDegrees/PolynomialValuationMultiplicity.lean`.
SHA256 `b3d7d03e8ad6fa34a328117f579ab929f58bf28cfde4125d862a2a0952a4ba86`;
Git blob `3539ccb80e89e733020be2e068fbb181573e1238`.
Final log SHA256
`87f88346dfc8c0041d557d44415aa780d77a0e8ab6e23ddd5c1da4718bfb706d`.
The source-bound summary binds both direct project imports and the pinned
Mathlib manifest. The independent review and its receipt bind that summary,
log, source and six-field gate.

The generic law factors a nonzero polynomial by the existing exact root
multiplicity theorem. Its residual factor has valuation one by the explicit
residue-unit hypothesis. The actual coordinate polynomial map and point
evaluation agree by the existing quotient lift theorem. This gives exponent
minus the root multiplicity at nonbranch points, and minus twice the root
multiplicity at branch points, with the existing actual local valuations.
The zero polynomial is explicitly excluded; multiplicity zero and a zero
image of the linear generator remain valid generic cases.

Failed attempts and their source receipts are retained. The final changes
make the named point-evaluation and algebra-map expressions explicit and
use a lint-clean integer normalization. They change no mathematical
hypothesis or interface. No new axiom, placeholder, native evaluation or
resource-limit override was introduced.

N42 consumes these laws with the actual conjugation/norm identity. The
global product formula, support and height/spread/FEI argument are separate
obligations. This component continues in PR #370.
