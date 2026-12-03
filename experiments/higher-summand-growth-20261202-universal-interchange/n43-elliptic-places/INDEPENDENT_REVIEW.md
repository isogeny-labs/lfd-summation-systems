# Independent review of N43: actual places and coordinate product formula

**Disposition: pass for the exact coordinate-ring product formula and
finite support enclosure.** Reviewer: `/root`, independent of source
author `/root/interchange_review` and sole compiler
`/root/interchange_proof`. The review inspected the complete final source,
gate, retained first diagnostics, exact successful compiler log, summary,
N42 norm-fiber source and the existing infinity valuation construction.
No additional Lean process was run by the reviewer.

## Exact qualification

| Item | Binding |
| --- | --- |
| Source | `formal/ICFallDegrees/GrowthEllipticPlaces.lean` |
| Source SHA256 | `c754474102d9e6449a88443b2f398f072dfa0b070adb7523e5e8019d4335b893` |
| Git blob | `debc321113061fe40a5bcbe3930adcd50d7aebf4` |
| Compiler | Lean 4.19.0, commit `6caaee842e94` |
| Mathlib | `c44e0c8ee63ca166450922a373c7409c5d26b00b` |
| Manifest SHA256 | `98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547` |
| Final result | Exit zero in 11.96 seconds; 21 distinct exact axiom answers; no diagnostics |
| Final log SHA256 | `22b2061588ee55ab62744d766ff8d51d227c946c66f57a5c48c7aaae71f1422b` |

The source, Git blob, actual log, printed declaration set, allowed axiom
sets, direct project import set and hashes, manifest and review evidence
are independently recomputed in the accompanying receipt. The final
qualified source contains no placeholder, additional axiom, native
evaluation or raised resource limit. The first attempt is preserved as
failed evidence, including its unqualified `sorryAx` answers. Its repairs
restrict a coordinate rewrite to one summand and use the pinned root
namespaces of the exponent laws; no mathematical statement was weakened.

## Carrier, hypotheses and finite fibers

The place index is exactly the existing `(shortCurve a b).Point`. The
zero constructor uses the existing infinity valuation. A finite constructor
uses N39's valuation of the actual point local ring on the same standard
function field. There is no assumed product-formula structure or substitute
curve model.

The finite fiber over t is the image of the attached distinct roots of
`X^2-C(cubic a b t)`. This quadratic is nonzero over every field, including
when its constant is zero. Its root equation is the actual short-curve
equation. The explicit nonzero discriminant supplies nonsingularity via
Mathlib's existing equivalence; point equality is equality of the two
coordinates with proof irrelevance. Infinity is excluded. Membership says
exactly that a finite point's abscissa is t, which proves coverage and
disjointness of different fibers.

If cubic(t)=0, the fiber is the branch singleton. Given any square root Y,
the fiber is the pair with ordinates Y and -Y. The pair identity permits
coincident points, but the product over two factors is used only after
proving distinctness from `2≠0` and `Y≠0`. Thus a branch point is counted
once. Algebraic closure is introduced only where existence of a square
root or complete splitting is needed. The finite fiber and support
membership lemmas themselves remain over an arbitrary field.

## Support, multiplicities and signs

For a nonzero coordinate-ring element u, its actual norm N is nonzero by
the existing coordinate basis norm criterion. The support enclosure is
infinity plus the disjoint fibers over the distinct roots of N. A finite
point outside it has N(t) nonzero; N42 then proves that its actual valuation
is one. This establishes a genuine finite enclosure for every nonunit
value, not merely a list of possible zeros. Infinity is deliberately
included even when its value is one.

N42 gives the same fiber product in both cases: `ofAdd(-rootMultiplicity
N t)`. In the branch case its proof has already cancelled the factor two
coming from the polynomial valuation, so N43 correctly inserts a single
factor. The nonbranch case multiplies the two distinct point values.

Taking distinct roots as the finite index does not lose multiplicity.
The source uses the existing `count_roots` law, then the multiset
count-sum identity, then `natDegree_eq_card_roots` under actual splitting.
It obtains the full norm degree, including repeated norm roots. The zero
polynomial convention is harmless in that generic summation lemma; the
coordinate product endpoint separately retains u nonzero and hence N
nonzero. Nonzero constants have an empty finite root union and are also
covered.

Disjoint fibers justify the product over the union. Its value is
`ofAdd(-natDegree N)`. The existing infinity valuation on the actual
coordinate image is exactly `ofAdd(natDegree N)`, so the final product is
one by addition of the opposite integer exponents. This is the correct
multiplicative valuation convention: zeros have negative exponents and
poles have positive exponents. No factor, residue weight, or extra branch
multiplicity is inserted in the cancellation.

## Fidelity and boundary

The proved global statement is for nonzero elements of the actual affine
coordinate ring, embedded in its existing function field, over an
algebraically closed field with nonzero discriminant and characteristic
different from two. It supplies both the explicit finite support enclosure
and the exact product on that enclosure. It does not yet state the product
formula for arbitrary fractions, construct integer exponent functions,
prove the six-point coordinate support bound, or conclude a cofactor
height, spread, FEI or higher-summand growth theorem. Those remain separate
consumers. N43 is outside the already frozen N12–N40 first publication
batch and continues under PR #370.
