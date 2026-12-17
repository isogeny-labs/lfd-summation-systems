# Conditioning on earlier digits lowers the required agreement

At h=2 let r=1+2^c w with w any odd 2-adic unit. Write
τ=(3500/141)/(1+10⁻⁸), η=24.81725 and β=24.82916.
The [third](fine_trace.md) and [second](parallel_trace.md)
trace estimates give Λ<η and √t₂<β. Combining them yields a
comparison that neither the second trace by itself nor a
[finite agreement block](agreement.md) of two rows provides.

**Two-step theorem.** If c tends to infinity and
d=v₂(w−σ) satisfies d−c→∞ for σ=±1, then

    limsup R(r) ≤ (Λ³ t₂)^(1/5) < 24.8221 < τ.

In particular d/c need not stay above 1 by a fixed amount.
Only the stated low bits matter. The multiplier may vary
and its height is unrestricted. This leaves slower agreement, including the case d=c, open
in general. For k=1 the same argument below applies as soon as
d→∞ but the certified constants give only (η β²)^(1/3)>τ
as an upper bound. This does not disprove the desired comparison.

**Finite version.** Each line is sufficient for R(r)<τ.
For a listed k,M take c≥M and require

    d ≥ (k−1)c + ceil(c/floor(c/M)).                               (1)

| k | M |
|---:|---:|
| 2 | 82000 |
| 3 | 27000 |
| 4 | 19600 |
| 5 | 16600 |
| 6 | 15100 |
| 8 | 13400 |
| 10 | 12600 |
| 16 | 11400 |
| 32 | 10600 |
| 64 | 10200 |
| 128 | 10000 |

For example d≥c+164000 suffices for all c≥82000. Another
simple sufficient condition there is d≥2c. The [earlier
tests](agreement.md) still cover other cases.

**General rational center.** For fixed odd rational u=a/b
in lowest terms with b>0, let d=v₂(w−u). If d−143c→∞, then

    limsup R(r) < τ     whenever κ(u)≤31029/1250.

Here κ is the [twisted Gram rate](twisted_rows.md). This
improves the previous sufficient condition d≥287c. The
[superlinear estimate](agreement.md#arbitrary-fixed-rational-u)
remains sharper when applicable.

## Predictable shifts

Split long words into n rows of c bits each, starting at
the low end. Partition c further into contiguous pieces of
widths m, repeated in each row. Work down each column, so
successive symbols in that column are c bits apart. Use
the polygon weights for the two signs and the ordinary
Frobenius weights for general u. In either case denote the
local quadratic weight by v, the linear correlation by C,
and use q=2^m for the current column.

Write r=1+2^c u+2^(c+d)z, with the last term zero at exact
agreement. For the quadratic word X form Y=2^(c+d)zX. At a
piece beginning at bit j let x be the current symbol, y the
one in the preceding row (zero for the first row), and T
the symbol of Y. For fixed X the zero-target condition on
the two linear words gives

    q s' = s + b(x+T) + a y − b i + b l

for the current linear symbols i,l and integer carry s starting
at zero. All carries stay in [min(a,0)−b+1,max(a,0)+3b−1]
since each symbol is in [0,q−1]. For fixed incoming s, summing
the linear weights over admissible choices gives

    C(x+u y+T+s/b),

reading division modulo q. Replace this by a bound independent
of s. This works successively from the last piece backwards for
fixed X, since T is already determined. Submultiplicativity of
the weights justifies the initial splitting.

For the two signs take b=1 and a=σ. The carry set consists of
four consecutive values. By the [adjacent bound](fine_trace.md#an-adjacent-correlation-bound)
for m≥6, any of the four C values is at most γ=1.325 times
the average of the middle two. Indeed for an extreme value the
middle values are at least 1/1.21 and 1/1.21² times that value,
and 2·1.21²/(1+1.21)<γ. The middle values themselves satisfy
the stronger comparison with factor 2·1.21/(1+1.21). For general
u take the average over all possible carries, with γ their
number. In both cases denote the averaged kernel by D(x,y).
It can vary from one piece to the next.

Fix a column and a window of k consecutive edges from X₀ to
X_k, where the subscripts now count rows locally. If

    d ≥ (k−1)c + m,

all k shifts T on these edges are determined by the digits
strictly before X₀. Indeed at the last piece the highest
input bit used by Y is at most j+kc+m−1−(c+d) < j, where j
is the start of X₀. No independence assumption on X is needed.

## The conditional entropy inequality

Use the probability law on full words X proportional to

    ∏ v(x) D(x,y),

over all pieces in all rows. The logarithm of the sum of these
products is the entropy of that law plus the expectation of the
log product. All logarithms are natural. For each symbol let h_i
be its conditional entropy given **all** lower bits. These sum
to the total entropy by the chain rule.

Suppose for positive weights A,B and p=1 or 2 that all the
matrices

    M(y,x) = √A(y) D(x,y)^p √B(x)

have Euclidean operator norm at most L. In a window condition
on the full past before X₀. The matrices are now fixed. Contract
their product between the unit vectors given by square roots
of the conditional marginal laws of X₀ and X_k. The result is
at most L^k. Applying the log-sum inequality with the conditional
joint law of the window, then averaging, gives

    Σ_(i=1…k) E[½ log A(X_(i−1)) + p log D_i + ½ log B(X_i)]
      + H(window | past) − ½ h₀ − ½ H(X_k | past) ≤ k log L.

The joint entropy is at least Σ_(i=0…k) h_i since the chain
rule within the window conditions on fewer symbols than the
full digit history. Sum over all windows down the column. Use
bars for averages over its n rows. Let H* be the sum of the
last conditional entropies H(X_k | past) divided by n.
Each interior edge occurs k times, and end effects are O(1/n)
for fixed c,k because all local alphabets are finite and all
weights are strictly positive. Thus

    k [h̄ + Ē log √(AB) + p Ē log D]
        ≤ k log L + ½(H*−h̄) + O(1/n).                          (2)

The notation Ē log √(AB) evaluates both weights at the same
symbol after averaging. This argument applies to a finite
nonstationary law, including the dependence between columns.

## Combining the two powers

For the selected weights write K and K^u for the ordinary
and twisted Gram matrices with entries
√(v(x)v(y)) times C(x−y) and C(u(x−y)), respectively.
Set ρ=‖K‖₂, ρ_u=‖K^u‖₂, and

    g_t(x)=Σ_y v(y) C(t(x−y))²,     t=1,u.

For p=1 take A=B=v and L=√(ρ ρ_u) by the cross Gram
factorization for each translate and the triangle inequality.
For p=2 take A=v/g_u and B=v/g₁. The pointwise square C² is
positive definite in the nonnegative Gram sense, by taking
tensor squares of its translating vectors. For each t the
Gram with weights v/g_t and correlation C(t(x−y))² has
norm one. After similarity it acts by summing against
v(y)/g_t(y), with positive eigenvector g_t and eigenvalue
one. Cross Grams for individual translates thus have norm
at most one. Jensen bounds D² by the average of the squares,
so L=1 also works for the average by entrywise domination.

Add 2k−1 copies of (2) at p=1 and one at p=2, and divide by k.
If F=h̄+Ē log v+Ē log D, the result is

    (2k+1) F ≤ (2k−1) log √(ρ ρ_u)
                   + H* + Ē log(v √(g₁ g_u)) + O(1/n).

Use the entropy bound with weights v √(g₁ g_u) at the final
symbol of every window. The last two terms before the error
are at most log Σ_x v(x)√(g₁(x)g_u(x)) up to O(1/n). By
Cauchy–Schwarz the sum is at most
√(tr(K²) tr((K^u)²)). Consequently a column of width m costs
at most

    γ [ (ρ ρ_u)^((2k−1)/2) √(tr(K²) tr((K^u)²)) ]^(1/(2k+1))    (3)

per row in the limit. This includes the carry allowance γ.
Multiply across columns and take the c-th root. Indeed the
column entropies sum to the total and the estimates precede
the limit n→∞ at fixed c. Norm equivalence on the whole words
and the [zero-target inequality](neighborhoods.md#two-submultiplicative-bounds)
lose only constant factors before this limit.

## Consequences

For either sign K^u=K. Using the finite polygon bounds from
the [fine trace](fine_trace.md#a-polygon-for-the-linear-slots)
and [parallel trace](parallel_trace.md#finite-boundary), the
column cost raised to 2k+1 is at most

    γ^(2k+1) (275^(1/3) η^m)^(2k−1) · 64 β^(2m).

For each listed k this is below τ^(m(2k+1)) for every m≥M,
by [rational log bounds](check_history_constants.py). Partition
c as evenly as possible into floor(c/M) columns, so that the
minimum width is at least M and the maximum is the ceiling in
(1). This proves the finite version.

For the limit with k=2, take widths tending to infinity and
bounded by d−c. More generally if d−(k−1)c→∞, take
s=min(c,d−(k−1)c), using s=c for exact agreement. Partition c
as evenly as possible into ceil(c/s) pieces. All widths then
tend to infinity and none exceeds s. The fixed per-column
costs disappear after taking roots. The polygon weights
are uniformly comparable to the ordinary weights, so the
norm and trace rates coincide. This gives the two-step theorem.

For other rational centers use the ordinary weights. Since
tr((K^u)²)≤ρ_u tr(K^u) and tr(K^u)=(Σv)², the same argument
in (3) gives

    limsup R(r)^(2k+1) ≤ Λ^((2k−1)/2) κ(u)^k √t₂ (1+√17).

Use k=144, κ(u)≤31029/1250 and the certified bounds above.
The [constant checker](check_history_constants.py) verifies
the strict comparison by squaring. The hypotheses of this
argument do not imply a bound for every delayed multiplier.

## Reproduction

Follow the [parallel trace instructions](parallel_trace.md#reproduction).
The [finite examples](check_history_examples.py) compare 56
positive-weight shift rules on memory states, with 84,480
transitions. Each uses an integer autocorrelation, the oldest
symbol of a length k+1 history for the shift, and both choices
of sign. A positive test vector bounds each memory transfer
above and another bounds ρ below. All comparisons with
ρ^(2k−1) tr(K²) pass by integer arithmetic.
