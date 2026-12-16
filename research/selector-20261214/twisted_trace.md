# A uniform gap for all sufficiently late delays

At h=2 set τ=(3500/141)/(1+10⁻⁸). The following bounds hold
for [twisted Gram rates](twisted_rows.md) at **every** odd
2-adic unit u, and for arbitrarily varying odd units w.

    κ(u) ≤ 15170/611,
    limsup_(c→∞) sup_w R(1+2^c w) ≤ √(24.81722 · 15170/611) < τ.

In particular no sequence approaching the endpoints in this
sense at unbounded delays can challenge 31/16. The result says
nothing by itself about how early the uniform bound starts.

## The eleven remaining multipliers

The [three-window proof](three_windows.md) reduces the limiting
comparison to u in {3,5,7,9,11,15,17,21,43,63,65}. We prove for
every such u and every m≥1, using the ordinary Frobenius weights,

    ‖K_m^u‖₂ ≤ tr((K_m^u)²)^(1/2) < 40 · 24.81726^m.             (1)

Thus κ(u)≤24.81726 there. For u=±1, the [fine trace](fine_trace.md)
gives κ(u)=Λ<24.81722 by retaining another decimal place in
the rational comparison. For all other rational units use
κ(u)≤R(u) and the [twelfth bound](twelfth_slope.md#uniform-upper-comparison).
For irrational units κ(u)=G/2<24.8 by the
[shifted cycle theorem](shifted_cycles.md). Sign has no effect
on κ. This proves the first bound.

In the [subsequence proof](three_windows.md#consequence-for-arbitrarily-late-deviations)
the cases of irrational limits and varying multipliers tending
to rational limits have caps 24.70 and 24.8059 respectively.
For constant rational multipliers use L(u)≤√(Λ κ(u)). This
gives the second bound.

## Keeping the common carry

The [parallel trace calculation](parallel_trace.md) changes in
one place. Both differences in the correlation pairs are now
u(X−Y). For low bits x,y the common carry a starts at zero.
Write

    a+u(x−y)=2a'+t,    −u≤a,a'<u,    t∈{0,1}.

Each edge has its own local carry e initially zero. After
complementing the second linear word on that edge, its digits
i,j must satisfy

    e+t+1−i−j=2e',    e,e'∈{0,1}.

Indeed the original carry is a+e and its successor is a'+e'.
The two local updates are independent given t. Accept all
terminal carries. The [finite checker](check_kappa_examples.py)
verifies this decomposition for 8,288 transitions and compares
768,944 paths with direct sums through width four.

Use the [64-ray normalization](third_trace.md#a-transfer-on-three-edges)
with l=3.104218227018166, q=5.123105626 and base=l²q/2.
The two matrices M_t act on the 4,160 local states consisting
of a carry and an unordered ray pair. For a family H indexed
by a the normalized transfer is

    (B H)_a = Σ_(x,y) [(M_t ⊗ V_x/q) ⊗ (M_t ⊗ V_y/q)] H_(a').

The omitted factor per step is base². As before, interpolation
bounds the separately convex exact sums above, and the
transfer preserves order on evaluations on real columns.

## Integer tests

Use the [same signed test](third_trace.md#a-signed-test-and-its-residual)
with two modes. There is one 32-column basis F, and a core
G_a for each a. The verifier takes the minimum under interchange
of the two **basis** indices, holding the quadratic indices
fixed. Each core has norm at most 4. All local checks use
S=2⁵¹ and the same row-error allowance Δ=9600/S.

For each a, after the two changes by diag(1,L) and T, the
rounded block with both indices nonleading has Frobenius norm
at most .110. For every local row, form the central term plus
twice its unary contribution, embedded as a 4 by 4 matrix.
The diagonal minus the absolute off-diagonal sum exceeds .73
in every row, and the absolute row sum is less than 1.21.
Averaging over the two chosen rows handles both unary terms by
symmetry of the exact core. With the tail and rounding errors
the normalized parent lies between .61 I and 1.33 I.

The residual fit is now [F,M₀F,M₁F]/f ≈ Z R on 96 coordinates.
For each u the verifier accepts 0<α≤1.0056 with denominator
10⁹. For each a it computes the four terms at their own child
cores and subtracts α times the parent at a. The entire
rounded residual has norm at most .0032. Contract both basis
indices with their fitted rows.

For clarity, in the [two-mode error calculation](parallel_trace.md#positive-test-and-residual)
allow 400 for every basis matrix norm. For quadratic norm bound
t the row error is 2·25·4·t² Δ. The two-mode error is bounded
by (1+t)(400 t i+j)/S with i=j=96 for the parent and i=167,
j=288 for the residual. Indeed 167²≥96·288. Use t=3 for
parent terms and 1.1 for images. With ρ=1.00001 the parent
mode error costs a factor (1+ρ)² and the tail .110 ρ².
The residual mode errors, including the last 288/S, and
the rounded residual cost ρ². Add row errors separately,
weighting the parent by α and counting all four images.
The [fraction checks](check_kappa_constants.py) give

    true residual < .00321,
    base² (1.0056 + .00321/.61) < 24.81726².

Iteration of the positive inequality proves the growth bound.
The [ordinary boundary factors](third_trace.md#a-finite-bound-at-both-signs)
give (1) since

    (1.33/.61) (1.02/.97)² [(2.2·1.17)² · 2.02/.56]² < 40².

The [shared arithmetic](trace_modes.hpp) uses the same bounds
as before. Entries of R,L are loaded below 128 S, others below
64 S. For the new diagonal estimates the unembedded entries are
checked below 3 S² in absolute value, so row comparisons fit
signed 128 bits by 100·4·3·17² S² < 2¹²⁷.

## Reproduction

Follow the [third trace environment](third_trace.md#reproduce-the-certificate)
and run the [fine trace](fine_trace.md#reproduction) for the
untwisted estimate. The [new search](fit_kappa.py) uses seven-bit
suffix products to propose a common basis. It writes 86,644,912
bytes in little-endian signed 64-bit integers. The header is
ticks, h, F. For each multiplier in ascending order it writes
10⁹α followed by G, Z, R, Zh, L in row-major order. G has shape
(2u,32,32,9) with the carries in increasing order. Except for
ticks and 10⁹α all arrays are in units 1/S. Only the
[integer verifier](check_kappa.cpp) and the rational comparisons
certify the proposed bounds.

```sh
OPENBLAS_NUM_THREADS=1 python3 -B fit_kappa.py /tmp/kappa.bin
g++ -O3 -std=c++17 -march=native -fopenmp check_kappa.cpp -lgmpxx -lgmp -o /tmp/check_kappa
OMP_NUM_THREADS=2 /tmp/check_kappa /tmp/kappa.bin
python3 -B check_kappa_constants.py
python3 -B check_kappa_examples.py
```
