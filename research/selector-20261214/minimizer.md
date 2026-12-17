# The minimizing slope at h=2

**Theorem.** For every 1<a<2, d(a)>d(1)+log₂(2507/2506).
The [reverse carry proof](reverse.md) gives the uniform upper
bound on competing growth rates, using the lower test here at
one. In particular the minimizing directions in [1,2] are 1 and
2. By the
[optimization theorem](optimal_decay.md) the irrational
slopes already satisfy this inequality. For a rational a use
D_a=d(a) in the octave and extend D by dyadic scaling. It
suffices to consider coprime odd positive p,q, since powers of
two can be removed from the numerator and denominator.

**Stronger test for small odd parts.** For all 212 distinct coprime odd pairs
p,q≤31 with p≠q we have D_(p/q)>D_1. This statement concerns
the infinite-depth exponents. The verification uses a finite
system of strict inequalities on the entire real row space.
The test in this section alone covers only these pairs.

Write R_(p,q)=λ² λ₂ 2^(−D_(p/q)) for the unnormalized growth
rate. The [integer certificate](check_minimizer.cpp) proves

    R_(1,1) > 25.07 > 25 > R_(p,q)

for each of those 212 pairs. In particular no approximation
to the nonquadratic growth constant λ enters this comparison.

**Extensions.** [Quantitative neighborhoods](neighborhoods.md)
give a limiting gap of at least 1/38,400,000 near the dyadic
direction and all 212 competitors under explicit real or 2-adic
conditions. [The 2-adic argument](unit_pruning.md) proves that
irrational units have exponent one. Together these reduce the
original conjecture to the integer test below. The new reverse
carry argument proves that test without enumerating the residues.

## The comparison principle

Use [the interior transfer](rational_tangent.md), now without
transition weights or exponential normalization. On functions
indexed by −q<c<p+q and even in each of three nonzero real rows
define

    (L f)_c(x,y,z) = Σ f_(c')(x A_i, y A_j, z A_k),
    c' = 2c+q(i−j)−pk,

summing over bit triples with c' interior. Functions below
are continuous and separately homogeneous of degrees 1,1,2
under positive rescaling. Put g(x,y,z)=D_row(x) D_row(y) R(z),
where R is the quadratic row form and D_row is the original
harmonic row norm. The normalized transfer P in the cited
proof gives the exact identity

    L^n g / g = R_(p,q)^n P^n 1.

The powers on the right after removing R_(p,q)^n are bounded
above and below by fixed positive constants for each p,q.
Any strictly positive test f as above is comparable to g by
compactness of the unit triples. If Lf−Tf is strictly positive,
then Lf≥(T+δ)f for some δ>0 by compactness. Iteration and
the growth comparison imply R_(p,q)≥T+δ. The reversed
inequality works identically for an upper bound.

## A finite proof on real cones

For each carry and each pair of rays of a projective mesh,
store a symmetric matrix for the quadratic in z. Its entries
(a,b,c) represent a z₁²+2b z₁z₂+c z₂². The 4n rays run up
the right edge of the square of radius n and left along its
top edge in unit steps. The final corner is the negative of
the initial ray. Extend by evenness, homogeneity and linear
interpolation on each oriented cone, separately in x and y.
This makes f bilinear on each pair of cones, with matrix
coefficients. Positive definiteness at all vertex pairs
implies strict positivity everywhere off zero.

For h=2 the row actions are

    (x,y) A_0 = (x+y,−2y),       (x,y) A_1 = (−2x,x+y).

Refine by adjoining for every mesh ray (x,y) its two preimages
(2x+y,−y) and (−x,2y+x), scaled by two to remain integral.
On each refined cone both section maps land in individual
original cones. Thus the signed difference ±(Lf−Tf) is also
bilinear in the first two rows there. The verifier tests the
matrix difference at **every** pair of refined rays and every
carry by the leading entry and the determinant. Positive
definiteness extends to every interior pair by nonnegative
bilinear interpolation. At the seam use the negative of the
first ray as the last endpoint, with unchanged matrix values
by evenness.

The program generates candidates by 48 transfer iterations
on the original mesh, rescaling with integer truncation to a
maximum absolute entry of 10¹¹ for the original upper tests and
10⁸ for lower and two-sided tests. The generator does not need to converge. The final exact
test alone determines success. The test at one uses n=64 and
100Lf−2507f. The upper test at (3,1) uses 25f−Lf and n=16.
The upper test at (5,1) uses 499f−20Lf with n=12. Other pairs
use 249f−10Lf at n=8, 12 or 16. These upper tests also check
a lower eigenvalue bound at carry zero for the neighborhood proof.
The [third comparison](third_slope.md) includes a separate
two-sided test at (5,1).

The [second comparison](second_slope.md) adds a lower test at
(3,1) with n=160 and 25Lf−624f. Every interpolation has a common
factor n² after clearing denominators. The per-entry bounds
given there keep all comparisons below 2^61 in absolute value.
Signed 128-bit arithmetic therefore suffices for determinants
and rescaling, including the factor 65536 on the untransformed
terminal determinants.

## Why this certificate does not immediately cover all slopes

A uniformly conditioned family of positive tests with Lf≤25f
for every other odd pair is impossible. Take q odd, p=q+2.
Consider a length-l path starting at zero at slope one.
At the dyadic slope its interior carries c_j are 0 or 1.
The same digits at p/q give carries q c_j−2K_j, with K_j
the third prefix index. If 2^(l+1)≤q all these carries are
strictly interior. Thus every such path survives at p/q too.

Normalize the first two rows in the sup norm and the third
in Euclidean norm. Let κ_f be max f divided by min f on
all normalized triples and interior states. The dyadic lower
certificate gives a test g₀ with L_(1,1) g₀≥(25+δ)g₀ for
a fixed δ>0. Comparing the shared paths at state zero shows
that any upper certificate at p/q must satisfy

    κ_f ≥ (1+δ/25)^l / κ_(g₀).

Indeed bound each test between its minimum and maximum times
the common product of the three row norms with degrees 1,1,2,
then iterate on the shared subset of paths. For integer mesh
entries of magnitude at most S and positive integer determinant
the matrix eigenvalues lie between 1/(2S) and 2S. Interpolation
on the square preserves those bounds up to the common factor
from normalization. Thus κ_f≤4S², even if the mesh is refined.
No fixed S can handle the unbounded sequence. This is an
obstruction to one proof method. The reverse carry bound avoids it.
The [earlier local jump](peak_isolation.md) is now quantitative
at slope one by the separate five-bit bridge argument.

## Finite experiments and a failed ordering argument

For N=2^n let u_i be a norm of the matrix of binary word i,
with leading zeros included. Write v_i for a squared norm of
that matrix. Use indices modulo N and compare the sums

    C(t)=Σ_i u_i u_(i−t),         S_n(r)=Σ_k v_k C(rk),
    r=p q^(−1) mod N.

The [carry comparison](energy_carries.md) identifies the limiting
exponent via the exponential rate of S_n divided by
(Σ u_i)² Σ v_i. Equivalent norms give the same limiting
exponent. They can have different finite orderings.

With u the induced column 1-norm and v=u², at depth five
C(5)=7488<C(11)=7504 but v_5+v_(−5)=400>320=v_11+v_(−11).
Even an actual multiplier beats 1 at this depth.

| n | S_n(1) | S_n(17) |
|---|---:|---:|
| 5 | 73,996,032 | 73,997,312 |
| 6 | 1,911,582,720 | 1,874,346,736 |

Yet the strict exponent comparison for 17 follows from the
certificate above. This rules out a proof relying on dyadic
dominance at every finite level for this norm.

The [Python scan](check_minimizer.py) compares the ratio of
normalized sums at depths 16 and 12 for all 213 pairs. It
packs the coefficients into nonoverlapping integer digits for
exact cyclic correlation. Ranking is rational. The printed
values are −1/4 times the base-two logarithm of the ratio.
Here are the first four directions normalized to [1,2).

| Slope | Column norm | Entrywise absolute sum with squared Frobenius weight |
|---|---:|---:|
| 1 | 0.976101 | 0.974815 |
| 3/2 | 0.984044 | 0.983172 |
| 5/4 | 0.987103 | 0.986336 |
| 11/8 | 0.989049 | 0.988517 |

In the second model an [independent exhaustive scan](check_min_odd.cpp)
checks all odd multipliers modulo 2^n up to sign. At depth three
there is a tie. At every depth from 4 to 22 the best class is ±1
and the runner-up is ±(2^(n−1)−1), covering 2,097,148 sign classes
across these depths. The scan first computes additive cyclic
correlation. On each stratum k=±(N/m)5^j for dyadic 4≤m≤N,
multiplication by 5^t shifts j, so a second cyclic correlation
covers the unit group modulo sign. The two remaining indices
0,N/2 are fixed. Five verified prime moduli give a product
above 2^145, exceeding the bound 8N^6≤2^135 on each score.
Mixed-radix integer comparison recovers the ordering exactly.
Direct sums cross-check all multipliers through depth nine.
Finite rankings do not give a uniform exponential separation.

Call the unnormalized entrywise score T_n(r). A further obstacle
is that permutations preserving all low-bit congruences are too
general. At depth five swap 2 with 18 and 14 with 30, fixing the
other indices. This respects the entire low-bit tree and negation,
but raises Σ v_k C(π(k)) from 144,999,424 to 145,004,800.
It fixes 1, so it cannot be a nonidentity multiplication.

Put c(r)=max(v₂(r−1),v₂(r+1)). The extended scan verifies

    T_n(r) < (199/200)^(n−c(r)−1) T_n(1)   for 4≤n≤22, c(r)<n,
    T_n(1) > 630 T_(n−2)(1)                for 13≤n≤22,
    T_n(r) < 624 T_(n−2)(r)                for 13≤n≤22, c(r)<n−2.

The first check rounds its right side down after every ratio step.
For the latter checks the code multiplies mixed-radix digits with
an explicit overflow check. The last inequality fails at n=12,
r=3, where the numerator is 834434366978025856 and the denominator
is 1336338261002240. An eventual uniform two-step bound below
25.07² for every c(r)<n−2 would suffice for the conjecture.
No such bound is proved.

## An equivalent finite certificate

There exists an integer n≥k₀=2^30 such that

    2^23 T_n(r) < T_n(1)     for every odd r mod 2^n
                             with r not congruent to ±1 mod 2^k₀    (A)

**if and only if** the conjecture holds. The [uniform proof](reverse.md)
gives an explicit witness n=2^38. Direct enumeration at that
depth would be impractical.

Indeed let W_n(r)=max_t S_n(r,t) for the Frobenius model of
[the neighborhood proof](neighborhoods.md). Norm comparison and
the Fourier bound give

    W_n(r) ≤ 2 T_n(r),       T_n(r) ≤ 4 W_n(r),
    R^n/2 ≤ T_n(1) ≤ 2^22 R^n.

For the last line use submultiplicativity W_n(1)≥R^n and the
five-bit bridge bound on S_n(1,0). Thus (A) implies W_n(r)<R^n
on every tested residue, sufficient by repetition. The explicit
punctured unit neighborhoods handle every other unit except ±1.

Conversely if the conjecture holds, every unit outside those
neighborhoods and ±1 has exponent strictly above D₁ by rational
comparison and the irrational-unit theorem. The complement of
the two congruence classes is compact. At each point there is
a length j with W_j(r)<R^j, valid on its whole cylinder. Take
a finite subcover, and use a common multiple of these lengths.
Submultiplicativity gives a uniform factor below one at that
multiple. Repetition gives (A) by the same norm comparison.

This criterion also permits separate block lengths in different
residue classes. To see the explicit witness, apply the finite
bound at the end of [the proof](reverse.md). Off the excluded
classes, c<k₀, so T_n(r)≤4·640·(40/39)^k₀ 25.06^n. We have
(40/39)^16<2 and (2507/2506)^2048>2 by direct integer powers.
Since n/2048=2^27>k₀/16+36, this gives (A) using T_n(1)≥R^n/2.

## Reproduction

From this directory use Python 3.9 or later and a C++17 compiler
with signed 128-bit integers. OpenMP is optional.

```sh
g++ -std=c++17 -O3 -fopenmp check_minimizer.cpp -o /tmp/check_minimizer
OMP_NUM_THREADS=3 /tmp/check_minimizer
g++ -std=c++17 -O3 -fopenmp check_reverse.cpp -o /tmp/check_reverse
OMP_NUM_THREADS=3 /tmp/check_reverse
python3 check_minimizer.py
python3 check_bit_gram.py
python3 check_neighborhoods.py
g++ -std=c++17 -O3 check_min_odd.cpp -o /tmp/check_min_odd
/tmp/check_min_odd --extended
```

Omit `-fopenmp` for serial verification. Omitting `--extended`
stops the multiplier scan at depth 16. The cone, Gram and row
verifiers jointly support the infinite-depth neighborhood bounds.
The finite scans only test the proposed further inequalities.
