# The sixteenth value is attained

**Theorem.** At h=2 the sixteenth distinct minimum on [1,2]
exists, is attained by a nonempty finite set of rational
slopes and has a uniform positive gap to every larger exponent.
Write B for the supremum of R=G·2^(−d) outside the first fifteen
values. By the [direct comparisons](sixteenth_slope.md) and
[previous upper bound](fourteenth_slope.md),

    T = 9927/400 < B ≤ 248212/10000.

The sixteenth minimum is log₂(G/B). The proof leaves the
winning slopes and the numerical size of the global gap open.
It supplies an explicit gap on all sufficiently small punctured
2-adic neighborhoods of the previous winners.

Put δ=1+10⁻⁸. For each odd part p in

    P = {1,3,5,7,9,11,15,17,21,31,33,43,63,65,85},

every odd 2-adic unit w and every finite c≥1,000,000,000,

    δ R(p + 2^c w) < B.                                         (1)

This includes both signs by the symmetry of R. At p=1 and
w=±1, the [fine estimate](fine_trace.md#from-the-trace-to-a-single-delay)
with the [sharper root](effective_delays.md) already gives
δ R(1±2^c)<T for c≥184,000, since
R(1±2^c)^c < 7.88 · 24.81722^c.

## Bounding the Gram rates by the unknown supremum

Use the [cyclic Gram matrices](twisted_rows.md) K_m^u and
their limiting rates κ(u). Set η=24.81726. We need

    ‖K_m^p‖₂ ≤ 42 η^m           (p in P, m≥1),
    κ(u) ≤ B                    (every odd rational unit u).     (2)

For p=1 use the [ordinary boundary estimate](effective_delays.md#explicit-comparison).
For the eleven earlier twists use the [second trace](twisted_trace.md).
For 31,33,85 apply the same trace proof with the following
changes to the [integer checks](check_kappa.cpp).

| p | 10⁹α | Coarse carries |
|---:|---:|---:|
| 31 | 1001959274 | 62 |
| 33 | 1001874339 | 66 |
| 85 | 1002178761 | 170 |

Use the same 4,160 local rows, the same core and residual
budgets and the same upper diagonal test. Require lower
diagonal dominance .60 in place of .73, and α≤1.0022 in
place of 1.0056. The original .73 test failed for the
candidate at 85. The earlier parent error below .12 gives
.48 I < parent < 1.33 I. The earlier residual error bound
.00321 still applies since α decreased. With the same base
and boundary factors we have

    base² (1.0022 + .00321/.48) < η²,
    (1.33/.48)(1.02/.97)² [(2.2·1.17)² · 2.02/.56]² < 42².

This proves the first line of (2). Thus κ(±p)≤η<T.
Every other rational odd unit u represents an actual slope
outside the first fifteen upon normalization, so κ(u)≤R(u)≤B.
This is the important use of a supremum. We have yet to show
that B is attained.

## Multipliers that vary with the delay

Generalize the [effective delay argument](effective_delays.md)
to r=p+2^c w. Set M=12288. Test every multiple m of eight
from M through c, writing q=2^m. Use the lattice

    L_m(w) = {(x,y) in ℤ² : y ≡ wx modulo q²}.

First suppose at one such width every nonzero vector has
sup norm at least q/32. In the [three windows without a rational center](effective_delays.md#three-windows-without-a-rational-center)
write A,U,V for the windows starting at j−c−m, j−c, j.
The last argument in the correlation becomes

    pV + wU + g(A) + i    modulo q,       0≤i≤p+1.

Indeed the low digits of pX give an incoming floor between
0 and p−1. Adding the delayed term and allowing the correlation
borrow each contribute at most one more. The multiplier p
permutes frequencies since it is odd. The entropy and Fourier
estimates therefore replace 3 by p+2≤87 in the bound on
R(r)^(3m). The lattice bound on the third energy still uses
the same g(A) and 192²<34³. With H=165·6.655⁶ we get

    R(r)^(6m) ≤ 87² · 34 H · 24.8059^(6m) < (T/δ)^(6m).

Otherwise the [consecutive short vectors](effective_delays.md#consecutive-short-vectors)
give a primitive odd pair b,a with b>0 and max(|a|,b)<2^M/32.
The determinant argument is unchanged because the lattice
only involves w. For m=8 floor(c/8), w agrees with u=a/b
through at least m bits.

Suppose w≠u and write w=u+2^d z with d≥m and z odd. Use
the [three separated windows](three_windows.md#a-sliding-entropy-inequality)
at j−c−d, j−c, j. The last argument is now

    pV + uU + zA + D(z,j−c−d) + i/b    modulo q,
    min(a,0)−b ≤ i ≤ max(a,0)+(p+2)b.

The extra floor from pX adds at most (p−1)b to the old
upper endpoint. All three multipliers are units. With
N=|a|+(p+3)b+1<2^(M+7) the same entropy inequality gives

    R(r)^(6m) ≤ N² H · 24.8059^(6m) < (T/δ)^(6m)

as soon as c≥8,000,000, since then m≥8,000,000. The two
strict estimates use H<2²⁴, 87²·34 H<2⁴² and respectively

    6M log(T/(δ·24.8059)) > 42 log 2,
    6·8000000 log(T/(δ·24.8059)) > (2(M+7)+24) log 2.

Thus only exact rational multipliers of bounded height
remain at the cutoff in (1).

## Exact rational multipliers

Let w=u=a/b be as above, now q=2^c. Modify the
[two Gram factors](real_rows.md#the-two-gram-matrices).
Use integer carries in the open interval

    min(a,0)−b < s < max(a,0)+(p+1)b.

From (x,s) with next word y and correlation words I,J take

    q s′ = ax+s+b(py−I+J),       next state (y,s′).

Each word ranges from 0 to q−1. The terms other than s lie
between q−1 times the two endpoints, proving invariance.
Starting at (0,0), the congruence imposed row by row is
b(I−J)≡(bp+qa)X for the concatenated words. All final
states are allowed. By splitting norms at row boundaries,
R(r)^c is bounded by the transfer norm. In fact the entries
are W(x)W(y) times the unwrapped correlation at
(ax+s+bpy−qs′)/b, zero at nonintegers. The two half weights
give v at interior words, and the endpoint factors do not
affect the limiting rate.

Factor this matrix as F*H₁ using translates of the vector
supported at bi with value W(i). The translations are ax+s
and qs′−bpy, weighted by W(x) and W(y) respectively. For
H₁*H₁ fix y and y′. Nonzero overlaps require b to divide
the carry difference since q is a unit modulo b. Each row
or column sum over the other carry is therefore bounded by
the full periodization at p(y−y′), with the two exterior
weights. This gives ‖H₁‖₂²≤‖K_c^p‖₂ by the block norm test.

For F, each fixed incoming carry has exactly the unwrapped
Gram matrix of the [joining lemma](effective_delays.md#exact-centers-via-the-unwrapped-correlation).
There are J=|a|+(p+2)b−1<2^(M+7) possible carries. Summing
the positive output operators, applying that lemma and
using (2) gives

    R(r)^(2c) ≤ J · 8·28⁴ κ(u)^(c+3) · 42 η^c
              < 2^(M+7+42) (B η)^c.

Here 42·8·28⁴·25³<2⁴² and B<25. Finally

    1000000000 log(T/(δ²η)) > (M+7+42) log 2.

Since B>T this proves (1) even if the multiplier u represents
an unknown sixteenth-place winner.

## Attainment and the gap

Remove all 30 residue classes ±p modulo 2^1000000000
from the compact unit group. They are disjoint already
modulo 256. The complement is compact and excludes the
previous winners. By (1) every other removed unit has rate
at most B/δ. Irrational real slopes have rate G/2<24.8.
Thus the supremum on the complement equals B. By
[unit concentration](unit_pruning.md), R is upper
semicontinuous and irrational 2-adic units have rate G/2.
The maximum exists and every maximizer is rational.

Each maximizing unit has a neighborhood on which all other
rates are bounded strictly below B by a fixed margin. As in
the [earlier compactness proof](attainment.md), finitely many
such open sets cover the compact maximizing set. This proves
finiteness. The remaining compact set, if nonempty, has
strictly smaller maximum. Combining the finitely many margins,
the bound B/δ and the irrational bound gives a uniform positive
exponent gap on the real octave.

## Sharper bounds away from the endpoints

For all the nonendpoint members of P and also for 255 and
257, we can improve (2) to **κ(p)<24.8104**. The same
integer proof works with the following margins, retaining
the residual ceiling .00321.

| p | Maximum α | Parent lower bound | Strict root cap |
|---|---:|---:|---:|
| 3 | 1.0056 | .683 | 24.8104 |
| 5,7,9,11,15,17,21,43,63,65 | 1.0045 | .61 | 24.804 |
| 31,33,85,255,257 | 1.0022 | .48 | 24.7931 |

At 3 the sharpened test checks .78 in the diagonal condition
and .096 for the tail. This saves .014·1.00001² in the
parent error from the original .110 test. The remaining ten
earlier twists have a smaller verified α. For 255 and 257
the new files use the same tests as at 31,33,85. The two
values of 10⁹α are 1001939920 and 1001951709, with 510 and
514 coarse carries. In every row the square of the listed
cap exceeds base²(α+.00321/parent lower bound).

In particular none of these sixteen odd parts can occur as
either coefficient, up to sign, of a family with limiting
rate ≥24.8166. Indeed 24.8104·24.8212<24.8166² by the
[limit theorem](rational_limits.md). This conclusion concerns
limits. It does not exclude exceptional finite terms.

## Reproduction

Use the [earlier environment](twisted_trace.md#reproduction).
The three-twist search wrote 35,960,880 bytes and the pair
search wrote 85,179,424 bytes. The integer verifier uses
the original format in the listed order. The old commands
still use the original bounds.
The [rational check](check_sixteenth_attainment.py) bounds
logarithms by the positive atanh series with a geometric tail.
It also checks 21,152 trace transitions and 349,520 paths,
plus 105,120 accepted sample transitions and 5,040 cyclic
sums for the generalized Gram factors at widths 1 through 3.

```sh
OPENBLAS_NUM_THREADS=1 python3 -B fit_kappa.py /tmp/extra.bin --sixteenth
g++ -O3 -std=c++17 -march=native -fopenmp check_kappa.cpp -lgmpxx -lgmp -o /tmp/kappa16
OMP_NUM_THREADS=2 /tmp/kappa16 /tmp/extra.bin --sixteenth
OPENBLAS_NUM_THREADS=1 python3 -B fit_kappa.py /tmp/earlier.bin
OMP_NUM_THREADS=2 /tmp/kappa16 /tmp/earlier.bin --sharpen
OPENBLAS_NUM_THREADS=1 python3 -B fit_kappa.py /tmp/pair.bin --order255
OMP_NUM_THREADS=2 /tmp/kappa16 /tmp/pair.bin --order255
python3 -B check_sixteenth_attainment.py
```
