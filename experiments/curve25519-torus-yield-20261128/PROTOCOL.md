# Matched five-sum yield diagnostic

Freeze before the exact run. Work over the Montgomery reduction
`y^2=x(x^2+486662*x+1)` modulo the 14-bit prime `p=11549`.
Independently enumerate its `11404=4*2851` points; verify `2851`
prime. Use `F_(p^2)=F_p[s]/(s^2-2)`, `h=(8248,4949)`,
`z=(10657,4348)`, and `S=15`. Verify norm one, exact order of `z`,
`h^(2S)!=1`, and all 15 distinct traces. Lift each trace to a curve
point when possible and project with the cofactor 4; discard identity.
Verify each projected column has order 2851 and distinct signed class.

Compare the first five projected coset columns and all eight projected
coset columns, separately, with 16 independently seeded random
same-size prime-subgroup bases. For every base, enumerate all unordered
five-term multisets from its signed columns. Record exact output support
in the prime subgroup and the number of representations of each of 16
fixed same-target queries `R_j=a_j*P+b_j*Q`, `Q=[37]P`. Verify each
query's subgroup identity. The controls and queries use seed 20261128.
The checker may construct a full subgroup log table to verify outputs;
this is an offline diagnostic and is excluded from any IC timing claim.

Amendment before the rank run: for each represented query, retain its
five-column signed coefficient vector, the query coefficient of `Q`,
and the known `P` coefficient. Deduplicate complete relation rows and
compute exact coefficient-matrix rank modulo 2851 for both base sizes
and every control. Verify each row against the subgroup log table;
do not feed the planted `Q` logarithm into the rank calculation.

Retain zero-hit queries and all control outcomes. This comparison tests
five-sum support, relation incidence, and row rank only. It does not measure F4
solving degree or show the cost of finding a representation.
