# Explicit height and accumulation gaps after rank 21

Work at h=2. Let B be the supremum of rates outside the
[first 21 winners](full_twenty_first.md), so

    24.8152219 < R(511) ≤ B ≤ 24.8162.

The [covering proof](cover22.md) gives a terminating search for a
finite candidate set. Here a height cutoff and a gap outside the corresponding
box can be specified **before** any search. Both are impractical.
Use the maximum of the reduced odd numerator and denominator as
height, with infinite height for irrationals.

Put

    L = 2^49,   γ = 2^(−16−2L),   D = 2^16 / γ²,   X = L D^(1/γ).

Every slope of height at least 2^X has rate strictly below
B·2^(−γ/8). Write H_j(r)=max_t S_j(r,t) for the
[unnormalized word sums](unit_pruning.md) and put

    C = 2^34,
    U = {±511} ∪ {±(1+2^c w) : 12≤c<C, w an odd 2-adic unit},
    A_j = max_(r in U) H_j(r)^(1/j).

Then B ≤ A_X ≤ B·2^(γ/16). Both statements remain valid for
any smaller reciprocal power of two γ with D,X recomputed.
The maximum at width X uses only a finite residue set.
These bounds do not decide ties inside the height cutoff.

There is a much larger explicit separation from **all accumulation
rates**. Put γ′=2^(−16−2^22). For any sequence of distinct
real slopes in the octave,

    limsup R ≤ B·2^(−γ′/2).

The exponent gap here is still extremely small. It does not
bound the distance from the winner to a finite runner-up.

## Uniform finite estimates

The [residue reduction](classes22.md) and [uniform exclusions](trace22.md#uniform-exclusions)
show that outside U and the first 21 values every rate is at
most B/(1+10⁻⁸). In detail, the cap 24.815207 suffices outside
the two tails, the exact tail and the arbitrary tail at c≥C
have the stated separation, and irrational real slopes have
rate below 24.8. U misses the earlier centers. Irrational
2-adic units have rate G/2, so the supremum over U is B.

Set P=2^38, ε=1/1200 and λ=15170/611. For every j≥1 and r in U,

    H_j(r) ≤ B^j 2^(εj+P).                                      (1)

For a rational of height h and rate at most 25 the
[two-bit guard inequality](attainment.md#a-two-bit-inequality-for-rational-rates)
gives H_j≤1024 h R^j. This proves (1) at ±511. For other
units drop the outside sign by symmetry. When w≡±1 modulo 8
choose the matching σ in {1,−1} and put d=v₂(w−σ), possibly
infinite. Put d=0 for the other classes.

* At d<3·2^43 use the [twelfth comparisons](twelfth_slope.md#uniform-upper-comparison)
  as in the [finite estimates at rank 13](height_bound.md#uniform-estimates-at-finite-widths).
  The eigenvalue and axis factor remains below 2^128. The first
  register contributes at most 2^c. In the
  [second register](tenth_slope.md#the-second-weight) the only
  factors are 1 and 199/200 with (199/200)^128>1/2. Thus
  H_j≤2^(128+c+d/128) λ^j. Use 128+C+(3·2^43)/128<P and
  (λ/24.8152219)^1200<2.
* At d≥3·2^43 split into blocks of length 3·2^43 and at most one
  remainder. On these blocks the multiplier agrees with
  1+σ2^c, of height at most 2^(c+1) and rate at most B.
  The guard bound and submultiplicativity give
  H_j≤2^((c+12)(j/(3·2^43)+1)) B^j. Use (C+12)/(3·2^43)<ε.

## A common counting step

Use the [balanced bits and smoothing proof](height_bound.md#counting-large-targets).
Here are the precise hypotheses for both applications. Write
l for the interval length, g≤2^(−16−2l) positive and b≥24.815.
For the unit being tested suppose

    H_j ≤ b^j 2^(εj+P)   for every j≥1,
    H_n ≤ b^n 2^(gn/8),      gn≥256l.

Use either (l,P,ε)=(2^49,2^38,1/1200) or (2^21,9610,0).
Then fewer than 2^(n/4) translates satisfy S_n(t)≥b^n 2^(−gn).

Indeed otherwise f_n from the [column identity](unit_pruning.md)
has at least 2^(n/4−1) values at least b^n 2^(−gn−1).
The same 4096-bit tree selection gives a probability law ν
on these points and at least n/(5l) disjoint intervals with
conditionally balanced first bit. For ℓ=4^l the signed sum law
σ=(ν∗ν̃)^{∗ℓ} has conditional atoms at most 2^(1−l) on
these intervals. By the [64-ray bound](check_height_constants.py),

    2^(1−l) Σ_t S_l(t) ≤ 2^13 (3.105²·41/16)^l ≤ b^l 2^(−l/160).

Use (3.105²·41/(16·24.815))^157<1/2 and 1/157−13/l>1/160.
For k selected intervals there are at most k+1 gaps.
Charge each nonempty gap its H_j bound by conditioning
on the lower output and triple digits as in the linked proof.
Since l/160>P, k≥n/(5l) and n≥256l, this gives

    log₂(∫ S_n dσ / b^n) ≤ εn + P − k(l/160−P)
        ≤ n[ε+(1/5+1/256)P/l−1/800] < −n/4096.

But the nonnegative Fourier coefficients of f_n and Jensen give

    ∫ S_n dσ ≥ (∫ f_n dν)^(2ℓ)/f_n(0)^(2ℓ−1) ≥ b^n 2^(−5ℓgn).

Since 5ℓg≤5/65536 this is impossible.

## The finite width

Apply the [width argument](height_bound.md#choosing-two-widths)
with the first triple, g=γ. The total logarithmic drop in A_j
from L to X is below 1/16 by (1). Along 1/γ successive steps
of factor D choose J and M=DJ with b=A_M and A_J≤b·2^(γ/16).
For any r in U, splitting at J and using (1) on the remainder
gives H_s≤b^s 2^(γs/16+2J). Thus the counting step applies
to every n≥N=256J/γ.

If the lattice d−rx≡0 modulo 2^(2n) has no nonzero vector of
sup norm below 2^n/4, the [separated split](height_bound.md#a-finite-drop-at-a-separated-width)
now gives

    H_(2n)/b^(2n) ≤ 256·2^(−n/64+γn/8)+2^(−7γn/8) < 2^(−γn/2).

Indeed at most 32 low pairs feed any high target. Each pair
weighs at most 8·20.5^n and 20.5/b<2^(−34/128). Use this
on the fewer than 2^(n/4) exceptional targets and the entire
low mass H_n on the rest.

Take r realizing A_M. A separated split anywhere from N to M/2
would contradict H_M=b^M by taking as many full blocks of
length 2n as possible and using the remainder bound
2^(2γn/16+2J) relative to b. Hence at each such integer n
there is a short vector. Consecutive determinants vanish by
size and divisibility by 2^(2n). All vectors have one primitive
direction, an odd rational u of height below 2^N agreeing
with r through at least M/2 bits after cancellation.

Since M/2≥2N>C, this u belongs to U. For the cylinders this
uses only the first C bits. At r=±511 the difference numerator
is bounded by 512·2^N<2^(M/2), forcing equality. Write p=M/2.
Then

    b^p ≤ H_p(r)=H_p(u) ≤ 2^(N+10) B^p,     (N+10)/p ≤ γ/16.

This proves the approximation since A_X≤A_M. Finally any
r in U of rate at least B·2^(−γ/8) has no separated split
at any n≥N, since b·2^(−γ/4)<B·2^(−γ/8).
The same direction now agrees at every width and represents
r exactly. Since N<X, this proves the height claim.
The other cases use 2^(γ/8)<1+10⁻⁸.

## A stronger bound for accumulation

For any odd rational u with κ(u)≥24.815 the
[Gram height theorem](gram_heights.md) at M=9600 gives
height below 2^(M−5). Set b=R(u)≥κ(u).
The sum over all targets gives b≤G<49.6 by the
[row estimates](neighborhoods.md#arbitrary-translates-and-rounding).
With height h the guard inequality now gives
H_j≤(108/121)h b^(j+2) ≤ b^j 2^9610. Apply the second
counting triple at g=γ′ for all sufficiently large n.

Use the [two-step comparison](shifted_cycles.md#strict-comparison-with-the-multiplier-itself)
with Q₂. Its row sums are the translates S_n(t), each once,
and its entries are at most 8·20.5^n. Thus

    κ(u)^(2n) ≤ ‖Q₂²‖_∞
        ≤ H_n [2^(n/4)·8·20.5^n + b^n 2^(−γ′n)].

The first term in brackets has strictly smaller exponential
rate than the second. Taking roots and passing to the limit
gives κ(u)≤R(u)·2^(−γ′/2). Outside the first 21 winners use
R(u)≤B. For those 21 use κ≤24.815198478 by the
[trace comparison](trace22.md), which also dominates the
case κ(u)<24.815. This cap times 2^(γ′/2) is below B.
Finally every subsequential limit above 24.8059 along distinct
slopes is bounded by the geometric mean of two such Gram rates
by the [family theorem](rational_limits.md).

## A smaller set for testing failure of isolation

Let H consist of the reduced positive odd ratios x/y with

    max(x,y) < 2^9595,    x ≡ ±y modulo 65536,    x ≠ y.

Every κ above 24.815207 comes from H up to sign. In particular,
all potential obstructions above this threshold have a finite
first delay between 16 and 9595.

To see this, use the Gram height bound above and κ(u)≤R(u).
The first 21 centers are ruled out by their Gram bounds.
By the [residue proof](classes22.md#exhaustion), the only
remaining exceptions to the congruence are 511 and the exact
centers at delays 12 through 15. Use the limit of R(u(1−2^j))
at each exception. For large j these are finite deviations
at [511](check_thirteenth_partition.py) with cap 24.810287 or at the corresponding [two lifts](fourteenth_slope.md#ordinary-residues-and-the-first-endpoint-deviations),
so the same cap 24.815207 applies in the limit. Finally
0<|x±y|<2^9596 bounds the delay for the sign giving the
congruence.

Consequently, after **any** finite list of rational winners
including the endpoints, if the remaining supremum is above
24.815207, failure of isolation with finite multiplicity
requires a removed winner in H. Indeed the [isolation
criterion](isolation22.md) requires equality of the remaining
supremum with the Gram rate of a removed winner. Membership in H
alone does not establish an obstruction. The delay range itself
is sharp for membership. At each endpoint c=16 and c=9595
take x=2^(c−1)+1 and y=2^(c−1)−1. These odd parts are coprime
and their sum is 2^c. No large Gram rate is claimed for these
examples. The set has not been enumerated.

## Reproduction

Run the linked certificates and then

```sh
python3 -B check_height_examples.py
python3 -B check_height22.py
```

The [new checker](check_height22.py) verifies the modified
rational margins for both interval lengths, without expanding
X or 1/γ. It checks the primitive directions and agreement
for all odd residues modulo 2^14 at widths 4 through 7,
including 832 consecutive pairs with short vectors.
