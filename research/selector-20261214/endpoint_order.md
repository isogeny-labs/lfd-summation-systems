# Comparing one center with two infinite sequences

At h=2 put Z_c^±=R(1±2^c), Λ=κ(1), and T=R(129).
For both signs we obtain the uniform estimate

    |log₂(Z_c^±/Λ)| < 13/c     (c≥4).

This gives an integer test for a **uniformly separated**
ordering of T against *every* Z_c^± with c≥9, with
no advance choice of which side wins. The examples
below do not yet establish this ordering. The
[new limit comparison](retuned208.md) separately proves
T>Λ and hence reduces the problem to [finite delays](endpoint129.md). At c=7 the
two odd parts are 127 and 129, and at c=8 they are
255 and 257. Their ordering is [already strict](sixteenth_slope.md).

## A weighted three-bit join

We strengthen the [two joins](endpoint_rows.md#three-digits-between-rows)
simultaneously. For m≥1 and either sign,

    4 ‖K_m‖₂ ≤ min((Z_{m+3}^±)^(m+3), Λ^(m+3)).            (1)

Use the same data paths, with x words, I and J as there.
Let σ be the sign. The outgoing data carry s is in
{−1,0,1} for σ=−1 and {0,1,2} for σ=1. Let D be the
previous three-bit x guard, initially zero, and put

    δ = (1+σ)/2,   h = 8δ−σD−s,   U = V+B−h.

Here δ is the incoming carry for the next data row.
The first row starts with zero. The new guards U,V,B range from zero through seven.
In particular h is within one of D for the minus sign
and within one of 7−D for the plus sign. Give the
guard B weight w_B, where

    w = (1,2,5,10,10,5,2,1).

For three arbitrary independent choices of real unit
rows f and unit columns z, write a_i,b_i,c_i for the
respective |f A_i z| at three-bit word i. We claim

    Σ_{U,V,B admissible} a_U b_V c_B² w_B > 4 w_D.          (2)

First put C=(12,29,6,4,0,0,0,0,0). For d=0,1,2,3,

    16 Σ_{j=0}^{7−d} a_{j+d} b_j > C_d.

Indeed each product dominates the smaller square.
For every subset S of the j indices, the
[integer check](check_weighted_joins.py) obtains lower
bounds on 16 Σ_{j∈S} a_{j+d}² and
16 Σ_{j∉S} b_j² adding to at least C_d, with at least
one strict. Take S where a_{j+d}≤b_j. Interchanging
the two slots handles negative shifts. For the
remaining shifts use zero. Finally for each −1≤h≤8
the checker proves

    Σ_B C_{|B−h|} w_B c_B² > 64 max_{0≤i≤7, |i−h|≤1} w_i.

The maximum is at least w_D by symmetry. Summing
the overlap bounds at d=|B−h| proves (2).
For each quadratic check flatten the array (fᵢzⱼ) in row-major
order to X of norm one. Form the weighted Gram of
the flattened A_i, subtract the threshold times the
identity and add 2s′(X₀X₃−X₁X₂), zero on this
rank-one input. The shifts s′ are explicit in the
checker. Positive leading minors suffice. The tests
cover 480 subsets, ten offsets and 2,032 admissible
guard triples counted with sign, previous guard and
outgoing data carry.

### Why the weights telescope

Fix all the data first. At a join in one stream let
P be the accumulated lower product and F the new data
product. Sample a row of F and column of P independently,
each with probability proportional to its squared norm,
then normalize. Thus

    E |f A_i z|² = ‖F A_i P‖_F² / (‖F‖_F² ‖P‖_F²).

Use independent draws in the three streams. Take
expectations in (2), increasing the two first moments
to their root mean squares. This proves the weighted
join inequality for the product of the two Frobenius
norms and the third squared norm. It applies separately
to each already constructed prefix. All guards are
readable at fixed positions. The complement and swap
choices in the [original construction](endpoint_rows.md)
are prescribed by the row and sign, so the original
data are also recovered without a multiplicity factor.

For the delayed product with k data rows, take k−1
joins in order, giving length k(m+3)−3. At each join w_D is the preceding
weight. The initial weight is one and the final
weight is at most ten. The gain is at least
4^(k−1)/10. Taking kth roots in the path sum gives
the first inequality in (1). For the rectangular
join use only σ=−1. Process adjacent columns from low
to high, within each seam from top row to bottom.
Now D lies one row above in the same seam and is
zero at the top. Every incoming data carry is zero.
With t columns of k rows, the gain is at least
(4^k/10)^(t−1). First take kth roots as k increases.
With N=t(m+3)−3 this gives

    ‖K_N‖₂ ≥ 4^(t−1) ‖K_m‖₂^t.

Taking Nth roots and sending t to infinity proves
the remaining assertion of (1).

By the [upper estimate](endpoint_rows.md#an-upper-estimate-on-each-exact-sequence)
and Λ=inf ‖K_m‖₂^(1/m), for c≥4 we have

    4 Λ^(c−3) ≤ (Z_c^±)^c ≤ √3 ‖K_c‖₂ ≤ (√3/4) Λ^(c+3).

Use [Λ<25](affine_cells.md) and 3·25⁶<16·2²⁶ for
the claimed logarithmic error.

## A finite test with no prescribed exceptions

Take an integer k≥2 and n=k². Use the
[integer upper mass](center_enclosure.md) U_n(p)=2 A_n(p).
Put F=U_n(129). For 9≤c<6k put G=U_n(2^c±1).
For **all** c≥6k use G=T_n, defined below from a single
matrix. In every case

    |log₂(F/G) − n log₂(T/Z_c^±)| < e,    e=29+13k/6.       (3)

Indeed R≤25 for these odd parts by the earlier
rankings. The log₂ errors for F and the finite G are
one-sided and below 25+9b/25 for b=ceil(log₂ p).
They are therefore below 29 and 25+54k/25 respectively.
Their difference costs at most the larger of these.
For the infinite range we show below that the log₂
error for T_n as an upper estimate of Λ^n is below 13.
Use the same difference argument and add 13n/(6k)
for the convergence of the endpoint sequences.

For the limit estimate put q=2^n. In the positive
matrix P(y,x)=C_n(x−y) W_n(x)² round each norm **inside**
the correlation up to the nearest millionth. Write
P′ for the result and let

    T_n^n = max_y ((P′)^n 1)_y.

The all-ones vector is denoted by 1. Every norm is at
least two, so P≤P′≤(1+1/(2·10⁶))²P entrywise. Thus
T_n≥ρ(P)=‖K_n‖₂≥Λ^n. For the reverse estimate use
P=diag(W)⁻¹ K_n diag(W). The determinant and
[column-sum bounds](endpoint_limits.md#three-facts-about-the-two-digit-matrices)
give max W/min W≤2^(n/2). Bounding the infinity norm
of P^n by √q times its Euclidean operator norm costs
another 2^(n/2). Hence

    T_n ≤ 2(1+1/(2·10⁶))² ‖K_n‖₂ < 2¹³ Λ^n

by (1) and Λ<25. This proves (3). For the strict
test compare (F^n/G^n)^6 against 2^((174+13k)n)
and its reciprocal. All arithmetic can be integral
after clearing denominators.

A schedule resolves every comparison at some k **if
and only if** inf_{c≥9,±} |log₂(T/Z_c^±)|>0. A passing
finite set of tests gives a positive minimum excess
over the error in (3), divided by n. Conversely if
the infimum is positive then eventually it exceeds
2e/n. By convergence, failure of uniform separation
is equivalent to T=Λ or an exact tie at a finite
delay. The two signs can have different finite
exceptions. A strict limit separation forces their
eventual order to agree.

## Reproduction and limits

Run `python3 -B check_weighted_joins.py` for the
inequalities and assembled paths at width one.
The path check covers 544 and 480 delayed words for
the minus and plus signs and 372,096 rectangular joins.
Then run
`python3 -B check_endpoint_order.py`. The latter
[checker](check_endpoint_order.py) compares powers
against independent dense products through width four.
At k=2 and 3 the seven and nineteen comparisons
respectively are all inconclusive, counting the shared
tail comparison once. In particular a finite timeout
does not imply a tie. Direct costs are exponential in
k² and the method is a decision criterion for strict
uniform separation, with no useful runtime guarantee.
