# Only dyadic slopes minimize at h=2

**Theorem.** For every real 1<a<2,

    d(a) > d(1) + log₂(2507/2506).

Thus the minimizing set on the closed octave is exactly {1,2}.
In particular the exponent D_* in the [uniform decay theorem](optimal_decay.md)
is d(1). The two endpoint contributions in the [moment formula](ray_moments.md)
are the only minimizing ones.

This is a computer-assisted proof. It needs the lower test at one
in [check_minimizer.cpp](check_minimizer.cpp) and the four upper
tests in [check_reverse.cpp](check_reverse.cpp). The upper tests
use a finite number of states even when the first differing bit
of the slope is arbitrarily late.

## Reduction to four upper bounds

Use A₀ and A₁ from the [row certificate](minimizer.md), now acting
on **columns** by

    A₀(x,y)ᵀ=(x,x−2y)ᵀ,     A₁(x,y)ᵀ=(−2x+y,y)ᵀ.

Let G=λ²λ₂. For an odd 2-adic unit r and any 2-adic target T put

    S_n(r,T) = Σ ‖A_I‖_F ‖A_J‖_F ‖A_K‖_F²,
                 I−J−rK ≡ T mod 2^n.

The sum uses all triples of n-bit indices with leading zeros. Word
products have the high bits on the left. Let R(r) be the exponential
rate of max_T S_n(r,T). By [the unit comparison](unit_pruning.md),
or just the [finite Fourier signs](neighborhoods.md#two-submultiplicative-bounds)
and [carry theorem](energy_carries.md), R(p/q)=G 2^(−d(p/q)) for
odd positive p,q, extending d by dyadic scaling. For a fixed r the
maximum is submultiplicative by splitting off the low digits, and
lies between S_n(r,0) and 2 S_n(r,0).

The existing lower test gives R(1)>25.07. One can see this directly
by iterating the strict lower row inequality from carry zero. After
normalizing the three starting rows, the terminal test is bounded
by a constant times the product of Frobenius norms with degrees
1,1,2. Every contributing path ends at carry 0 or 1, so its integer
difference I−J−K is 0 or 1. Thus the iterated lower bound is at most
a constant times S_n(1,0)+S_n(1,1). Strictness on the compact set of
normalized rows gives a growth factor strictly above 25.07.

We will prove R(r)≤25.06 for every r≠±1. Swapping I,J changes
(r,T) to (−r,−T). We may therefore take either

* r congruent to 3, 5 or 7 modulo 16, or
* r=1+2^c w with c≥4 finite and w odd.

These four cases exhaust the units other than ±1. For a rational
a strictly inside the octave, removing powers of two gives an odd
ratio different from one. For irrational a use d(a)=1 and G<49.6
from [the row estimate](neighborhoods.md#arbitrary-translates-and-rounding),
so G/2<25.06. This gives the theorem once the four upper bounds
are established.

## The exact recurrence

For columns x,y,z let F_n(T;x,y,z) use the same sum as S_n with
the three norms replaced by ‖A_I x‖₂, ‖A_J y‖₂, ‖A_K z‖₂².
Suppress the dependence on r. At n=0 the value is the product of
the corresponding column norms. Removing the low bits gives

    F_(n+1)(T;x,y,z) = Σ F_n(T'; A_i x,A_j y,A_k z),
    T' = (T−i+j+rk)/2,                                          (1)

where i,j,k are single bits and the numerator must be even.
There are four choices, two for each k. Division by two is exact
on even 2-adic integers. The matrix order follows from
A_(2I+i)=A_I A_i. Bounds on the maximum of F_n at triples of the
two basis columns imply the same growth bound on max_T S_n.
Indeed a Frobenius norm is at most the sum of the two column
norms and its square equals the sum of their squares.

Use the 36 rays of the half-square of radius m=9, namely (m,l)
and (−l,m) for −m≤l<m in that order. An image of a ray is,
up to sign, (uX+vY)/m on two adjacent rays with nonnegative
integer weights u,v. At the seam use the negative of the first
ray. The function F_n is even, convex and homogeneous for positive
scalars in each column separately, of respective degrees 1,1,2.
For a slot of degree e its value at that image is at most

    (u+v)^(e−1) (u F_n(...,X,...) + v F_n(...,Y,...)) / m^e.

This is convexity after dividing by u+v and then homogeneity.
Apply this to all three slots in (1). Write P_ijk for the resulting
positive operator on ray tables. Each of its eight terms has weight

    x_a y_b z_d (z₀+z₁) / m⁴

where x_a,y_b,z_d denote the chosen interpolation weights in the
three slots. Only the **exact** F_n needs convexity. The numerical
test tables below may have arbitrary positive entries.

## Three residue tests

For r≡u mod 16 with u=3,5,7 take state d=T mod 8. For the two
possible lifts T≡d+8b mod 16, b=0,1, compute the four admissible
bits and the next state

    d' = ((d+8b−i+j+uk) mod 16)/2.

For a positive table H indexed by state and ray triple let
(B_u H)_d be the pointwise maximum over b of Σ P_ijk H_(d').
The verifier finds B_u H < 25.06 H for each of the three u.
Induction in (1) gives F_n(T)≤C 25.06^n H_d on every ray triple.
Choose C to cover n=0, possible since the tables are finite and
strictly positive. The mesh contains positive multiples of both
basis columns, proving the required bound in these cases.

## A single test for arbitrarily late differences

Let r=1+2^c w as above. Decompose T as

    T = s + t + 2^c y,   s∈{0,1,2},   0≤t<2^c,   y∈ℤ₂.

Such a decomposition exists with s=0. We prove the bound for
every decomposition. Write t_j for bit j of t, starting at zero.
The low bit of t and s decide admissibility in (1). For an
admissible triple put

    s' = (s+t₀−i+j+k)/2,    a = (y+wk) mod 2,
    t' = floor(t/2) + 2^(c−1) a,    y' = (y+wk−a)/2.

The even numerator for s' is between −1 and 5, so s' is again
0, 1 or 2. Substitution gives T'=s'+t'+2^c y' exactly. The stored
state is just d=8s+(t mod 8), with 24 possibilities. Knowing the
additional bit b=t₃ gives

    d' = 8s' + floor((t mod 8)/2) + 4b.

To retain information about the other digits, take α=39/40 and

    E(t) = Σ_(j=2 to c−2) [t_j ≠ t_(j+1)].

The shift removes one comparison and adds one. Since w is odd,

    E(t')−E(t) = [k ≠ g] − [t₂ ≠ b],
    g = (y mod 2) xor t_(c−1).                                  (2)

This identity includes c=4. The key restriction is that g is fixed
**before** summing over the four triples. Allow both b and g to
be arbitrary, but use a common choice for the entire sum.

For fixed b write L_k=Σ_(i,j admissible) P_ijk H_(d'). Define

    (B H)_d = max_b α^(−[t₂ ≠ b]) (max(L₀,L₁) + α min(L₀,L₁)).

The expression in parentheses maximizes over g. The fourth test
gives B H < 25.06 H. We claim for every decomposition, on the mesh,

    F_n(T) ≤ C_c 25.06^n α^E(t) H_d.                            (3)

At depth zero take C_c to be the maximum initial ratio without
the digit factor times α^(−(c−3)). At the inductive step, apply
the mesh inequality to the four exact child sums in (1), then
apply (3) at the child rays. After factoring out α^E(t), (2)
bounds the remaining expression by B H. This proves (3). The
constant may grow with c. For each fixed r it disappears upon
taking exponential rates, while the factor 25.06 is common to
all c. This proves the final upper bound.

## Integer verification

The code starts each table at 10⁸, applies its operator 36 times
and rescales to maximum 10⁸ by integer truncation after each step.
Only the final verification matters. Let Q=m⁴ in the first three
cases and Q=39·40·m⁴ in the fourth. The program calculates
G_table=Q B H in integers, checking entrywise

    H≥10⁸/20,        100 G_table < 2506 Q H.

Indeed in the fourth case 40 times the maximized pair is
39(L₀+L₁)+max(L₀,L₁), and the remaining multiplier is 39 or 40
according as t₂ equals b or differs. The four admissible triples
are enumerated by i+2j+4k, and the code checks that the first two
have k=0 and the last two k=1. Each image has radius at most 3m.
Before rescaling the entries are bounded by
4·30⁴·10⁸·40² < 2^59. Rescaling and comparison use signed
128-bit integers. No floating-point estimates enter acceptance.

| r modulo 16 up to sign | Entries | Strict upper bound on the largest ratio |
|---|---:|---:|
| 3 | 373,248 | 25.050475 |
| 5 | 373,248 | 25.007316 |
| 7 | 373,248 | 24.935061 |
| 1 excluding the two exact units ±1 | 1,119,744 | 25.047419 |

**Finite prefactor.** At depth zero the product on the mesh is
at most 4m⁴. The ratio of largest to smallest table entries is
at most 20. Summing the eight basis triples and dividing by m⁴
therefore gives, with c=max(v₂(r−1),v₂(r+1)),

    max_T S_n(r,T) ≤ 640 (40/39)^max(c−3,0) 25.06^n.

An independent implementation using determinants for the ray
decomposition, three successive one-dimensional contractions
and both choices of g explicitly reproduced all four rounded
upper bounds. A separate Python calculation checked the lower
test at one using primitive refined rays and matrix products.

Run from this directory with GCC or Clang supporting signed 128-bit
integers. OpenMP is optional.

```sh
g++ -std=c++17 -O3 -fopenmp check_minimizer.cpp -o /tmp/check_minimizer
g++ -std=c++17 -O3 -fopenmp check_reverse.cpp -o /tmp/check_reverse
OMP_NUM_THREADS=3 /tmp/check_minimizer
OMP_NUM_THREADS=3 /tmp/check_reverse
```

The finite ordering reversals in [the earlier experiments](minimizer.md)
are compatible with this proof. It bounds exponential rates and
does not assert monotone finite growth or identify the second
smallest exponent.
