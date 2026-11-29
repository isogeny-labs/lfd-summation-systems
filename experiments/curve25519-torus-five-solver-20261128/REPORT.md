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
group identities, all 15 torus traces against the Dickson equation,
and a known five-point relation for each form in both the symbolic
equations and serialized input. The torus witness lies in target
branch 1; the random witness lies in branch 0.

**Scope limit:** the chained three-point system covers finite
intermediate sums. It can omit relations whose selected intermediate
sum is the identity. Exceptional branches must be included before
using it as a complete decomposition predicate. No msolve run or
solving-degree result is claimed here. Input degree and term counts
alone do not bound the five-summand target-test cost needed for an
`O(p^(2/5))` IC algorithm.

Replay: `PYTHONDONTWRITEBYTECODE=1 python3 experiments/curve25519-torus-five-solver-20261128/generate.py`.

SHA-256: `PROTOCOL.md` `1f10f03600b79a77e87b28e5da0fe2841f813d6d51d63202fdb7a14ced38e029`;
`generate.py` `db8dc60e7f695729a1a69d09c0af768fb37fd0cb0424add03d2ee223ab536037`;
`manifest.json` `bdb703a6a8a96b2c0042a24be926633ad0a784eb6755984008863b66308ad59f`.
