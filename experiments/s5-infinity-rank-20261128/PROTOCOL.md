# Frozen S5 infinity and useful-rank audit

Frozen before the audit implementation. This is a rank and degeneracy
analysis of the already measured degree-19 Koblitz four-summand cell,
not a new relation search or a timed solver comparison.

## Identity

Use `y²+xy=x³+1` over `F_(2^19)`, modulus `524327`, group prime-subgroup
order `r=130873`, cofactor `h=4`, and the exact abscissa base
`[1,3,5,6,7,8,11,13]`. Reuse the frozen direct pair-table source at
SHA-256 `3f5a2a8709f9a84fad145f0d9ce56e2c40be0dc0842d21ad698565144454306f`
and the group law at SHA-256
`0e5a650d3717ac029e3cbbc10c8e7f1525c11f46461d651187ce40d89c25afe1`.

Four target strata:

1. The prior positive prime-subgroup target `(238313,23725)`.
2. The prior negative prime-subgroup target `(165165,232688)`.
3. A base-pair target `(304832,456097)`, the first nonidentity
   prime-subgroup point in the ordered signed-base-pair scan. It is a
   positive control for the intermediate-identity branch.
4. The identity target `O`, a separate homogeneous-relation control.

The exploratory direct scan before freeze observed 24, 0, 80 and 176
ordered abscissa rows for these four strata. These counts select controls;
the audit must independently replay and verify them.

## Equivalence and rank questions

Enumerate all signed base pairs directly and all four-point relations
with the frozen pair-table routine. Verify every returned point tuple by
group addition and source-row hash. For each target, count separately:
ordered abscissa tuples, unordered abscissa multisets, canonical signed
point multisets, and classes with an inverse pair in any position. Count
fixed-pairing O-compatible rows (`x1=x2` plus a valid residual two-point
sum). Do not equate raw row count with relation-matrix rank.

Project every base point by `[4]` into the prime subgroup. Drop columns
whose projection is `O` and merge exactly equal or inverse projected
points. Encode each verified signed relation as a coefficient vector over
`F_r`; for finite target `R`, normalize relations summing to `-R` by
negating all coefficients and append the target coefficient `-1`.
For target `O`, append zero. Compute exact modular rank of m=2 and m=4
row sets, their union, and the incremental m=4 rank over m=2. Retain the
coefficient rows and basis projections for independent replay.

The mathematical claim to test is: if an intermediate pair sums to `O`,
it contributes a canceling inverse pair, and the four-point equation
reduces to the residual two-point equation. Thus its *new* rank over
the same m=2 relation set is zero. This does not assert that every
four-point relation to target `O` is trivial; classify those separately.
For the prime-subgroup projection, record any torsion-only class.

No wall-time, solving-degree, or ECDLP speed conclusion follows from the
rank screen. Preserve all raw per-class data and a machine-checkable
summary.
