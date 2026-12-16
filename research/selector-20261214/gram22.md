# One finite graph for every delay from 22 onward

Use the [seven-bit argument](suffix20.md) with **nine**
observed bits. For both signs and every c≥22 we get

    R(2^c±1) ≤ 24.817001.

This proves the last comparison for the
[full eighteenth theorem](full_eighteenth.md).

## From local bounds to a rate

At h=2 take either exact sign, c≥22 and U=L¹²h in the
notation of the [positive comparison](suffix20.md#positive-comparison-with-local-rates).
Normalize P b W to marker b=0 by complementation. Retain
x=s−value(P) as before and let q be the first nine bits
of W, oldest bit of weight 256. This observation always
exists since |W|=c−13. Set

    y ∈ {floor(x/2), floor(x/2)+1},
    r = (2q+d) mod 512,   d ∈ {0,1}.

If q<256 use (y,r) as child. Otherwise reflect to
(1−4096−y,511−r). At c=22 the bit d is appended. For
longer queues it is the old tenth bit of W. The
[graph checker](check_graph22.py) reconstructs both
relations by ungrouped digit transitions and checks
the column shifts separately. This is a graph of
2,098,176 nodes and 8,392,704 arcs.

Find integer costs mᵢ with 10⁶ LU≤mᵢ U at each node
for every ray pair and twist. If positive integer weights
v satisfy mᵢ vⱼ≤24817001 vᵢ on every arc, then

    L(vU) ≤ 24.817001 vU,

by positivity of each pullback. This suffices for
R(2^c±1)≤24.817001 by the [growth argument](signed_difference.md#consequence-for-rates).
The weights can distinguish prefixes of W that have
the same P and marker. In particular the [nine-state obstruction](nine_cycle.md)
requires control of weight changes on replacing the
first 32 bits of W. We impose no such restriction.

## Two recurrences for every prefix

The [local verifier](check_gram22.cpp) uses the
[depth-12 identity](full_sixteenth.md#positivity-at-variable-depths)
at λ=24.817 and λ−1. Call the exact matrix at λ C,
and the difference of the two exact matrices D.
The matrix at λ+t is C+tD by affinity. Use the four
[angular corners](signed_difference.md#controlling-all-suffixes)
of each matrix. For a corner use the [eight lower bounds](alltails.md#one-test-for-all-continuations)
on its normalized trace. Reverse the errors and use a
maximum for the matching upper bound. Both twists are
included. Denote the lower bound for C by f and the bounds
for D by l and u. Require l>0. For that corner it suffices
to take

    m ≥ 24817000 − 10⁶ f / (u if f>0 else l).

Indeed a negative increment multiplies the upper bound
for D and a nonnegative increment multiplies its lower
bound. Maximize over all four corners and 8,256 unordered
ray pairs. The true difference at this rate is positive
semidefinite by affinity in the two angular parameters.
The rounding need not vary monotonically with the rate.

## Integer part of the error budget

Apply the [column error proof](full_sixteenth.md#a-sharper-bound-on-propagated-rounding-errors)
to both runs. Both parent multipliers are below one
after division by 25. The numerator is below
25000000·4·2⁵⁸·22200000 < 2¹⁰⁹. Each run costs
less than 781001 units of 2⁻⁵⁸ through depth 12.
Subtract **before** truncating the corner for D.
In units of 2⁻³⁸, called ticks, the respective entry
errors are bounded by 1+3·781001/2²⁰ < 4 and
1+6·781001/2²⁰ < 6. Thus the normalized trace
errors are below 20 and 30 ticks since the normalized
word has absolute entry sum below five.

Use the [shared integer kernel](corner_schur.hpp)
for the Schur cost s and the transformed rows P,
with the [same size checks](alltails.md#integer-implementation).
Here P denotes the transformed matrix, separate from
the prefix. Its first row is exact for the truncated
corner. Each lower entry incurs less than one tick
in the multiplication by V. This adds at most 2√11
to h and 11 to e in the notation of the eight bounds,
by the column sums below two for the first column
vector and below one for each column of T.
The rounded Schur cost is an upper bound by integer
squaring and is below 2⁴⁷.

## Certified Gram contractions

Write Y=(1,y_A) for the normalized first column at
the observed word A. Let Z be the bottom eleven rows
of the stored P, and b the last eleven entries of its
first row. Use the entrywise inner product to compute

    h² = ⟨ZᵀZ, YYᵀ⟩,
    e² = ⟨(ZᵀZ)₁₁, TTᵀ⟩,
    u² = ⟨bbᵀ, TTᵀ⟩.

Here subscript 11 denotes the lower right block. In
this paragraph u is the norm in the eight bounds.
Count each off-diagonal twice. The seven remaining
first-row dots use normalized first columns for A
with zero, one or two more bits. The [preparation](prepare_gram22.py)
takes entrywise floors at scale 2⁵² for YYᵀ and
the seven columns, and 2⁶¹ for TTᵀ. Before and after
rounding their absolute entry sums are below 4, 2
and 1/512 respectively. All mantissas are at most
2⁵² in magnitude. A [second computation](check_gram_tables.py)
reconstructs all 178,688 floors directly from the
recurrence file using integer inequalities.

Assume IEEE binary64, round to nearest, correctly
rounded square root and ordinary evaluation in the
given order. Fused multiply-add is allowed. Reassociation,
approximate reciprocals and fast math are excluded.
With M=max(1,max |Pᵢⱼ|)<2³⁵ and γₖ=k/(2⁵³−k), the
absolute errors for the stored P are bounded by

| Quantity | Error bound | Below |
|---|---|---|
| h² | 11 M² (4γ₈₉ + 144·2⁻⁵²) | 2⁻³⁹ M² |
| e² | 11 M² (γ₈₉/512 + 121·2⁻⁶¹) | 2⁻⁴⁹ M² |
| u² | M² (γ₈₉/512 + 121·2⁻⁶¹) | 2⁻⁵² M² |
| each first-row dot | M (2γ₁₂ + 12·2⁻⁵²) | 2⁻⁴⁵ M |

Indeed each summand passes through at most 11 roundings
in the inner dot and 78 in the outer one, including
the products. A product of k such relative factors
differs from one by at most γₖ by the geometric
series bound. Apply this to the sum of absolute
products using the rounded entry sums, then add the
exact input floor errors. Doubling is exact.

Clip negative squares to zero. Each root perturbation
is bounded by the square root of the corresponding
absolute error before the final rounding of the root.
The three bounds sum to less than .74·2⁻¹⁹ M.
Use a total allowance **64 + 2⁻¹⁹ M** ticks, subtracted
from each lower bound and added to each upper bound.
It covers the integer errors above and the first-row
and root errors. In detail, the Schur terms are below
2⁴⁰, the roots below 2³⁹ and the first-row dots below
2³⁷. Each remaining rounding, including scaling the
Schur cost and rounding each root, contributes below
2⁻¹⁰ ticks to the result. There are fewer than 64
such contributions even counting all alternatives.
Min and max are nonexpansive in the largest error.

The dots are sums of dyadics with magnitudes well
within binary64 range and grid at least 2⁻⁶¹.
All later sums and differences of the roots, guards,
dots and scaled Schur terms are also in normal range
when nonzero. In particular the subtrahend containing
the guard is at least 64, so a nonzero difference
of magnitude below one has magnitude at least 2⁻⁴⁷.
The rate division has a positive denominator and
cannot overflow. Initialize the running maximum at −10⁶. For a stored maximum with magnitude
below 2²⁴, the product and division error in the
maximizing range is below 2⁻²⁶ by γ₂. More negative
values cannot increase the bound. Adding 2⁻²⁰ before
the final ceiling covers this and the rounding of the
addition. All subsequent weight arithmetic is integral.

## Full verification and obstruction

All 4,098 groups passed, covering 69,290,164,224
combinations of group, unordered ray pair, angular
corner and nine-bit word. Each covers both twists
and every continuation, including the empty one.
The 2,098,176 costs range from 24814813 to 24819538.
The [weight search](fit_suffix_graph.py) takes 39
simultaneous updates from 10¹⁰ at threshold 24817001.
Its largest weight is 10001029566. The independent
checker uses 393,216 transitions at delay 22 and
786,432 for longer queues, each with 256 fillings.
All 8,392,704 inequalities passed with minimum slack
zero. A second direct enumeration found 2,181
zero-slack arcs.

The smaller threshold 24817000, also used as the
**nominal** rate of the local expansion, is impossible
for this cost table. Here is a directed cycle in order,
returning from the last entry to the first.

| x | q | mᵢ |
|---:|---:|---:|
| −127 | 254 | 24816194 |
| −64 | 508 | 24816356 |
| −4064 | 7 | 24817337 |
| −2032 | 15 | 24816501 |
| −1015 | 31 | 24817585 |
| −508 | 63 | 24816439 |
| −254 | 127 | 24818519 |
| −126 | 254 | 24816176 |
| −62 | 508 | 24816300 |
| −4065 | 7 | 24817337 |
| −2033 | 15 | 24816488 |
| −1017 | 31 | 24817619 |
| −509 | 63 | 24816434 |
| −255 | 127 | 24818729 |

The product of the fourteen costs is strictly above
24817000¹⁴. Multiplying the arc inequalities cancels
all positive weights, including real weights. This
proves optimality in integer millionths for these costs
and the maximum-child test only. The obstruction gives
no lower bound on the actual rates. Tighter enclosures
could also change the optimal threshold.

SHA-256 digests for the run below are
`79890ecadb90018900cd8c477fe61bc3764e906bb835da89c943a7ccfe71a863`
for rows22 and
`4f2aed0d1bfe2d658aec5273bf8f99a517554fb627d814f2a86e13aa17f8f22f`
for v22. The local error analysis permits different
rounding choices with and without fused operations.
The obstruction test refers to the resulting particular
table and is separate from the rate bound.

## Reproduction

Use the [signed files](signed_difference.md#reproduction)
and the [Schur checks](weighted_schur.md) first. With
a writable directory d and GCC on x86-64 run

```sh
set -e
python3 -B prepare_gram22.py /tmp/signed.bin > "$d/gram22"
python3 -B check_gram_tables.py /tmp/diff.bin "$d/gram22"
g++ -std=c++17 -O3 -march=native -mprefer-vector-width=512 -fopenmp -fno-math-errno -ffp-contract=fast check_gram22.cpp -o "$d/local22"
for i in 0 1 2 3; do
    lo=$((-4096+1024*i))
    hi=$((lo+1023))
    if [ "$i" = 3 ]; then hi=1; fi
    "$d/local22" /tmp/diff.bin "$d/gram22" "$lo" "$hi" > "$d/part$i" &
done
wait
cat "$d"/part[0123] > "$d/rows22"
python3 -B fit_suffix_graph.py "$d/rows22" "$d/caps22" "$d/v22" --all-tails
python3 -B check_graph22.py "$d/v22" "$d/rows22"
```

A separate [direct test](check_alltails.cpp) computes
the integer recurrence at each indicated local rate,
without the slope estimate or Gram contractions.
Use the executable and tails file from the
[seven-bit reproduction](alltails.md#reproduction).
Run `OMP_NUM_THREADS=1 /tmp/tails /tmp/diff.bin /tmp/tails.txt X Q CAP --nine`
for each row. An undefined-behavior sanitizer build with contraction
disabled reproduced all 512 caps for x=−768. The minima
cover all 33,024 ray corners
per row, with both twists bounded together.

| X | Q | CAP | Minimum ticks |
|---:|---:|---:|---:|
| −4096 | 511 | 24817206 | 8113 |
| −3072 | 63 | 24815793 | 797247 |
| −2048 | 341 | 24816421 | 466920 |
| −1024 | 0 | 24816152 | 613247 |
| −768 | 284 | 24817498 | 93572 |
