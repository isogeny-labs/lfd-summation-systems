# Seven suffix bits suffice at delay 20

**Claim.** At h=2, for both signs,

    R(2²⁰±1) ≤ 24.817 < (206006/8301)/(1+10⁻⁸).

Indeed (206006/8301)/24.817=2482000/2481999. This extends
the [restricted ranking](restricted18.md) by one delay.
The [nine-state obstruction](nine_cycle.md) rules out several
simpler tests on sufficiently long queues. We use an additional
seven bits of state here and verify only length 20.

## Positive comparison with local rates

Use L and the symmetrized signed parent h of the
[signed difference proof](signed_difference.md). Write U=L¹²h.
It is positive definite by positivity of h and the invertible
pullbacks. For a queue P b W in oldest-first order, |P|=12,
normalize by complementing the whole state if b=1, including
carry negation, ray reflection and quadratic diagonal exchange.
Then b=0. In this normalization let

    x = s−value(P),    −4096≤x≤1,
    q = integer represented by W,    0≤q<128.

The oldest bit of P has weight 1. The oldest bit of W has
weight **64** for indexing the word table. Neither convention
changes matrix multiplication order.

For each node i=(x,q) find a rate cᵢ in millionths such that
10⁶ LU ≤ cᵢ U for all 8,256 ray pairs and both twists.
Construct positive integers vᵢ with

    cᵢ vⱼ ≤ 24817000 vᵢ    for each successor j of i.

Then V=vᵢU at node i satisfies LV ≤ 24.817 V. Indeed each
positive summand in LV costs at most the largest child weight
times its contribution to LU. Apply the [same growth argument](signed_difference.md#consequence-for-rates)
to V. There are only finitely many nodes at this delay.

## Successors at fixed depth

Let h₀ be the top bit of q. Before normalizing the child, the
prefix loses its first bit and gains the old marker zero.
For digits i,j,k the new carry minus this new prefix value is

    y=(x+1+k−i−j)/2 ∈ {floor(x/2), floor(x/2)+1}.

The new marker is h₀. Put r=(2q+d) mod 128 for either bit d.
At delay 20 the appended bit d is k xor the twist. Including
both values is sufficient. If h₀=0 take (y,r) as successor.
Otherwise take (1−4096−y,127−r), because complementation changes
the new prefix value p to 4095−p and negates its carry.

The [weight search](fit_suffix_graph.py) starts every entry
at 10¹⁰. Simultaneously raise each vᵢ to the larger of itself
and the ceiling of cᵢ maxⱼ vⱼ / 24817000. We only use a
verified fixed point. A search timeout would be inconclusive.
The [separate graph check](check_suffix_graph.py) uses Python
integers and reconstructs the four arcs per node from individual
carries, prefixes, markers, digits and bit strings. It checks
the inequalities on all 2,098,176 arcs.

All 4,098 groups passed, for 8,661,270,528 combinations
of group, ray pair, word and twist. The 524,544 rates ranged
from 24814351 to 24818783 in millionths. Six simultaneous
updates gave a fixed point with largest weight 10000718460.
The independent check enumerated 393,216 digit transitions
and 512 suffix shifts and validated every requested rate.
The SHA-256 of the concatenated group output was
`046dc5d5cae12334a9273d220fb531f248e2708a12647ecc1dc63ce820221856`.
The full run used the same kernels without the extra cache
tag and sign assertions. A separate traversal checked those
assertions on all four ranges. The final build reproduced groups
−3004 through −3000 byte for byte.

## Computing local rates

For each ray pair use the [depth-12 identity](full_sixteenth.md#positivity-at-variable-depths)

    tr(J^ε C(P) F_W) = 25⁻¹³ (λU−LU)(P 0 W).

This is affine in λ. The [local verifier](check_suffix20.cpp)
computes the three coefficient matrices at λ=24.810000 and
24.824000 using the same grouped recurrence as before. It
checks all 128 words explicitly, dividing each trace by the
positive (0,0) entry of F_W. The two twists take the sum and
difference of the contributions from positive and negative
rows of J.

At each node start at the lower endpoint. When a test fails,
require a pass at the upper endpoint. Bisect in millionths,
keeping a passing upper endpoint until the endpoints differ
by one unit. Continue at the passing rate. Every previously
proved matrix inequality remains valid since U is positive
definite. No monotonicity of a rounded test or optimality of
the final cap is needed.

### Error and integer sizes

At both endpoints the [column error estimate](full_sixteenth.md#a-sharper-bound-on-propagated-rounding-errors)
applies since λ/25≤1. The parent numerator is bounded by
24824000·4·2⁵⁸·22200000 < 2¹⁰⁹. The error of each stored entry
is below Δ=781001 ticks at scale 2⁵⁸ by the bound
8000 Σ_{j=0}^{12} 1.3ʲ < Δ.

The [preparation](prepare_suffix20.py) multiplies each word
exactly and checks that its normalized entrywise absolute sum
is below 4. It transposes the product for the trace and rounds
down at scale 2²⁵. The rounded absolute sum is at most 4·2²⁵
in ticks. Truncate each stored coefficient toward zero at
scale 2³¹. The verifier checks magnitudes below 2²⁵ ticks
and absolute sum below 2²⁸ ticks. Thus every integer dot
product and every partial sum has absolute value at most
2²⁵·4·2²⁵=2⁵². Binary64 computes them exactly. Truncate
toward zero by division by 256 to obtain scale 2⁴⁸.
The resulting error per normalized coefficient is below

    4(Δ/2⁵⁸ + 2⁻³¹) + (2²⁸/2³¹)2⁻²⁵ + 2⁻⁴⁸ < 2⁻²⁷.

For a rate (24810000+t)/10⁶ take the integer blend with
weights (14000−t,t). The error per entry is below 14000·2²¹
ticks of this blend. Subtract twice this from each diagonal
to dominate the symmetric error by its maximum absolute row
sum. Each resulting magnitude is below 14000(2⁴⁴+2·2²¹)<2⁵⁸.
The positive first diagonal and determinant tests therefore
fit in signed 64 and 128 bits respectively.

### A failed local cap

For s=0, value(P)=3000, b=0, q=0, twist one and zero-based
ray pair 5670, the local rate 24.817170 fails even on the
first axis. An [ungrouped recurrence](check_single20.cpp)
uses 82,642 reachable rows and evaluates that rate directly
with the same fixed-point kernels. The [exact word contraction](check_single20.py)
encloses the normalized first coefficient strictly between
−757/10⁹ and −7569/10¹⁰ including propagation error.
The negative value refutes the proposed local inequality.
It gives no lower bound on the growth rate. The final test
uses 24.817193 at this node.

### The same weights fail a sufficient test at delay 21

Suppose we keep these weights, use the first seven suffix
bits to index the same graph and require a single rate per
node for every continuation. For x=−768 and q=71 the weight
is 10000344525. The largest child weight among rows 384,385
(indexed by 4096+y after reflection) and columns 112,113 is
10000293751. Hence the graph requires a local rate below
24.817127 even allowing real rates.

For carry zero, prefix value 768, marker zero, suffix 10001110
in queue order, twist zero, ray pair zero and input (1,−1),
the local inequality already fails at 24.817127. The
ungrouped test uses 121,778 rows. The input combines the
three matrices with coefficients (1,−2,1), so multiply the
entrywise allowance by four. The normalized coefficient is
strictly between −868/10⁹ and −867/10⁹. Decreasing the rate
only worsens this by positivity of U. This rules out extending
the same weights by this maximum-child argument. Other
weights and a comparison that treats the children separately
are outside this particular argument. The stronger obstruction
below also treats the children separately.

### The delay-20 weights themselves fail at every later delay

Keep the exact weights produced at delay 20 and define V=vU with
U=L¹²h as before. At every c≥21 and for both twists, the inequality
LV ≤ 24.817 V fails. This concerns these particular weights and
gives no lower bound on the rate.

Use carry zero, value(P)=256, marker zero, ray pair zero, input
(0,1) and suffix starting 0011000. Then x=−256 and q=24.
The weight at table row 3840, column 24 is 10000123303. Every
possible child is in rows 3968 or 3969 and columns 48 or 49.
All four weights equal 10¹⁰, so LV=10¹⁰ LU at this state even
when evaluating the children separately. The proposed inequality
would imply LU ≤ λ U for

    λ = 24.817307 > 24.817·10000123303/10¹⁰.

The [ungrouped calculation](check_single20.cpp) uses 117,552 rows
at this λ. Let A be its matrix for the second diagonal at scale
2⁵⁸ with entrywise error below Δ=781001 ticks. Put Q=00110000.
For c=21 use suffix Q. For c=22 use 001100010 at twist zero
and 001100001 at twist one. For 23≤c≤36 use Q followed by
c−21 ones. The [checker](check_old_weights.py) verifies negativity
of the trace in every case, allowing Δ times the entrywise
absolute sum of the integer suffix product.

For c≥37 take suffix Q followed by eight ones, an arbitrary
word of length c−37, then eight ones. Let H be the integer
product for Q and the first eight ones, T that for the last
eight, and G the middle product divided by its positive top
left entry. By cyclicity, after removing positive scales the
trace is centered at tr(BG) with B=T J^ε A H. The [same block
bounds](full_sixteenth.md#a-persistent-obstruction-for-the-same-parent)
allow the empty middle word and give the upper bound

    B₀₀ + .25 ‖B₀₁‖ + .26 ‖B₁₀‖ + 3.382 ‖B₁₁‖_F
        + 41 Δ (maxᵢ Σⱼ |Tᵢⱼ|) (maxⱼ Σᵢ |Hᵢⱼ|).

Indeed each entry error in B is bounded by Δ times the two
maximum sums, and the entrywise absolute sum of G is below 41.
The checker verifies a strictly negative bound for both twists.

## Reproduction

Use the [signed preparation](signed_difference.md#reproduction)
to generate /tmp/diff.bin. The main check takes about 2.3 GB
per process. The four ranges may also be run sequentially.

```sh
set -e
export OPENBLAS_NUM_THREADS=1
python3 -B check_deep_bounds.py /tmp/diff.bin
d=$(mktemp -d)
python3 -B prepare_suffix20.py > "$d/words"
g++ -std=c++17 -O3 -march=native -fopenmp check_suffix20.cpp -o "$d/local"
for i in 0 1 2 3; do
    lo=$((-4096+1024*i))
    hi=$((lo+1023))
    if [ "$i" = 3 ]; then hi=1; fi
    "$d/local" /tmp/diff.bin "$d/words" "$lo" "$hi" > "$d/rows$i" &
done
wait
cat "$d"/rows[0123] > "$d/rows"
python3 -B fit_suffix_graph.py "$d/rows" "$d/rates" "$d/v"
python3 -B check_suffix_graph.py "$d/v" --covers "$d/rates"
g++ -std=c++17 -O3 -march=native -fopenmp check_single20.cpp -o "$d/single"
"$d/single" /tmp/diff.bin > "$d/axis"
python3 -B check_single20.py "$d/axis"
"$d/single" /tmp/diff.bin --next > "$d/next"
python3 -B check_single20.py "$d/next" "$d/v"
"$d/single" /tmp/diff.bin --both > "$d/both"
python3 -B check_old_weights.py "$d/both" "$d/v"
```
