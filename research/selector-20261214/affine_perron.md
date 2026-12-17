# Uniform bounds from affine permutations

Use the [word weights and correlations](endpoint_limits.md).
Write q=2^m, P_m(y,x)=v_m(x) C_m(x−y), and ρ_m=‖K_m‖₂.
The positive matrix P_m is diagonally similar to K_m and
has Perron root ρ_m. Let G_m be its positive right Perron
vector, normalized to have sum one.

**Finite result.** For each 2≤m≤9, every y, odd u and shift
θ modulo q,

    Σ_x P_m(y,x) G_m(ux+θ) ≤ ρ_m G_m(y).                         (1)

Equality holds precisely for the identity and the complement
x↦−x−1. Already at m=3 this fails if arbitrary permutations
preserving all binary residue partitions are allowed.

**Uniform reduction.** Below we define finite positive numbers
a_m,b_m and prove

    Λ ≤ limsup_{c→∞} sup_{w odd} R(1+2^c w)
      ≤ A = inf_m a_m^(1/m) = lim_m b_m^(1/m),
    ρ_m ≤ b_m ≤ a_m ≤ √6 b_m.

Here w can vary with c, even over all odd 2-adic units.
In particular, if (1) holds for unbounded widths, all the
limiting quantities above equal Λ. More generally it would
suffice to allow factors exp(o(m)) on the right of (1)
along a subsequence. The finite checks do not prove either
hypothesis.

## Two positive operators

On nonnegative functions F modulo q define

    (B_m F)(y) = max_{u,θ} Σ_x v_m(x) C_m(x−y) F(ux+θ),
    (A_m F)(y) = max_{e=−1,0,1} (B_m F)(y−e).

Always take u odd. Let b_m and a_m be their respective
positive eigenvalues. In fact the maps are continuous,
order preserving and positively homogeneous. Each takes
the probability simplex to strictly positive vectors, so
normalizing the output to have sum one gives a fixed point
by Brouwer. A strictly positive test vector with image at
most λ times itself bounds the eigenvalue above by λ.
Scale the test vector to dominate a positive eigenvector
with equality at one coordinate, and compare at that
coordinate. Reversing the comparison gives the lower test
and also uniqueness of the eigenvalue.

The identity substitution gives ρ_m≤b_m. Maximizing over
e gives b_m≤a_m. The [neighbor estimate](endpoint_limits.md#three-facts-about-the-two-digit-matrices)
gives C_m(t±1)≤√6 C_m(t) by shifting one factor, so
A_m F≤√6 B_m F. This proves the last comparison. Whenever
(1) holds, B_m G_m=ρ_m G_m and b_m=ρ_m.

## Joining widths without a loss

For all m,n≥1,

    a_(m+n) ≤ a_m a_n.                                            (2)

Take positive eigenvectors F_m,F_n of A_m,A_n and test
the product F_m(y)F_n(Y) at y+qY, low digits first. Fix
an affine substitution and e at this full width. Split
all words and bound each norm by the product of the two
shorter norms. For fixed low digits x,i,j in the correlation
sum the incoming offset at the high edge is

    e' = (x−y+e−i+j)/q.

This is an integer and its numerator has absolute value
at most 2q−1. Thus e' is in {−1,0,1}. The low affine
argument is ux+θ modulo q. Its high part at x+qX is

    uX + floor((ux+θ)/q)    modulo 2^n.

The high shift may depend on the low data. For each fixed
choice the high sum is at most a_n F_n(Y), since its
correlation is C_n(X−Y+e'). Summing low data yields at
most a_m F_m(y) times this bound. The upper test proves (2).

For the actual rate put m=c and use the [register](endpoint_rows.md#a-sufficient-test-uniform-in-the-odd-multiplier)
with one word t of length c. Weight it by F_c(−t−1).
The incoming small carry s lies in {0,1,2}, and the new
word is z+w x modulo q. At y=−t−1 choose e=s−1, u=−w
and θ=−z−1. The correlation argument becomes x+t+s and
the new weight is F_c(−z−wx−1). Thus the entire weighted
block is at most a_c times the old weight. Iteration and
taking roots give

    R(1+2^c w)^c ≤ a_c.

The fixed initial and final weights do not affect the rate.
Subadditivity of log a_m now proves the uniform upper bound
and the formula for A. The lower bound follows by taking w=1
in the [common limit theorem](endpoint_limits.md).
Since ρ_m^(1/m) tends to Λ, a subsequence of upper tests
B_m G_m ≤ exp(o(m)) ρ_m G_m would imply A≤Λ as claimed.

## A fixed multiplier suffices for the worst auxiliary limit

One can keep u fixed and maximize only over e and θ in A_m.
Write a_m(u) for this eigenvalue. The same proof gives (2)
with the same u at all three widths. Put

    D_m = max_{u odd mod 2^m} a_m(u).

For each w, use u=−w. Then

    sup_{w odd} R(1+2^c w)^c ≤ D_c ≤ a_c,
    lim_m D_m^(1/m) = max_{u odd 2-adic} inf_m a_m(u)^(1/m).

Indeed D_m is submultiplicative. Take maximizing residues
along a subsequence of widths tending to infinity which
stabilizes at every fixed binary precision, by diagonal
extraction. Let u be their limit. For each fixed d, split
these widths into blocks of d and one remainder of size
less than d. Eventually every full block has bound a_d(u)
and the remainder is bounded independently of the width.
Taking roots gives lim D_m^(1/m)≤a_d(u)^(1/d) for every d.
The converse is immediate. This maximizer concerns the
auxiliary bounds. It need not be rational or maximize the
actual rates.

For instance take λ=3500/141. To prove a uniform strict
asymptotic upper bound it suffices to find **for each** odd
2-adic u **some** d with a_d(u)<λ^d. Widths need not agree.
Each strict test covers an entire residue class. Equivalently,
if this strategy fails there is a single compatible sequence
of residues with a_d(u)≥λ^d at every d. This condition
concerns the test and would not refute a bound on R.

A finite covering gives a cutoff directly. Let d₀ be its
largest width, η the largest d-th root of the certified
upper bounds in the covering, and M=max(1,D_j/η^j for
1≤j<d₀). For each u repeat its chosen width and bound
the remainder by D_j. This gives R(1+2^c w)^c≤M η^c
uniformly, so any c with (λ/η)^c>M suffices.

The [second moment comparison](collision.md) now proves
the strict test at some width for every irrational 2-adic
u. The unresolved case is rational u, including ±1.

## Certifying an unrounded Perron vector

Run `python3 -B check_affine_perron.py`. The [checker](check_affine_perron.py)
uses the same integer [brackets](check_row_products.py) for
the two W factors in C_m as the row tests. Write P,Q for
the lower and upper integer matrices, so

    P ≤ 10¹² P_m ≤ Q.

Take F=Q⁴ 1, L=PF and U=QF. In each tested case

    κ = max_y (U_y/F_y) / min_y (L_y/F_y) < 1.000001,
    2 min_t C_m(t) > max_t C_m(t).

To bound the spread M of G_m/F, rescale G_m so its minimum
ratio to F is one. The normalized rows

    p_y(x)=P_m(y,x) F(x) / (P_m F)(y)

all dominate half the same probability vector proportional
to v_m(x) F(x). If the average of G_m/F under that common
probability is r, its averages under the rows lie between
(r+1)/2 and (r+M)/2. Apply the eigenvector equation at the
largest and smallest ratios. Since r≥1 this gives

    M ≤ κ (r+M)/(r+1) ≤ κ (1+M)/2,
    M ≤ κ/(2−κ) < 1.000003.

For all substitutions π except the identity and complement,
the checker proves

    2000 Σ_x Q(y,x) F(πx) ≤ 1999 L_y.                            (3)

Since 1999 M<2000 this proves strict inequality in (1).
Complementing both arguments preserves P_m, so G_m is
complement symmetric by uniqueness. This proves both
equalities. The same spread bound and direct checks of F
give G_m(y) < (21/20) G_m(y−1) cyclically, and the reverse
by complementing. Thus a_m≤(21/20)ρ_m at these widths.
Even the lower bound on ρ_m exceeds (3500/141)^m here.

### Integer comparisons

For each row put H=max F and round up

    p(x)=ceil(2²⁴ Q(y,x) H/L_y),    g(z)=ceil(2²¹ F(z)/H).

Multiply the arrays with p(x) at index −ux and g(z) at
index z as integers in base 2⁴⁸. Fold the high half into
the low half to obtain all cyclic coefficients
Σ_x p(x)g(ux+θ). Each is bounded by max(g) Σ p < 2⁴⁷,
checked before multiplying. Thus neither step carries
between digits. Subtract the coefficients from a repeated
digit 2⁴⁷+floor(1999·2⁴⁵/2000). There is no borrow, and
a retained high bit in each digit proves (3). Exclude
the identity digit before subtraction. Complementing the
output replaces u by −u, and complementing x and y together
reflects the rows. These two symmetries reduce the checks
to u<q/2 and y<q/2, with all shifts. The complement exception
is the reflection of the identity exception.

The checks cover 76,693,800 nontrivial rows including the
reflections. Through width six each is also tested by direct
summation. Larger widths include direct spot checks.

### Why the affine restriction matters

At width three, interchange 2 and 6 and fix every other
index. This preserves congruence at every binary precision.
At y=2 the increase over the identity is

    18 (C_3(0)−C_3(4)) (G_3(6)−G_3(2)) > 0.

Indeed both v weights are 18 and the checker verifies both
strict differences using the same brackets and spread bound.
Thus the larger permutation class fails even though (1)
holds at this width.
