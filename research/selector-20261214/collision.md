# A second moment test for moving endpoint multipliers

Write W_m, v_m and C_m as in the [endpoint limit theorem](endpoint_limits.md),
q=2^m and λ₂=1+√17. Put

    T_m = Σ_d C_m(d)²,    T = lim_m T_m^(1/m),    B = λ₂² T,
    E_m(u,t) = Σ_{x,y} v_m(x) v_m(y) C_m(y−ux−t)²,
    M_m(u) = max_t E_m(u,t),    P(u) = lim_m M_m(u)^(1/m).

The indices and shifts are cyclic modulo q and u is an odd
2-adic unit. In particular these definitions need no rational
height bound.

**Endpoint theorem.** If c tends to infinity and the odd units
w_c converge 2-adically to u, then

    limsup_c R(1+2^c w_c) ≤ √P(u).

This holds along subsequences as well. For **every irrational
2-adic limit u** the right side is

    √(B/2) < 24.70 < 3500/141 < R(31).

Thus any sequence of delayed competitors with limiting rate
at least 3500/141 can accumulate in its odd multiplier only
at rational units, regardless of how quickly its heights grow.
This is a statement about the multiplier after removing the
delay. Even when every individual slope is rational the
limiting multiplier can be irrational.

The [concentration proof](collision_concentration.md) also
shows P(u)>B/2 at every rational unit, with a uniform drop
on a punctured neighborhood of that unit. The auxiliary
maximum is attained at finitely many rational units with
a positive gap to the rest. None of this ensures that its
square root is below 3500/141. At u=1 the second moment
equals the second [trace rate](endpoint_traces.md), as
explained below. The [dual certificate](trace_obstruction.md)
shows that this test alone is too large at u=±1.

## From the affine bound to a single energy

Fix u at width m and take a positive eigenvector F of the
[affine operator](affine_perron.md) with eigenvalue a_m(u),
maximizing over the small offset e and the shift θ, keeping
the linear coefficient u fixed. Define

    H = max_t Σ_x v_m(x) F(ux+t)² > 0.

Cauchy–Schwarz on the eigenvector equation gives

    a_m(u)² F(y)² ≤ H max_{|e|≤1} Σ_z v_m(z) C_m(z−y+e)².

Evaluate at y=ux+t, weight by v_m(x) and sum, choosing t
attaining H. Replace the maximum over e by the sum to get

    a_m(u)² ≤ 3 M_m(u).                                          (1)

The sign costs nothing because M_m(−u)=M_m(u) by replacing
x by its complement and absorbing a translation. The
register estimate gives R(1+2^c w)^c≤a_c(−w). Consequently

    R(1+2^c w)^(2c) ≤ 3 M_c(w).                                  (2)

This argument allows the original maximizing θ to depend
on the row. Only the last expression has a common shift.

## Exact width bounds

Both T_m and M_m(u) are submultiplicative. Expand T as a
four-word sum equating two differences. For each fixed
choice of low words in a width split, the higher differences
must agree up to a fixed offset δ. The high sum after
bounding each norm by a product is at most

    Σ_t C_n(t) C_n(t+δ) ≤ T_n.

For M the same split gives two high targets t₁,t₂, possibly
distinct. The high sum is at most

    Σ_{x,y} v_n(x) v_n(y) C_n(y−ux−t₁) C_n(y−ux−t₂)
        ≤ √(E_n(u,t₁) E_n(u,t₂)) ≤ M_n(u).

All low word choices are weighted exactly as in the shorter
sum. Thus both limits exist as infima and P is upper
semicontinuous, since every finite bound is locally constant.
If w_c→u, split c into blocks of fixed size m and a remainder.
Eventually M_m(w_c)=M_m(u), and the remainder factors are
bounded at fixed m. Taking roots in (2) and then the infimum
over m proves the endpoint theorem's first assertion.

For u=1 the zero-shift sum is tr(K_m²). The [Fourier comparison](collision_concentration.md#normalization-and-fourier-signs)
gives M_m(1)≤4 E_m(1,0), proving P(1)=t₂ in the notation
of the trace proof. Even changing the Cauchy weights at
this order has a limitation. In (1) place a positive h(z)
in the squared C factor and its reciprocal in the squared F
factor, replacing v_m(x) by v_m(x)/h(x) in H as well. The
resulting zero-shift term at u=1 contains h(z)/h(x).
Interchanging x and z and using the arithmetic-geometric
mean shows this term is at least tr(K_m²) for every h.

The [weighted Hölder bounds](holder_moments.md) allow
other powers while retaining a width limit. They supply
a sufficient test of the remaining rational units, with
converging two-sided estimates at each fixed rational.

## An integer upper certificate for T

Complement the two negatively signed words in the equal
differences. This leaves their W weights unchanged and
gives the congruence

    I₁+I₂+I₃+I₄+2 ≡ 0 mod q.

Start at carry s=2. For a four-bit vector d retain just
the eight choices with s+Σd_i even. The new carry is
(s+Σd_i)/2 in {1,2,3}. All final carries are accepted.
Replace each Frobenius norm by a column norm with its own
initial vector. The one-step sum evaluates the next function
at A_(d_i) applied to each column. This is separately even,
convex and homogeneous of degree one in each column. At
the two basis choices in each slot the 16 sums together
bound T_m above by the triangle inequality.

Use the [half-square rays](reverse.md#the-exact-recurrence)
of radius 12. Interpolate each image by its two surrounding
rays with nonnegative weights divided by 12, allowing
antipodal identification at the seam. Convexity gives an
upper bound on the exact functions. Permuting the four
columns leaves the sum unchanged, so sorted ray tuples
suffice. For 0≤i≤j≤k≤l<48 the rank is

    i + binom(j+1,2) + binom(k+2,3) + binom(l+3,4).

Let C denote the integer stencil before dividing by 12⁴.
Starting with all entries 10⁹, apply C 48 times, each time
scaling the largest entry to 10⁹ with downward rounding.
Only the final positive vector f and comparison matter.
The [integer verifier](check_collision.cpp) checks

    10⁶ C f < 46484713 · 12⁴ f

on all 749,700 entries, with 35,946,805 nonzero terms.
The strict integer quotient bound is floor of the ratio
plus one, including when the ratio is integral. A positive
multiple of f bounds the initial product of norms on this
finite mesh. Iteration therefore gives T≤46.484713.
In particular T<46.485 and

    λ₂² T/2 < (512311/100000)² · 46.485/2 < 24.70².

Each image weight sum is at most 36. Before rescaling the
largest sum is bounded by 8·36⁴·10⁹ < 2⁵⁴. Use signed
128-bit arithmetic for the rescaling and the comparison
numerator. The final quotient before adding one is at most
648·10¹⁵. Even 128 terms per entry fit the signed 32-bit
offsets. All interpolation products fit signed 32 bits.

## Lower estimate used in the packing argument

For N(x,y)=max(|x|,|y|,|x−y|)=(|x|+|y|+|x−y|)/2, one has

    Σ_{|I|=4} N(A_I z) ≥ 84 N(z).

The [exact check](check_collision.py) cuts the plane at
the zeros of each of the three linear forms for N(z)
and for every N(A_I z). It tests one direction per line,
allowing repetitions. Evenness covers the opposite direction,
and on each resulting cone the difference is linear.
Iterating gives λ⁴≥84 by equivalence of norms and the
[stationary word estimates](energy_carries.md#comparing-word-probabilities).
Since Σ C_m=(Σ W_m)², Cauchy–Schwarz gives

    T ≥ λ⁴/2 ≥ 42 > 8λ₂.

## Reproduction

```sh
g++ -std=c++17 -O3 -fopenmp check_collision.cpp -o /tmp/check_collision
OMP_NUM_THREADS=4 /tmp/check_collision
python3 -B check_collision.py
```

The Python check reconstructs all stencil term counts by
determinants, tests 50 break vectors, enumerates 37,448
four-word paths through width five, and checks 98 width
splits and the constituent Fourier identities. It uses both
integer brackets for W and exact values for v.
