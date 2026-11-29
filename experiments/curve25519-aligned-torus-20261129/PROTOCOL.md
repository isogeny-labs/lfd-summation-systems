# Two-torsion aligned torus-trace screen

Freeze before the checker. Use the exact norm-one coset and first 1024
sampled exponents from
`../curve25519-torus-coset-20261128/torus-coset.json`.
For each torus element `a+b*s`, `s^2=2`, with trace `t=2a`, set
`x=(t+2)/4`. Verify `b^2=2x(x-1)` and the transformed membership
equation `D_S(4x-2)=Tr(h^S)`. Check whether `x` lifts to the
Curve25519 Montgomery equation, retain every result, and project the
first 32 lifts by cofactor 8 to check distinct signed prime-subgroup
columns. Compare the lift count with the published unaligned sample,
without interpreting the selected exponents as a scaling theorem.

Derive the normalization of the fiber-product curve
`y^2=x(x^2+A*x+1), w^2=2x(x-1)`. Check that on the target elliptic
curve the function `2x(x-1)` has odd valuation only at the two
geometric points over `x=1`: `x` has a double zero at `(0,0)` and a
double pole at infinity. By Riemann-Hurwitz the double cover has genus
two. Compare with the unaligned trace cover
`w^2=(x^2-4)/8`, which has four generic branch points and genus three.
Check the second elliptic quotient identity on sampled lifted points:
for `x!=0`, `v=y*w/x` satisfies
`v^2=2(x-1)(x^2+A*x+1)`. This is a geometric property only; do not
claim lower Gröbner solving degree or IC runtime without a matched
solver and cost analysis. Record source and checker hashes.
