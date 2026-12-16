# Three separated windows and a finite list of possible limits

Let τ=(3500/141)/(1+10⁻⁸). Use the [endpoint notation](endpoint_limits.md)
at h=2. In particular R measures growth, with larger values
corresponding to smaller exponents. For odd 2-adic w write
r=1+2^c w. Fix an odd rational u=a/b in lowest terms, b>0.
Suppose **w differs from u** and put d=v₂(w−u).

**Theorem.** For c,d tending to infinity at arbitrary relative
speeds,

    limsup R(r) ≤ 4.839 · 18146.362^(1/6) < 24.8059 < τ.

There is no height condition. This covers d much smaller than c,
a case left open by the [two-step inequality](history.md). For
N=|a|+4b+1 and any positive multiple m of eight with m≤min(c,d),

    R(r)^(6m) ≤ 165 N² · 6.655⁶ · (4.839⁶ · 18146.362)^m.        (1)

For example each row suffices for R(r)<τ.

| Upper bound on N | Minimum of c and d |
|---:|---:|
| 6 | 5000 |
| 70 | 6200 |
| 1000 | 7504 |

The first row covers both punctured neighborhoods of ±1.
At w=u the third window disappears. The argument below
gives no estimate at exact equality.

## A sliding entropy inequality

Use q=2^m, v=v_m the squared Frobenius norm of the word product,
W=√v and C its cyclic autocorrelation. For n≥m set

    S_n = Σ_X v_n(X) C_n(rX),

summing over n-bit words, with arithmetic in the argument modulo
2^n. The [zero-target comparison](neighborhoods.md#two-submultiplicative-bounds)
gives S_n^(1/n)→R(r). Give X the probability law proportional to
these summands. Write [X]_j for its m bits starting at position
j, counted from the low end, and put

    h_j = H([X]_j | bits below j),
    L_j = log max_{e=0,1} C([rX]_j+e).

Use natural logarithms. Partition the n bits into m-bit pieces
at one offset, with shorter ends if needed. Submultiplicativity
bounds v_n by the product of piece weights. For C_n, expand the
pair of words with difference rX. At each piece the incoming
borrow is zero or one, so the sum of the products of local
weights with this incoming borrow is C([rX]_j+e). Starting at
the high end bound each such sum by its maximum, independently
of the lower choices. The two short pieces have bounded cost
at fixed m. Entropy is additive over pieces conditioned on all
lower bits. Apply the entropy identity for log S_n with the
**same law on X** at all m offsets and sum. Each full window
appears once. Thus

    m log S_n ≤ Σ_j (h_j + E log v([X]_j) + E L_j) + O_m(1).     (2)

Write w=u+2^d z. Here z is an odd unit. For j≥c+d let

    l=j−c−d,    A=[X]_l,    B=[X]_(j−c),    P=[X]_j.

These windows are disjoint. Conditional on all bits below l,
the three symbols have joint entropy at least h_l+h_(j−c)+h_j
after averaging. Indeed the chain rule in that order conditions
on at most the full past at each window. No independence is
assumed.

For any unit t the incoming shift for multiplication at bit k is

    D(t,k) = (t(X mod 2^k) − (tX mod 2^k)) / 2^k,

taking remainders in [0,2^k). The digit at k of tX, of width m,
is t[X]_k+D(t,k) modulo q. In particular D(z,l) is known under
the conditioning. Also bD(u,j−c) is an integer between
min(a,0)−b and max(a,0). Adding X, 2^c uX and 2^(c+d) zX costs
an incoming carry of 0, 1 or 2. Including the borrow from L_j
shows that exp(3L_j) is bounded by the sum of

    C(P+uB+zA+D(z,l)+i/b)³

over the N integers min(a,0)−b≤i≤max(a,0)+3b. The shift set
depends only on the conditioned past. Division by b is modulo q.

Put Q(t)=Σ_(A,B,P) v(A)v(B)v(P) C(P+uB+zA+t)³. Apply the
log-sum inequality to the conditional joint distribution with
the product of the three v weights times this sum of cubes.
It gives

    Σ_(k=l,j−c,j) (h_k + E log v([X]_k)) + 3 E L_j
        ≤ log (N max_t Q(t)).

Sum over c+d≤j≤n−m. Each entropy and log v term occurs three
times in the interior. For fixed c,d,m all boundary terms are
bounded independently of n. By (2), dividing by n and passing
to the limit gives R(r)^(3m)≤N max_t Q(t).

## Separating the two sixth moments

Let v̂ be the unnormalized Fourier transform on the group of
order q. The weights for P+uB+zA form a convolution with
transform v̂(ξ)v̂(uξ)v̂(zξ). Apply Cauchy–Schwarz to Q(t), use
Parseval on that convolution and then Hölder with three equal
exponents. Both u and z permute frequencies. This gives

    R(r)^(6m) ≤ N² (q⁻¹ Σ_t C(t)⁶) (Σ_ξ |v̂(ξ)|⁶).              (3)

The condition w≠u is essential to this argument. At equality
there is no third unit and hence no third permutation.

### Correlation check

The [integer verifier](check_sixth_c.py) proves, for 8 dividing m,

    (q⁻¹ Σ_t C(t)⁶)^(1/6) ≤ 6.655 · 4.839^m.

Complement the second word in a difference I−J=t. Complement
preserves W by swapping the two coordinates. The two new
words sum to t−1 modulo q. Start at s=0. For a target bit x
and two word bits i,j impose 2s'=s+x+1−i−j. Both carries are
in {0,1} and the final carry is free.

Use two Euclidean column norms with prescribed initial vectors.
As in the [ray construction](reverse.md#the-exact-recurrence),
the sums are separately even, convex and homogeneous of degree
one in each vector. The low bit acts first. Interpolate each
image of a radius-360 ray between its neighbors by determinants.
The two matrices M_x index a carry and an unordered pair of
rays. They sum the two allowed bit choices and round each
product of interpolation coefficients upwards to a multiple
of 10⁻⁹. Symmetry in the two linear words allows sorting the
rays. By convexity, products of the nonnegative matrices
applied to the terminal vector of ray norm products dominate
the exact sums.

For all 4,160 states a the verifier checks a positive integer h
against every block of eight target bits, using upward rounding
at every matrix application. With M_X the ordered product
(low bit on the left), the checked condition is

    (2⁻⁸ Σ_X (M_X h)_a⁶)^(1/6) < 4.839⁸ h_a.

For a fixed low block, take the sixth norm over all higher
blocks. Minkowski bounds each row by the same nonnegative
matrix applied to the vector of higher-block norms. Then take
the sixth norm over the low block and iterate. Thus a terminal
bound D h costs at most D · 4.839^m h after averaging.

Take D=max_a ‖p_i‖ ‖p_j‖/h_a over the rays in each state.
The Frobenius norm is bounded by the sum of the two basis
column norms. Let H be the sum of h at the four ordered
pairs of axis rays with initial carry zero. The checker tests
D H / 360² < 6.655 by squaring at every state. Minkowski
over the four starts gives the stated prefactor.

### Quadratic check

The [six-slot verifier](check_sixth_v.py) proves for m≥1

    Σ_ξ |v̂(ξ)|⁶ ≤ 165 · 18146.362^m.

Fourier orthogonality imposes equality of two three-word
sums and contributes q. Complementing the three words on
the right gives a sum of six words plus 3 congruent to zero.
Start at carry 3 and require 2s'=s+Σ_i x_i for the six low
bits. Carries stay in {1,…,5}. The transfer T sums the
pullbacks by the sixfold tensor products of the word matrices,
with factor 2 per step for q. It preserves positive semidefinite
order. With I the identity at each carry, the desired Fourier
sum is the trace at carry 3 of B_m=T^m I, since each v sums
over both initial basis columns.

For each slot encode the symmetric matrix entries 00, 01 and
11. The displayed V in the verifier applies A_xᵀ F A_x in these
coordinates. Slot permutation invariance leaves 28 sorted
indices per carry. The stencil groups the two possible bits by
their total and the child entries by their multiplicities.
Positivity is checked on the full 64 by 64 matrices reconstructed
from the sorted indices, using fraction-free positive pivots.

Scale B_64 so its largest absolute entry is S=2⁷⁰ and floor
entrywise to obtain F. At all five carries the checks are

    F ≻ 0,    18146.362 F ≻ T F,    5·18146⁵ F ≻ 2 S B_5.

Also 5 tr F[3] < 2·153 S. Iteration from width five now
gives a prefactor 153. Widths one through four are checked
directly with 165. The script compares all five starting
carries through width seven with direct cyclic convolutions.

## Consequence for arbitrarily late deviations

The only possible obstruction to a uniform bound below τ at
**all sufficiently large c** is now a finite list of fixed
multipliers. More precisely,

    limsup_(c→∞) sup_w R(1+2^c w) < τ

holds if and only if L(u)<τ for

    u ∈ {3,5,11,21,15,17,43,7,9,65,63}.

Here L is the [fixed-multiplier limit](shifted_cycles.md).
Necessity follows by keeping w fixed. For sufficiency, suppose
there is a sequence with c tending to infinity and rates at
least τ−o(1). Extract a 2-adically convergent subsequence of
the odd units w. An irrational limit is excluded by the
[collision theorem](collision.md). At a rational limit u, any
infinite subsequence with w≠u contradicts (1) by taking m to
infinity through multiples of eight. Hence w=u eventually on
the chosen subsequence. Sign is immaterial for L.

The [fine trace budget](fine_trace.md) actually gives Λ<24.81723
using the same .000051 error allowance. Outside the first
twelve the [twelfth comparison](twelfth_slope.md#uniform-upper-comparison)
gives R(u)≤15170/611. Therefore

    L(u)² ≤ Λ κ(u) ≤ Λ R(u) < 24.81723 · (15170/611) < τ².

The endpoints u=±1 have limit Λ. The eleven remaining absolute
odd parts are exactly the displayed list. This reduction alone
does not give a computable starting delay for the full family
or settle the comparisons at earlier delays.

## Reproduction

Use Python with assertions enabled and NumPy and SciPy for
the proposal step. Only integer calculations accept the
proposal. For the final reduction use the existing
[fine certificate](fine_trace.md#reproduction) as well.

```sh
OPENBLAS_NUM_THREADS=1 python3 -B check_sixth_c.py
python3 -B check_sixth_v.py
python3 -B check_three_windows.py
```

The [small examples and constants](check_three_windows.py)
check 239,232 carry cases, including negative rational centers
and unequal separations, and 1,170 shifted triple sums through
width four using integer-bracketed correlations. They verify
the three cutoffs and the two rational comparisons used in the
finite-list reduction.
