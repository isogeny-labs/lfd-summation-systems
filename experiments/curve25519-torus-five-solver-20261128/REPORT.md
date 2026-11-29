# Five-summand prime-field solver inputs for the torus coset

The [source-pinned generator](generate.py) now makes the missing
algebraic step testable on the same `p=11549` Montgomery reduction and
same eight projected prime-subgroup columns as the
[yield diagnostic](../curve25519-torus-yield-20261128/REPORT.md).
It uses query `j=0`, with `R=aP+bQ` and `(a,b)=(1887,469)`, for all
three forms. Each form has four target inputs, one for each preimage
of `R` under cofactor projection. The source relation rows are read
only after the inputs are written, to check positive witnesses.

The systems have five leaf `(x,y)` pairs, three intermediate
x-coordinates, five curve equations, and four three-point summation
equations. The torus direct form adds `D_15(x_i)=Tr(h^15)`; the circuit
form uses the binary quadratic Dickson ladder; the random control
uses the polynomial whose eight roots are its preimage x-coordinates.
The curve equations exclude the seven torus traces that do not lift.
The selected random control also has eight distinct lifted preimage
coordinates, so the comparison controls the projected factor-base size.

| Form | Variables | Equations | Maximum input degree | Total polynomial terms |
|:--|--:|--:|--:|--:|
| Torus, direct Dickson | 13 | 14 | 15 | 107 |
| Torus, quadratic circuit | 43 | 44 | 4 | 162 |
| Random eight-column control | 13 | 14 | 8 | 107 |

The counts are identical across the four target branches of each
form. The maximum degree of the circuit system is four because its
three-point sum equations remain quartic. The [manifest](manifest.json)
retains SHA-256 hashes and counts for all 12 [msolve inputs](inputs/).
The generator checked the three-point formula on 99 independent
group identities and matched its exact root polynomial against
`V+W` and `V-W` for all 64 ordered pairs in each base. It checked
all 15 torus traces against the Dickson equation,
and a known five-point relation for each form in both the symbolic
equations and serialized input. The torus witness lies in target
branch 1; the random witness lies in branch 0.

## Completeness for the nonzero target

The [standard three-point summation condition](https://people.maths.ox.ac.uk/petit/files/16PKC_primeECDLP.pdf)
has, for two rationally liftable x-coordinates, exactly the finite
x-coordinates of the two possible signed sums as roots, with the
usual degree drop when a sum is the identity. Chaining it therefore
represents every signed five-point sum whose selected two-, three-,
and four-point partial sums are finite. Because the leaf `y_i`
variables are constrained by the curve equations, any chain root
can be oriented consistently by choosing leaf signs. Matching the
final target x permits an overall sign flip, which leaves every leaf
x-coordinate unchanged.

For the fixed nonzero target, an identity intermediate can be avoided
by reordering. Work in the prime-order subgroup of order `r=2851`.
If the sum `S_k` of `k` remaining nonzero summands is nonzero, select
a last element unequal to `S_k`. One exists: if all `k` elements
equaled `S_k`, then `(k-1)S_k=0`, impossible for `k=3,4,5<r`.
Removing it leaves a nonzero sum. Repeating at `k=5,4,3` produces
an order with nonzero two-, three-, and four-term projected partial
sums. Their full-curve preimage partial sums cannot be the identity,
because cofactor projection would then be zero. The checker applied
this construction to every unordered signed five-multiset in both
eight-column bases: **15,502 nonzero-output torus multisets and
15,504 random ones, with zero reordering failures**. Two torus
multisets have zero total and are outside the fixed nonzero-target
claim. Thus the finite chain is complete for the specified nonzero
target and these nonzero projected bases; the input generator does
not claim an identity-target construction.

No msolve run or solving-degree result is claimed here. Input degree
and term counts alone do not bound the five-summand target-test cost
needed for an `O(p^(2/5))` IC algorithm.

Replay: `PYTHONDONTWRITEBYTECODE=1 python3 experiments/curve25519-torus-five-solver-20261128/generate.py`.

SHA-256: `PROTOCOL.md` `733c1064f9fc04c2ab54abaeeac43f6f06afd184dfd7c69438c1510d81a2288b`;
`generate.py` `6c6a870adf1d3ffd47d80c9e4a6d3988c9c50725472eb414f69f885c1297c099`;
`manifest.json` `7c09bc9243e6c5f36bb53ec17c9b16a227bb0caca1858a24c9b3e2574d89d92c`.
