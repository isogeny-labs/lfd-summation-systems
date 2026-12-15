# Testing the fourth distinct minimum at h=2

**Open question.** Is there a common ε>0 such that
d(a)≥d(11/8)+ε for 1<a<2 outside {3/2,5/4,11/8}?

The [third comparison](third_slope.md) identifies the first three
minima. The new bounds prove the proposed comparison for 209
small odd pairs and several infinite families. They also show
why simply iterating the two largest tables from that comparison
cannot finish this problem.

## A tight target interval

Use the growth rate R(r) of [the reverse proof](reverse.md).
The integer bounds are

    572/23 < R(11) < 4951/199,        24.86956… < R(11) < 24.87940.

The rational endpoints are the certified numbers. Direct comparison
gives R(11)>24.868. Any upper test at 24.868 therefore gives a gap
of at least log₂((572/23)/24.868) in the corresponding exponents.
Real irrational slopes also satisfy the comparison since G/2<24.8.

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

The [upper verifier](check_second.cpp) also checks the ordinary
bounds below using 24 iterations. Signs are interchangeable.

| Class | Radius | Strict upper bound |
|---|---:|---:|
| ±7 mod 32 | 12 | 24.860361 |
| ±53 mod 128 | 9 | 24.821988 |
| ±61 mod 128 | 9 | 24.844973 |
| ±43 mod 256 | 12 | 24.858853 |

The second row deliberately checks part of the delayed family
directly. The union including the two exact centers meets 30 of
the 128 odd residues modulo 256. The [finite check](check_fourth_states.py)
counts this union and tests 412,672 raw transitions at delays
6 through 10. An independent stencil implementation at a different
integer scale obtained a delayed upper bound of 24.842285.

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
128-bit integers. OpenMP is optional. Allow about 1.2 GB for the
largest pair of tables.

```sh
g++ -std=c++17 -O3 -fopenmp check_minimizer.cpp -o /tmp/check_minimizer
g++ -std=c++17 -O3 -fopenmp check_second.cpp -o /tmp/check_second
g++ -std=c++17 -O3 -fopenmp check_delayed.cpp -o /tmp/check_delayed
OMP_NUM_THREADS=3 /tmp/check_minimizer --fourth
OMP_NUM_THREADS=3 /tmp/check_second --fourth
OMP_NUM_THREADS=3 /tmp/check_delayed --barrier
python3 check_fourth_states.py
```

The finite four-step estimates on 210 candidates give 0.988517329
at 11/8 and 0.989467722 at 21/16 in the entrywise model. The
column model gives 0.989049016 and 0.990215943. Neither ranking
settles the unbounded cases.

The next step is to strengthen the relaxation itself. For example,
retain information linking consecutive predictions of the high
bit instead of allowing a fresh arbitrary prediction at each step.
Test the new transfer against 24.868, including delayed deviations
at 1, 3 and 5. The ordinary cover also needs to be completed.
The lower tests above rule out spending more iterations on the
unchanged tables at 1 and 3.
