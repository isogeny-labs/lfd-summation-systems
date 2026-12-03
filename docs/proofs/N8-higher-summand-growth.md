# Prime-field higher-summand growth: the canonical E0 theorem

## Current qualified endpoint

The actual canonical higher-summand family now has a closed Lean theorem.
`ICFallDegrees.HigherSummandGrowth.exists_prime_lfd_window` proves that,
for every stage `j`, depth `k` and requested prime threshold `L` with

```text
m = j+2,    max(24,m) <= k,
```

there are a prime `p` and a target `(t,Y)` over `ZMod p` satisfying

```text
L < p,
2*2^k < p,
2^k divides p-1,
p % 3 = 2,
(2*2^k)^m+5 < p,
Y^2 = t^3-1,    Y != 0,    t != 0,    t != 1,    t != -2.
```

For the literal source

```text
F = HigherSummandRaw.inputs j k hk 0 (-1) t
  = chainInputs (ZMod p) m k
      union {normalForm(chainInputs, rawEmbed(raw j 0 (-1) t))},
```

it proves that `1` belongs to `Ideal.span F` and returns an actual natural
`d` with

```text
IsLastFallDegree F d,
floor((k-10)/14)+1 <= d <= m*k+1.
```

The general core `exists_prime_growth` takes `m <= k`, `1 <= D` and
`14*D+10 <= k`, constructs the same prime and target guards, and proves
the actual unit ideal, `not HasLFDBound F D`, and
`HasLFDBound F (m*k+1)`. Neither existence theorem has a FEI, unit,
grid-nonvanishing, source-identity, height or abstract curve-model premise.
The finite upper bound supplies the actual minimum by `Nat.find`; its
existence is not assumed.

Source: [`HigherSummandGrowth.lean`](../../formal/ICFallDegrees/HigherSummandGrowth.lean).
Final SHA256:
`e90cd4246c787127b419f4ba7420a1de7f2ab7843908743a0410d2a2cda0a840`.
The final source-bound local compile exited zero with seven exact audits,
only `propext`, `Classical.choice` and `Quot.sound`, and no warnings.
The six-field gate, both successful source snapshots, logs, final summary,
author checkpoint and custody receipt are in
[`n49-higher-summand-growth/`](../../experiments/higher-summand-growth-20261202-universal-interchange/n49-higher-summand-growth/).
The manuscript states this as Proposition `prop:e0highergrowth`.

## What is bound to the literal source

`HigherSummandRecursion.summationPolynomial a b u j` is the canonical
fixed-degree resultant recursion for `S_(j+3)`, consuming the first `j+2`
prefix coordinates. `HigherSummandRaw.raw` places the original coordinate
variables in those positions and pins the target last. Its `inputs`
definition applies the actual `rawEmbed` and chain normal form.

The universal interchange/grouping laws and exact S3/S4 calculations prove
both order-two parity formulas at every index, including the prescribed
leading-coefficient factors after specialization. Setting the extra
coordinates to `1` gives a scalar times a positive power of S3. For even
`m` the actual kernel is evaluated at `(t,Y)`; for odd `m` it is evaluated at

```text
t'=(t+2)/(t-1),    Y'=-3*Y/(t-1)^2.
```

The E0 target transport proves the transformed curve equation and nonzero
guards. The source input and its unit witness remain at the original `t`.

The normal-form specialization proof retains the outer target normal form:
it identifies `NF_2(phi(NF_m(...)))`, without silently replacing it by
`phi(NF_m(...))`. Only the surviving two-coordinate degree bound is needed
to recover the raw slice. It is at most `2^(m-1)` in each coordinate and is
strictly below `2^k` from `m <= k`. No upper bound for every coordinate of
the original raw polynomial is a premise of N49.

The normalized slice belongs directly to the prime-ideal invariant space
at its existing degree. Thus **the direct membership argument has
preprocessing cost `C_m=0`**. The old proved `4*(m-2)` budget derives a
normalized power from an S3 input; it is a separate historical route and
is not a threshold of the new existence theorem. In particular, the old
sufficient depths 178 for `m=5` and 234 for `m=6` do not apply to N49;
the new sufficient depth is `max(24,m)`. This change does not prove the
observed sharp slope `1/4` or identify any small-depth computational cell.

## Actual unit and analytic inputs are discharged

| Obligation | Qualified component and exact scope |
| --- | --- |
| Canonical recursion, grouping and parity identities | N12/N14/N16/N19/N21 and the N23 `HigherSummandRaw` adapters; all prescribed degrees and exact parity scalars are retained. |
| Nonvanishing for every prefix | N20 `summationPolynomial_ne_zero`, using the N17 actual-degree padding law and nonzero literal S3 factors; intermediate degree drops and degree zero are included. |
| Rational target avoiding the full root grid | N22 and N25 combine the final-variable degree bound with cube surjectivity for `p % 3 = 2`; the strict size bound is `(2*2^k)^m+5 < p`. This uses finite polynomial root bounds, not Hasse's inequality or an assumed geometric zero property. |
| Actual unit ideal | N15 and N25 identify raw evaluation on the full grid and the actual chain quotient; the source unit is proved at the original target. |
| Arbitrarily large admissible primes | N24 constructs primes above each requested threshold with `2^k` dividing `p-1` and `p % 3 = 2`. |
| Standard function field and actual prime-field FEI | N27-N48 construct the exact standard curve coordinates/kernel, derivation, Frobenius field, Wronskians, finite-place regularity, infinity estimate, product formula, support at most six, base change and circuit spread. `GrowthEllipticSpread.actual_fei_linear` has no CurveModel or height premise. |
| Exact lower, upper and minimum | N49 composes N23/N25/N26/N27/N48. The upper bound is `ChainQuotient.reduced_inputs_lfd_bound` applied to the literal normal form; ordinary natural well-ordering supplies the existing IsLastFallDegree predicate. |

N48's concrete endpoint is over `ZMod p`, with `p` prime and `p > 2`, a
nonsingular short curve and a rational target satisfying `t*Y != 0`.
For `D >= 1`, `p >= 2*2^k+1` and `k >= 14*D+10` it proves FEI at weight
`D-1` for the exact evaluation kernel. Its circuit spread is measured over
the actual field of p-th powers in the original standard function field.
The nonzero Wronskian is transported by an injective map to the standard
curve field over algebraically closed constants; independence over an
enlarged coefficient field is not assumed. N49 specializes this result
to E0 and discharges its discriminant and every target guard.

## Evidence and remaining scope

Lean is pinned to 4.19.0 and Mathlib to
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. N48 has 14 clean selected local
audits and N49 has seven. Standard registration now selects 689 default
names, the prior 679 plus three N48 endpoints and all seven N49
declarations. Hosted qualification/adoption for the expanded source is
pending; the saved earlier hosted N11 receipt does not cover these later
modules. The revised paper source and abstract also await a new canonical
PDF build and publication receipt. Historical reports retain their original
source and evidence scope.

The paper's broader arbitrary-field/all-curve corollary is retained as a
written proof. Its characteristic-zero genus-one specialization, arbitrary
fixed-point geometric slice, and Hasse-based all-curve target count are not
claimed by the new closed E0 endpoint. The theorem does not assert that a
single prime or target works at every depth, and it does not certify the
native interpolation/DFT producer. The sharp slope `1/4`, the depth-14 lift
and the outstanding higher-depth closure certificates remain separate.

# Historical PR #45 development record

The sections below preserve the earlier route and its then-open gates.
Their statements of provisional status refer to that stage. They are
superseded for the exact canonical E0 endpoint by the qualification above;
the broader written corollary retains the limits just stated.

Historical status: work in progress, PR #45. At that stage the
higher-summand growth theorem was not proved; the transfer statements had
passed local Lean elaboration and CI was tracked on the PR. No new exact
closure was asserted.

## Current preprocessing status

The target-side linear preprocessing bound is now proved in Lean.
`normalForm_rawEmbed` identifies the explicit binary lift of every raw
polynomial with its actual chain normal form. `actual_s3_power_degree`
then proves deg NF(g^(2^j)) <= 2(j+1) for the actual normalized two-summand
generator g, for every depth k>=2 and every field of characteristic other
than two. `prime_input_power_derived` constructs its degree-charged derivation
at max(2,4n), without a support or correction hypothesis.

Thus the target-side cost for the powers in the written specialization is
C_m=4(m-2) for m>=3. The old exponential cost below is retained as a
conservative derivation and for comparison; the linear cost supersedes it
on the target side. The source-side universal Semaev specialization,
commutation with fixing the extra chains, and actual elliptic-curve target
counting still need formalization and independent review. Consequently the
full higher-summand growth theorem remains a written proof candidate.

## What is already proved at arbitrary depth

`GrowthRationalPrimeNative.not_one_of_large_prime` excludes 1 from the
degree-D closure of the normalized two-summand input on

    E_a: y^2 = x^3 + a*x - 1 - a, target T = (1,0)

when D >= 1, k >= 14D+10, p >= 2*2^k+1, and a+3 != 0 in F_p.
This is an arbitrary-depth theorem, not an extrapolation from depth fourteen.
To deduce LFD > D from this exclusion one also needs the unit-ideal property.
`GrowthRationalPrimeCutoff.rational_prime_growth` supplies a complete window
for its rational parameter family above its explicit cutoff, subject to
2^k dividing p-1 and the listed rational exclusions.

These results do not prove the observed sharp staircase with steps at
k=2,6,10,14,18. They also do not themselves cover S_{m+1} for m>2.

## Degree-controlled specialization: formal result

Let phi be an affine polynomial substitution from a source input F to a
target input G. Fix a preprocessing cost C. Suppose every source input f
whose degree is at most D maps into V_{G,max(D,C)}. Then

    phi(V_{F,D}) is contained in V_{G,max(D,C)}.

Proof: induct on the source derivation. Inputs use the supplied derivations;
addition and scalar multiplication commute with phi. For a product h*f,
the affine substitution does not increase either degree, so its product
budget remains at most D, hence at most max(D,C). The preprocessing cost
is paid once, rather than added at each multiplication step.

Consequently exclusion of 1 from the target space implies exclusion from
V_{F,D}. If the source ideal contains 1, this rules out an LFD bound D.
Unit status of G does not imply unit status of F: that is a separate gate.

`SummandGrowthTransfer.lean` proves these three statements, and
`prime_growth_transfer` instantiates them with the native prime-field
two-summand theorem. Its explicit depth condition is

    k >= 14*max(D,C)+10,  p >= 2*2^k+1.

The source can have arbitrarily many variables, but the theorem explicitly
requires the specialized-input derivations. It is not an unconditional
theorem about elliptic summation polynomials with m>4.

## Order-two specialization and a degree-drop trap

The point T belongs to the coordinate factor base because its abscissa is
1. Fixing an extra summand to T is the affine substitution setting every
variable in its squaring chain to 1. Every equation in that chain becomes
zero. Repeating this for m-2 blocks leaves two free chains.

The universal Semaev polynomial must be specialized *after* forming its
resultant with the prescribed degrees. One must not recompute a resultant
after a leading coefficient vanishes. For two quadratics A*z^2+B*z+C and
d*z^2+e*z+f the formal-degree-(2,2) Sylvester formula is

    (A*f-C*d)^2 - (A*e-B*d)*(B*f-C*e).

Putting d=e=0 gives A^2*f^2. The ordinary resultant computed with the
second polynomial now regarded as a constant would instead be f^2.

For E_a, S3(1,1,z)=(a+3)^2 and the leading coefficient in z of S3(x,y,z)
is (x-y)^2. Thus specialization of the universal S4 gives

    S4(x,y,1,1) = (a+3)^4*(x-y)^4.

The exact substituted Sylvester-formula identity is proved by `ring` in
`order_two_pair_specialization`. Independently, symbolic expansion of the
universal quadratic resultant before substitution gives the same expression.
Substituting first and asking a CAS to compute a reduced-degree resultant
gives only (a+3)^4, losing the diagonal factor. That shortcut is invalid.

This already shows why fixing extra summands to T is not a uniform
same-target reduction: with one extra T, the remaining two summands must
sum to the identity, giving the diagonal. With two extra T's their total
is the identity and the original target is retained. The parity matters.

For odd m, the full system with target T has the rational solution with
every summand equal to T: m*T=T. Every chain variable is 1. Therefore
this family cannot supply unit-ideal instances for odd m. This does not
exclude growing LFD for its proper ideals, but exclusion of 1 alone cannot
prove it. It also does not rule out other targets or families for odd m.

## Remaining proof obligations

1. Establish the universal specialization identity at arbitrary m, retaining
   formal degrees and all leading-coefficient factors, before normalizing
   into the squaring-chain presentation. The scalar S4 calculation alone
   does not establish that identity for m=5 or higher.
2. Give a preprocessing degree C_m independent of k for an admissible
   specialization, and prove the specialized-input derivations required by
   `prime_growth_transfer`. Ideal divisibility without a degree-controlled
   derivation is insufficient.
3. Prove unit status of the higher-summand source family, or supply an ideal
   element witnessing an LFD lower bound for a proper ideal. For odd m and
   target T, a unit-ideal claim is contradicted by the explicit grid point.
4. Preserve the original prime-field and subgroup conditions. Extending a
   theorem over a function field does not by itself give prime-field instances.
5. The sharp slope 1/4 remains a separate obligation. Even successful
   transfer of the existing theorem initially gives the lower slope 1/14.

The prior depth-fourteen certificate, split-D8, and depth-eighteen computations
are not marked complete by these transport lemmas.


## Written extension for every fixed m: proof candidate

This section is a written proof candidate, not a Lean theorem about Semaev
polynomials. It uses the existing written two-summand growth theorem, the
standard defining zero property of Semaev polynomials, and Hasse's bound.
The normalization, universal-resultant, and counting arguments below still
need independent review and formalization before a headline claim is changed.
The earlier remaining-obligations list records the formalization gates; the
following argument proposes how to discharge the mathematical ones.

### Two universal resultant identities

Write S_n for the universal, symmetric summation polynomial with its usual
normalization, S_2(x,y)=x-y, and formal degree 2^(n-2) in each variable.
These are the polynomials defined before specializing the arguments.
The recursion with the last two arguments grouped together gives

    S_n(U,u,v) = Res_z(S_{n-1}(U,z), S_3(u,v,z)).

There are n-2 arguments in U and the first polynomial has degree
 d=2^(n-3) in z. As a polynomial in v, the coefficient of v^2 in
S_3(u,v,z) is (z-u)^2. Homogeneity of the Sylvester determinant in its
second input therefore gives

    [v^(2d)] S_n(U,u,v) = Res_z(S_{n-1}(U,z), (z-u)^2)
                             = S_{n-1}(U,u)^2.

This is an identity of universal coefficients, so it remains valid when
specialization makes that coefficient zero. Equivalently, the leading
formal coefficient of S_{n-1}(U,z) is S_{n-2}(U)^2.

For E_a and c=(a+3)^2, S_3(1,1,z)=c. The formal-degree Sylvester determinant
with a second input specialized to a constant has value LC(P)^2*c^d.
Consequently, for n>=4,

    S_n(U,1,1) = c^(2^(n-3)) * S_{n-2}(U)^4.                 (A)

For one order-two argument and t!=1, put u=(t+a+2)/(t-1). Directly,

    S_3(1,t,z) = ((t-1)*z-(t+a+2))^2,
    S_4(x,y,1,t) = (t-1)^4 * S_3(x,y,u)^2.                  (B)

The second equality follows by taking the resultant against that squared
linear polynomial. No new curve is introduced: u is the abscissa of R+T
on E_a when t is the abscissa of R.

Applying (A) repeatedly gives these exact formulas:

* m=2r+2: S_{m+1}(x,y,1,...,1,t)
      = c^(r*4^r) * S_3(x,y,t)^(4^r).
* m=2r+3, t!=1: the same specialization equals
      c^(2*r*4^r) * (t-1)^(4^(r+1)) * S_3(x,y,u)^(2*4^r).

The even scalar recurrence is separately checked in Lean by
`pairIterate_closed`; that lemma does not itself define Semaev polynomials.
Exact arithmetic using the existing formal-degree resultant engine agreed
with both formulas in 252 cases: m=2..8, primes 257 and 65537, parameters
0 and 6, (x,y)=(2,3),(1,2),(7,7), and t=3,5,11. These checks include
vanishing intermediate leading coefficients. Separately 126 checks at
t=1, including a=-3, agreed with the torsion/diagonal formulas. These are
polynomial identity checks, not closure computations or an induction proof.

### An explicit preprocessing cost independent of depth

A deliberately loose total-degree bound for S_{m+1} is

    C_m = (m-1)*2^m,  m>=2.

To check it without using a sharp degree formula: S_3 has total degree at
most 4. If S_{n-1} has total degree at most delta, its resultant with S_3
has total degree at most 2*delta+4*2^(n-3), since each determinant term uses
two coefficients of S_{n-1} and 2^(n-3) coefficients of S_3. Induction gives
S_n total degree at most (n-2)*2^(n-1).

Every binary-chain normalization step replaces a square by its successor
(or by 1) and does not raise ordinary degree. The difference between a raw
polynomial of degree at most C_m and its chain normal form is therefore
derivable from the chains at degree C_m. This holds before and after fixing
extra chains to 1, and the resulting normal form commutes with that fixing.

The right side of either specialization formula is a scalar times a power
of a raw S_3. That power has total degree at most 2^m <= C_m. Its derivation
from the normalized two-summand S_3 and the two chains stays within C_m:
first recover raw S_3 using its degree-four normalization identity, multiply
by its remaining power with the literal product-degree budget, then normalize
again. Scalars involving t are constants of the coefficient field.
Thus the specialized-input condition in the transport theorem holds at
max(D,C_m). This does not assert that the source generator has small degree
at every D: if its degree exceeds D it is not an available input, exactly
as the transport hypothesis specifies.

### Conditional lower bound for the actual direct m-summand input

Let E_a be nonsingular, t!=0,1, and t+a+2!=0. Assume

    k >= 14*max(D,C_m)+10,  D>=1,  p > 2^(k+1).

For even m use the two-summand target t; for odd m use u. Both target
abscissae are nonzero. The existing written two-summand growth theorem
excludes 1 at degree max(D,C_m). The specialization and preprocessing
argument just given then exclude 1 from the degree-D closure of the
normalized direct m-summand input. If that input is a unit ideal, its
last fall degree is greater than D. This implication does not assume or
infer source unit status from a two-dimensional slice.

### Prime-field unit instances exist for every such depth

Take E_0: y^2=x^3-1 over F_p, and H of order N=2^k. In the algebraic
closure, there are at most 2N affine points whose abscissa belongs to H.
Therefore the set of sums of m such points has size at most

    B = (2N)^m.

It is closed under negation. By the defining zero property of summation
polynomials, any rational target R outside this sum set has no zero of
S_{m+1}(H^m,x(R)). Notice that the summands here range over the algebraic
closure, not just E(F_p); restricting this count to rational summands would
not establish unit status of the polynomial system.

Exclude also O and targets of abscissa 0,1,-2, at most seven further points.
Hasse gives #E(F_p)>=p+1-2*sqrt(p)>p/2 for p>=16. Hence a suitable rational
target exists whenever

    p > max(16, 4*(B+7)).

For this target, t and (t+2)/(t-1) satisfy all guards above. The chain
quotient splits as the function algebra on H^m, since p is odd and
N divides p-1. The nonvanishing summation input is invertible in that
algebra, so the actual source input generates the unit ideal.

Combining the arguments: for each fixed m>=2, each D>=1, and each depth
k>=14*max(D,C_m)+10, every prime satisfying

    N divides p-1,
    p > max(2^(k+1), 16, 4*((2N)^m+7))

admits a rational target on E_0 whose direct m-summand system has LFD>D.
The standard chain upper bound also gives LFD<=mk+1. Primes in this
progression are unbounded, so these conditions provide prime-field
instances at arbitrarily large depths. This is an existence statement
with targets chosen after p and k; it is not a statement about every target
or the frozen computational instances.

For k>=14*C_m+10, taking D=floor((k-10)/14) yields the written candidate
window floor((k-10)/14)+1 <= LFD <= mk+1. Its lower asymptotic slope is 1/14
for every fixed m. No slope-1/4 claim follows. For example C_5=128 gives
an initial sufficient depth 1802 and C_6=320 gives 4490; this deliberately
loose preprocessing bound is far beyond the observed small-depth cells.

Source for the standard summation-polynomial properties: Igor Semaev,
[Summation polynomials and the discrete logarithm problem on elliptic curves](https://eprint.iacr.org/2004/031),
Theorem 1. The new written argument above must be reviewed separately from
that source and from the repository's existing two-summand proof.


## Formal counting and a sharper preprocessing candidate

`card_sumTargets_le` now proves the finite counting inequality
|{sum of m points from B}| <= |B|^m in any additive commutative monoid.
`exists_target_outside_sums` proves that |Q| > |B|^m+|Z| yields a target
in Q outside both those sums and Z. B and Q are independent finite sets
in the same ambient group: there is no hypothesis that the points of B
are rational whenever Q is the rational target set. Both lemmas passed
local Lean elaboration and axiom printing. Applying them to the actual
elliptic curve still requires its finite algebraic-closure factor-base set,
the fiber bound 2N, and Hasse's inequality; these are not hidden assumptions
of a claimed Lean elliptic-curve theorem.

There is also a sharper written preprocessing candidate. Let h_j be the
chain normal form of raw S3 raised to 2^j, for the appropriate specialized
two-summand target. Its degree in each raw coordinate is at most 2^(j+1).
Every integer exponent e<=2^(j+1) has binary weight at most j+1; reducing
e modulo 2^k also satisfies that bound. Therefore deg(h_j)<=2(j+1).
A square of h_j has ordinary chain degree at most 4(j+1), and its
normalization correction h_j^2-h_{j+1} is derivable from the chains
within that same budget.

Starting from the normalized S3 input h_0 at degree two and normalizing
after each square would thus derive h_n at max(2,4n), rather than at the
raw total degree 4*2^n. Both parity formulas require n=m-2. This proposes

    C_m = 4(m-2), m>=3,

which would reduce the sufficient initial depth to 178 for m=5 and 234
for m=6. These sharper thresholds do not replace the conservative theorem
candidate above until the concrete normalization and support claims have
been independently checked and formally instantiated.

`normalized_square_tower` formalizes the degree-budget induction: given
the actual degree estimates and degree-charged normalization corrections,
it derives h_n at max(2,4n). It does not assume an oracle identifying a
normal form with a closure element. The remaining work is to construct
those corrections and support estimates for the actual two-chain input.

The integer support bound was checked exhaustively on e=0..2^(j+1),
j=0..16, with residues modulo 2^k for k=2,3,5,8,12,20: 1,572,954 checks
passed. This is arithmetic falsification evidence, not a closure certificate
and not a proof for arbitrary j and k.


## Constructed normalization corrections and exact binary bound

The corrections are no longer an assumed closure-membership interface in
`actual_normal_power_tower`. The proof uses the repository's existing
`normalForm_reduction`, which derives p-NF(p) from the reducing inputs
at the literal budget deg(p). Normal-form uniqueness proves
NF(NF(p)^2)=NF(p^2), so at each step p=h_j^2 gives exactly the required
correction, not an independently postulated replacement row.

`prime_input_power_tower` instantiates this construction with the actual
normalized `PrimeM2General.inputs` at arbitrary depth and characteristic
other than two. The chain subset, degree-two base membership, and reduced
base identity are discharged by existing kernel theorems. Its remaining
hypothesis is the uniform support-degree estimate for NF(g^(2^j)).

`binary_weight_power_support` now proves the integer assertion for every
j,k,n with n<=2^(j+1): wt(n mod 2^k)<=j+1. The proof establishes the
below-power bound by binary recursion, handles equality to the power
separately, and uses the low/high weight decomposition for cyclic reduction.
It does not rely on the finite arithmetic checks in the previous section.

All these statements passed local Lean elaboration and printed only propext,
Classical.choice, and Quot.sound. The step still to formalize is the
connection from the raw polynomial's per-coordinate degree bound to the
support of its chain normal form. Thus C_m=4(m-2) and the improved numerical
thresholds remain provisional. The concrete square corrections and base
input are now constructed; the polynomial support bound, universal Semaev
identity, and actual elliptic-curve counting instantiation are the open gates.


## Identification with the actual normal form

`rawEmbed` substitutes the first variable of each chain for the corresponding
raw coordinate. The proof of `normalForm_rawEmbed` starts with monomials of
coefficient one. The existing `normalForm_X_mul_monomial` carry theorem
handles one multiplication by a base chain variable, including top wrap.
Finsupp induction builds arbitrary exponents; linearity then handles every
coefficient and sums of monomials. This proves the actual normal form is
exactly `binaryLift`, rather than merely a reduced polynomial with the desired
degree. The proof applies to arbitrary positive depths and arbitrary block
counts, with characteristic other than two.

For S3, `rawEmbed_s3` checks the polynomial substitution and
`raw_normalized_congr` proves its difference from the normalized generator
belongs to the chain ideal, using the explicit degree-four normalization
identity. `nf_pow_of_congr` transports that congruence through arbitrary
powers via the ideal quotient. Together with the binary lift bound these
prove `actual_s3_power_degree`, and finally `prime_input_power_derived`.
The final result has no support-degree hypothesis and no supplied correction
rows. All statements passed local elaboration and printed only propext,
Classical.choice and Quot.sound.

Under the remaining written source-specialization argument, the sufficient
initial depth becomes k>=56(m-2)+10: 178 for m=5 and 234 for m=6. These are
sufficient thresholds in a proof candidate, not exact breakpoints, measured
values, or claims about every rational target. The sharper slope 1/4 is still
open. CI on this source snapshot is separate from local elaboration.
