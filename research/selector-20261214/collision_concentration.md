# The second moment separates rational and irrational units

Use T_m, T, B, E_m, M_m and P from the [collision test](collision.md).
For each odd 2-adic unit u define D by P(u)=B 2^(−D).
Then 0≤D≤1. We prove

* D=1 exactly at irrational units.
* At every rational unit D increases by at least some
  positive amount throughout a punctured neighborhood.

Consequently √P has a finite, nonempty set of maximizers,
all rational, and a uniform positive gap off that set.
The argument follows the [unit concentration proof](unit_pruning.md),
with two congruences sharing a target. The normalization
here only needs subexponential errors.

## Normalization and Fourier signs

Write q=2^m. The total mass at width m is

    Σ_t E_m(u,t) = (Σ v_m)² T_m = B^m 2^o(m).

Thus the maximum is at least the average and at most the
total, proving the range for D. Write e_m(t)=E_m(u,t)/B^m
and h_m=max e_m=2^(−Dm+o(m)). In e_m replace both v
weights by b(x)=‖A_x e₂‖² to get f_m. By the [section
identity](neighborhoods.md#two-submultiplicative-bounds),
b has nonnegative Fourier transform and v(x)=b(x)+b(x+1).
The pointwise square C_m² also has nonnegative transform
by convolution of the nonnegative transforms. Therefore
f_m has nonnegative transform, and

    e_m(t) = Σ_{i,j∈{0,1}} f_m(t+j−ui),
    f_m(t) ≤ f_m(0) ≤ e_m(0),    M_m(u) ≤ 4 E_m(u,0).

## Counting high targets

If D<1, for any 0<α<1 there is γ>0 such that for all
sufficiently large m,

    #{t : e_m(t) ≥ 2^(−(D+γ)m)} ≤ 2^(αm).                       (1)

Otherwise the four translates give a subsequence with
at least 2^(αm/2) points where f_m≥2^(−Dm−o(m)). Apply
the tree selection in [counting large translates](unit_pruning.md#counting-large-translates)
with α/2. For arbitrarily large fixed block sizes l it
produces a probability ν on retained points and a fixed
convolution power σ=(ν∗ν̃)^{∗k}. On at least αm/(8l)−1
disjoint l-bit intervals the output of σ has every conditional
atom at most 2^(1−l), given its lower digits. The selection
uses only the size of the set. Jensen on the nonnegative
Fourier coefficients, normalized by f_m(0), gives

    ∫ e_m dσ ≥ ∫ f_m dσ ≥ (∫ f_m dν)^(2k)/f_m(0)^(2k−1)
              ≥ 2^(−Dm−o(m)).

For the upper estimate partition the gaps into lengths at
most l. In the expanded product there are two congruences

    y−ux−I_i+J_i ≡ t mod q,     i=1,2.

The low words and the low output t determine two offsets
at the next block. Thus the next targets are the **same**
fresh output block plus two possibly different fixed offsets.
After splitting word norms, bound the mixed block sum by
the arithmetic mean of the two single-target sums, using
2ab≤a²+b² on the two correlations. A gap block of length
j costs at most h_j. A selected interval costs at most

    2^(1−l) Σ_t e_l(t) = 2^(1−l+o(l)).

These factors multiply by summing successively with the
conditional output law. Equivalently, bound the remaining
blocks uniformly in the previous words and output prefix
before summing the current block. There are at most 3m/l+1
gap blocks. Relative to 2^(−Dm), each gap costs at most
2^o(l) because max_{1≤j≤l} log₂(2^(Dj) h_j)=o(l).
Each selected interval saves (1−D)l−o(l) bits. Taking l
large first yields an exponential contradiction, proving (1).

## Lattice separation

Suppose D(u)<1. Write q=2^m, take a unit u'≡u mod q and
assume that every nonzero integer pair (d,x) satisfying
d−u'x≡0 mod q² has sup norm at least cq for some fixed c>0.
Then for some δ>0 and all sufficiently large such m,

    M_(2m)(u') / B^(2m) ≤ 2^(−2m(D(u)+δ)).                     (2)

Fix a full target t. On the low block put d_i=y−I_i+J_i
in ordinary integers, with −q<d_i<2q. The high targets are
t_i'=(t−d_i+u'x)/q modulo q. For a fixed first high target
there are only O_c(1) choices of (d₁,x), by the separation
of their differences. Each such pair has normalized low
weight at most

    B^(−m) v_m(x) Σ_y v_m(y) C_m(y−d₁)²
       ≤ (4λ₂/T)^m 2^o(m).

Indeed the first congruence with fixed d₁ only restricts
the correlation, the second has the same low target, and
v_m(x)≤2·4^m, max C_m=Σv_m=λ₂^(m+o(m)). Use T≥42>8λ₂
from the [four-digit estimate](collision.md#lower-estimate-used-in-the-packing-argument).
Choose α>0 small enough that 2^α·4λ₂/T<1/2.

The high mixed sum after normalization is bounded by
√(e_m(t₁') e_m(t₂')). For the at most 2^(αm) large first
targets in (1), use h_m for this factor. Their total is
at most O_c(1) (2^α·4λ₂/T)^m 2^o(m) h_m. On the remaining
terms the high factor is at most √(2^(−(D+γ)m) h_m), and
the entire low mass is at most h_m. Both estimates give
an exponential saving, proving (2).

For irrational u one can take u'=u and c=1/4 for infinitely
many m, by the [consecutive lattice argument](unit_pruning.md#two-blocks-and-a-lattice).
This contradicts the infimum formula for P if D<1.
For rational u=a/b in lowest terms, b>0, take m equal to the
finite valuation of u'−u. The same lattice argument gives
c=1/(|a|+b). Indeed a shorter vector would have bd−ax=0
by reduction modulo q. Its multiplier of (a,b) must then
be divisible by q. Thus (2) proves the punctured jump once
we establish strictness at the center.

## Strictness at rational units

We use the stationary circle laws κ, κ₂ in the [resonance
proof](resonance.md), with κ singular and every Fourier
coefficient of κ₂ strictly positive. Their dyadic prefix
probabilities are comparable to λ^(−m) W_m and λ₂^(−m) v_m
by the [word comparison](energy_carries.md#comparing-word-probabilities).
All entropies below are in bits.

First, T>λ⁴/2. The difference of two independent κ samples
modulo one is doubling invariant and nonuniform. Its Fourier
coefficients are the squared moduli of those of κ, and κ
is not Haar. As in the [entropy bound](resonance.md#concentration-at-zero-on-the-circle),
its m-bit entropy is at most dm+O(1) for some d<1.
The sum of squared bin masses is at least 2^(−dm−O(1))
by Jensen. Each bin i has mass at most a constant times

    λ^(−2m) (C_m(i)+C_m(i+1)),

by subtracting the two prefixes and allowing a borrow.
Squaring and summing proves T≥λ⁴ 2^(−d)>λ⁴/2.

Now let Z_m be an integer modulo q with probabilities
Q_m(i)=C_m(i)²/T_m. For a large block size l, set

    H_l = {i : Q_l(i)>2^(−(1−ε)l)},    δ_l=Q_l(H_l^c).

Choose ε>0 so small that 2^(−(1−ε)/2) λ²/√T<1.
Then δ_l is exponentially small, since it is bounded by

    2^(−(1−ε)l/2) Σ_i √Q_l(i)
      = 2^(−(1−ε)l/2) (Σ_i W_l(i))² / √T_l.

We claim that any weak limit ν of the laws of Z_m/q
averaged over the first m doublings gives mass at least
3/4 to the union of closed l-bit bins in H_l or H_l−1.
To see this, split the bit positions into complete blocks
of length l at any given offset and at most two short ends.
For each argument z with these blocks z_j of lengths l_j,

    C_m(z) ≤ ∏_j max_{e=0,1} C_(l_j)(z_j+e).

In the equation I−J≡z the incoming borrow e gives the next
borrow (z_j+e−I_j+J_j)/2^l_j, which is again zero or one.
Split norms and sum low blocks first, bounding subsequent
sums uniformly in this borrow. Thus the squared weight
on a full block is bounded by T_l(Q_l(z_j)+Q_l(z_j+1)).
Summing it costs at most 2T_l, or 2T_l δ_l if outside the
indicated bins. If there are N full blocks, the probability
of at least N/4 failures is bounded by

    O_l(1) (4 (T_l/T^l) δ_l^(1/4))^N.

Here we used T_m≥T^m and a union bound over subsets.
Since T_l/T^l=2^o(l), this tends to zero for fixed sufficiently
large l. Averaging over all offsets counts all complete sliding
windows. The last l−1 incomplete windows have vanishing weight.
Passing to the closed bins proves the claim.

Fix u=a/b odd rational in lowest terms with b>0. For large
l the multiplication-by-b image of the union just found has
Haar length at most 2b·2^(−εl)<1/2. Thus the image of ν under
multiplication by b cannot be Haar.

Suppose now D(u)=1. Take independent X,Y with law κ₂,
independent of Z_m, and write X_m,Y_m for their m-bit prefix
integers. The discrete circle variable

    V_m = (b(Y_m−Z_m)−a X_m)/q mod 1

has maximum atom at most 2^(−m+o(m)). Indeed b is a unit
modulo q and the prefix bounds give a constant times
M_m(u)/(λ₂^(2m) T_m). Its entropy is therefore m−o(m).
The average of the laws of V_m over the first m doublings
tends to Haar. For any fixed l, split the binary string at
each offset into disjoint l-blocks with short ends.
By entropy subadditivity the sum of the l-block entropy
deficits is at most the full deficit o(m) at each offset.
Averaging and concavity give entropy tending to l for the
averaged l-bit law, forcing the uniform distribution for
every l.

On the other hand along a subsequence with doubling average
of Z_m/q tending to ν, the doubling average of V_m tends
to the convolution of the images of κ₂, κ₂ and ν under
multiplication by b, −a and −b respectively. The replacement
of prefix fractions by X,Y costs O_{a,b}(2^(j−m)) in circle
distance after j doublings, negligible on average. The two
stationary variables remain independent with their original
laws at each j. Since both κ₂ factors have strictly positive
Fourier coefficients, Haar convolution would force the
image of ν under multiplication by b to be Haar, a
contradiction. This proves D(u)<1.

Finally the compactness of the unit group and lower
semicontinuity of D give a minimum. All minimizers are
rational and isolated by the jump, so they form a finite
set. Remove disjoint neighborhoods with those strict jumps.
The compact remainder has strictly larger minimum if nonempty.
This proves the gap assertion for the auxiliary second moment,
without asserting a gap for the original slopes.
