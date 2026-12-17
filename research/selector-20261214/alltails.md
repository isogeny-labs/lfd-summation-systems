# A local certificate for arbitrarily long tails

At the [first failed node](suffix20.md#the-same-weights-fail-a-sufficient-test-at-delay-21)
x=−768, q=71, use the first seven bits of W for q. For all
|W|≥9, all 8,256 unordered ray pairs and both twists, the
[depth-12 test](suffix20.md#positive-comparison-with-local-rates)
U satisfies

    LU < 24.817800 U.

At the [second failed node](suffix20.md#the-delay-20-weights-themselves-fail-at-every-later-delay)
x=−256, q=24, the same conclusion holds with 24.818000.
Both bounds are local. The [common weights](suffix21.md)
pay for both caps. The [nine-bit verifier](gram22.md)
extends this comparison to every node with new weights.

## One test for all continuations

Use the [four angular corners](signed_difference.md#controlling-all-suffixes).
At each corner write K for the 12 by 12 matrix to be tested,
with blocks a, bᵀ, c, D in the 1+11 split. Write G_W for
the word product divided by its positive top left entry, with
blocks 1, x_Wᵀ, y_W, y_W x_Wᵀ + E_W. The
[endpoint ellipsoids](check_signed_parent.py) give
y_W in U₀ times the unit ball and x_W in V times the
unit ball, where U₀ denotes the column shape and V the
row shape. Both are symmetric and commute with the lower
sign block of J.

Let A be the first nine bits of W. There are four such A
at fixed q. For any continuation B, including the empty word,
block multiplication gives

    y_AB = y_A + E_A y_B/(1+x_Aᵀ y_B).

Take 0 < d ≤ 1−‖x_Aᵀ U₀‖ and T=E_A U₀/d. The
[preparation](prepare_alltails.py) takes d=1 minus the norm
rounded strictly upward in millionths. Thus y_AB lies in
y_A + T times the unit ball, where the sum means translation
of the image ball by y_A. Put

    h = ‖V(c+D y_A)‖,   e = ‖V D T‖_F,
    u = ‖bᵀ T‖,       s = ‖L D R‖_F.

Here L,R are the two [Schur preconditioners](weighted_schur.md),
separate from the queue operator. In tr(J^ε K G_W) the
term using x_W has absolute value at most h+e by the triangle
inequality and commutation with V. The remainder using E_W
costs at most s times the weighted bound. Therefore a lower
bound on the trace for every W beginning with A is the
minimum of these eight expressions, minus h+e.

* For each B of length 0, 1 or 2, use
  a + bᵀ y_AB − β s, with β respectively 3725, 2652 or
  1836 in millionths from the [finite products](check_weighted_schur.py).
* For every |B|≥3 use a + bᵀ y_A − u − .001094 s.

This separates the exact short first columns from the
all-length top-row bound while sharing h,e,s. It avoids
splitting on any final bits or on the twist.

## Integer implementation

One tick is 2⁻³⁸. The [verifier](check_alltails.cpp) uses
the [same recurrence](check_signed_difference.cpp) with
numerator 24817800 or 24818000 and denominator 25000000. The pre-rounding
error is below 781001 ticks of 2⁻⁵⁸ per entry as at delay 20.
The corner combinations have absolute coefficient sum at most
three, so after truncation K has entry errors below four ticks.
For |W|≥9 the absolute entry sum of G_W is below

    (1+√11·.26)(1+√11·.25) + 11·.099 < 5

by the [unweighted estimates](signed_difference.md#controlling-all-suffixes).
Thus using the stored K instead of the exact one costs below
20 ticks in the trace. All remaining bounds concern the stored
K in integer ticks.

The first row of P equals that of K. Each lower row of P is
the corresponding row of V[c,D] truncated toward zero.
The preparation rounds each entry of T and each column
(1,y_AB) down at scale 2³⁴. Every column of the exact T
has absolute sum below one and (1,y_A) below two. Each
stored row of P has absolute sum below 2³⁵. Consequently
an integer dot product divided by 2³⁴ and truncated toward
zero costs below three ticks for the first row, counting
the column rounding and the final division. For lower rows
allow another two ticks at (1,y_A) or one at T for the
rounding of P. The resulting norm allowances are at most
5√11, 4·11, 3√11 for h,e,u respectively. Together with
three ticks for the first-row evaluation and 20 for K,
the total is below the subtracted 128 ticks.

All K entries are checked below 2³⁵ in absolute value.
The product by V at scale 10⁷ fits signed 64 bits by its
row sum bound. Products by the integral Schur matrices
256L,256R stay below 11·18·256²·2³⁵ < 2⁵⁹, including
partial sums. Their squared norm stays below 121·2¹¹⁸
< 2¹²⁵. The dots involving T or first columns use signed
128 bits with absolute sums at most 2⁶⁹ before division,
and the resulting squared norms are below 121·2⁷⁰.
Every square root starts with a floating estimate but
checks the strict upper inequality by integer squaring.

## Reproduction

Use the [signed preparation](signed_difference.md#reproduction)
and [Schur verifier](weighted_schur.md) first, with matching
candidate and recurrence data. Then run

```sh
python3 -B prepare_alltails.py /tmp/signed.bin > /tmp/tails.txt
g++ -std=c++17 -O3 -march=native -fopenmp check_alltails.cpp -o /tmp/tails
OMP_NUM_THREADS=1 /tmp/tails /tmp/diff.bin /tmp/tails.txt -768 71 24817800
OMP_NUM_THREADS=1 /tmp/tails /tmp/diff.bin /tmp/tails.txt -256 24 24818000
```

The 132,096 checks per node gave minima of 498,176 and
877,579 ticks respectively after the allowance. The two
bounds apply at |W|≥9, hence c≥22.
