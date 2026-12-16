# Weighted tests for the remaining rational limits

Use the [row notation](endpoint_limits.md) with q=2^m. Choose
any real k≥1, put p=1+1/k, and choose 0<η≤1. Let N_m(x)
count changes between adjacent bits in the m-bit word x,
including leading zeros. Write h_m(x)=η^N_m(x). Define

    S_m(d) = Σ_y v_m(y) h_m(y) C_m(y−d)^p,
    M_m(u) = max_t Σ_x v_m(x) h_m(x)^(−k) S_m(ux+t)^k,
    P_(k,η)(u) = lim_m M_m(u)^(1/(m(k+1))).

In this note S and M refer only to these sums. The
[second moment test](collision.md) is the case k=η=1,
with P_(1,1) the square root of its rate.

**Theorem.** For any sequence w_c tending 2-adically to
an odd unit u,

    limsup_c R(1+2^c w_c) ≤ P_(k,η)(u)
      = inf_m (η^(−k) M_m(u))^(1/(m(k+1))).

For fixed rational u there are also converging lower
estimates on this auxiliary quantity. They are not lower
bounds on the original R.

In particular, it would suffice to find for every **rational**
unit u some k,η,m with

    η^(−k) M_m(u) < (3500/141)^(m(k+1)).                         (1)

The parameters need not agree across rationals. At every
irrational unit the [collision theorem](collision.md) supplies
such a test. Each test certifies a residue class, so compactness
gives a finite cover if (1) holds at all rational units.
As in the [affine bound](affine_perron.md#a-fixed-multiplier-suffices-for-the-worst-auxiliary-limit)
this would yield a strict uniform bound for all sufficiently
late delays. Earlier delays would still need checking.
The examples below do not establish (1) for u=1.
The [dual lower bound](trace_obstruction.md) restricts the
possible orders there to 1.02<k<65, or 1.02<k<25 if η=1.

## The row inequality

Let F be a strictly positive eigenvector for the [fixed-u
affine operator](affine_perron.md) with eigenvalue a_m(u).
It maximizes over the shift θ and the offset e in {−1,0,1}.
Write

    H = max_t Σ_x v_m(x) h_m(x)^(−k) F(ux+t)^(k+1).

Use Hölder with conjugate exponents p and k+1 in the
eigenvector equation. The factors multiplying C and F
are (v h)^(1/p) and (v h^(−k))^(1/(k+1)) respectively.
This gives

    a_m(u)^(k+1) F(y)^(k+1) ≤ H max_e S_m(y−e)^k.

Substitute y=ux+t at the shift attaining H, multiply by
v_m(x) h_m(x)^(−k) and sum. Replacing the maximum over e
by a sum gives a_m(u)^(k+1)≤3 M_m(u). Complementing x
preserves its weight and absorbs a translation, so
M_m(−u)=M_m(u). Therefore

    R(1+2^c w)^(c(k+1)) ≤ 3 M_c(w).                               (2)

## Combining widths

We claim M_(m+n)≤η^(−k) M_m M_n at the same u. Fix the
shift t+qT and low x. Use low and high variables x+qX,
y+qY. The inner h on the combined word is at most the
product of the two h factors. The outer h^(−k) costs
at most η^(−k) times the product because there is one seam.

For fixed low y put d=y−ux−t. For low correlation words
i,j with i−j≡d modulo q, the weights W_m(i)W_m(j) sum
to C_m(d). The high argument is Y−uX−T+δ with

    δ=(d−i+j)/q.

Take a representative of u at full width. Splitting norms
and using Jensen with these low weights divided by C_m(d)
bounds the full correlation to power p by

    C_m(d)^(p−1) Σ_{i,j} W_m(i)W_m(j) C_n(Y−uX−T+δ)^p.

Sum over Y with weight v_n(Y) h_n(Y). In the resulting
bound for the inner sum take the ℓ^k norm over X with
measure v_n(X) h_n(X)^(−k). By Minkowski we may sum the
norms for fixed y,i,j. Each high factor S_n(uX+T−δ)
has norm at most M_n^(1/k). Restoring the low weights
gives at most S_m(ux+t) M_n^(1/k). Raise to k and sum
over low x with the outer weight and the seam cost. This
proves the claim for all real k≥1.

Hence η^(−k) M_m is submultiplicative, proving the limit
and infimum. Combining (2) with a split into fixed-width
blocks and one shorter remainder gives the asserted moving
bound, since at each fixed width the unit residue eventually
stabilizes.

## Lower estimates at rational units

Let u=a/b be in lowest terms with a,b odd and b>0. Choose g
as in the [general guard construction](endpoint_limits.md#an-auxiliary-matrix-and-finite-bounds).
Write G=2^g and L=|a|+2b locally. Then

    M_(m+g+n)(u) ≥ η^(k(g+1)) 56^(−4(k+1)) M_m(u) M_n(u).          (3)

Take shifts t,T attaining the two maxima, with least
nonnegative representatives. Use the combined shift
t+qG T with a zero guard. Fix x,X and then y,Y. Each
low correlation pair i,j satisfies

    s = (b(y−t−i+j)−ax)/q  integral,    |s|≤L.

The residue of s modulo b depends only on x. Choose a
guard B on the x stream with aB≡s modulo b, using the
[prescribed residue estimate](endpoint_limits.md#three-facts-about-the-two-digit-matrices).
It can be chosen from x,X alone with B<2^(3e) in that
notation, giving the joined W weight at least 1/56 times
the product. Choose a guard D in [0,7] on the y stream
independently of the correlation pairs using the same
norm bound for eight adjacent choices.

For each low and high correlation pair choose guards U,V
on the two remaining streams with

    U−V = D+(s−aB)/b.

This is integral and has magnitude at most 7+G/5 by the
choice of g. The admissible interval of V contains eight
aligned consecutive words. The adjacent-word argument
excludes at most two choices for V and at most four for
U in the translated interval. Thus both norm bounds hold.
The guard equation cancels the low carry so the high
congruence has exactly the chosen shift T.

Read back the two data words at each level of the nested
sums. The choices of B and D were independent of the
deeper summation indices, so one first obtains a product
lower bound for the correlation, then for S and finally
for M. Powers preserve these lower bounds, with no
integrality restriction on k. The four norm exponents
add to 2+2k+2pk=4(k+1). The outer h^(−k) loses nothing.
The inner h costs at most g+1 extra changes before raising
to k. This proves (3). Iterating with fixed m gives

    P_(k,η)(u) ≥ (η^(k(g+1)) 56^(−4(k+1)) M_m(u))^(1/((m+g)(k+1))).

At u=1 use g=3 and replace 56 by 28. Here −2≤s≤1.
Choose B in {2,3,4}, then D in {B,B+1,B+2}. At most two
choices fail in each triple by the [three-bit estimate](endpoint_rows.md#three-digits-between-rows).
Now U−V=D+s−B lies in [−2,3], leaving at least five
choices, of which at most four fail. By sign symmetry the
same bounds hold at −1.

## Finite comparisons

Run `python3 -B check_holder_moments.py`. At widths 2 through
8 and all four parameter pairs below, the maximum over
both odd u and shifts t occurs only at (1,0) and its
complement (−1,−1). The following are strict upper endpoints
at width eight, rounded up with error less than one.

| k | η | M₈(1)^(1/(k+1)) | (η^(−k) M₈(1))^(1/(k+1)) |
|---:|---:|---:|---:|
| 1 | 1 | 824528425811 | 824528425811 |
| 2 | 1 | 823570844923 | 823570844923 |
| 2 | 197/200 | 823340664556 | 831678380155 |
| 4 | 197/200 | 823016666851 | 833028089143 |

At this width the seam cost reverses the gain from weighting
at k=2. The best of these four bounds after joining uses k=2
and η=1. None beats the target at these widths. No claim of
optimality at larger widths follows.

The [integer checker](check_holder_moments.py) brackets each
W by multiples of 10^(−14). For a scaled correlation c,
compute c times an integer bracket of 10^14 c^(1/k) using
integer square roots and check both power inequalities.
For η=a/b, clear b^(m−1) on each inner h and a^(k(m−1))
on the outer h^(−k). The total denominator is
(ab)^(k(m−1)) 10^(14k) 10^(28(k+1)). All comparisons
are rational. The checker covers 87,376 profiles up to sign
and verifies 392 width comparisons with upper brackets on
the long side and lower brackets on the short sides.
It also constructs 32,768 joins at multipliers 1, −3, 5/3
and −3/5. It checks the combined congruence, the squared
norm inequalities and the change-count bounds directly.
