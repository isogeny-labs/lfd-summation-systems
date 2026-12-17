# Finite precision in the moving multiplier

Let r=1+2^c w for an arbitrary odd 2-adic unit w. Write
τ=(3500/141)/(1+10⁻⁸). There is no height bound in these tests.

The [conditional entropy proof](history.md) strengthens the
relative precision estimates below and gives additional
finite tests using two consecutive correlations.

**Explicit neighborhoods.** In any row of the table, for either
sign σ=±1, if c≥c₀ and w≡σ modulo 2^((k−1)c), then R(r)<τ.

| c₀ | k |
|---:|---:|
| 9500 | 16000 |
| 10000 | 2304 |
| 12000 | 640 |
| 16384 | 320 |
| 20000 | 256 |
| 32768 | 192 |
| 65536 | 160 |
| 131072 | 144 |
| 4194304 | 128 |

**Other fixed rational centers.** Suppose c tends to infinity
and u is a fixed odd rational. If w_c≡u modulo 2^((k−1)c)
for a fixed k≥1, then with the [twisted rate](twisted_rows.md)
and λ₂=1+√17,

    limsup R(1+2^c w_c) ≤ Λ^(1/2) κ(u)^((k−1)/(2k)) λ₂^(1/k).   (1)

In particular k=288 gives a strict upper bound below τ for
every u with κ(u)≤31029/1250. This includes all rational
centers covered by the [extended restricted theorem](thirteenth_slope.md)
outside the first twelve, since κ(u)≤R(u)≤R(31). It also
includes ±1 by κ(±1)=Λ.

If v₂(w_c−u)/c tends to infinity, the sharper upper bound
L(u) from the [shifted cycle proof](shifted_cycles.md) holds.
These results allow arbitrary higher digits. They do not
give the same bounds for arbitrarily slow 2-adic convergence.

## A finite block

Use S_n with the [original Frobenius weights](reverse.md#reduction-to-four-upper-bounds).
For any k with the specified agreement,

    R(r)^(kc) ≤ max_T S_(kc)(r,T) ≤ 2 S_(kc)(1+2^c u,0).         (2)

Indeed the first inequality is submultiplicativity and the
second is the Fourier bound followed by exact equality of the
multiplier residues at width kc. In particular apply this step
**before** changing norms. The factor two needs no analogue
for the polygon weights.

## Explicit bounds at the two signs

Take u=σ. In this section use the [fine trace notation](fine_trace.md)
W,V,b,J,K,C,P,η. Write V₀=Σ_x V(A_x) over words of width c.
The mesh checks imply

    ‖z‖₂ ≤ 2.2 b(z),      b(z) ≤ .59 (|z₁|+|z₂|) ≤ ‖z‖₂.

The first follows on all vertices, the second on the two
coordinate directions. The condition number of J is 1.6.
Thus ‖A‖_F≤√2·2.2·.59 W(A)<2 W(A) for nonzero A, and
‖A‖_F²≤4 V(A). The two linear slots and the one squared
slot therefore cost a factor 16 once for the full kc-bit
word. In the reverse direction W(A)≤1.6 ‖A‖_b because
½Σ b(e_i) is at most the checked sum of the initial weights.
Consequently W(A)≤1.6·2.2·1.6 √V(A)<6 √V(A) for nonzero A.

By the [first trace recurrence](endpoint_traces.md#varying-the-trace-order)
the sum of the original squared norms is at most 3 λ₂^c.
Indeed it is a linear combination of (1±√17)^c with initial
values 2 and 12, and the sum of the absolute coefficients
is 10/√17<3. Hence V₀≤1.6²·3 λ₂^c<8·5.12311^c.

Put ρ=‖K‖₂. By the [row induction](fine_trace.md#from-the-trace-to-a-single-delay)
the right side of (2) is bounded by 32·1.21^(k−1)(P^k 1)(0).
To estimate this entry use the matrix Z with columns √v(x)
times the translate of W by x, so Z*Z=K. Writing √v for the
vector, the entry equals the inner product of the unshifted
W with Z K^(k−1) √v. Thus it is at most

    √(C(0) V₀) ρ^(k−1/2) ≤ 6 V₀ ρ^(k−1/2).

Use ρ≤275^(1/3)η^c and 1.21·275^(1/3)<7.88. This gives

    R(r)^(kc) ≤ 1536 · 7.88^k · η^(kc) · (5.12311/√η)^c.

The [rational comparisons](check_fine_constants.py) give
log(τ/η)>.00021937, log(5.12311/√η)<.027993, log(1536)<7.34
and log(7.88)<2.065, using natural logarithms. Every listed
row satisfies

    c₀ (.00021937 k − .027993) > 7.34 + 2.065 k.

The same holds at every larger c, proving the table.

## Arbitrary fixed rational u

Now use **ordinary** Frobenius weights W_c and v_c=W_c².
Write u=a/b in lowest terms with b>0 and q=2^c. In (2)
split the words into k rows. Start with previous word y=0
and incoming carry s=0. For current word x, the correlation
words i,j satisfy

    a y + s + b(x−i+j) = q s'.

There are at most N=2(|a|+2b)+1 choices for each carry, by
the [row bound](endpoint_limits.md#upper-estimates).
Fix the incoming carries, leave the last exit free and drop
the requirement that an exit agree with the next prescribed
carry. Then the bound is a product of k shifted matrices

    P_c(θ)(y,x)=v_c(x) C_c(x+u y+θ),      θ=s/b modulo q.

There are at most N^(k−1) products. Take row zero of each
product times the ones vector.

After diagonal similarity by W_c each matrix is a cross
Gram matrix of translates by x and by −uy−θ, with column
weights W_c. Its norm is at most √(‖K_c‖₂ ‖K_c^u‖₂).
For the first row, the W_c(0) factor cancels in undoing
similarity. This leaves a translate of W_c paired with the
ordinary column family, of row norm at most
√(Σ v_c) √‖K_c‖₂. The final vector is W_c. Hence

    R(r)^(kc) ≤ 2 N^(k−1) (Σ v_c) ‖K_c‖₂^(k/2) ‖K_c^u‖₂^((k−1)/2).

Take roots and limits with k fixed to get (1). For the stated
application use Λ<24.81725 and λ₂<5.12311, and raise to the
power 576 to check strictness.

Finally suppose the agreement holds eventually for each fixed
k. In each product, entries within a column are within a
factor max C_c / min C_c by the first matrix. This bounds
the row sum by the same factor times the trace. The ratio
is at most 6^c since 1≤W_c(x)≤6^(c/2) by determinant and
submultiplicativity. By the [shift comparison](shifted_cycles.md#the-zero-shift-controls-all-cycles)
the maximum trace is at most 2^k times the unshifted trace.
Thus the limsup is at most 6^(1/k) z_k(u)^(1/k) for every
k. Letting k increase proves the bound L(u).

## Finite checks

Run `python3 -B check_agreement.py`. The [checker](check_agreement.py)
tests 25 choices of c,k,a,b including negative and fractional
centers. It compares the upper bracket for the unsplit sum
against the lower bracket on the carry paths, then enumerates
4560 shift products and checks the row-to-trace comparisons.
Each case tests a change at the first untested bit and at the
last required bit. The explicit thresholds are checked by
`python3 -B check_fine_constants.py`.
