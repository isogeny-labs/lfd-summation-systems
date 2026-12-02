# Independent arithmetic review of the dimension-two Jacobian control

2026-12-02 UTC. Parent evidence: PR #337 (tracking PR #333), `LFD-ECC2K130-JACOBIAN`.
This is a second agent's mathematical and implementation review, not an
external human review. Its conclusions concern the frozen dimension-two
control. The genus-130 realization question remains open.

## Inputs and review boundary

The read-only review used these unchanged inputs, identified by Git blob:

| Input | Blob |
|---|---|
| `2026-12-02-jacobian-f8-execution-receipt.md` | `9cced54a84e533205039e9e6152ec07978c7196d` |
| `2026-12-02-jacobian-finite-orbit-certificate.md` | `5d4406c4ae45cc554d2f2c1b639a3be5bc24d4ac` |
| `2026-12-02-jacobian-orbit-jet-independent-replay.py` | `ba9d8cbf48d272c67bcf5844bc223ec2cb31e25b` |
| `2026-12-02-jacobian-degree-two-tangent-cones.md` | `3be304a3777f8eda11be2d00d39c6bd726923e9b` |

The field, curve, basis order, section columns and common cover are unchanged:

\[
E:y^2+xy=x^3+1,\qquad
z=(y+1)/x,\qquad
T(X,Y)=(X-(F-1)Y,[3]Y).
\]

Here `F` denotes the Frobenius **isogeny**. Arithmetic Galois action will be
written `sigma` below; its semilinear tangent action must not be confused
with the zero differential of the Frobenius isogeny.

The new Rust replay is an implementation under review. Its exact final
source, compiler and execution hashes belong in the parent execution
receipt. The mathematical derivations below do not depend on a successful
compilation, and none proves the archived global section construction on
its own.

## 1. Boundary chart first jets independently derived

At the origin use `u=x/y` and put `h=u^2*x`. Substitution into the elliptic
equation gives

\[
h^2(h+1+u)=u^6.
\]

The unit solution therefore satisfies `h=1+u mod u^2`. Also
`z=u^-1+u^2/h`. Multiplying the outer basis `(1,x,z)` by `u^2` gives value
and first Hasse coefficient

\[
(0,1,0),\qquad (0,1,1).
\]

For the inner basis
`(1,x,...,x^7,y,xy,...,x^5*y,z)`, multiply by `u^14`. The only terms
contributing through degree one are `u^14*x^7=h^7=1+u mod u^2` and
`u^14*x^5*y=u*h^6=u mod u^2`. The inner jets are consequently
`e7` and `e7+e13`, with zero-based indices. This derives the origin chart
normalization rather than trusting its hardcoded vectors.

At `P=(0,1)` put `v=y+1`. The curve equation becomes

\[
v^2+x(1+v)=x^3.
\]

Its local solution starts `x=v^2+v^3 mod v^4`. More directly, the exact
identity

\[
v z=v^2/x=1+v+x^2
\]

gives the needed normalized jets. Multiplying either basis by `v` gives
outer jets `e2`, `e0+e2`, and inner jets `e14`, `e0+e8+e14`.

At `Q=(1,0)` and `-Q=(1,1)`, the parameter `x-1` is regular. Implicit
differentiation gives `y'=(x^2+y)/x` and `z'=1+x^-2`. Thus `z'=0` at
both points, while `y'=1` at `Q` and `y'=0` at `-Q`. These calculations
agree with every affine and boundary first-jet basis used in the frozen
Python replay.

**Verdict:** no error found in the boundary normalization or first-jet
formulas. Their interpretation as jets of the intended divisor still
uses the global line-bundle identification.

## 2. A coverage assertion needed a narrower interpretation

The final assertion in the frozen Python source checks that every
degree-three orbit coordinate is `O` or has `x` in `{0,1}`. That does not
establish that a coordinate requires a boundary chart: `x=1` is regular.

The five **chosen** source representatives all require at least one
boundary chart. However, four of their target orbits admit a different
source representative with two regular affine coordinates. This can be
checked entirely in `E(F8)=E(F2)=Z/4`, writing `Q` as `1`, `P` as `2`,
and using `T(a,b)=(a,3b)`:

| Chosen source representative | Its target orbit in `(Z/4)^2` | An alternate regular affine source lift |
|---|---|---|
| `(Q,O)` | `(1,0),(0,1),(3,3)` | `(3Q,Q)` |
| `(-Q,O)` | `(3,0),(0,3),(1,1)` | `(Q,3Q)` |
| `(P,O)` | `(2,0),(0,2),(2,2)` | None |
| `(Q,P)` | `(1,2),(2,3),(1,3)` | `(Q,Q)` |
| `(P,-Q)` | `(2,1),(3,1),(3,2)` | `(3Q,3Q)` |

The five sets are disjoint and their union is all fifteen nonzero target
pairs. Therefore dropping the five prescribed representatives loses all
five prescribed tests. An exhaustive affine scan could retain four
orbits but would still miss the orbit represented by `(P,O)`.

The Rust continuation makes both facts explicit: it applies `T` to each
chosen source representative, verifies coverage of the actual target
orbits, and checks the number of orbits admitting alternate regular
affine lifts is four. It also applies `T` to all six nonzero source pairs
`(X,[2]X)` of order seven, checks their images exhaust the nonzero
`g^2`-fixed points, and verifies the two signs are exactly one length-two
`g`-orbit for each `x` coordinate. The same checks were independently
executed during this review using the frozen field routines, and the
degree-three coverage was separately checked using only arithmetic
modulo four.

This is a correction to the interpretation and strength of a control,
not a change to any frozen jet value or genus calculation.

## 3. Full degree-two tangent cones

Write the common-cover section in the archived compact form

\[
f=P(w)+Q(w)+(z(x)+s(w))R(w)+xL(w),
\qquad z^2+z=x+x^{-1}.
\]

For local parameters `u=x-x0`, `v=w-w0`, put

\[
z_1=1+x_0^{-2},\quad z_2=x_0^{-3}+z_1^2,
\qquad s_1=1+w_0^{-2},\quad s_2=w_0^{-3}+s_1^2.
\]

These are Hasse coefficients, not second ordinary derivatives. With
`d=z(x0)+s(w0)`, the quadratic initial form is
`a*u^2+b*u*v+c*v^2`, where all right-hand polynomials are evaluated at
`w0`:

\[
\begin{aligned}
a&=z_2R,\\
b&=z_1R'+L',\\
c&=P^{[2]}+Q^{[2]}+dR^{[2]}+s_1R'+s_2R+x_0L^{[2]}.
\end{aligned}
\]

For a polynomial, `P^[2]` denotes the coefficient of `v^2` in
`P(w0+v)`. The exact local quadratics in the frozen F8 encoding are:

| `x0` | `w0` | Section | `(a,b,c)` |
|---|---|---|---|
| 2 | 7 | A | `(5,3,5)` |
| 4 | 2 | C=A+B | `(6,5,6)` |
| 7 | 4 | B | `(3,6,3)` |

All three mixed coefficients are nonzero, so the two geometric tangent
lines are distinct. Both signs of each lifted point give the same
quadratic. The Rust implementation computes these coefficients by
solving the local `y` series modulo the cube of its parameter and
contracting the original tensor basis, a different calculation from
the displayed compact formulas. The two calculations agree.

## 4. Direct descent of the two node branches

The invariant differential on this Weierstrass curve is `omega=dx/x`.
This is the specialization of `dx/(2y+a1*x+a3)`; see Milne,
[Elliptic Curves, second edition, Chapter II](https://www.jmilne.org/math/Books/EC2.pdf).
Use invariant tangent coordinates

\[
r=du/x_0,\qquad s=dv/w_0.
\]

The corresponding quadratic coefficients are
`(A,B,C)=(a*x0^2,b*x0*w0,c*w0^2)`:

| `x0`, section | `(A,B,C)` | Finite slopes `t=s/r` in F64 encoding |
|---|---|---|
| 2, A | `(3,5,7)` | `14,23` |
| 4, C | `(5,6,2)` | `23,25` |
| 7, B | `(6,3,4)` | `14,25` |

The slopes use `F64=F2[X]/(X^6+X+1)` and the least root `15` of
`t^3+t^2+1` for the frozen F8 embedding. Every `C` is nonzero, so there
is no omitted projective root at infinity. The listed two roots solve
`A+B*t+C*t^2=0`.

Let

\[
H=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
S_0=\begin{pmatrix}0&1\\1&1\end{pmatrix}.
\]

In invariant tangent coordinates `dT=H`: `dF=0`,
`d(F-1)=-1=1`, and `[3]` has differential one in characteristic two.
The split target's arithmetic action is `g=S*sigma`, whose tangent
action is `S0*sigma`, where `sigma` squares coefficients semilinearly.
Because `T` is defined over F2 and is etale, its local inverse at the
selected lift gives the lifted action

\[
\widetilde g=H^{-1}S_0H\,\sigma=S_0^2\sigma,
\qquad
\widetilde g^2=S_0\sigma^2.
\]

The enumerated cover identities ensure that each chosen degree-two
source point is fixed by this lifted square. On the projective tangent
vector `(1,t)`, the square acts as `(t^4,1+t^4)`. Thus the tangent slope
map is

\[
t\longmapsto (1+t^4)/t^4.
\]

Every listed tangent slope is individually fixed. At an ordinary node,
each of the two distinct tangent lines determines its unique smooth
branch. Individual fixedness therefore proves both branches descend
to the node's F4 residue field, conditional on the same global
identification as the node calculation. This does not use the
normalization point-count argument in PR #330.

A discriminating orientation control replaces `S0*sigma^2` by
`S0^2*sigma^2`. Its slope map is `t -> 1/(1+t^4)`, which sends
`14 -> 23 -> 25 -> 14` and fixes none. Checking only that an unordered
set of slopes is preserved would be insufficient to prove split
branches; the positive test must check each line individually.

## 5. Second review of the hyperelliptic consequence

The following deduction was proposed independently by the geometry
reviewer and checked here. It retains the global identification,
descent, integrality and genus-three premises.

Simultaneous inversion of the two source points fixes each section:
it fixes `x,w` and sends `z,s` to `z+1,s+1`, leaving the compact
formula unchanged. Since `T` commutes with inversion, the divisor and
its normalization `N` inherit the involution over F2.

The reduced geometric two-torsion of `E` consists of `O` and `P`:
the affine inversion formula is `(x,y) -> (x,x+y)`, whose fixed
points have `x=0`, and the curve then forces `y=1`. Hence the split
surface has exactly four geometric inversion-fixed points. On these
points `c=F-1` vanishes and `[3]` is the identity, so the common cover
identifies them with the four reduced two-torsion points of the
target. Its three nonzero points form the rational degree-three
orbit represented by `(P,O)`.

That representative has zero section value and nonzero first jet in
all three candidates. Descent gives three smooth fixed points on
each divisor. The rational cusp has exactly one normalization
preimage, which is the fourth fixed point. No further fixed point
on `N` can exist, because its image would have to be one of these
four target points. The two degree-two nodes are exchanged by
inversion, and contribute no fixed point.

The involution is nontrivial, since a curve cannot be contained in
the finite reduced two-torsion locus. Its fixed function field gives
a separable degree-two quotient `N -> Q`, including in characteristic
two. Each of the four fixed geometric points has ramification index
two, and its different exponent is at least two. The Riemann-Hurwitz
formula with the different therefore gives

\[
4=2(2g(Q)-2)+\deg(\mathrm{Diff}),\qquad
\deg(\mathrm{Diff})\geq8.
\]

Consequently `g(Q)=0`, the different has degree eight, and all four
geometric different exponents equal two. The rational cusp image is
an F2 point of `Q`, so `Q` is isomorphic to `P1/F2`. Thus each of the
three conditional genus-three normalizations is hyperelliptic over
F2. The wild different bound, rather than the tame fixed-point
formula, is essential here; see the Stacks Project,
[Riemann-Hurwitz, Lemma 53.12.4](https://stacks.math.columbia.edu/tag/0C1B).

**Second-review verdict:** the deduction is valid under the stated
premises. It identifies an additional structure of the small control;
it neither constructs nor excludes a genus-130 target Jacobian.

## 6. Completeness and uniqueness of the fourteen-model screen

The separate Rust source
`2026-12-02-jacobian-genus3-model-screen.rs` enumerates equations

\[
y^2+y=x+c+\frac{r(x)}{x^3+x+1},
\qquad c\in\mathbb F_2,\quad
0\ne r\in\mathbb F_2[x],\quad\deg r<3.
\]

There are fourteen literal equations. The required completeness statement
is stronger than simply calling this a candidate family. It follows from
the reviewed branch data as follows.

1. The quotient is `P1/F2` and the degree-two cover is Galois over F2.
   Artin-Schreier theory therefore supplies an equation `y^2+y=f(x)`
   with `f` in `F2(x)`. This works over F2, not just its algebraic closure;
   see [Stacks Project, Lemma 9.25.1](https://stacks.math.columbia.edu/tag/09I7).
2. Replace `f` by `f+g^2+g` to reduce its pole orders. This can be done
   over F2 at every irreducible finite place: its residue field is finite
   and hence perfect. For a leading pole term of even order `2m`, choose
   a polynomial representative of the square root of its leading residue
   and divide it by the irreducible uniformizer to the power `m`.
   Its Artin-Schreier coboundary removes the leading term and only adds
   lower-order terms at that place. This rational function has no other
   finite poles and vanishes at infinity. Repeating removes all even
   leading orders. Polynomial terms of even degree are removed similarly
   at infinity. Thus the reduction does not require an extension of the
   constant field.
3. A pole of reduced odd order `m` has different exponent `m+1` for
   a degree-two Artin-Schreier cover. The four different exponents already
   proved to equal two therefore force all four reduced poles to be
   simple. For the pole/ramification relation, see Pries and Zhu,
   [The p-rank stratification of Artin-Schreier curves, Section 2.2](https://www.math.colostate.edu/~pries/Preprints/12paper34clean1210.pdf).
4. Move the unique rational branch point to infinity by an F2 coordinate
   on the quotient. The remaining branch place is an irreducible cubic
   `h`. Partial fractions force `f=a*x+c+r/h`, with `deg r<3` and
   `r!=0`. A simple pole at infinity forces `a!=0`, so `a=1` over F2.
   Irreducibility of `h` ensures every nonzero `r` of degree below three
   is nonzero at each of its three geometric roots.
5. The only monic irreducible cubics over F2 are `x^3+x+1` and
   `x^3+x^2+1`. The F2 substitution `x -> x+1`, which preserves
   infinity, interchanges them. Hence it is sufficient to fix
   `h=x^3+x+1`. For `r=a2*x^2+a1*x+a0`, that substitution changes
   `r` to `a2*x^2+a1*x+(a0+a1+a2)` and changes `c` to `c+1`.
   These are exactly the transformations checked in the Rust screen.

This proves that every normalization satisfying the reviewed hypotheses
is F2-isomorphic to at least one member of the enumerated family. It is
not necessary to prove that all fourteen family members are mutually
nonisomorphic to use the screen's unique survivor.

The point-count implementation was reviewed and independently executed
with the parent's pinned Rust 1.85.1 compiler. At every regular finite
`x`, it directly enumerates all `y`, and separately checks the
Artin-Schreier trace criterion. Each finite simple pole contributes one
normalization point over its residue field; infinity contributes one.
The cubic has no roots over F2 or F4 and three simple roots over F8, so
the pole contributions over the three fields are respectively `1,1,4`.
The source verifies the denominator derivative and lack of numerator
cancellation at each F8 root. It preserves every rejected candidate.

The independent execution returned exactly one survivor:

\[
\boxed{y^2+y=x+\frac{x}{x^3+x+1}+1.}
\]

It has point counts `(1,5,4)` over F2, F4, F8. The source checks the
Newton-identity reconstruction of its genus-three Frobenius polynomial
and its factorization as

\[
(X^4-X^3-X^2-2X+4)(X^2-X+2).
\]

**Classification verdict:** under the finite-certificate and geometric
hypotheses already stated, each of the three preferred divisor
normalizations is F2-isomorphic to the smooth projective model of this
equation. This follows from proven family membership and uniqueness
within that complete family. Equality of Weil polynomials alone would
not imply it. The computation, taken without the family-membership
proof, establishes only a unique zeta-compatible member of the displayed
family.

This is an abstract isomorphism-class identification. No rational
functions implementing an isomorphism to an archived divisor, no
explicit map from this equation into B, and no evaluatable higher
dimensional transfer have been constructed by this review.

## Execution and remaining limitations

This review rederived the boundary charts, computed the full tangent
quadratics from the frozen coefficients, checked the six tangent
lines under the correct and wrong semilinear actions, and checked
the source-to-target orbit association. Those exploratory arithmetic
checks ran in temporary Python code using the frozen field routines;
the orbit calculation modulo four used no elliptic-curve routines.
The persistent standalone implementation and its execution receipt
are the Rust continuation in the parent task.

An initial reviewer invocation of `rustc +1.85.1` triggered a default
toolchain installation and failed before compilation with `No space left
on device` while downloading `rust-docs`. This is an infrastructure
failure, not a failed mathematical test. The parent subsequently supplied
a minimal installation on the workspace filesystem. Using its direct
`rustc` binary, this reviewer compiled the fourteen-model screen with
edition 2021, optimization, overflow checks and `-D warnings`, then ran
it successfully (exit zero). All fourteen rows and the unique survivor
were checked. The root's execution receipt records final file and output
hashes and the independent replay of the original upstream chain.

No finite tangent or point-count check establishes the global
interpolation identities. The geometry review separately addresses
the line bundle and descent arguments; any remaining global
interpolation obligation must stay explicit. No timing, generic
complexity improvement, genus-130 realization, or ECDLP acceleration
is claimed.
