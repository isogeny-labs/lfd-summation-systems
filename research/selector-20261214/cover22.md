# A terminating reduction to finitely many candidate slopes

At h=2 take the exclusions E and remaining supremum B from
[the isolation criterion](isolation22.md). Include both signs
of each excluded odd ratio as 2-adic units. Assume B>24.8059
and B>max_{p in E} κ(p). This holds after rank 21 by
[the new trace comparison](trace22.md).

There is an algorithm that returns a nonempty finite list of
unexcluded rational slopes and a rational δ>1 such that every
unexcluded slope outside the list has rate at most B/δ.
Consequently B is computable to any prescribed absolute error.
The algorithm can certify a unique maximizer if there is one.
The theorem gives no useful complexity estimate. In particular
interval refinement alone need not decide equality between
distinct members of the list.

## Effective neighborhoods

Fix any odd rational p=A/D in lowest terms, D>0. There is a
rational upper bound U for κ(p) and a rational lower witness
V for B with

    κ(p)<U<V<B,    V>α=24.8059.

For excluded p this is the hypothesis. Otherwise use
[κ(p)<R(p)](shifted_cycles.md#strict-comparison-with-the-multiplier-itself)
and R(p)≤B. Upper bounds for κ(p) are enumerable by the
[finite Gram infimum](twisted_rows.md). For V enumerate odd
rationals outside E and lower bounds on their rates. All
irrationals have rate below 24.8. A direct lower test for any
odd rational is given below. All finite matrix and word sums
here are computable real algebraic quantities. Strict tests can
also be run with rational intervals, in parallel over widths.

Choose rational T and δₚ with α<T<V, δₚ>1,
δₚ T<V and δₚ² U<V. We compute a depth Cₚ such that

    R(p+2^c w) ≤ B/δₚ   for every odd unit w and every c≥Cₚ.

Apply the [local family argument](rational_limits.md#why-no-other-families-are-needed)
with H=165·6.655⁶ and N₁=|A|+3D+1. Take a multiple M
of eight with (T/α)^(6M)>34 H N₁². Take Cₚ≥M also
divisible by eight with

    (T/α)^(6Cₚ) > H (2^M (|A|+6D)+1)².

At c≥Cₚ either the rate is below T or w is an exact odd
rational u=a/b with 0<b<2^M and |a|<2^M. Indeed the larger
bound covers N₂=b|A|+D|a|+5Db+1 at m=8 floor(c/8).

For such u put J=b|A|+D|a|+Db. The
[shifted cycle bound](rational_limits.md#cycles-and-an-upper-estimate)
with common denominator Db gives

    R(p+2^c u)^c ≤ 2(2J+1) √(‖K_c^p‖₂ ‖K_c^u‖₂).

For each v in {p,u}, apply the lower side of (1) in the
[same proof](rational_limits.md#a-finite-comparison-with-a-common-denominator)
to the pair (v,−v) in lowest terms. The matrix is similar to
the positive semidefinite Gram matrix, and L(v,−v)=κ(v).
Thus ‖K_c^v‖₂≤56⁴ κ(v)^(c+g_v), with g_v given there.
Use κ(u)≤B, by the sequence u(1−2^j) eventually avoiding E.
All rates are below 64 by the [word sums](neighborhoods.md#arbitrary-translates-and-rounding).
Increase Cₚ in multiples of eight until for every such u

    (V/(δₚ² U))^Cₚ > [2(2J+1)56⁴]² 64^(g_p+g_u).

This terminates since the base exceeds one and there are
only finitely many u. Squaring the shifted cycle bound gives
the claimed comparison since V<B.

## A finite cover with remembered centers

Enumerate the balls p mod 2^Cₚ from the previous step, retaining
p as a possible exception in its ball. Independently enumerate
all cylinders modulo 2^n on which

    max_t S_n(r,t) < T₀^n,    24.8<T₀<V₀<B,

where V₀ is any one lower witness above α. This test only
depends on the residue r. By [submultiplicativity](unit_pruning.md)
it bounds R there by T₀, and these cylinders cover every
irrational unit. The two enumerations together cover the
compact space of odd units. Dovetail the searches and stop
when the union of the balls found covers the space. Finite
coverage is decidable by splitting into residues at the
largest depth, or recursively joining sibling cylinders.

Keep the rational centers of the finite cover, remove exclusions
and normalize to the real octave. Merge duplicate slopes
before comparing intervals. Take δ to be the minimum
of V₀/T₀ and the finitely many δₚ used. Every remaining
slope outside the list has rate ≤B/δ, including irrational
real slopes. The list must therefore contain a maximizer.
Compute its largest rate by simultaneous interval refinement.
If there is a single winner its interval eventually separates
from the others. We have not run this covering search to
completion for rank 22. The [finite examples](check_cover22.py)
compare sibling reduction with direct enumeration on every
subset of the seven odd cylinders through depth three. They
also check 42 signed centers through depth 12, including
one deliberately omitted residue.

## Direct lower witnesses

For r=a/b in lowest terms, b>0, put e equal to the bit length
of b. Take g≥6 with 2^g≥4(|a|+b+1)2^(5e+8).
For the sums in [unit concentration](unit_pruning.md),

    (S_n(r,0)/56⁴)^(1/(n+g)) ≤ R(r) ≤ (max_t S_n(r,t))^(1/n).

Join independent zero-target triples with g-bit guards. If
b(I−J)−aK=2^n s then |s|≤b+|a|. Choose X≡−K/2^n
modulo b by the [four prescribed-residue choices](rational_limits.md#four-choices-for-a-prescribed-residue).
Then (aX−s)/b is integral with magnitude at most 2^(g−1).
Choose U,V with this difference by the
[eight adjacent choices](rational_limits.md#joining-words).
This resets the carry to zero. At each seam apply the join
to the accumulated product and the next data word. The loss
is at most 56⁴, counting X twice, and data positions recover
all triples. Taking roots as the number of blocks grows
proves the lower bound. Both sides converge since Fourier
positivity gives max_t S_n(r,t)≤2 S_n(r,0).

The examples test the reset equation on all zero-target
triples through five bits for 1, −3, 5/3 and −7/5, including
each of the four prescribed-residue words. These are checks
of the arithmetic. The proof of the norm bound for a good
join is the one linked above. Run `python3 -B check_cover22.py`.
