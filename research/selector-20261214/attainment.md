# The thirteenth value is attained

At h=2 on the real octave there **exists a thirteenth distinct
minimum**. It is attained by a nonempty finite set of rational
slopes. There is a uniform positive exponent gap from this
value to every larger exponent. This result does not identify
the full set of winners or give a numerical size for that gap.
The [height theorem](height_bound.md) gives an explicit finite
list containing all winners, a gap outside that list and a
width sufficient for a prescribed rate error.

The [comparison at 31](effective_delays.md) and the
[twelfth bound](twelfth_slope.md#uniform-upper-comparison)
give an enclosure for the corresponding maximal remaining
rate R₁₃, so the exponent is log₂(G/R₁₃).

    11493/463 < R(31) ≤ R₁₃ ≤ (15170/611) · 781249983/781250000.

In particular 85/64 is ruled out. A winner other than 31/16
must be in the unexcluded intermediate delays. Below we give
converging finite bounds for R₁₃ and a separate test of whether
31/16 wins uniquely.

## Compact set after excluding the earlier minima

Use odd 2-adic units r, with sign identified when passing
back to slopes. For a rational unit remove its sign and scale
by a power of two into the octave. The endpoints count as
one value. Use

    c(r) = max(v₂(r−1), v₂(r+1)),    v₂(0)=∞,
    E = {r : 14 ≤ c(r) < 230,000,000},
    U = E ∪ {31,−31}.

The finite upper cutoff makes E both open and closed in the
compact unit group. It omits the endpoints and all eleven
other [earlier centers](twelfth_slope.md). U is compact and omits the
same centers. Outside U and the first twelve, the [restricted octave
theorem](thirteenth_slope.md) and [effective delay bound](effective_delays.md)
give a uniform exponent gap above d(31/16), including
irrational real slopes.

The [unit concentration theorem](unit_pruning.md) makes R
upper semicontinuous on U. It therefore has a maximum R₁₃.
This maximum is at least R(31)>G/2, so the same theorem
excludes irrational 2-adic units from its maximizers.
All remaining units represent actual rational slopes, proving
attainment. The earlier strict gap below the twelfth rate
ensures the new exponent is distinct.

Each maximizing rational has a punctured neighborhood on which
the exponent exceeds the minimum on U by a fixed positive
amount. The maximizing set is compact, and these neighborhoods
with their centers restored cover it. Each contains just one
maximizer, hence there are only finitely many. Outside the
finite subcover the remaining compact set, if nonempty, has
strictly smaller maximum rate. Combining that gap with the
finitely many punctured jumps and the gap outside U proves the
uniform assertion on the full octave. It is unnecessary to
know in advance whether 31 is one of the maximizers.

## A two-bit inequality for rational rates

Write H_m(r)=max_t S_m(r,t) for the [unnormalized word sums](neighborhoods.md#two-submultiplicative-bounds).
For r=a/b in lowest terms with b positive, a and b odd, let
L=|a|+2b. For every m≥1,

    [121 H_m(r)/(36 L)]^(1/(m+2)) ≤ R(r) ≤ H_m(r)^(1/m).         (1)

The upper estimate follows from submultiplicativity. To see
the lower one, consider all four two-bit guard matrices A_g.
For a real row f and column z, flatten their outer product
in row-major order to w=(f₁z₁,f₁z₂,f₂z₁,f₂z₂). In the
sum of squares Σ_g |f A_g z|² subtract 4(w₁w₄−w₂w₃)=0.
The resulting symmetric coefficient matrix is

    H = [22  −4   2  10]
        [−4   6  −2   2]
        [ 2  −2   6  −4]
        [10   2  −4  22].

The leading principal minors of 3H−11I are 55,241,319,49.
Summing over rows of F and columns of P gives

    Σ_g ‖F A_g P‖_F² ≥ (11/3) ‖F‖_F² ‖P‖_F².

For a linear norm use the square root of this inequality
and the sum of the norms. Inserting independent guards
at one seam in two linear streams and one squared stream
therefore gains a factor at least (11/3)² when summed.
Iterate by adding data blocks at the high end.

Choose a maximizing target 0≤t<q=2^m. Take k independent
copies of the sum at t and join the data words with all
two-bit guards. On one data block write

    b(I−J−t)−aX = q s.

As the data vary, s lies in an interval of length strictly
less than L, since each digit word ranges from 0 to q−1.
For following guards U,V,B in {0,1,2,3}, record only

    h = s+b(U−V)−aB.

This integer has at most 4L possible values. Indeed adding
the guard term increases the span by at most 3L. At length
n=km+2(k−1) the scaled target modulo 2^n is

    bt Σ_(i=0…k−1) (4q)^i + q Σ_(i=0…k−2) (4q)^i h_i.

The last carry vanishes modulo 2^n. Division by b is allowed.
The data and guards can all be recovered from the long words.
Thus the sum for any one record is at most H_n(r). Comparing
the total with the product lower estimate gives

    (11/3)^(2(k−1)) H_m(r)^k ≤ (4L)^(k−1) H_n(r).

Take k-th roots and let k increase to prove (1). Only the
fixed value of L matters for convergence at a given rational.

## Finite approximation and the remaining comparison

For V=U or V=E take A_m(V)=max_(r∈V) H_m(r). This is a finite
calculation. Project the two residue classes ±1 modulo 2^14
to width m, removing the classes ±1 modulo 2^230000000 only
once m reaches that width. Include ±31 separately for U.
Then

    lim_m A_m(V)^(1/m) = max_(r∈V) R(r).

The lower inequality holds at every width. Along a subsequence
realizing the upper limit choose maximizing units converging
to r₀ in V. For each fixed j, eventually H_j agrees with
H_j(r₀). Split m into j-bit blocks and a bounded remainder.
The upper limit is at most H_j(r₀)^(1/j) for every j and
therefore at most R(r₀).

For U take the largest lower estimate in (1) over rational
units in U of height max(|a|,b)≤max(31,m). This converges
to R₁₃ because one actual maximizer is eventually always
included. Rational brackets on the two linear norms, even
at fixed relative precision, change a whole sum by only
a constant factor before taking roots. For example use
integer floors on the lower side and ceilings on the upper
side, since each norm is at least one. Enclose the positive
roots by rational bisection to error 1/m. This gives a
terminating approximation to any prescribed positive accuracy
for R₁₃, without an efficiency claim.

A strict upper estimate on E below a lower estimate for
R(31) would prove uniqueness of 31/16. If 31/16 is the
unique winner, compactness of E ensures this test eventually
succeeds. If a competitor beats 31/16, rational enumeration
and (1) will eventually exhibit one by comparison to the
upper estimate for R(31). Neither procedure decides an exact
tie by convergence alone.

## Finite checks

Run `python3 -B check_attainment.py`. The [checker](check_attainment.py)
reconstructs the four guard products and verifies the four
principal minors. It checks 8,388,608 translated joins at
k=2 with every three-bit target for four signed rational
examples. It tests 21 small shell projections, seven prefix
counts at the actual cutoffs and 642 width splits with
opposite integer rounding on the two sides.
