# LFD-ECC2K130-JACOBIAN: independent review of the global geometry

2026-12-02. Independent agent review within parent evidence PR #337 (tracking PR #333). This is a
written mathematical review of the dimension-two control, not a formal proof
certification or a genus-130 realization claim. After the written review,
this reviewer executed the exhaustive 14-model Rust screen in Section 8.

## Scope and conclusion

The exact Picard identities, canonical deck normalization, cyclic descent,
geometric-integrality argument, and finite singularity reduction are sound
under the computational input contract stated below. They need no additional
unproved geometric hypothesis specific to this control. In particular, the
two-torsion corrections cannot be discarded, and inverse orientation is
required for the archived ordered Weil embeddings.

The remaining dependency is the fidelity of the published finite-field
implementations and coefficient receipts to that input contract. Reviewing
the geometric argument does not independently recompute those matrices or
their local series. The parent task separately replays that computational
chain. The conclusion here is therefore an independently reviewed theorem
conditional on explicit, finite computational certificates, rather than on
unspecified global line-bundle or descent premises.

The reviewed chain gives normalization genus three for the three preferred
divisors. An additional consequence proved in Section 7 is that those
normalizations are hyperelliptic over F2, with branch closed-point degrees
one and three. The exhaustive normal-form argument and executed screen in
Section 8 identify a single possible F2-isomorphism class. This remains a
result about this abelian surface only; explicit rational functions mapping
the resulting curve to the three archived divisors are still missing.

## 1. Inputs and the computational contract

The reviewed source tree includes these records:

- `ecc2k130-jacobian-recovery-20261201/intrinsic-theta/CHECKPOINT.md`:
  the definition of N and its corrected pullback.
- `ecc2k130-jacobian-recovery-20261201/deck-multipliers/CHECKPOINT.md`:
  exact divisor formulas and inversion normalization.
- `2026-12-01-jacobian-theta-projector-replay.rs` and its
  `2026-12-02-jacobian-projector-execution-receipt.md`: the nine paired
  deck operators and the five-dimensional invariant space.
- `2026-12-01-jacobian-projective-twist-replay.md`,
  `2026-12-02-jacobian-twist-frame-replay.rs`, and its execution receipt:
  the actual projective S action and strict interpolation bounds.
- `2026-12-02-jacobian-f8-descent.md` and its execution receipt:
  the inverse-orientation coefficient columns A, B, and A+B.
- The origin, cubic cusp, integrality, finite-orbit, affine first-jet,
  independent orbit-replay, and degree-two tangent-cone reports of 2026-12-02.

The finite certificate obligations are precise: the normalized multipliers
must be interpolated in the displayed product basis; the reported invariant
basis must lie in the full nine-operator invariant space; the reported M
must pass the global projective identity certificate; and the F8 columns
and local-series/point tables must be evaluated from that same basis. The
source inspection supports this correspondence, but the reviewer did not
execute another implementation of the projector or twist matrix.

## 2. Exact Picard identities, including the correction

Let E/F2 be `y^2+xy=x^3+1`, with identity O, P=(0,1), Q=(1,0),
and -Q=(1,1). Put L=O_E(O), delta=O_E(P-O), alpha=Frobenius,
beta=Verschiebung, and c=alpha-1. Counting the four rational points gives
`alpha+beta=-1`, `alpha beta=2`, and therefore

```text
c=beta^2,  bar(c)=alpha^2,  c+bar(c)=-3,  c bar(c)=4.
```

The derivative of alpha-1 is -1, so c is separable. Its degree is four,
and its kernel consists exactly of E(F2). The sum of these four points in
the cyclic group of order four is P. Consequently

```text
c^*L = L^4 tensor delta,   c^*delta = delta,   alpha^*L = L^2.
```

Here the middle identity follows from the dual action alpha^2 on Pic^0(E),
which fixes P. Also `div(x)=2P-2O` shows `delta^2=O_E`, while delta is
nontrivial because P is not O in Pic^0(E). These are identities of line
bundles, not just equalities of degree or numerical class.

On E squared let `a(X,Y)=X+cY` and define

```text
N0 = p1^*L^2 tensor p2^*L^3 tensor a^*L
     tensor p2^*(c^*L)^(-1),
N  = N0 tensor p1^*delta tensor p2^*delta.
```

The two axis restrictions of N0 are L cubed. Its polarization matrix is
`H=[[3,c],[bar(c),3]]`. For `S(X,Y)=(-Y,X-Y)`, direct multiplication gives
`S^dagger H S=H`. The first axis restriction of S^*N is L cubed tensor
delta. On the second axis S is the negative diagonal; there N0 restricts to

```text
L^5 tensor (1+c)^*L tensor (c^*L)^(-1)
 = L^5 tensor L^2 tensor (L^4 tensor delta)^(-1)
 = L^3 tensor delta.
```

The two additional delta factors cancel on that diagonal. Thus S^*N and N
have the same numerical class and the same restrictions on both axes.
Their quotient lies in Pic^0(E squared), which is the product of the two
dual elliptic curves and is determined by its two axis restrictions.
It follows that `S^*N isomorphic to N`. N0 alone fails this check.

Now put `T(X,Y)=(X-cY,[3]Y)`. It is an etale isogeny of degree nine,
with kernel `{(cU,U): U in E[3]}`, and
`T^dagger H T=diag(3,15)`. The first axis restriction of T^*N is
L cubed tensor delta. For the second set M=c^*L. Since M is symmetric,
the symmetric-bundle identity `[n]^*M=M^(n^2)` gives

```text
(-c,[3])^*N0
 = M^2 tensor L^27 tensor M^4 tensor M^(-9)
 = L^27 tensor M^(-3)
 = L^15 tensor delta.
```

The additional delta pullbacks again cancel, since c^*delta=delta and
[3]^*delta=delta. The diagonal numerical class and these two restrictions
therefore give the exact identity

```text
T^*N = M3 external tensor M15,
Md = O_E((d-1)O+P).
```

This also supplies a useful independent intersection check. The pullback
is ample, hence N is ample by finite surjective descent of ampleness. Its
self-intersection satisfies

```text
9 N^2 = (M3 external tensor M15)^2 = 2*3*15 = 90,
N^2=10,    p_a(D)=1+N^2/2=6.
```

Thus positivity and arithmetic genus can be recovered from the exact
pullback without relying only on positivity of the Hermitian matrix.

## 3. Why the computed functions are sections of this bundle

For `z=(y+1)/x`, the pole orders give the bases

```text
H^0(M3):  1,x,z,
H^0(M15): 1,x,...,x^7,y,xy,...,x^5 y,z.
```

The first fourteen functions in the second list have distinct pole orders
at O. The remaining z has a pole at P where those functions are regular.
Their independence and elliptic Riemann-Roch prove completeness; their
45 products form H^0(T^*N).

For nonzero R in E[3], let L_R be the tangent at -R, J_R the secant
through P and -R, and V_R the vertical through P-R. The respective divisors
are `3[-R]-3[O]`, `[P]+[-R]+[P+R]-3[O]`, and
`[P-R]+[P+R]-2[O]`. Hence the archived function
`f_(d,R)=L_R^(d/3) V_R/J_R` has divisor `t_R^*D_d-D_d`.
Multiplying a translated basis function by it therefore returns a section
of M_d with the correct sign of the divisor correction.

Normalize by `F_(d,R)=f_(d,R)/f_(d,R)(R)`. The denominator is nonzero:
for a=x(R), it equals `a^(d/3-2)(a^2+1)`, and the 3-division equation
`a^4+a^3+1=0` excludes a=0 and a=1. Inversion compatibility follows from
`F_(d,R)(X)F_(d,R)(-X-R)=1`. Any two compatible lifts differ by a scalar
lambda with lambda squared equal to one; over a characteristic-two field
this forces lambda=1. This uniqueness applies to the paired graph lifts,
and identifies them with the canonical deck linearization of T^*N. It
does not assert an ordinary commuting group law for the one-factor theta
lifts separately.

For each d, a section of M_d vanishing at d+1 distinct regular points is
zero. Accordingly, the full rectangular training interpolation and
disjoint held-out checks in the archived source identify the actual
global weighted translations, once their field arithmetic passes.
Finite etale descent identifies the full graph-invariant section space
with H^0(N). This closes the geometric bridge from the exact projector
to the stated line bundle; a rank-five matrix alone would not suffice.

## 4. Cyclic descent and the inverse orientation

Rigidify N at the origin. The isomorphism `S^*N -> N` can be chosen over
F2 and uniquely made to preserve that rigidification. Its third composite
is an automorphism of N fixing the origin fiber. A global automorphism
of a line bundle on this proper geometrically connected surface is a
constant scalar, so this composite is the identity. This supplies the
order-three cocycle explicitly, without an unspecified descent scalar.

For the ordered embeddings `a -> a^(2^i)`, the trace-zero coordinates
`(X,Y) -> (X,Y-X,-Y)` transform by `g=S sigma`. If M represents S
pullback on column coefficients, images of divisors transform by

```text
g(D_w)=D_(M^(-1) sigma(w)).
```

Thus the inverse-orientation fixed columns define rational Cartier
divisors. The descent follows either from the rigidified line-bundle
cocycle or by fpqc descent of their invariant ideal sheaves.

The bridge from the computed M to S pullback also checks out: the common
cover identity `T B=S T[3]`, with
`B=[[c,-5],[1,bar(c)]]`, compares the same target sections. The cross
differences have pole degrees at most 54 in X and 270 in generic Y.
The archived 55-by-271 pole-safe test grid therefore proves global
vanishing by two successive zero bounds. Its strict inequalities and
pole exclusions are necessary. Once this exact finite certificate is
replayed, projective equality is sufficient to identify the divisor
action; an explicit comparison-trivialization scalar is not needed.

## 5. Integrality and completeness of the singularity screen

The trace-kernel surface has Frobenius polynomial
`P_B(X)=X^4-X^3-X^2-2X+4`. If it were F2-isogenous to two elliptic
curves, their integer traces s,t would satisfy `s+t=1` and `st=-5`.
The resulting discriminant is 21, not a square. Thus B is F2-simple;
geometric simplicity is neither true nor required here.

Let D be one of the rational divisors with the certified reduced,
unibranch singular germ at the origin. Exactly one geometric prime
component C passes through the origin, with multiplicity one. Since the
origin and D are rational, this unique C is rational. Its normalization
cannot have genus zero, because a rational curve has no nonconstant map
to an abelian variety. Genus one would make its image a smooth elliptic
translate, contradicting its singular germ. Hence its normalization has
genus at least two and `C^2 >= 4` by adjunction.

If the rational effective residual divisor R=D-C is nonzero, its connected
stabilizer is a rational abelian subvariety of B. Simplicity and nonzero
effectivity force the stabilizer to be finite; thus R is ample and
`R^2 >= 2`. Hodge index gives `(C.R)^2 >= C^2 R^2 >= 8`, so `C.R >= 3`.
Then `D^2 >= 4+6+2=12`, contradicting D squared equal to ten. Therefore
D is geometrically integral. This verifies the earlier integrality
argument, including its use of arithmetic rather than geometric simplicity.

The origin cusp certificate has quadratic initial form a nonzero square
and cubic restriction nonzero on its double tangent. Its single blowup
has one smooth point above the origin, proving a reduced unibranch germ
with delta one. Since p_a(D)=6 and its normalization has genus at least
two, all other geometric singularities have total delta at most three.

Also `#B(F2)=P_B(1)=1`, `#B(F4)=P_B(1)P_B(-1)=7`, and
`#B(F8)=#E(F8)^2=16`. Thus there are exactly three degree-two and five
degree-three nonorigin closed points. Any closed point of larger degree
would exceed the remaining delta budget. The complete 24 divisor/orbit
first-jet tests, including boundary charts, therefore constitute a finite
complete screen under the input contract.

Each preferred divisor has exactly one degree-two singular closed point
and no degree-three singularity. Its two conjugate geometric points have
the same positive integer delta, forcing each delta to be one. No further
singularity fits the remaining budget. Hence `g(normalization)=6-1-2=3`.
The nonzero mixed quadratic coefficients 3,5,6 further certify ordinary
nodes in characteristic two. The earlier argument for F4 splitness via
normalization counts is valid, although direct tangent descent supplies
a separate and stronger implementation check.

## 6. Normalization point counts and Weil polynomial

Write C for the smooth normalization. Its rational cusp preimage is its
only F2 point, since every C(F2) point maps to B(F2)={0}. The map C to B
induces a nonzero map Jac(C) to B. Simplicity makes this map surjective,
so Poincare reducibility gives `Jac(C) ~ B times E'` over F2, with E'
elliptic. From `#C(F2)=1`, the total Frobenius trace is two; since B has
trace one, E' has trace one. Therefore

```text
P_C(X) = (X^4-X^3-X^2-2X+4)(X^2-X+2)
       = X^6-2X^5+2X^4-3X^3+4X^2-8X+8,
#C(F2)=1,  #C(F4)=5,  #C(F8)=4.
```

These are consequences of the verified geometric chain and finite
certificates, not independent measurements of an explicit normalization
equation. The arithmetic degrees of the cusp and nodes must be retained
when counting fibers.

## 7. Additional consequence: the normalizations are hyperelliptic

This proposition uses the same certificate contract, without any new
point enumeration or uncomputed tangent slopes.

For each of A, B, and A+B, the archived affine reduction is

```text
F=P(w)+Q(w)+(z(X)+z(Y))R(w)+x L(w),
z(X)=(y(X)+1)/x,  z(Y)=(y(Y)+1)/w.
```

Inversion on E sends `y -> y+x`, so it sends each z to z+1 and leaves x
unchanged. Simultaneous inversion consequently fixes F. The product pole
divisor defining M3 external tensor M15 is also symmetric. Therefore
inversion fixes the intrinsic pulled-back zero divisor, and, since T
commutes with inversion and is faithfully flat, fixes D itself. It
induces an F2 involution iota on C. This involution is nontrivial because
otherwise the whole image D would lie in the finite geometric 2-torsion
set of B.

The only geometric 2-torsion points of E are O and P. Hence those of B
in split coordinates are `(O,O)`, `(P,O)`, `(O,P)`, and `(P,P)`.
The last three form the degree-three Frobenius orbit represented by
`(P,O)` in the finite-orbit certificate. T acts identically on these
four points because c(P)=0 and [3]P=P. The boundary first jets at
`(P,O)` are `(0,6,0)`, `(0,5,0)`, and `(0,3,0)` for A,B,A+B,
respectively. Thus all three nonzero 2-torsion points lie on every D
and are smooth. They each have one fixed normalization preimage. The
origin cusp has one further fixed preimage. These are exactly the four
geometric fixed points of iota, since any fixed point maps into B[2].

Let Y=C/<iota>. This is a smooth quotient curve, and C to Y is a
separable Galois cover of degree two, even in characteristic two. At each
fixed point its ramification index is two. Over an algebraic closure,
write a quotient parameter as `t=u s^2`, with u a unit and s a source
parameter. Then `dt=s^2 du`. The different exponent is therefore at
least two; it is finite because the map is generically separable.
Riemann-Hurwitz with the different gives

```text
4 = 2g(C)-2 = 2(2g(Y)-2) + deg(Diff)
  >= 4g(Y)-4+8 = 4g(Y)+4.
```

Consequently g(Y)=0, deg(Diff)=8, and each of the four different
exponents is exactly two. The rational cusp preimage gives Y an F2
point, so Y is P1 over F2. Thus C is hyperelliptic over F2. Its branch
points have closed-point degrees one and three, inherited from the
four fixed points. Using the tame expression sum(e-1) would not prove
this result; the characteristic-two different is essential.

This does not conflict with the scoped genus-130 hyperelliptic
obstruction. Here the Jacobian has the extra elliptic factor E' and
dimension three, and B carries a nonprincipal polarization.

## 8. Executed exhaustive normal-form screen

The reviewed global geometry no longer requires a free-standing
line-bundle/descent assumption beyond the explicit finite input contract.
Independent execution of the full upstream arithmetic chain remains
necessary before describing the archived coefficient realization as fully
replayed. This reviewer did not rerun those matrices; the parent task owns
the upstream execution receipts. The new point-count computation below is
a separate bounded construction gate.

### Completeness over F2

Send the unique rational branch point to infinity on the quotient P1. A
separable quadratic Galois extension in characteristic two is
Artin-Schreier, so its function field has a generator satisfying
`y^2+y=f(x)` with f in F2(x). Replacing y by y+g replaces f by f+g^2+g.

This reduction can be performed over F2 itself at every finite closed
point. If p is its irreducible polynomial and the leading pole order is
even, say 2m, the leading coefficient belongs to the finite residue field
F2[x]/(p), which is perfect. Choose a polynomial A representing its square
root there; adding `(A/p^m)^2+A/p^m` removes the leading pole term.
Iterate as necessary. This operation introduces no other finite poles;
choosing deg(A)<deg(p) also introduces no pole at infinity. At infinity
the same reduction uses polynomials in x. Thus all poles can be reduced
to odd order over F2, with no descent obstruction from the cubic residue
field.

For a reduced Artin-Schreier pole of odd order m, the different exponent
is m+1 (see Pries and Zhu, Section 2.2 and Lemma 2.6, below). Here every
different exponent is two, so all four poles have
order one in the reduced representative. A pole at an unramified place
must disappear completely during reduction. There is one rational pole
at infinity and one degree-three pole with irreducible polynomial h.
Partial fractions consequently give exactly

```text
y^2+y = x + (a2*x^2+a1*x+a0)/h(x) + c,
```

with all displayed coefficients binary. The coefficient of x is nonzero
because infinity is ramified, and the only nonzero binary coefficient is
one. The numerator is nonzero; since its degree is less than three,
it is then automatically coprime to the irreducible h. Conversely every
such function has exactly four geometric simple poles. Artin-Schreier
ramification and Riemann-Hurwitz give a smooth projective normalization
of genus three.

The only two monic irreducible binary cubics are `x^3+x+1` and
`x^3+x^2+1`, interchanged by x -> x+1. Under this substitution the
numerator coefficients change by

```text
(a0,a1,a2) -> (a0+a1+a2,a1,a2),   c -> c+1.
```

This is a permutation of the seven nonzero numerators and two constants.
Fixing `h=x^3+x+1` therefore leaves an exhaustive list of 14 models for
the normalizations under review. This is the additional classification
argument needed to extract an isomorphism class from the screen; matching
a Weil polynomial in an arbitrary non-exhaustive family would not do so.

### Instrument and observed output

The standalone source is
`2026-12-02-jacobian-genus3-model-screen.rs`, SHA-256
`1f1343b802b13f68a30283490d5221099f65a31b30dd0e0a3abb4e9e08d608ab`.
It compiled with Rust 1.85.1, commit
`4eb161250e340c8f48f66e2b929ef4a5bed7c181`, host
`x86_64-unknown-linux-gnu`, LLVM 19.1.7. The compilation flags were
`--edition=2021 -C opt-level=2 -C overflow-checks=yes -D warnings`.
The compiler and executable both exited zero; stderr was empty. Replayed
executions produced the same 796-byte stdout, including its trailing LF,
with SHA-256
`8863643b34586a5408a890b0ba8f62fdc7322f06fec16e83a0337dc8692b5928`.

The field representations are F2, F2[t]/(t squared+t+1), and
F2[t]/(t cubed+t+1). Point counts enumerate all regular x and all y.
They are checked separately against the Artin-Schreier trace test. Every
field element passes Frobenius and trace identities, and every nonzero
element passes the inverse law. The finite poles are verified simple
and uncancelled. Each pole contributes one point on the smooth
projective curve: the total pole contributions are 1,1,4 over F2,F4,F8,
respectively, including infinity. All 14 translated-cubic controls
produce the same respective triples. After the first successful screen,
the unique observed survivor was frozen as an assertion and replayed.

Numerator encoding below is `a0+2*a1+4*a2`.

| numerator | c | #F2 | #F4 | #F8 | target match |
|---:|---:|---:|---:|---:|:---|
| 1 | 0 | 3 | 9 | 12 | no |
| 1 | 1 | 3 | 9 | 6 | no |
| 2 | 0 | 5 | 5 | 14 | no |
| 2 | 1 | 1 | 5 | 4 | yes |
| 3 | 0 | 1 | 9 | 4 | no |
| 3 | 1 | 5 | 9 | 14 | no |
| 4 | 0 | 5 | 9 | 8 | no |
| 4 | 1 | 1 | 9 | 10 | no |
| 5 | 0 | 1 | 5 | 10 | no |
| 5 | 1 | 5 | 5 | 8 | no |
| 6 | 0 | 3 | 9 | 12 | no |
| 6 | 1 | 3 | 9 | 6 | no |
| 7 | 0 | 3 | 5 | 6 | no |
| 7 | 1 | 3 | 5 | 12 | no |

The target counts determine the first three Frobenius power sums as
2,0,5. Newton identities and the genus-three reciprocal relation give
`[1,-2,2,-3,4,-8,8]` in descending order. The source independently
checks this against the product polynomial in Section 6.

### What the unique survivor identifies

The unique survivor is the smooth projective model of

```text
C*: v^2+v = u + u/(u^3+u+1) + 1
            = (u^4+u^3+u^2+u+1)/(u^3+u+1).
```

The names u,v denote new hyperelliptic coordinates, not the affine
coordinates of either source elliptic factor. The source output calls
this a zeta-compatible candidate because the computation alone proves
only the finite screen. Combining it with the complete normal-form
classification above proves the stronger conditional conclusion: each
of the three archived divisor normalizations is F2-isomorphic to C*.
The condition is the explicit upstream computational contract in
Section 1, not an inference that isogenous Jacobians determine a curve.

No explicit rational functions for any of those isomorphisms, the
normalization maps to the three divisors, or the induced homomorphism
Jac(C*) to B have been produced. Constructing and verifying those maps
is the next concrete gate. The new model is not a genus-130 curve.

The genus-130 Torelli question, explicit high-dimensional curve and
evaluatable transfer, and any ECDLP improvement remain open.

## References and review method

Standard tools used above are the theorem of the cube/symmetric pullback
identity, product Picard duality, finite descent, adjunction, Hodge index,
and Riemann-Hurwitz with the different. Primary references checked:

- [Milne, Abelian Varieties](https://www.jmilne.org/math/CourseNotes/AV.pdf),
  especially Corollary 5.4 and the sections on duality and polarizations.
- [Moonen, Line bundles and divisors on abelian varieties](https://www.math.ru.nl/personal/bmoonen/BookAV/LineBund.pdf),
  including the see-saw principle and ampleness criteria.
- [Stacks Project, tag 023T](https://stacks.math.columbia.edu/tag/023T),
  effective fpqc descent of quasi-coherent sheaves.
- [Stacks Project, tag 0C1B](https://stacks.math.columbia.edu/tag/0C1B),
  the different and Riemann-Hurwitz in positive characteristic.
- [Pries and Zhu, The p-rank stratification of Artin-Schreier curves](https://www.math.colostate.edu/~pries/Preprints/12paper34clean1210.pdf),
  Section 2.2 and Lemma 2.6, reduced pole orders and ramification/genus.

The review rederived the Picard identities from elliptic divisors,
recomputed the axis restrictions and intersection numbers symbolically,
checked contravariance of the descent convention, audited the exact
interpolation implications, and checked every geometric implication in
the integrality and delta-budget arguments. It then proved the
hyperelliptic reduction and implemented the exhaustive 14-model screen.
The parallel arithmetic reviewer independently checked the inversion
and wild Riemann-Hurwitz implication and independently compiled the model
screen. That review also confirms the F2 normal-form completeness proof
and the abstract-isomorphism conclusion; it is recorded separately.
This is an independent agent review, not
a proof-assistant certificate. Parent task owns the branch, PR, upstream
execution receipts, and integration.
