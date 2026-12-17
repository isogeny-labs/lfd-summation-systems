# Delay spectrum and counts for long delays

Use [the full-set theorem](full.md). For a degree-d monic pivot over
F_Q let K be the first affine depth with stable least divisor and T
the first with stable minimizing set. Put a=v₂(Q−1). In degree one
T=K. For d≥2 the possible values of T−K are precisely the integers
from zero through

    max([d≥3], a+floor(log₂(d−1))−s−1).

## Necessity and witnesses

Suppose T−K≥2. The only possible cause is a second minimizer arriving
at v=T, the last dyadic root depth. The eventual rank is two, and the
dyadic part D is simple, nonempty and proper. Also r_K=2 since a
transient rank above two there contradicts the [onset](exact_depth.md).
The two eventual images already have separate rank-one contributions
at K. Thus all roots of D have the same 2^K-th power, rational by
Frobenius invariance. This value has order 2^(T−K), forcing Q equal
to 1 modulo 4 and every dyadic root to have depth T. The complementary
factor is either a power of Z or a simple set sharing one nontrivial
rational odd component. Indeed all its roots must have the same image
at K and nonzero multiplicities are preserved.

For Q equal to 1 modulo 4 the degree of a primitive root of order
2^T is 2^max(0,T−a), at most d−1 here. Subtract K≥s+1 from the
resulting bound on T. In degree two the [rational-root argument](full.md)
also covers a gap of one.

The zero gap is attained by (Z−1)^d. For d≥3 a gap of one comes
from Z^(d−2)(Z²−1). At s+1 either linear factor can be omitted,
but subsequently only 1 and their product minimize. For any positive
g≤a+floor(log₂(d−1))−s−1 take one primitive orbit of depth s+1+g
and fill the remaining degree with zero roots. This requires a≥g+2.
The orbit fits in d−1 dimensions, its images agree at s+1 and the
zero part then contributes rank one. Hence K=s+1 and T=s+1+g.

## Counting the pairs (K,T) with T−K≥2

Fix v≥b+2 and b≥s+1. Count pivots with T=v and K≤b. Put
h=max(s+1,b−1). Under the necessary conditions above, K≤b is
equivalent to r_h=2. A larger rank would force onset after b.
Conversely all later ranks are two, while r_i≤2^(h−i)·2 for
s<i<h by backwards doubling. These ranks fit the exact onset bound.
Thus the dyadic and complementary parts each map to a single rational
value at h. This criterion also proves sufficiency for the following
construction by the full-set theorem.

Return zero unless 2≤v−h≤a. Set m(j)=2^max(0,j−a) and
u=(Q−1)/2^a. For a fixed nonzero rational image of dyadic depth
t>0, the 2^h preimages all have dyadic depth t+h. Their odd
component is uniquely determined and rational because powering is
bijective on odd-order elements. Each orbit has size m(t+h).
The polynomial counting nonempty unions of orbits by degree is

    B_t(x) = (1+x^m(t+h))^(2^h/m(t+h)) − 1.

For t=0 separate the dyadic components by depth 0 through h, giving

    B_0(x) = ∏_{j=0}^h (1+x^m(j))^(φ(2^j)/m(j)) − 1.

There are φ(2^(v−h)) possible dyadic targets of the required order.
The other part may be a positive power of Z, or have a rational
target with nontrivial odd component. Its targets are disjoint from
the dyadic targets. Each nonempty preimage selection determines its
own target, so no pivot is counted twice. The required number is the
coefficient of x^d in

    φ(2^(v−h)) B_(v−h)(x) ·
      ( x/(1−x) + (u−1) Σ_{t=0}^a φ(2^t) B_t(x) ).

Subtract the cumulative count at b−1 (zero for b=s+1) to obtain
the exact pair K=b,T=v. In particular K=s+2 never contributes
since h is unchanged there. [stage_gap.py](stage_gap.py) uses
integer coefficients truncated by degree and omits zero entries.

## Reproduction

Run `python3 -B check_gap.py`. It checks both the spectrum and the
pair counts over 519,975 profiles in 81 parameter settings. It also
enumerates the possible depth-nine orbit sets at Q=257,d=8,s=3.
There are 1,472 pivots with (K,T)=(4,9), 4,096 with (6,9), and
16,384 with (7,9). In degree two over F65537 the independent count
at s=1 is 2^(v−1) for (2,v), 4≤v≤16, by choosing a primitive root
and zero. The count above excludes gaps zero and one.
