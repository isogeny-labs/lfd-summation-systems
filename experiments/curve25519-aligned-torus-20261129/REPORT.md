# Two-torsion aligned torus trace on Curve25519

The original [norm-one torus coset](../curve25519-torus-coset-20261128/REPORT.md)
uses the trace `t=z+z^(-1)` directly as a Montgomery x-coordinate.
Here set `x=(t+2)/4`, so the torus inversion branch value `t=-2`
maps to Curve25519’s rational two-torsion x-coordinate `x=0`.
The field-coordinate set still has exactly
`S=12965132697890207` distinct elements, and its membership
equation is `D_S(4x-2)=Tr(h^S)`. This affine change does not reduce
the Dickson index or, by itself, its binary-circuit size.

## Cover geometry

Writing `z=a+b*s` with `s^2=2` and norm one gives `t=2a` and
`x=(a+1)/2`. The norm equation becomes

`w^2=2x(x-1)`, with `w=b`.

Together with the target curve
`y^2=x(x^2+486662x+1)`, this defines a double cover of Curve25519
after normalization. On the target elliptic curve, the function
`2x(x-1)` has an even-order zero at `(0,0)` because x has order two
there, and an even-order pole at infinity because x has pole order
two. It has odd-order zeros at the two geometric points over `x=1`;
the curve RHS there is `486664`, which is nonzero. These are exactly
two branch points. Riemann–Hurwitz gives **genus two** for the
normalized cover. For the unaligned trace, the analogous equation
is `w^2=(x^2-4)/8`; both `x=2` and `x=-2` have two nonramified target
points, giving four branch points and genus three.

The aligned cover has a second elliptic quotient: away from `x=0`,
put `v=yw/x`. Then
`v^2=2(x-1)(x^2+486662x+1)`. The three sign involutions on
`(y,w)` explain the two elliptic quotient maps. This geometry is a
candidate source of extra algebraic structure, not an ECDLP
reduction or a solver-cost bound.

## Exact checks and limits

The [frozen checker](check.py) replayed the original 1,024 sampled
torus exponents and verified `w^2=2x(x-1)`, the transformed Dickson
equation, and the second elliptic quotient identity on every
applicable lift. It counted **531 aligned lifts versus 504 unaligned
lifts** on those same exponents: 260 lifted in both constructions,
244 only in the original, 271 only in the aligned construction, and
249 in neither. The first 32 aligned lifts gave 32 distinct signed
prime-subgroup columns after cofactor-8 projection. Every result is
in the [raw record](aligned-torus.json).

These sample counts do not establish full factor-base cardinality,
independent useful-relation yield, lower solving degree, or
`O(p^(2/5))` IC runtime. A matched five-summand solver comparison
must use the same targets and controlled projected base size and
charge setup, failed branches, extraction, and linear algebra.

Replay: `PYTHONDONTWRITEBYTECODE=1 python3 experiments/curve25519-aligned-torus-20261129/check.py`.

SHA-256: `PROTOCOL.md` `6cad0a9c2b26943837167795b85134b04f8f0284ed219c56ba1576d5f4b8fcbc`;
`check.py` `4fb46a78a3fe966e5a10bb0235d6ec61c8fc50351551b28b4e17d7ada39cd59e`;
`aligned-torus.json` `4e770431a04d1eca85fc32669a8874f68bfe83edbeb64551016a074ea45d41f7`.
