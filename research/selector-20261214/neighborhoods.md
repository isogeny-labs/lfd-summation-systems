# Explicit exclusions around the tested slopes

Take h=2. Write G=λ²λ₂, R=G 2^(−D₁) and use the notation of
[the minimizing-slope conjecture](minimizer.md). Extend d to positive
slopes by dyadic rescaling. Let D(r) denote the concentration exponent
for [2-adic units](unit_pruning.md). For odd positive p,q this gives
D(p/q)=d(p/q). Write v₂ for the 2-adic valuation.

**Theorem.** Put k₀=2^30. Each of the following conditions implies
a gap of at least 1/38,400,000 above D₁ in the indicated exponent.

* Real d(a), with 0<|a−1|≤2^(−k₀).
* Unit D(r), with k₀≤max(v₂(r−1),v₂(r+1))<∞.
* Real d(a), with |a−p/q|≤1/(q·2^9216), for any of the 212
  coprime positive odd pairs p,q≤31, p≠q.
* Unit D(r), with r≡±p/q mod 2^9216 for one of those pairs.

The first and third tests may be applied after any dyadic rescaling.
For the unit tests remove powers of two from rational inputs first.
These radii are very small. The unit tests still exclude a dense
family of real slopes with unbounded odd parts. For instance, take
arbitrarily large odd q and choose p≡3q mod 2^9216 nearest to a
desired multiple of q. Cancelling odd common factors preserves the
congruence. One can avoid equality to the target by taking an adjacent
representative, which forces unbounded reduced height as the error
tends to zero. None of these tests covers every odd pair.

## Two submultiplicative bounds

Let B=2^n. All matrix words have length n, including leading zeros,
with the most significant bit on the left. Put u_I=‖A_I‖_F, v_I=u_I²,
b_I=‖A_I e₂‖², and on ℤ/B write

    C(t)=Σ_I u_I u_(I−t),
    S_n(r,t)=Σ_K v_K C(rK+t),     f_n(r,t)=Σ_K b_K C(rK+t).

The coefficient rule for [binary sections](endpoint.md) gives, with
c_j the coefficients of ∏_(i<n)(1−z^(2^i))² and zero beyond its range,

    b_K=c_(K−1)²+c_(B+K−1)²,       v_K=b_K+b_(K+1 mod B).

Indeed the first column is (c_K,c_(B+K)) and the second comes from
multiplication by z. The wrap uses c_(2B−1)=c_(−1)=0. Centering the
polynomial by z^(1−B) and multiplying by (−1)^n gives the nonnegative
function ∏ |1−z^(2^i)|² on the unit circle. Its circular convolution
with itself is nonnegative and has coefficients c_(j+B−1)². Evaluating
at the B-th roots of unity gives exactly the discrete Fourier transform
of b up to the sign convention, hence that transform is nonnegative.
C also has nonnegative transform by autocorrelation. Consequently each
f_n(r,·) has nonnegative transform and

    S_n(r,t)=f_n(r,t)+f_n(r,t−r) ≤ 2 f_n(r,0) ≤ 2 S_n(r,0).

For fixed unit r the maximum over t of S_n is submultiplicative by
splitting low bits first. Their congruence fixes the required upper
target, and each word norm is at most the product of the two norms.
The [unit proof](unit_pruning.md) gives the exponent from this maximum
after normalization by G^n.

For real a>0 let H_n(a) be the maximum over real t of the sum of
u_I u_J v_K over closed dyadic boxes of side 1/B meeting U−V−aX=t.
This is submultiplicative by splitting high bits first. A prefix
meeting the plane fixes the intercept in its rescaled box. The
[stationary comparison](energy_carries.md) identifies the exponential
rate of H_n(a) as G 2^(−d(a)). Indeed each counted box is contained
in a strip of radius (2+a)/B. Conversely a box meeting a strip of
radius 1/B meets one of the three planes at its center and endpoints,
since the projected box is an interval of length (2+a)/B. Compare
with [the strip exponent](optimal_decay.md), whose irrational and
rational arguments apply to each fixed positive a.

Thus a single block upper bound R^n 2^(−εn) for either maximum
implies a limiting gap at least ε. No unspecified constants from
the stationary comparison enter that test.

## The 212 other centers

Use the tests of [the cone certificate](check_minimizer.cpp).
They give R>25.07. At each other center the upper test has
Lf≤25f and ratio between the largest normalized value over all states
and the smallest **at carry zero** at most κ=65536. Indeed each
matrix has maximum eigenvalue ≤2·scale, and at carry zero the
verifier checks det/trace > 2·scale/65536, a lower bound for the
smallest eigenvalue. Interpolation preserves these bounds up to
a common normalization. To see the finite prefactor, every triple
in S_n(p/q,0) has a unique interior starting carry
−(q(I−J)−pK)/B and ends at zero. A carry outside the interior
can never return. For each starting carry first multiply the path
weights by the normalized terminal test divided by its minimum
at zero. This can only increase the sum. Now include all interior
end states and use the transfer bound. For a matrix A,

    ‖A‖_F ≤ √2 Σ_i ‖e_iᵀ A‖_∞,       ‖A‖_F² = Σ_i ‖e_iᵀ A‖₂².

The eight choices of basis rows and the two factors √2 give

    S_n(p/q,0) ≤ 16(p+2q−1) κ 25^n.

Take n=9216. For a within 1/(qB) of p/q, a box meeting the plane
requires q(I−J)−pK in an interval of length at most p+2q+2,
by replacing aX by (p/q)X with error ≤1/(qB). Each integer
target gives one congruence after dividing by q modulo B. Therefore

    H_n(a) ≤ 32(p+2q+3)(p+2q−1) κ 25^n < 2^35 25^n.

The same bound holds for the unit maximum under the stated
congruence, using symmetry in I,J. Since (2507/2500)^256>2 the
gain exceeds one bit in this block.

## Quantitative mixing at one

Here take B=2^k and write S=S_k(1,0), f(t)=f_k(1,t).
For d,e in {0,1} and either specified last bit of K consider all
five-bit words satisfying 32d+I−J−K=e. If P_i,Q_i are arbitrary
outer matrices of Frobenius norm one, put

    x_I=‖P₁ A_I Q₁‖_F,   y_J=‖P₂ A_J Q₂‖_F,   z_K=‖P₃ A_K Q₃‖_F.

In every class we have

    330 < Σ x_I y_J z_K² < 8,200,000.                          (1)

The [integer verifier](check_bit_gram.py) checks the following Gram
inequalities by positive leading minors, using symmetric fraction-free
elimination. For t=vec(A_I)⊗vec(A_J)⊗vec(A_K) it checks

    Σ t tᵀ/(u_I u_J) > 330 Id

with each reciprocal rounded **down** to a multiple of 2^(−40).
For the pair tensors using just I,K or J,K the unweighted Gram
is below 8,200,000 Id. To apply the first bound, replace x_I by
x_I²/u_I≤x_I and similarly for y_J. The squared products expand into
squares of linear forms on t. Their squared coefficient norms sum to
one, since the coefficients for a sandwich entry are the tensor of
a row of P and a column of Q. This proves the lower bound. For the
upper use Cauchy–Schwarz on x_I z_K and y_J z_K and the pair bounds.

The congruent triples at one have initial carry 0 or 1 and final
carry zero. Inserting a five-bit bridge from zero to the initial
carry of a second triple gives

    S_(n+m+5)(1,0) ≥ 330 S_n(1,0) S_m(1,0).

Indeed normalize all outer matrices in (1) and restore their norms.
Iteration and the limiting growth rate give S≤R^(k+5)/330≤2^20 R^k
using R≤G<50 as checked below.

Under the probability ν₀(K)/S where ν_d(K)=v_K C(K+d), reveal K
from low to high. Each of the first k−4 bits has both conditional
probabilities above 1/25000. To see this, fix the initial carry and
all exterior triple digits around a five-bit block ending in that bit.
The high prefix determines the incoming carry and the low suffix
determines the outgoing one by working backwards from zero. Every
filling in the corresponding class is admissible. The two weights
are bounded by (1) with a common outer factor. Now average over the
exterior choices consistent with the known lower K bits.

Let l=50000 and m=2l. For the signed sum of l independent differences
of samples from ν₀/S modulo B the largest atom is at most

    16 (2001/2000)^k / B.

Indeed given all lower input bits the incoming carry is fixed and the
absolute parity bias is at most (1−2/25000)^m<1/2000 by independence.
The same bound holds given just lower output bits. The last four bits
cost the factor 16.

## Arbitrary translates and rounding

Let g(K) be either wK for odd integer w or floor(cK) with 1≤|c|≤2.
Use the unnormalized pushforward of ν_d by g modulo B. The peak of
the convolution of l copies with l reflected copies is bounded by

    P = 16 (4l+1)(2l+1) (2S)^m (2001/2000)^k / B.              (2)

First take g(K)=K. At each frequency the modulus of the transform
of ν_d is at most twice the transform of the pointwise product C b.
Indeed expand v_K=b_K+b_(K+1) and use the Fourier product formula.
All translations contribute phases and both original transforms
are nonnegative. By inversion the peak is bounded by 2^m times
the corresponding convolution at zero for C b. Since 0≤C b≤ν₀
pointwise, the parity estimate applies. Odd multiplication preserves
this peak. For rounding, each signed sum of floors lies in
[−2lB,2lB] and differs by less than l from c times the original
signed sum on the integers. A fixed residue has at most 4l+1 lifts,
each allowing at most 2l+1 original integer sums. Each such sum costs
at most the original modular peak, proving (2).

For any t, Fourier positivity and Jensen give

    (Σ_K ν_d(K) f(g(K)+t))^m ≤ f(0)^(m−1) P Σ_j f(j).         (3)

In fact use the Fourier series coefficients of f divided by f(0)
as probabilities, take absolute values to discard the phase, then
raise to the m-th power by Jensen. The resulting absolute m-th
powers of the transform are the Fourier transform of the signed
convolution. Inverting and using (2) proves (3).

For clarity, the [row verifier](check_neighborhoods.py) constructs
an even piecewise linear homogeneous function H on the mesh of
[minimizer.md](minimizer.md) with n=128, normalized to satisfy

    ‖x‖_∞/4 ≤ H(x) ≤ ‖x‖_∞,
    H(xA₀)+H(xA₁) ≤ (311/100) H(x).

The latter is checked at every mesh ray and its two preimages.
Summing over the two basis rows gives Σ u_I≤8√2 (311/100)^k.
The quadratic row form x²+y²+(5−√17)xy/2 has transfer eigenvalue
λ₂=1+√17<41/8 and lies between 3/4 and 5/4 times squared Euclidean
norm. Thus Σ v_K≤4 (41/8)^k. These estimates give G<49.6 and

    Σ_j f(j) ≤ (Σ u_I)² Σ v_K ≤ 2^10 (49.6)^k.

Use f(0)≤S≤2^20 R^k and
(2001/2000)·49.6/2 < (127/128)·25.07 < (127/128) R.
Since (127/128)^96<1/2, taking roots in (3) gives

    Σ_K ν_d(K) f(g(K)+t) ≤ 2^42 R^(2k) 2^(−k/(96m)).         (4)

Here 16(4l+1)(2l+1)·2^10 < 2^m and the factor 2 in 2S costs
one more bit.

## Using the two blocks

For the unit condition, change sign if necessary and write
r=1+Bw modulo B² with w odd, k the specified valuation. A low
triple satisfying the zero congruence has I−J−K=−Be for e=0 or 1.
The upper triple must satisfy i−j−k'≡wK+e mod B. Dropping the
restriction on e and using submultiplicativity of the word norms
bounds S_(2k)(r,0) by the sum of ν₀(K) S_k(1,wK+e) over K and e.
This costs four instances of (4), then a factor two for the maximum.

For real a=1+c/B with 1≤|c|≤2, k≥k₀, take a plane with intercept t.
For high indices I,J,K and low indices i,j,k' write the coordinates
as (BI+i+u)/B² and similarly with remainders v,x in [0,1]. Put
d=I−J−K. Then |d−Bt|≤5 by the prefix equation, since |c|≤2 and
0<a≤2. The full equation gives

    i−j−k'−floor(cK) = B²t−Bd + {cK} + ck'/B − u+v+ax.

For each d the right side is within 6 of B²t−Bd. Thus there are
at most 11 prefix targets and 13 suffix offsets. Enlarge the exact
constraints to congruences modulo B. Submultiplicativity now costs
at most 11·13·2 instances of (4), the last factor from S=f+f(·−1).

Both maxima are therefore at most 2^52 R^(2k) 2^(−k/(96m)).
For k≥2^30 we have 52≤k/(192m). Repeating this block gives the
claimed gap 1/(384m). This only controls a late first difference.
The [reverse carry argument](reverse.md) handles every finite first
difference and gives a stronger uniform exponent gap.
