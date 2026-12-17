# An explicit uniform delay bound at h=2

**Theorem.** For every odd 2-adic unit w and every c≥230,000,000,

    (1+10⁻⁸) R(1+2^c w) < 11493/463 < R(31).

By sign symmetry this is a uniform exponent gap greater than
log₂(1+10⁻⁸) for the corresponding slopes. The delay cutoff is
a sufficient condition. It leaves many intermediate delays
unsettled. No bound on the numerator or denominator of w is
required.

For the two exact sequences w=±1 the new lower comparison
gives the same conclusion already at **c≥9031**, using the
[fine trace estimate](fine_trace.md#from-the-trace-to-a-single-delay)
with 7.88 · 24.81722^c. For c≥1,900,000 the only remaining
possibilities are exact rational w=a/b with max(|a|,b)<2^5499.

There is also a test starting at c=5504. If for **any** multiple
of eight m in [5504,c], with q=2^m, every nonzero integer pair
in

    L_m(w) = {(x,y) : y ≡ w x mod q²}

has max(|x|,|y|)≥q/32, the same conclusion holds. Thus failure
of this sufficient test at a given c constrains w at all of
these widths simultaneously.

## A stronger lower comparison

Run the [comparison for 31](thirteenth_slope.md#exact-comparisons-at-31-and-33)
at radius 320 with 1,280 rays and 3,182 refined directions.
Keep the scale and iteration schedule. The image is C and the
interpolated parent is P. At each of 81,026,448 comparisons
on each pass the [checker](check_close.cpp) verifies

* 31029 P − 1250 C positive definite after 52 ordinary steps,
* 491 C − 12188 P and 463 C − 11493 P positive definite after
  24 corrected steps and six further two-step correction blocks.

The second line uses a single final candidate. The independent
grid checks cover 9,546 edge projections, 128 direct carry
examples and 6,272 expanded comparisons on the small grid.
For the search, the bounds 1284·320²·S < 2⁶⁰ and
257·320²·S² < 2⁹⁰ hold with S=5·10⁹. The pre-narrowing
entry bound is (4·31029+256·1250)·320²·5·10⁹ < 2⁶⁸. All
difference entries are checked to fit signed 64 bits before
determinants are taken in signed 128 bits. Put

    T = (11493/463)/(1+10⁻⁸),    M=5504,    C₀=230,000,000.

## Three windows without a rational center

Use the [sliding entropy argument](three_windows.md#a-sliding-entropy-inequality)
at any multiple m of eight in [M,c]. Use its notation except
that the three disjoint windows now start at l=j−c−m,
j−c and j. Call their symbols A,B,P. Condition on bits below
l. Then D=D(w,l) in that proof is known. Choose integer
representatives of w,D modulo q² and set

    g(A)=floor((wA+D)/q) mod q.

The target window [rX]_j equals P+wB+g(A) plus the carry
from adding X and 2^c wX, modulo q. Indeed the low two symbols
of wX starting at l have combined value w(A+qB)+D modulo q².
Including the possible borrow in the correlation gives just
three offsets 0,1,2. The conditional log-sum argument thus
gives, with v=v_m, C=C_m,

    R(r)^(3m) ≤ 3 max_(D,t) Σ_(A,B,P) v(A)v(B)v(P) C(P+wB+g(A)+t)³.

For each D write p for the pushforward of v by g. As in the
[sixth-moment separation](three_windows.md#separating-the-two-sixth-moments),
apply Cauchy–Schwarz and Parseval, then Hölder on the three
transforms. Only two factors now come from permutations. With
E(f)=Σ_ξ |f̂(ξ)|⁶ for the unnormalized transform, we obtain

    R(r)^(6m) ≤ 9 (q⁻¹ Σ C⁶) E(v)^(2/3) max_D E(p)^(1/3).        (1)

### Recovering the third energy by lattice separation

For a sextuple use Δ for the sum of the first three entries
minus the sum of the last three. Fourier orthogonality gives
E(p)/q as the weighted sextuple count for Δg(A)≡0 modulo q,
with original weights v on the six A symbols. Put
Y=(wA+D) mod q in [0,q). Then

    w ΔA − ΔY ≡ q Δg(A) ≡ 0 mod q².

Both integer differences are in (−3q,3q). Under the separation
hypothesis at this m, tiling the square by 192² half-open
squares of side q/32 gives at most 192² points of L_m(w)
there. In particular there are at most that many possible ΔA.
For any one value, relax to a congruence modulo q. Its weighted
count is at most the zero count E(v)/q, by the nonnegative
Fourier coefficients |v̂|⁶. Hence E(p)≤192² E(v) uniformly
in D. This argument does not require g to be injective.

Since 192²<34³ the [two sixth-moment certificates](three_windows.md)
now give

    R(r)^(6m) ≤ 9·34·165·6.655⁶ · 24.8059^(6m) < T^(6m)

for all such m≥M. This proves the lattice test.

## Consecutive short vectors

Suppose no width in the test is separated. At every tested
width choose a nonzero vector with sup norm below q/32. At
the next width the norm is below 256q/32. The determinant
of consecutive vectors is divisible by q² and has magnitude
less than 2·256 q²/32² < q². Thus the vectors have one common
primitive direction (b,a), b positive. Neither coordinate can
vanish. The valuations of the two coordinates agree since w
is odd, so a,b are odd. From the first width,

    max(|a|,b) < 2^M/32.

Write m=8 floor(c/8) for the last tested width. If the vector
is k(b,a) then |k|<2^m/32. Thus w agrees with u=a/b to at
least m bits by cancelling k from the congruence modulo 2^(2m).

For w≠u use [the rational-center estimate](three_windows.md)
with this m and N=|a|+4b+1<2^(M+3). At c≥1,900,000 we have m≥1,900,000
since this threshold is a multiple of eight. Consequently

    R(r)^(6m) ≤ 165 N² · 6.655⁶ · 24.8059^(6m) < T^(6m).

Only exact equality w=u remains.

## Exact centers via the unwrapped correlation

Use the [two Gram factors](real_rows.md#the-two-gram-matrices)
at width c, writing D_c for the unwrapped autocorrelation,
extended by zero at nonintegers. For fixed incoming carry the
first factor has Gram matrix

    A_c(y,x) = W_c(x) W_c(y) D_c(u(x−y)).

Let ν_c be its norm. The second Gram norm is at most
‖K_c‖₂ for the ordinary cyclic matrix. With at most
J=2|a|+4b+1<2^(M+3) choices of incoming carry, summing
the positive output operators as in the
[twisted estimate](twisted_rows.md#when-rational-heights-grow-slowly)
gives

    R(1+2^c u)^(2c) ≤ J ν_c ‖K_c‖₂.                             (2)

**Joining lemma.** For every such rational u and every c≥1,

    ν_c ≤ 8·28⁴ κ(u)^(c+3).

Choose a nonnegative unit eigenvector f for ν_c and expand
k independent copies of its Rayleigh quotient. Each data
quadruple x,y,I,J' satisfies the **ordinary equality**
a(x−y)=b(I−J'). The weights are f(x)f(y) times the four
Frobenius norms.

Insert a three-bit word between consecutive data blocks in
each stream. Use a common word in the x,y streams and a
second common word in the I,J' streams. This preserves the
ordinary equality at the full length n=kc+3(k−1). It is
important here that the fixed-carry factor is unwrapped.

For a previous matrix and next data matrix use their largest
column and row respectively. For the eight three-bit choices,
the [three-digit guard calculation](endpoint_limits.md#three-facts-about-the-two-digit-matrices)
loses at most two choices per stream at the scalar threshold
1/14 for the corresponding unit vectors. Each pair therefore
has at least four common good choices. The largest column
and row have at least 1/√2 of the respective Frobenius norms.
The new Frobenius norm is at least the product of those two
matrix norms divided by 28. Select one good pair of words
per seam, proceeding from low to high. Different data paths
remain distinguishable by reading their original blocks.

On n-bit words take the test vector equal to the product of
f on the k data blocks, regardless of the inserted digits.
Its squared norm is 8^(k−1). The selected long quadruples
contribute to its quadratic form for the cyclic K_n^u since
ordinary equality implies the congruence. Therefore

    ν_c^k ≤ (8·28⁴)^(k−1) ‖K_n^u‖₂.

Taking k-th roots and sending k to infinity proves the lemma.

## Explicit comparison

By the [twisted trace theorem](twisted_trace.md), κ(u)≤15170/611.
For the untwisted matrix use the [fine trace](fine_trace.md)
with the [ordinary boundary factors](third_trace.md#a-finite-bound-at-both-signs).
They give ‖K_c‖₂ ≤ 40 · 24.81722^c. These estimates use
the same ordinary Frobenius weights as (2). Thus

    R(r)^(2c) ≤ 2^(M+3) · 40·8·28⁴ · (15170/611)³
                     · (24.81722 · 15170/611)^c < T^(2c)

for all c≥C₀. The [rational check](check_effective_delays.py)
bounds the prefactor by 2^(M+45) and uses outward logarithm
bounds from the positive atanh series for the final comparison.
All three comparisons are strict at the specified starting
widths and improve at every subsequent tested width.

## Reproduction

Run the [twisted trace](twisted_trace.md#reproduction) and
[three-window](three_windows.md#reproduction) checks, then

```sh
g++ -O3 -std=c++17 -march=native -fopenmp check_close.cpp -o /tmp/close
OMP_NUM_THREADS=4 /tmp/close --late31
python3 -B check_width3_guard.py
python3 -B check_effective_delays.py
```

The finite examples include 2,340 pushed energies, 67,616
upper-half carry checks and 1,612 consecutive short-vector
pairs. To make the last example nontrivial at small widths,
it uses step one and threshold q/2, satisfying the analogous
strict determinant bound. The examples supplement the
all-width proof.
