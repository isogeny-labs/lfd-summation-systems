# The fourth distinct minimum at h=2

**Theorem.** For every real 1<a<2 outside {3/2,5/4,11/8},

    d(a) > d(11/8) + log₂(1144000/1143997).

Together with the [third comparison](third_slope.md), this orders
the first four distinct minima on the closed octave. They occur at
{1,2}, then 3/2, 5/4 and 11/8. The gap here is about 0.0000037833.
The proof is computer-assisted.

Use G=λ²λ₂ and the odd 2-adic unit growth rate R from the
[reverse proof](reverse.md). We prove

    572/23 < R(11) < 4951/199,
    R(r) ≤ 24.8695 for every odd unit outside {±1,±3,±5,±11}.

For positive rational slopes remove powers of two and apply
R(p/q)=G 2^(−d(p/q)) on odd parts. On the open octave the
excluded units give only the three named slopes. The ratio
(572/23)/24.8695 gives the claimed gap. For irrational real
slopes use d(a)=1 and G/2<24.8.

## Row bounds

At p=11,q=1 use the [cone test](minimizer.md) with 12 carries,
48 iterations, mesh radius 160 and scale 10⁸. The
[row verifier](check_minimizer.cpp) checks both 23Lf−572f and
4951f−199Lf positive at every pair of refined rays. A separate
Python test of 50Lf−1243f checked the weaker lower bound 24.86
on 1,582 primitive rays per variable.

The same verifier checks 1243f−50Lf positive, hence R<24.86,
for every coprime positive odd pair p,q≤31 except the units
1, 3, 5 and 11. This gives 209 tests. The mesh radius is 8
except at q=1 with p=7,9,17,31 (radius 12), p=15 (24) and
p=21 (48). Scales at radii 8,12 are 10¹¹, at 24 they are 10¹⁰,
and at 48 the scale is 10⁹. These are asymptotic comparisons.
No carry-zero condition number is needed for them.

Entries in the comparisons at 11 are bounded by
(199·72+4951)(6·160)²·10⁸<2^61. For the other pairs the bound
(50·72+1243)(6·16)²·10¹¹<2^62 also dominates the two larger
meshes at their reduced scales. Determinants use signed 128-bit
products.

## Complete partition

The following ordinary tests use [check_adaptive.cpp](check_adaptive.cpp).
For each residue r modulo M store T modulo M/2. For each of the
two lifts modulo M, sum all four terms using that same lift.
Take the larger of these sums. See [the ordinary test](reverse.md#three-residue-tests).
All representatives include their negatives by swapping I and J.
Bounds in the tables report the maximum upper ratio from one run,
rounded further up for portability. The verifier enforces 24.8695
regardless of floating-point differences in candidate generation.

| M | Representatives | Rays per slot | Steps | Upper bound |
|---:|---|---:|---:|---:|
| 64 | 7,9,13,19,23,25,27,29 | 36 | 32 | 24.8642 |
| 128 | 31,33,47,49,61 | 36 | 32 | 24.8552 |
| 256 | 43,125 | 36 | 36 | 24.8648 |
| 128 | 15,17,63 | 48 | 38 | 24.8690 |
| 256 | 127 | 48 | 40 | 24.8470 |
| 128 | 21 | 72 | 40 | 24.8664 |

These cover 106 odd residues modulo 256. The remaining 22 are
±5 and ±11 modulo 64 and ±1, ±3, ±1/3 modulo 256. Here ±1/3
means 3r≡±1, equivalently r≡±85. The exact centers ±1/3 have
R<24.86 by the row test above. The other exact centers are the
exceptions in the theorem. Every remaining unit has a finite
first difference from its signed center.

## A common delayed test

After choosing sign let qr=p+2^c w with w odd. Multiplying the
target congruence by the unit q permutes the targets, so use
q(I−J)−qrK≡T. Write T=s+t+2^c y where 1−q≤s≤p+q, 0≤t<2^c,
y∈ℤ₂. Initially s=0 suffices. Write t_j for bit j of t. For
each i,k the required bit j and updated quantities are

    j=(s+t₀+i+k) mod 2,             T'=(T−qi+qj+qrk)/2,
    s'=(s+t₀−qi+qj+pk)/2,          v=(y+wk) mod 2,
    t'=floor(t/2)+2^(c−1) v,       y'=(y+wk−v)/2.

Then T'=s'+t'+2^c y'. The numerator for s' lies in
[1−2q,2p+2q+1] and is even, preserving the range for s.

Choose D,L with 1≤L<D<c. Set A=2^L, H=A/2, n=2^(D−L).
Write δ_j=t_j xor t_(j−1) and let P_j be the L-bit integer
with bits δ_j,δ_(j−1),…,δ_(j−L+1) in low-to-high order.
Store only

    u=s+(t mod n),     a=floor(t/n) mod A,     h=P_(c−1) mod H.

There are n+p+2q−1 possible u from 1−q through n+p+q−1.
For b=t_D, g=(y mod 2) xor t_(c−1) and Δ=k xor g,

    j=(u+i+k) mod 2,         u'=(u−qi+qj+pk)/2+(n/2)(a mod 2),
    a'=floor(a/2)+Hb,        h'=(2h+Δ) mod H.

Indeed the high bit appended by the shift gives δ'_(c−1)=Δ,
and all earlier changes shift down one place. For a positive
array W of length A take V(t) to be the product of W[P_j]/10⁷
for D≤j<c. The patterns shift too, hence

    V(t')/V(t) = W[2h+Δ]/W[P_D].

P_D is determined by a+Ab. The formula includes c=D+1 where the
product has just one factor. Relax any consistency conditions on
b,g but choose the **pair** before i,k. Thus each test with a
positive table f on states and ray triples verifies pointwise

    max_(b,g) Σ_(i,k) (V(t')/V(t)) P_ijk f_(u',a',h') < 24.8695 f_(u,a,h).

Here P_ijk denotes the three column interpolations of [the exact
recurrence](reverse.md#the-exact-recurrence). Apply convexity
to the exact child sums first. By induction the column sums at
depth m are at most C_r 24.8695^m V(t) f on every ray triple.
At depth zero the constant exists since c is fixed and all
factors are positive on a finite set. The bound on rates is
uniform even though C_r may depend on c. Both coordinate axes
are represented, giving the required Frobenius bound.

All four new delayed tests use 48 rays per slot. The arrays W in
`one` and `other` in the verifier are part of the certificate.

| p/q | D | L | Least c | States | Steps | Upper bound |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 7 | 5 | 8 | 3072 | 54 | 24.8694 |
| 3 | 7 | 2 | 8 | 288 | 36 | 24.8604 |
| 5 | 5 | 1 | 6 | 44 | 32 | 24.8564 |
| 1/3 | 7 | 1 | 8 | 140 | 40 | 24.8672 |

The test at 1 uses a separate mesh and five successive changes
per factor. Its final comparison checks all 339,738,624 entries.
An independent check using 96 equally spaced rays and different
weights at 3 gave 24.868351. The ordinary tests also include
the last deviations before the longer memories start, in
particular ±125 and ±127 modulo 256.

## Arbitrarily late deviations from 11

Use the [shift proof](third_slope.md#all-three-delayed-tests) with
p=11, c≥6 and odd w, so r=11+2^c w. Keep 0≤s≤12 in the target
T=s+t+2^c y, 0≤t<2^c. The state is u=s+(t mod 16), a=t₄, giving
28·2 possibilities. With b=t₅ and g=(y mod 2) xor t_(c−1),

    j=(u+i+k) mod 2,     u'=(u−i+j+11k)/2+8a,     a'=b.

These are valid for the full range, since the even numerator lies
between 0 and 38. Take the weight (99/100) raised to the number
of bit changes δ_j=t_j xor t_(j−1) for 5≤j<c. The ratio at the
child is (99/100)^((k xor g)−(a xor b)). This includes c=6,
with a single change bit. The same maximization over b and g as
at 5 gives a strict bound below 24.842238 at radius 12 after 24
iterations. This excludes every unit in ±11 mod 64 except ±11.

This finishes the partition. The [upper verifier](check_second.cpp)
retains four overlapping ordinary checks from the initial partial
cover. A separate stencil implementation gave 24.842285 for the
delayed test at 11 with a different integer scale.

## Integer bounds for nonuniform meshes

Each slot has a fixed list of rays. The first two lists coincide.
A parameter t in [0,1440] gives (x,y)=(360,t−360) up to 720
and (1080−t,360) thereafter. Divide the vector by

    l = floor sqrt(10000(x²+y²)−8769xy).

The verifier checks both integer inequalities defining l. The
lists contain 360 and its reflection 1080. The last endpoint
is the negative of the first ray, equivalent by evenness.

Use Q=2²⁵. For an image p/l of a source ray, after choosing sign,
find adjacent rays a/l_a and b/l_b with det(p,b)>0 and
det(a,p)≥0. The linear coefficients are

    det(p,b) l_a / (det(a,b) l),   det(a,p) l_b / (det(a,b) l).

Round both up to multiples of 1/Q. In the squared slot multiply
each by their rounded sum, again rounding upward. This dominates
the exact convex interpolation because all quantities are
nonnegative. Apply the squared slot first, then the second and
first linear slots, taking integer ceilings after each. The
weight ratio is applied to the two subtotals for k=0,1 with a
common denominator and a single ceiling after addition.

Floating-point iterations generate a candidate only. They may
guess half the delayed entries by reflection. The integer check
uses every entry independently, requires 1≤f≤10⁷, and obtains
an upper table g by these ceilings and maxima. It requires

    floor(10⁶ g/f)+1 ≤ 24869500

at every coordinate. This proves the strict test above.
All ray lengths are ≤61061 and the determinants in the
coefficient numerators have absolute value ≤518400. Including
the ceiling adjustment, the scaled numerators fit in 64 unsigned
bits. The rounded coefficient sums are checked to be ≤3,3,9.
For input bounded by 10⁷ the intermediate bounds are therefore
9,27,81 times 10⁷ per term, with products before division
bounded by 81·10⁷ Q plus Q. Four terms sum to at most 324·10⁷.
With 9500000≤W≤10⁷, the weighted result is at most
ceil(324·10⁷·20/19)<2³², and the numerator before division
is below 2⁵⁵. The final ratio test also fits in 64 bits.

## An obstruction for the previous two tables

Let B be either **fixed** relaxed transfer at 1 or 3 used in the
[third proof](third_slope.md#deviations-from-1-and-3). This fixes
the mesh, weights, memory length, and common choices in each sum.
It is order preserving and positively homogeneous on tables. For
the two positive integer tables H used there, entrywise bounds are

| Center | Strict lower bound on (B H)/H | Strict upper bound |
|---:|---:|---:|
| 1 | 24.899482 | 24.901227 |
| 3 | 24.887862 | 24.888036 |

Indeed the integer G returned by [the verifier](check_delayed.cpp)
is the ceiling of m⁴ B H entrywise, since taking a maximum and
taking ceilings commute. Thus G−1<m⁴ B H≤G. The lower test uses
G−1 and the upper uses G. Both lower bounds exceed 24.88, which
in turn exceeds 4951/199.

Consequently neither of these two operators admits **any** positive
table K with B K≤R(11) K. Otherwise take the largest scalar t>0
with tH≤K. At a coordinate of equality monotonicity gives
B K≥t B H>24.88 K, a contradiction. The obstruction persists
under iteration since B^n H≥24.88^n H. It is a lower bound for
the relaxed operators only. It gives no lower bound on the actual
growth rates in their slope classes.

## Reproduction and handoff

Use Python 3.9 or later and a C++17 compiler supporting signed
128-bit integers. OpenMP is optional. Allow about 3 GB for the
largest pair of tables.

```sh
g++ -std=c++17 -O3 -fopenmp check_minimizer.cpp -o /tmp/check_minimizer
g++ -std=c++17 -O3 -fopenmp check_second.cpp -o /tmp/check_second
g++ -std=c++17 -O3 -fopenmp check_delayed.cpp -o /tmp/check_delayed
g++ -std=c++17 -O3 -fopenmp check_adaptive.cpp -o /tmp/check_adaptive
OMP_NUM_THREADS=3 /tmp/check_adaptive
OMP_NUM_THREADS=3 /tmp/check_minimizer --fourth
OMP_NUM_THREADS=3 /tmp/check_second --fourth
OMP_NUM_THREADS=3 /tmp/check_delayed --barrier
python3 check_fourth_states.py
```

The [Python checks](check_fourth_states.py) count the partition
and compare raw and stored transitions, including weight windows,
for 1,029,120 examples in the four new families and 412,672 at
11. The general shift proof covers arbitrarily large delays.

The finite four-step estimates on 210 candidates give 0.988517329
at 11/8 and 0.989467722 at 21/16 in the entrywise model. The
column model gives 0.989049016 and 0.990215943. Neither ranking
settles the unbounded cases.

The next candidate is 21/16. First certify both sides of its
row estimate and separate the remaining small pairs. A fifth
comparison will need tighter uniform upper tests, including
arbitrarily late deviations from ±21 as well as the old centers.
The obstruction above applies only to the indicated fixed tables.
