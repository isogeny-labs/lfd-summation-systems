# Independent review: every-stage polynomial nonvanishing

Lead: LFD-HIGHER-SUMMAND-GROWTH. Parent PR: #365.
Reviewer: `/root/interchange_review`, separate from the N20 source author
and the sole Lean execution owner. This reviewer authored the earlier N18
base lemma, whose independent review was performed separately by the root
coordinator; the N20 assembly itself has a different source author.

**Verdict: pass for the five exact N20 statements and their local kernel
qualification.** Reviewed source: `formal/N20SummationNonvanishing.lean`.
SHA256: `62ad0a566c897d57ec757ca0b4f147747b0795bfa79e7f8fc7ba510a54c96a91`.
Git blob: `62fe76abad837c7ba7b9e482dd4a648afc905194`.

## Exact final statement

For every field K, every sequence u, every stage j, and parameters a,b:

    (2 : K) ≠ 0 and 4*a³+27*b² ≠ 0
      ⇒ summationPolynomial a b u j ≠ 0.

The polynomial is the actual N12 family. The statement has no splitting,
distinct-coordinate, generic-position, exact-degree, or geometric
nonvanishing premise. Characteristic three remains allowed, while the
explicit two_ne premise excludes the N18 characteristic-two counterexample.
The conclusion is inequality to the zero coefficient polynomial, not
nonzero evaluation at every scalar or root-grid point.

## Coefficient-ring and root-factor fidelity

For a split input P in K[Z], let r=P.natDegree and map its coefficients by
C:K→K[T]. The resulting PC is in (K[T])[Z]. Mapping leaves the eliminated
variable Z as that polynomial ring's variable; it does not identify Z with
the remaining variable T. Its coefficient sequence is exactly C(P.coeff i).

The Newton-prefix map law transports the N11 root-multiset factorization
to this coefficient ring, retaining all r roots and their multiplicities.
The proof uses the bound PC.natDegree≤r and reconstructs PC at prescribed
degree r. It does not need an unproved claim that coefficient mapping
preserves every actual degree.

The tensor-root factor initially denotes S3(x,T,alpha). N12's tensor
identity, literal S3 evaluation, and the proved last-argument swap identify
it with S3(x,alpha,T), the exact `s3Polynomial a b x alpha` covered by N18.
The subsequent map/evaluation-at-X rewrites recover this as an equality of
polynomials in T. No finite-field pointwise equality is used as a polynomial
identity, and no root-evaluation predicate is assumed in place of the
literal S3 factor.

## Actual-degree padding and nonzero factors

The prescribed successor degree d may be larger than r. N17 supplies the
exact factorization

    Res_(d,2)(PC,G)
      = G(2)^(d-r) * Res_(r,2)(PC,G),

with r≤d retained from the supplied degree bound. The tensor gives
G(2)=(C(x)-T)². This is a nonzero polynomial because T differs from every
constant polynomial, independently of the value of x. Its nonvanishing
does not say that its evaluation at T=x is nonzero.

The smaller root product is exactly

    C(lc(P))² * product_(i<r) s3Polynomial(a,b,x,alpha_i).

The leading amplitude is nonzero because P is nonzero. Each literal factor
is nonzero by N18 under the same two_ne and discriminant assumptions, even
when roots repeat or a root equals x. Every multiplication used to infer
nonvanishing takes place in K[T], which is a domain. The proof does not
apply an arbitrary-ring nonzero-product rule; N17's all-ring identity is
combined with the stronger structure actually present here.

The padding scalar, leading amplitude, and every root factor remain
explicit. There is no cancellation of a potentially zero leading scalar,
nor a silent replacement of d by r in a leading-coefficient exponent.

## Empty product and degree-drop boundaries

If r=0, P is a nonzero constant and the root product is empty, equal to 1.
The result is G(2)^d*C(P.coeff 0)². The finite-product proof is valid on
Fin 0; it does not invent a root or assume r>0. This also covers d=0, when
the padding exponent is zero. If r=d at any degree, the padding factor is
1, with the usual natural-power convention. Repeated roots are counted
with multiplicity by the inherited N11 factorization.

For a written source check, over Q with a=0,b=-1 the actual base
P_0(1,1;T)=9 is constant, so r=0 despite prescribed degree d=2.
The next stage with another coordinate 1 is

    P_1(1,1,1;T)=81*(T-1)^4.

N17 contributes ((1-T)²)^2 and the empty root product contributes 9².
This is a nonzero polynomial but vanishes at T=1. It simultaneously checks
the constant-input path, the indispensable padding factor, and the exact
limit of the conclusion. No new scientific execution is asserted here.

## Induction and algebraic-closure descent

Over an algebraically closed field, the base stage is precisely N18 on
u(0),u(1). At the successor, the induction hypothesis supplies a nonzero
P_j; N12 supplies only its upper bound P_j.natDegree≤2^(j+1), and algebraic
closedness supplies splitting. The split-successor lemma is applied with
x=u(j+2), exactly matching the actual recursion. No full-degree induction
hypothesis is introduced.

For a general field K, the proof maps to AlgebraicClosure K. This map is
injective, so it preserves the two specific nonzero assumptions: 2 and
4a³+27b². Their images are the corresponding numeral/parameter expressions
in the larger field by ring-homomorphism laws. There is no division by 3
and no restriction to characteristic zero.

N12 naturality identifies the lifted recursive polynomial with the image
of the original one. Nonvanishing then descends because a zero polynomial
would map to zero. Injectivity is used to transport the hypotheses; the
final contradiction itself only requires that zero maps to zero. Only
fields are embedded here, so no arbitrary target ring is incorrectly
embedded into a field.

## Exact-source qualification

The proof worker ran
`lake env lean -o .lake/build/lib/lean/N20SummationNonvanishing.olean N20SummationNonvanishing.lean`
under Lean 4.19.0 and Mathlib revision
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.
It exited zero in 4.440 seconds. The reviewer independently read the final
source, checked its exact hash, matched all five distinct printed audit
names to the five axiom lists in [compile.log](compile.log), and verified
N17/N18 source and lake-manifest hashes against [summary.json](summary.json).
All five lists contain only `propext`, `Classical.choice`, and `Quot.sound`.
There is no placeholder, new axiom, assumed target equality, or resource
override in the source.

The compile-log SHA256 is
`d158bfd505ef33b6f65c118546d843d6dcc07e10082ab69e4d7fdc49e5e6dbf3`.
No reviewer Lean process or additional scientific control run was started.
Hosted CI and integration/publication remain parent-owned gates.

## Remaining target and source obligations

The theorem makes each fixed-prefix final-coordinate polynomial nonzero.
It does not by itself select one scalar target avoiding the roots for every
prefix in a grid. Such a target requires the separate finite-root counting
and admissibility argument. In a finite field, a nonzero polynomial may
even vanish at every field element when its degree is large enough.
N15's whole-grid nonvanishing premise therefore remains explicit until that
argument is supplied. Native interpolation/DFT refinement, the normalized
raw slice, and the analytic growth premise also remain separate. No full
higher-summand theorem, improved slope, or cryptanalytic performance claim
is promoted by this component.
