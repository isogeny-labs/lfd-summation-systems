# All high accumulation rates at h=2

For odd rational units p,u, define

    L(p,u) = lim_(c→∞) R(p+2^c u),       α = 24.8059.

**Theorem.** These limits exist, are unchanged by either
sign, and satisfy

    L(p,u) ≤ √(κ(p) κ(u)),       L(p,−p) = κ(p).

For every T>α, all units with R≥T are contained in a
finite set together with finitely many sequences of the
displayed form. A sequence of **distinct** units whose
rates tend to a value above α has a subsequence in one
fixed family, with c tending to infinity. In particular
every such limit is an L(p,u). Conversely each L(p,u)
is approached along distinct units. Rates along a family
need not be distinct. No eventual sign of convergence is
assumed.

At the thresholds needed for the [sixteenth comparison](sixteenth_slope.md)
the following bounds hold for **both** primitive heights,
by the [Gram height theorem](gram_heights.md).

| Lower bound on L(p,u) | Lower bound on each κ | Both heights below |
|---:|---:|---:|
| 24.8166 | 24.812 | 2^14099 |
| 24.8175 | 24.8138 | 2^10883 |

Indeed κ≤24.8212 everywhere by [the first fifteen twists](sixteenth_attainment.md#bounding-the-gram-rates-by-the-unknown-supremum),
the [full-octave bound](fourteenth_slope.md) and κ≤R.
Divide the square of the first column by 24.8212.

## A finite comparison with a common denominator

Write p=A/D and u=B/D with D positive and A,B,D odd.
Neither A nor B need be invertible modulo D. For m≥1
write q=2^m and use [the word notation](endpoint_limits.md).
Set

    P_m(y,x) = v_m(x) C_m(px+uy),       ρ_m = spectral radius of P_m.

Let e be the bit length of D, a=5e+8, and choose the least g with
G=2^g≥max(64, 4(|A|+|B|+D)·2^a). Then

    (ρ_m / 56⁴)^(1/(m+g)) ≤ L(p,u) ≤ (2ρ_m)^(1/m).              (1)

The logarithmic width g can be used even for large odd
denominators. The factor 56 is deliberately conservative.

### Cycles and an upper estimate

Allow independent additive shifts inside C_m and write Z_m(k)
for the largest trace of a product of k shifted matrices.
The [zero-shift proof](shifted_cycles.md#the-zero-shift-controls-all-cycles)
works verbatim with px+uy. Indeed replacing v by its
two translated column weights contributes only constant
shifts to the edges. Fourier expansion of the column weights
and correlations still gives nonnegative coefficients.

Thus tr(P_m^k)≤Z_m(k)≤2^k tr(P_m^k). Splitting off low
words gives Z_(m+n)(k)≤Z_m(k) Z_n(k), since the high
arguments have the same coefficients with new fixed shifts.
As in the [width and order argument](shifted_cycles.md#splitting-the-width-and-the-order),
the k-th root limit D_m exists by comparison to maximum
row sums. At fixed m each column of a product is within
max C_m/min C_m across its rows. Hence

    ρ_m ≤ D_m ≤ 2ρ_m,       D_(m+n) ≤ D_m D_n.

It follows that ρ_m^(1/m) converges to inf D_m^(1/m).
Complementing alternate words on even cycles changes the
relative sign up to shifts. Simultaneous negation uses
evenness of C_m. Conjugation by diag(W_m) gives a cross
Gram of translates at px and −uy, so ρ_m is at most
√(‖K_m^p‖₂ ‖K_m^u‖₂). At u=−p this is the Gram matrix
itself.

For R(p+q u), split a word into m-bit rows. The scaled
target at row start is By+τ, where y is the previous word
and y=τ=0 initially. The row equation is

    A x + B y + τ − D(I−J) = q s.

The next target is Bx+s. The interval |τ|≤J=|A|+|B|+D
is invariant. Allow any incoming shift τ/D independently
at each row. Splitting the norms and summing row products
gives R(p+q u)^m≤(2J+1)D_m by the same row-sum comparison.
Here the zero-target sum has rate R by [Fourier positivity](unit_pruning.md).
The fixed factor disappears in the width limit.

### Four choices for a prescribed residue

For a desired residue modulo D, take its representative
in [0,D) in the low e bits. Follow it by e bits encoding
either 0 or D, then t=2e+8 zeros, then another independent
e bits encoding 0 or D. Pad with zeros to g bits. These
four choices all have the desired residue and value below
2^a. For every unit real row f and column z one choice
satisfies |f A_guard z|≥1/28.

To prove this, put P=A₀^e, M equal to the e-bit word
matrix for D, ψ=(−1,3), v=(0,1)ᵀ and b=(3,1)ᵀ.
The two columns Pv,Mv are independent, as are the two
rows ψP,ψM. Indeed the low digit of D sends v,b to
(1,1)ᵀ,(−5,1)ᵀ respectively. All later digits preserve
odd coordinates and primitivity since the determinants
have absolute value two. Neither digit decreases the
sup norm. Thus Mv is not vertical and Mb cannot be
proportional to b. Also ψP=(−2)^e ψ and Pv=(−2)^e v.

Both nonzero integer determinants therefore have magnitude
at least 2^e. The two-row matrix has Frobenius norm at
most √40·2^e and the two-column matrix at most 2·2^e,
using the digit norm bound ‖A_word‖_F≤√2·2^e.
For unit directions at the inner boundaries choose
R,S in {P,M} with |ψRz|≥1/9 and |fSv|≥1/3 by the
smallest singular value bound and a largest component.
Using 3A₀^t=(−2)^t vψ+b(1,0) gives

    3 |f S A₀^t R z| ≥ 2^t/27 − √40·2^(2e) > 3.

The fixed low residue and high padding cost at most √2
each by the least singular value bound. This proves the
claim, with room to spare.

### Joining words

Take k edges of P_m starting at x₀=0. On each edge

    A x_i + B x_(i−1) − D(I_i−J_i) = q s_i,       |s_i|≤J.

Insert g-bit guards X_i,U_i,V_i between rows in the
three streams, with X₀=0. For i<k require

    s_i + A X_i + B X_(i−1) − D(U_i−V_i) = 0.                  (2)

Just choose X_i≡−x_i/q modulo D. Multiplication of (2)
by q and the data equation show that the required guard
difference is integral. Its magnitude is at most G/2
by the bound on X_i and the choice of G. The prescribed
residue construction allows a good join in the x stream.
For U_i,V_i use the [eight adjacent choices](endpoint_limits.md#three-facts-about-the-two-digit-matrices):
an aligned interval of eight fits in the allowed range
for V_i. At most two choices fail there, and at most
four in the translated interval for U_i. Use the largest
column and row of the adjacent products as in that proof.
The total loss across a seam is at most 56⁴.

With multiplier p+qG u, the scaled target at the start of
row i is B(x_(i−1)+q X_(i−1)). The data pass it to
B X_(i−1)+s_i+BG x_i. The guard equation passes this to
B(x_i+q X_i). The last row needs no guard. Original data
are read back at fixed positions, so choosing guards
deterministically gives an injection. Letting k grow at
fixed m yields R(p+qG u)^(m+g)≥ρ_m/56⁴. Together with
the upper estimate this proves convergence to the stated
width limit and identifies the two Gram comparisons.

For the lower inequality in (1) join n independent copies
of these k-edge paths **across** corresponding rows. The
new width is N=n(m+g)−g. At each seam use (2) for all
i=1,…,k, now with i indexing rows and the seam between
data columns. The term B X_(i−1) is exactly the previous
row's guard contribution. Each next column starts with
zero carry. Process columns from low to high, using the
accumulated products in each row to choose good joins.
All initial words are zero. The injection and k-th roots
give ρ_N≥ρ_m^n / 56^(4(n−1)). Taking N-th roots and
letting n grow proves (1).

## Why no other families are needed

Fix a reduced odd rational center p=A/D. Take any T>α
and r=p+2^c w with w an odd unit. Repeat the
[effective lattice argument](sixteenth_attainment.md#multipliers-that-vary-with-the-delay).
Here are the changes needed for a denominator. At position
j the incoming offset from pX is t_j/D where

    t_j = [A(X mod 2^j) − D(pX mod 2^j)] / 2^j
           lies in [min(A,0)−D, max(A,0)].

Thus in the first three-window estimate at most
N₁=|A|+3D+1 shifts suffice, including the addition carry
and the borrow. Multiplication by p still permutes the
frequencies. Put H=165·6.655⁶ and choose a multiple M of
eight with (T/α)^(6M)>34 H N₁². At any separated width
m in [M,c] divisible by eight the estimate gives R(r)<T.
If no such width is separated, the consecutive short
vectors give an odd rational u=a/b with height below
2^M/32 agreeing with w through m=8 floor(c/8) bits.

If w differs from u, write w=u+2^d z with d≥m. In the
second three-window estimate, besides the shift determined
by the conditioned prefix, the numerator of the shift
over Db is

    b t_j + D s_(j−c) + Db h,     h∈{0,1,2,3},

where s is the same offset rule for a/b. This gives at
most N₂=b|A|+D|a|+5Db+1 choices. Thus R(r)<T whenever
(T/α)^(6m)>H N₂². The right side is uniformly bounded
for this finite list of u. For sufficiently large c
only exact w=u remain.

The superlevel set R≥T is compact and consists of rational
units by [unit concentration](unit_pruning.md). Each point
has an open ball on which the preceding argument leaves
only the center and finitely many families. A finite
subcover proves the assertion. For a sequence with rate
limit above α use a threshold strictly between α and that
limit. Irrational real slopes have smaller rate and
normalizing signed rational units identifies at most two
units per slope.

## Consequences for deciding the next rank

The supremum of rates along distinct units in the limit,
whenever above α, is governed by sup κ. Indeed every
such limit is bounded by sup κ, and each κ(p) is itself
a limit along p(1−2^c). For any threshold T>α the
[height bound](gram_heights.md) makes the search for
κ≥T finite.

For example if every rational odd unit of height below 2^8035
has κ<24.8166 then no sequence of distinct units has
limiting rate ≥24.8166. Consequently there are only
finitely many units with R≥24.8166. This is a sufficient
test, still unevaluated. A large κ by itself would not
prove nonattainment. It would supply a specific competing
sequence whose limit must be compared with individual
rates.

### A necessary condition for failure at rank 17

Let E be the finite nonempty set of sixteenth-place slopes.
Write B′ for the supremum of rates after excluding the
first sixteen values. By [the two strict comparisons](sixteenth_slope.md),
B′≥R(255)>24.8175 since 257 beats 255. Every rational unit
p has κ(p)≤B′ by taking the limit along p(1−2^c), which
eventually avoids the finite exclusions.

Suppose the seventeenth value is absent, has infinitely
many winners, or has no uniform positive gap to larger
exponents. In each case there are distinct remaining
slopes with rates tending to B′. Hence B′=L(p,u) for
some p,u. The Gram inequality forces κ(p)=κ(u)=B′.
Both coefficients must represent excluded slopes because
[κ(p)<R(p)](shifted_cycles.md#strict-comparison-with-the-multiplier-itself)
for every rational odd unit. None of the first fifteen
can do this by the bound 24.81726, and neither can 257
by the [sharper twist tests](sixteenth_attainment.md#sharper-bounds-away-from-the-endpoints).

Thus failure requires a sixteenth-place winner other than
257/256 of height below 2^7395, and both coefficients of
any limiting family at B′ must be such winners. In particular
if 257/256 wins uniquely then the seventeenth minimum exists,
has finitely many winners and a positive gap. This implication
does not assume that 255/128 is next.

### The corresponding condition at rank 18

Assume that the seventeenth minimum exists and also has
finitely many winners. Let B″ be the supremum after removing
the first seventeen distinct values. At least one of the
three distinct rates at 257,255,127 survives. Hence
B″≥R(127)>1762/71 by the [endpoint comparison](endpoint208.md).
The same argument gives κ(p)≤B″ for every rational unit.

Absence of rank 18, infinitely many winners or lack of a
positive gap would again give B″=L(p,u)=κ(p)=κ(u).
The first fifteen and 255 and 257 are now all excluded as
coefficients. At the endpoints use κ(1)<24.816876, and
elsewhere on that list use κ<24.8104. Strict κ<R forces
both coefficients to be other winners at ranks 16 or 17.
The height of each would be below 2^7803.

The refined height cutoffs in these two conditions follow
from the [same lattice proof](gram_heights.md) before
rounding its prefactor to 2²⁰. With H=165·6.655⁶ the
[integer check](check_endpoint208.py) gives

    (T/24.8059)^(12M) > 27·192·H²

for (T,M)=(24.8175,7400) and (1762/71,7808).
Use height below 2^(M−5) in each case.

In particular **if 257/256 and 255/128 are the only winners
at ranks 16 and 17, rank 18 exists with finite multiplicity
and a positive gap**. This leaves open the hypothesis and
whether 127/64 would be the eighteenth minimizer.

## Checks

Run `python3 -B check_accumulation.py` for the
[integer examples and rational constants](check_accumulation.py).
The script checks the lattice counts and energies on
small grids, 20,000 instances of the two-window identity,
the determinants at every odd denominator through 2047,
65,536 four-choice guard comparisons and 3,600 exact
target-zero row joins including unequal denominators. The examples test the identities.
The estimates for arbitrary widths use the proofs above.
