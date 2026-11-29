# Large torus coset with a quadratic Dickson circuit

## Construction

For the Curve25519 field `p=2^255-19`, take
`F_(p^2)=F_p[s]/(s^2-2)` and the norm-one element `h=-3+2s`.
The two primes `q1=60824497` and `q2=213156431` divide `p+1`.
Set `S=q1*q2=12965132697890207` (54 bits) and
`z=h^((p+1)/S)`. The exact checker verifies that `z` has order `S`
and `h^(2S) != 1`.

The coset `h<z>` supplies **exactly `S` distinct field traces**
`u=Tr(h*z^k)`. Two norm-one elements with equal traces are equal or
inverse; an inverse collision in this coset would imply `h^2` lies in
`<z>`, contrary to the checked `h^(2S) != 1`. The traces are exactly
the roots in `F_p` of the degree-`S` Dickson equation
`D_S(u)=Tr(h^S)`: all `S` distinct traces satisfy it.

The Dickson equation has a quadratic arithmetic-circuit description.
Starting at `(D_0,D_1)=(2,u)`, compute the next pair by binary
doubling using `D_(2n)=D_n^2-2` and
`D_(2n+1)=D_n*D_(n+1)-u`. Its 54-bit index needs a linear number of
auxiliary variables and quadratic equations per summand. This is a
different symmetry from translation by Curve25519 torsion: it is the
inversion-invariant trace of a multiplicative coset in the norm-one
torus over `F_(p^2)`.

## What the check establishes

The [frozen protocol](PROTOCOL.md) and [checker](check.py) verify the
factor primality, exact subgroup order, distinct-trace criterion,
and Dickson identity. Of 1,024 uniform sampled coset exponents,
1,024 had distinct traces and **504 traces lifted** to the
Curve25519 Montgomery equation `y^2=u(u^2+486662u+1)`.
The [raw record](torus-coset.json) includes every exponent, trace,
and quadratic-character result. This is a sample of lift incidence,
not an exact count of curve points in the candidate factor base.

The large trace set clears the *field-coordinate cardinality* gate
that the previous bounded smoothness screen failed. It does not
establish the target-curve factor-base size, useful-relation yield,
five-summand solving degree, or total IC runtime. In particular,
quadratic circuit equations with roughly 54 doubling stages per
summand may be harder to solve than their degrees suggest. An
`O(p^(2/5))` result would require a uniform relation solver and a
complete setup, collection, and linear-algebra cost analysis; this
construction alone supplies neither.

## Reproduction and custody

Run `PYTHONDONTWRITEBYTECODE=1 python3
experiments/curve25519-torus-coset-20261128/check.py` from the
repository root with PARI/GP available. The checker writes the raw
JSON and its embedded protocol and script hashes. File SHA-256 hashes:

`PROTOCOL.md` `65abfa2c9cd986c1a718c8f04e372540e2dea51f893b3d3d7ae2141116bdfd8a`;
`check.py` `79d86c7198a89734033547c906ae2ac92103707eb89a0c9ae720ee9d58494b78`;
`torus-coset.json` `a50313cc8bd1a44f8a4dee07e981bef2c8151fa1a8a8e6a278d81ca9dbcf73ef`.
