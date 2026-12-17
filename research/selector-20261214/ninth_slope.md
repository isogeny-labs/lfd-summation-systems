# The ninth distinct minimum at h=2

**Theorem.** For every real 1<a<2 outside
{3/2,5/4,11/8,21/16,15/8,17/16,43/32,7/4},

    d(a) > d(7/4) + log₂(5464000/5463997).

The first eight values on the closed octave are ordered by
the [eighth proof](eighth_slope.md), including the shared
minimum at 1 and 2. This computer-assisted comparison places
7/4 ninth. A smaller part of the proof already suffices for
all positive coprime odd pairs p,q with p+q<2048, including
every pair through 127, after normalization by powers of two.

## The smaller cap

The [eighth proof](eighth_slope.md) orders the first eight
and gives 1366/55 < R(7) < 2583/104. Take

    ρ = 496727/20000 = 24.83635,
    1366/55 − ρ = 3/220000,
    (1366/55)/ρ = 5464000/5463997.

Thus R(p/q)≤ρ gives the stated gap by R(p/q)=G 2^(−d(p/q)).
Here dyadic scaling gives d(7)=d(7/4).

Use the [partition modulo 2,048](eighth_slope.md#a-partition-at-the-new-threshold).
The 26 ordinary tests cover 790 residues including their
negatives. The nine delayed tests cover deviations in another
232 residues. The 35 integer upper bounds in the eighth proof
are at most 24.836334, attained at the ordinary test for
±47 modulo 128. This uses the actual bounds printed by the
tests. Their older cutoff 24.836538 is too high. The
[cap check](check_ninth_bounds.py) requires every named test
exactly once, rejecting any value above 24836350/10⁶.
The two previously unnamed lifts are identified by their
distinct table sizes 512·64³ and 1024·64³ respectively.

At a delayed center with zero deviation the odd ratio is
positive and equals the center. The only center outside the
first nine is 1/3. Its rate is below 149/6 by the
[finite row tests](eighth_slope.md#other-pairs-through-63).
These arguments cover every case except ±1 modulo 2,048.

## Why the finite result follows

If p/q≡±1 modulo 2,048 then 2,048 divides p−q or p+q.
For p+q<2,048 this forces p=q, hence p=q=1. The argument
first fails at the boundary. For example 1025/1023 is
congruent to −1, and after the sign change the deviation
from 1 is −2¹¹/1023. This example is outside the shortcut.

The [pair enumeration](check_ninth_states.py) clears the odd
denominator and checks exactly one matching signed residue
or delayed class for each of the 424,457 pairs. There are 328,150 ordinary cases, 96,297
finite deviations and 10 centers in this region. Among the
3,327 distinct normalized slopes through 127, there are 2,593
ordinary matches, 724 finite deviations and 10 exact centers.
For delays c=6 through 12 the counts are respectively
105, 212, 233, 113, 41, 17 and 3. Each delay is computed from
the exact numerator after cross multiplication.

## A uniform bound for arbitrary delays

Keep the [linked matrix construction](eighth_slope.md#a-matrix-comparison-for-every-finite-delay-at-1)
for r=±(1+2^c w), c≥11 finite and w odd. In the notation there,
let M be the rounded sum over the four branches including the
incoming weights. Let H be the positive definite parent matrix
and W its departing weight. For the new test set

    D = floor(W·496727·104/(20000·2583))
      = W − ceil(7W/922500).

The [verifier](check_linked_quadratic.cpp) in `--ninth` mode
changes only the right hand side of the integer comparison.
The sufficient condition is

    104 M ≺ 2583 D H ⪯ 104 ρ W H.

The second inequality follows by positivity of H, even if
the mixed entry is negative. All incoming weights and the
telescoping product are unchanged. The new numerator is at
most 516596080000000, and D≤W leaves the previous signed
64-bit entry bound and signed 128-bit product bound valid.
Neither the candidate iteration nor its stopping rule changes.

The [expanded test](check_quadratic_sample.cpp) uses the ceiling
formula independently of the floor in the verifier. It checks
the geometry and compares with the unfolded action in the
original coordinates on an eight-ray test table. All 10,616,832
comparisons agreed, including 53,755 positives and 10,563,077
failures. The same test in the original mode still gives
53,760 positives.

### Result

The full run reached the integer test after 72 coarse and
32 fine sweeps. It checked positive definiteness at all
343,277,568 stored entries and **all 1,373,110,272 comparisons
passed at 496727/20000**. This is an inequality of quadratic
forms for every third column. Only the first two columns
need interpolation. The sampled value 24.836168 was used
to stop the pilot and plays no role in the bound.

By the [linked induction](eighth_slope.md#a-quadratic-form-on-the-entire-third-slot)
the rate is at most ρ for every odd w and finite c≥11.
The prefactor in the induction can depend on c. Thus the
bound includes every remaining rational in the open octave
since exact ±1 cannot occur after removing powers of two.
For irrational a use d(a)=1 and G/2<24.8 as in the eighth
proof. Together these give G 2^(−d(a))≤ρ throughout the
required set and hence the strict gap.

## Reproduction and finite-depth examples

Use the same compiler and memory as in the eighth proof.
Run the large checks separately on a machine with limited memory.

```sh
g++ -std=c++17 -O3 -march=native -fopenmp check_adaptive.cpp -o /tmp/adaptive9
g++ -std=c++17 -O3 -march=native -fopenmp check_linked_quadratic.cpp -o /tmp/matrix9
g++ -std=c++17 -O3 -fopenmp check_quadratic_sample.cpp -o /tmp/sample9
python3 check_eighth_classes.py
python3 check_ninth_states.py
OMP_NUM_THREADS=2 python3 check_ninth_bounds.py /tmp/adaptive9
OMP_NUM_THREADS=1 /tmp/sample9
OMP_NUM_THREADS=1 /tmp/sample9 --ninth
OMP_NUM_THREADS=4 /tmp/matrix9 --ninth
```

For the 3,327 pairs compare normalized masses over four depth
steps by exact rational arithmetic. The cyclic autocorrelation
is even, so one may pair k with −k, retaining each fixed point
once. At depths 12 to 16 both the entry and column models put
7/4 ninth. They disagree on tenth place. The entry model puts
63/32 there and the column model puts 65/64 there. At depths
10 to 14 even ninth place is unstable. The entry model puts
7/4 thirteenth. These are examples of finite behavior only.

For tenth place, compare 63/32, 65/64, 9/8 and 85/64 by
rigorous rate enclosures. Neither finite model proves that
these candidates exhaust the possibilities. A global comparison
must also lower the ordinary and delayed caps, including the
test at ±47 modulo 128 and arbitrarily late deviations from ±1.
