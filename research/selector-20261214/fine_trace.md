# Two endpoint sequences from delay 9500

Write η=24.81725 and τ=(3500/141)/(1+10⁻⁸). The refined
[third trace test](third_trace.md) proves

    Λ ≤ t₃^(1/3) < η,      R(1±2^c) < τ   for every c≥9500.

The proof keeps the third trace order. It tests a component of the
error against every actual local state, uses a polygon norm to
reduce the cost of the ends, and compares adjacent correlations
to bound the carry cost. The [finite agreement bounds](agreement.md)
also apply this test to multipliers of unrestricted height.

## Reproduction

Use the [same dependencies and conventions](third_trace.md#reproduce-the-certificate)
as for the original certificate. Run both verifiers on the **same**
45,064,200-byte file. No precomputed binary file is required.

```sh
OPENBLAS_NUM_THREADS=1 python3 -B fit_third_trace.py /tmp/fine.bin --fine
g++ -std=c++17 -O3 -march=native -fopenmp -DFINE_TRACE check_third_trace.cpp -lgmpxx -lgmp -o /tmp/fine
OMP_NUM_THREADS=4 /tmp/fine /tmp/fine.bin
python3 -B check_trace_frame.py /tmp/fine.bin
python3 -B check_fine_constants.py
python3 -B check_agreement.py
```

The [C++ verifier](check_third_trace.cpp) now uses 128 rays,
24768 local states, l=3.104076257572220 and α=1.016505976.
The spacing of the mesh and all signed arrays are supplied by the
[search](fit_third_trace.py). The rank is still 32. The old mode,
selected by omitting both fine options, remains available.

## A sharper bound for the residual

Use the notation of the [integer budget](third_trace.md#integer-error-budget).
The same checks give the lower bound .482 and upper bound 1.518
on the normalized parent. The rounded residual E first passes the
coarse Frobenius bound .000300. Flatten its first mode of dimension
384 and compute the 384 by 384 Gram matrix of the rows.

For each row of Z, truncate its entries toward zero to multiples
of 2⁻¹⁴, obtaining z. Contract the Gram matrix on both sides with
z ⊗ I₃, leaving a 3 by 3 matrix. Its absolute row sums are checked
at most .000048². This bounds the operator norm of the flattened
tensor after the first basis contraction by .000048. The coarser
check bounds the cost of restoring the actual row by
.000300·12/2¹⁴ since √128<12. The remaining two basis rows cost
at most ρ², with ρ=1.00001. Each unit quadratic test column in the
changed coordinates acts by the vector (x²,24xy/17,y²), of length
at most one. Thus the estimate holds for all triples of columns,
as needed for the positive substitution argument.

Each partial Gram entry has magnitude at most (.000300 S)² by
Cauchy–Schwarz. With S=2^51 the budget
3·128²·2²⁸·(.000300 S)² fits in signed 128 bits, including all
three absolute row terms. Each truncated component in integer
units is at most 2¹⁴ by the bound on ρ. The remaining rounding
terms are unchanged except for α. The [fraction checker](check_fine_constants.py)
adds them with the original ρ³ allowance and obtains

    residual < .000051,
    (l²·5.123105626/2)³ (α + .000051/.482) < η³.

This proves the rate comparison for the ordinary trace by
iteration exactly as before.

## A polygon for the linear slots

For finite estimates use different weights. Let h_i be the
verified gauge, p_i the integer mesh ray and g_i=min(h_i,h_(−i))
with indices modulo 128. Set X_i=p_i/(360g_i) for 0≤i<128 and
X_(i+128)=−X_i. Let b be the norm with these vertices in cyclic
order. The [frame checker](check_trace_frame.py) verifies all
supporting half-planes, adjacency and symmetry under coordinate
swap. With e_i=X_(i+1)−X_i, write

    W(A) = ½ Σ_(0≤i<128) b(A e_i),     V(A) = ‖J⁻¹ A J‖_F²,

where J is the change of variables from the third trace proof.
Both weights are invariant under complement, since conjugating
by the swap permutes the edges up to sign and acts in the J basis
by diag(1,−1). Also W dominates the induced b-operator norm.
Indeed each X_i is a signed half-sum of the e_j by telescoping
the two arcs to its antipode. Thus W(AB)≤‖A‖_b W(B)≤W(A)W(B).
V is submultiplicative as well.

At width c put C(t)=Σ_i W(A_i) W(A_(i+t)) cyclically, v(i)=V(A_i)
and K(y,x)=√v(y) C(x−y) √v(x). Here A_i denotes a whole word.
Then K is a Gram matrix. We claim

    ‖K‖₂³ ≤ tr(K³) < 275 η^(3c).                                 (1)

In the trace expand each W as the edge sum and each V using the
two columns of J with terminal quadratic Q=J^(−T)J⁻¹. Complement
the second linear word as before. At a terminal ray p_i/360,
b(p_i/360)=g_i≤h_i. Thus in the gauge the initial bound needed
for iteration is the reciprocal of .482·.97³, using f>.97.

For the initial evaluations expand each e_i in enclosing vertices
X_j by determinants. Convert to rays p_j/360 and restore the gauge
by multiplying each vertex coefficient by h_j/g_j. Sum over the
half-perimeter with factor ½, rounding the resulting weights ω_j
up to multiples of 10⁻⁸. The rounding increases an upper bound
since H is positive at each starting triple. With F from the
parent test, the one-edge starting vector is

    [Σ_(i,j) ω_i ω_j F_(s=0,i,j)] ⊗ (356,312,356)/289.

The second factor evaluates a quadratic on both columns of J,
including twice the off-diagonal of JJᵀ. The checker contracts
three copies into the cyclic minimum of G. Dividing by the
terminal lower bound gives less than 275. This proves (1).

## An adjacent-correlation bound

For c≥6 and all t, the frame checker proves

    C(t) ≤ 1.21 C(t+1).                                          (2)

Evenness gives the same comparison in the opposite direction.
Here are details reducing every width to the finite checks.

For a row z the dual norm b*(z)=max_i |z X_i| equals
½ Σ_(i<128) |z e_i|. Indeed the total variation of the linear
functional on the boundary is four times its maximum, half
of it on either half-perimeter. The same identity on the polar
polygon writes b as a positive sum of absolute linear functionals.
Consequently W(A) is a positive sum of terms b*(z A) over fixed
rows z with coefficients independent of A.

Split the first word into aligned blocks of 64. For offset d=t
modulo 64 the second word uses two consecutive high prefixes.
The second prefix matrix is the first times

    L(a) = [[a,1],[−1,0]],     a=−2(t'+2)/(3t'),  t'=(−2)^j

for j trailing ones, by the [neighbor identity](endpoint_limits.md#three-facts-about-the-two-digit-matrices).
Thus a is −2, 0, −1 or in [−.75,−.5]. At cyclic wrap conjugate
by the swap instead. The swap on the left disappears by invariance
of the output norm b, leaving just a swap as the right link.
This holds also for an empty high prefix.

It therefore suffices, for arbitrary real rows z,w and each
possible link L, to check

    Σ_(i=0…63) b*(z A_i) U_(i+d) ≤ 1.21 Σ_(i=0…63) b*(z A_i) U_(i+d+1),

where A_i now has six bits, U_j=b*(w A_j) for j<64 and
U_j=b*(w L A_(j−64)) otherwise. This uses the same second
high row on both sides of the boundary. Independent rows for
the two prefixes would lose that constraint.

By homogeneity and evenness, cover each row direction by 40
sectors of a half-square. For each sector and low word take
upper bounds on b* at the two ends and the link endpoints,
using strict integer upper bounds in units of 10⁻⁶ with the row multiplied
by four. Convexity gives an upper bound by interpolation. For
the lower bound choose one signed supporting vertex for all
corners of that sector, word and link interval. Round its
evaluations down, or use zero throughout if any is negative.
The interpolant remains a lower bound by linearity. Interpolate
the two rows and the link parameter independently. Products
of the nonnegative bounds use disjoint parameters, so the
corner inequalities suffice. All 2,457,600 comparisons passed.

## From the trace to a single delay

Put q=2^c and P(y,x)=v(x) C(x−y). This is similar to K. For
either sign σ, split the zero-target sum for 1+σq into k rows.
Given previous word x and carry s, let the next word be y and
the exit carry t. The row condition is

    qt = σx + s + y − I + J',      x=s=0 initially,

where I,J' are the linear word indices. The carry stays in
{−1,0,1} for σ=−1 and {0,1,2} for σ=1. After splitting weights
the transfer sums W(I)W(J')v(y) over this condition. Summing
over exit carries leaves v(y) C(y+σx+s).

For any nonnegative vector f invariant under x↦q−1−x, Pf has
the same symmetry. Its adjacent ratios are at most 1.21 when
nonzero by (2). Starting with the ones vector, induction gives
the k-row sum from state (x,s) at most

    1.21^(k−1) (P^k 1)(−σx−s),     k≥1.

Indeed in the continuation replace the argument −σy−t by y.
For the negative sign the difference is at most one. For the
positive sign use complement symmetry to replace −y−t by y+t−1.
The last step uses no ratio.

The original word weights are dominated by constant multiples
of the new ones by equivalence of norms. The [zero-target
bound](neighborhoods.md#two-submultiplicative-bounds) loses at
most two before taking roots. For fixed c, take k-th roots
and let k increase. Applying (1) gives

    R(1±2^c)^c ≤ 1.21 ‖K‖₂ < 7.88 η^c.

Since log(τ/η)>.00021937 and log(7.88)<2.065, c≥9500
suffices. For numerical log comparisons the fraction checker
uses a positive atanh series with a geometric remainder.
