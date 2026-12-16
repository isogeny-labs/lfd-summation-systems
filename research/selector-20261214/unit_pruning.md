# Concentration at 2-adic units

Take h=2, G=λ²λ₂ and r in ℤ₂^×. For n-bit words let u_I=‖A_I‖_F,
v_I=u_I² and b_I=‖A_I e₂‖². On ℤ/(2^n) put

    S_n(r,t) = Σ u_I u_J v_K,       I−J−rK ≡ t mod 2^n.

Write f_n for the sum with b_K in place of v_K. We use the [column identities](neighborhoods.md#two-submultiplicative-bounds)
S_n(r,t)=f_n(r,t)+f_n(r,t−r) and f̂_n(r,·)≥0. Define

    P_n(r,t)=G^(−n) S_n(r,t),       M_n(r)=max_t P_n(r,t).

By [word comparison](energy_carries.md), Σ_t P_n(r,t) ≍ 1 uniformly.
Splitting words into low and high blocks bounds their weights above
by the product of the block weights by Frobenius submultiplicativity.
Once the low triple satisfies the low congruence, it fixes the
target for the high block. Thus M_(n+m)≤M_n M_m. As in the
[real optimization argument](optimal_decay.md), the exponent

    D(r) = lim_n −log₂ M_n(r)/n = sup_n −log₂ M_n(r)/n

exists, is lower semicontinuous and lies in [0,1]. Indeed each finite
expression depends only on r modulo 2^n. Fourier positivity gives
M_n≤2G^(−n) f_n(r,0)≤2P_n(r,0). For rational units r=p/q with
odd q>0 the [carry theorem](energy_carries.md) therefore identifies
D(r) with D_(|p|/q), using symmetry in I,J for the sign.

**Theorem.** D(r)=1 for every irrational 2-adic unit. Each rational
unit has a uniform positive jump in D on some punctured 2-adic
neighborhood. This does not identify the minimizing rational.

## Counting large translates

Fix r and suppress it. Suppose D=D(r)<1. For every 0<α<1 there
exists γ>0 such that for all sufficiently large n,

    #{t with P_n(t) ≥ 2^(−(D+γ)n)} ≤ 2^(αn).                 (1)

It suffices to prove this for F_n=G^(−n) f_n with any 0<α<1,
then use the two translates with a smaller α and γ. If it fails
for F_n, along a subsequence at least 2^(αn) points satisfy
F_n≥2^(−Dn−o(n)) with uniform error.

Read these points as a tree of digits, least significant first.
Choose a large fixed block length L. Fix the final incomplete
block to its most frequent value, losing a factor at most 2^L.
At the full block levels work backwards from the leaves. Group
live parents by the integer part s of the base-two logarithm of
their number of children and by the first bit b within the block
where the children differ, using a special value for a single
child. Keep the class with most descendant leaves. At each kept
parent retain 2^s children, preserving both bit values at b when
s>0. At this step all live children have equal leaf counts by
induction. The loss factor per level is at most 2(L+1)². Earlier
levels will only delete whole subtrees of the retained parents.

Take log₂(2(L+1)²)≤αL/4. For large n at least 2^(αn/2) leaves
remain. Let ν be uniform on them. The sum of the common s values
is at least αn/2. At least αn/(2L) blocks have s>0. Choose the
more numerous parity of their block indices. Start a length-L
interval at bit b of each chosen block, dropping the last interval
if it runs past n. These intervals are disjoint and number at
least αn/(4L)−1. Conditional on any realized lower prefix at an
interval start, both values of its first bit have probability at
least 2^(−L). Indeed within that parent the b preceding bits are
common to all children, each of conditional probability 2^(−s).

Let σ=(ν∗ν̃)^{∗l}, with reflection denoted by a tilde. Given
all lower digits of the 2l independent inputs at an interval
start, the output block is the signed sum modulo 2^L of
independent blocks plus a known carry. Each input block law
has Fourier modulus at most θ_L<1 at every nontrivial character.
This follows by compactness since opposite parities give an odd
difference, distinguished by every such character. Choose l
fixed with θ_L^(2l)≤2^(−L). Fourier inversion bounds every
conditional output atom by 2^(1−L). This bound survives conditioning
only on the lower output digits.

By Jensen applied to the nonnegative Fourier coefficients of F_n
normalized by their sum F_n(0), in the Fourier series convention,

    ∫ F_n dσ ≥ (∫ F_n dν)^(2l) / F_n(0)^(2l−1) ≥ 2^(−Dn−o(n)),

since F_n(0)≤M_n=2^(−Dn+o(n)) and l is fixed.

For an upper bound integrate P_n against σ. Partition the gaps
between selected intervals, including both ends, into blocks of
length at most L. Sum from low to high using product upper bounds
for the triple weights. Given lower output digits and lower
triple digits the next congruence target is the output block
plus a known shift. The output law depends only on its lower
digits, since the output was sampled independently of the triple.
Thus a gap block of length j costs at most M_j. A selected
interval costs at most 2^(1−L) Σ_t P_L(t) ≤ C 2^(1−L).
These bounds multiply by successive conditioning.

Relative to 2^(−Dn), each gap block costs at most 2^A with
A=max_(1≤j≤L) log₂(2^(Dj) M_j)=o(L) as L grows. There are at
most 3n/L+1 gap blocks. Each selected interval contributes at
most C 2^(1−(1−D)L). Taking L sufficiently large before n gives
∫ P_n dσ ≤ 2^(−Dn−εn) for some ε>0. This contradicts F_n≤P_n
and proves (1).

## Two blocks and a lattice

Fix r with D=D(r)<1. Put B=2^m. Consider any unit a agreeing
with r modulo B such that every nonzero integer vector in

    Λ_(2m)(a) = {(t,k) in ℤ² with t−ak ≡ 0 mod B²}

has sup norm at least cB for a fixed c>0. We claim that for
some δ>0 and all sufficiently large such m,

    M_(2m)(a) ≤ 2^(−2m(D+δ)).                                (2)

Fix the full target y. For the low block write t=I−J, k=K,
so |t|<B, 0≤k<B and t−ak≡y modulo B. Its high target is
(y−t+ak)/B modulo B. Equal high targets force the differences
of the two pairs into Λ_(2m)(a). Thus each high target has
O_c(1) pairs by packing. Each fixed pair has normalized weight
at most

    G^(−m) v_k Σ_I u_I² ≪ λ^(−2m) v_k ≪ (4/9)^m,

by Cauchy–Schwarz, Σ_I u_I² ≍ λ₂^m and the single-word bound
λ^(−m) u_k ≪ (2/3)^m from [word comparison](energy_carries.md).
All low pairs together weigh at most M_m(r).

Choose 0<α<log₂(9/4)−1 and use (1) at r. Both blocks use
a≡r modulo B. The large high targets contribute at most

    O_c(2^(αm) (4/9)^m M_m(r)),

and all other targets at most 2^(−(D+γ)m) M_m(r). Both bounds
give (2) since M_m(r)=2^(−Dm+o(m)) and D≤1.

If r is irrational we may take a=r and c=1/4 at infinitely
many m. Otherwise for all large m choose a shortest nonzero
vector of Λ_(2m)(r) of sup norm below B/4. Two consecutive
choices have determinant divisible by B² and of magnitude
less than B². Hence all lie on a fixed primitive direction
(t,k). Since t−rk≠0 in ℤ₂, their integer multipliers are
divisible by 2^(2m−v₂(t−rk)) for large m, impossible. Now
(2) contradicts the supremum formula for D(r).

Finally let r=p/q be rational in lowest terms and a≠r with
m=v₂(a−r) large. Take c=1/(|p|+q). Any vector in Λ_(2m)(a)
shorter than cB satisfies qt−pk≡0 modulo B with |qt−pk|<B.
It is a multiple of (p,q), and the multiplier must be divisible
by B since v₂(p−aq)=m. Only zero is that short. Thus (2)
gives D(a)≥D(r)+δ throughout the punctured neighborhood.
Compactness and lower semicontinuity now give finitely many
minimizers and a uniform positive gap off that finite set.
