# Five-summand torus algebraic input

Freeze before generation. Reuse the `p=11549`, `E: y^2=x(x^2+486662x+1)`,
order-`2851` subgroup, cofactor `4`, selected torus coset of order 15,
first eight-column random control, and query `j=0` from
`../curve25519-torus-yield-20261128/yield.json`. The input generator
must use only curve, factor-base, and query data to construct equations;
the recorded relation rows may be used only after generation to verify
a positive witness.

For each of four target preimages `R' + T` under `[4]`, generate a
prime-field msolve input with five leaf coordinates `(x_i,y_i)`, three
intermediate x-coordinates, five lift equations, and a chain of four
standard three-point summation equations. Independently check the
three-point equation against group addition on at least 99 identities.
This chain covers finite intermediate sums. Record its exceptional
infinity limitation; it is not a complete decomposition predicate until
those branches are added or a completeness proof excludes them.
For torus membership generate (a) the direct degree-15 Dickson
equation and (b) the binary quadratic Dickson circuit. For the random
same-size base generate the exact product polynomial of its eight
preimage x-coordinates. The random base's projected subgroup columns
must match the frozen control. All inputs must have the same query and
eight signed projected columns; all four target branches must be kept.

Evaluate both the symbolic equations and the serialized input text on
a known five-point relation for
each base without putting that relation into the equations. Record
input hashes, variable/equation counts, maximum input degree, and
term counts. This stage prepares and validates inputs. Do not report
solver degree or runtime without a separate solver run and its raw log.
