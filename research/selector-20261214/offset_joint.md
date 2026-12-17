# A joint bound across consecutive rows

With r=1.2029, s₀=1.188 and β=.57361 we show

    R(1±2^c)^c ≤ s₀ β ‖K‖₂   for c≥6.

## Retaining the two linear columns

Use the [polygon and link conventions](fine_trace.md#a-polygon-for-the-linear-slots)
with the same 208 rays. For width c≥6, cyclic indices and all real
columns z,w, write B for the [linear test](check_offset_linear.py)
array BOUNDS, indexed modulo 64. Put λ(t)=(B[t]+B[−t])/20000. Then

    Σᵢ b(Aᵢ z) b(Aᵢ₊ₜ w) ≤ λ(t) C(t) b(z) b(w).

By homogeneity take b(z)=b(w)=1. Write b(X)=Σᵤ aᵤ|u X| with
aᵤ>0 using the polar polygon. Then W(A)=Σᵤ aᵤ b*(u A).
For fixed i,u,v put j=i+t, R=b*(u Aᵢ), S=b*(v Aⱼ) and use

    |u Aᵢ z| |v Aⱼ w| ≤ (|u Aᵢ z|² S/R + |v Aⱼ w|² R/S)/2.

This follows by squaring the difference of the two normalized
evaluations. The denominators are positive by invertibility and
the nonzero polar rows. After summing with the a weights, the
second term is the first with t negated and z replaced by w.
Thus we need the first term summed over i,u,v with weights
aᵤaᵥ bounded by B[t] C(t)/10000, since C is even.

Split i into aligned blocks of 64, with d=t mod 64. Absorb the
high matrices into the rows. Use the [same links](fine_trace.md#an-adjacent-correlation-bound)
on the second row, including the swap at wrap. At wrap the left
swap disappears after summing the v terms into W. It suffices for
arbitrary rows u,v, with Aᵢ now a six-bit word, to prove

    Σᵢ |u Aᵢ z|² Uᵢ₊ᵈ / b*(u Aᵢ) ≤ (B[d]/10000) Σᵢ b*(u Aᵢ) Uᵢ₊ᵈ,

where Uⱼ=b*(v Aⱼ) for j<64 and Uⱼ=b*(v L Aⱼ₋₆₄) otherwise.

Use 48 sectors of a half-square for each row. As in the adjacent
test, each input row has factor four, and the checker encloses
dual norms scaled by 80 between interpolants of lower and upper
integer bounds at sector and link corners. Take both lower
bounds on the right and the upper bound for U on the left.

For each low word put (x,y)=80 u Aᵢ. Let l be the interpolated
lower bound for 80 b*(u Aᵢ). If l is at least three fifths of
the corresponding upper bound at both ends, the scaled quotient
on the left is bounded by (x z₁+y z₂)²/l. By weighted Cauchy
this is convex along the sector since x,y,l are affine and l>0.
At each end use the matrix with entries floor(x²/l), floor(xy/l)
and floor(y²/l), adding two to both diagonals. This dominates
the unrounded form by the maximum absolute row sum of the
rounding errors. In every other case use the interpolated upper
dual norm itself over that sector, since |u Aᵢ z|≤b*(u Aᵢ).
These bounds interpolate with disjoint row and link parameters,
so corner checks suffice.

The resulting quadratic upper bound in z is convex. Check all
208 vertices up to sign. Round z₁² and z₂² up and 2z₁z₂ down
at scale 10000, allowing one extra tick on the mixed monomial
when its coefficient is positive. All 3,538,944 corner tests
passed with strict comparison against B[d] times the lower
denominator. Coordinates before scaling by 80 have magnitude
at most 10000 on the first row. The first factors are below
450000 in magnitude and the linked ones below 1300000. The
rounded monomials have magnitude below 49000. All signed
dot products and comparisons fit since

    450000·1300000·64·(3·49000+10000+1) < 2⁶³.

## Keeping the quadratic column

Write S_y=J⁻¹ A_y J and v(y)=‖S_y‖_F². For any positive g
with adjacent ratios in [1/r²,r²], offset a and column Z,

    Σ_y g(y) λ(y+a) ‖S_y Z‖² ≤ β ‖Z‖² Σ_y g(y) v(y).

On an aligned block y=8h+i, use A_y=A_h A_i. Let t be either
row of J⁻¹ A_h and put vᵢ=t A_i (17J), gᵢ=g(8h+i), d=8h+a.
We verify

    Σᵢ gᵢ λ(d+i) vᵢᵀ vᵢ ≤ β Σᵢ gᵢ ‖vᵢ‖² I.

This gives the claim after summing over rows and blocks and
dividing by 17². Normalize g₀=1. Each term is affine in each
of the seven successive ratios separately, so test the 128
corners with ratios r² or 1/r² and all 64 residues of d.

For nonzero t, the difference has positive trace by 2β>1≥λ
and invertibility. The [joint checker](check_offset_joint.py)
clears denominators and tests its homogeneous quartic determinant
using [integer polynomial operations](check_quadratic_row.py).
Begin with cones bounded by (1,0),(0,±1). On a cone with rays
u,w substitute t=Xu+Yw and check all five coefficients are
positive, splitting at u+w if necessary. This suffices by
nonnegativity of X,Y and evenness in t. The 8,192 tests passed
on 24,788 final cones.

## Adjacent ratios for the continuation

Write r=1.2029, s₀=1.188 and f_j=Pʲ 1. We retain r for
C. For f_j the adjacent ratios lie in [1/s₀,s₀].

Indeed the neighbor identity bounds the adjacent ratios
of v by 3.26. At a carry link J⁻¹L(a)J the determinant is
one and the squared Frobenius norm, convex for −2≤a≤0,
is at most max(2+(5/4)²,(8/5)²+(5/8)²)=57/16.
The squared operator norm is then less than 3.26 since
3.26+1/3.26>57/16. The inverse has the same norm. At wrap
the two weights are equal by symmetry.

Induct from f₀=1. Write

    f_(j+1)(u) = Σ_t C(t) g(u−t),   g=v f_j.

The adjacent ratios of g lie in [1/4,4] by 3.26 s₀<4.
Group consecutive t in fours starting at multiples of
four. For a group starting at t normalize its four g
weights by the first. For every such group and weights w
we check

    Σ_(i=0…3) wᵢ C(t+i) ≤ s₀ Σ_(i=0…3) wᵢ C(t+i+1).

As each side is affine in each successive ratio separately,
it suffices to use the eight endpoint choices. After common
scaling these are integer powers of four summing to at most
85. The same linked profiles as in the linear check apply,
using upper bounds on the left and lower bounds on the right.
Indeed d=t mod 64 is at most 60, so d+4≤64 and two high
prefixes suffice. All 7,077,888 tests pass. Integer magnitudes
are bounded by 450000·1300000·64·85·1188<2⁶³.

Summing over groups gives f_(j+1)(u) ≤ s₀ f_(j+1)(u+1).
Complement symmetry gives the other direction. In the
quadratic test one may retain the earlier r² for the product
of adjacent ratios since s₀≤r.

## Iteration

Use the [same row decomposition](fine_trace.md#from-the-trace-to-a-single-delay).
Start at state (x,s) with inputs z,w,Z and define F_k as the
sum over k rows. At a row I,J′,y update the inputs to
A_I z, A_J′ w, S_y Z and the state to (y,t) for the exit
carry t. Put F₀=b(z)b(w)‖Z‖². Summing over initial coordinate
columns controls the original product weights up to a constant
independent of k by equivalence of norms.

Let f_j=Pʲ 1. They have complement symmetry and adjacent ratios
in [1/s₀,s₀] by the preceding argument. We claim

    F_k ≤ β^k s₀^max(0,k−1) f_k(−σx−s) b(z)b(w)‖Z‖².

Insert the bound with k−1 remaining rows. Replace
f_(k−1)(−σy−t) by at most s₀ f_(k−1)(y), using complement
symmetry for σ=+1 and no loss at k=1. At fixed y, summing
over exit carries and both linear words now gives the first
bound with shift y+σx+s. Thus the remaining sum, apart from
the scalar factors and b(z)b(w), is bounded by

    Σ_y g(y) λ(y+σx+s) ‖S_y Z‖²,
    g(y)=f_(k−1)(y) C(y+σx+s).

Here C uses the [linked comparison](rowwise_grid.md).
Both factors have adjacent ratios in [1/r,r]. Apply the
quadratic comparison to obtain β ‖Z‖² f_k(−σx−s) as required.
Taking k-th roots at x=s=0 gives the result by similarity
of P to K.

Use the same 208-ray candidate, with assertions enabled.

```sh
python3 -B check_offset_linear.py /tmp/mesh208.bin
python3 -B check_offset_joint.py
```
