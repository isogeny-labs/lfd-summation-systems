# Every delay from 22 on lies below the rate at 129

At h=2, for either sign and every integer c≥22,

    R(2^c±1) ≤ 24.815959,
    (1+10⁻⁸) R(2^c±1) < 119837/4829 < R(129).

The last strict inequality is the [direct lower test](endpoint129.md).
The [trace proof](retuned_cells.md) gives a smaller asymptotic
bound but previously required c≥52380 for this comparison.

## The weighted comparison

Apply the [nine-bit proof](gram22.md) to the [retuned signed
parent](retuned_cycle.md). Write U=L¹²h₀ for its positive iterate,
where h₀ denotes the symmetrized initial table. Complement the
queue if needed to set the marker after the first twelve bits
to zero. Set x equal to the normalized carry minus the value
of the twelve-bit prefix, with the oldest bit least significant.
Let q be the **next nine bits after the marker**, with the
oldest of those bits most significant.

The [local calculation](check_gram22.cpp) bounds
10⁶ LU≤m(x,q) U at all 4,098·512 nodes. These are quadratic
form inequalities. Both twists and every continuation are
covered by the same [eight bounds](alltails.md), with the
[unchanged error allowances](retuned_cycle.md#signed-parent-on-208-rays).
At each node the checks cover 21,736 ray pairs and four
angular corners, giving 182,423,814,144 combinations.
The costs are between 24813833 and 24818336.

Before child normalization take

    y ∈ {floor(x/2), floor(x/2)+1},    r = (2q+d) mod 512.

At c=22 the bit d is appended. For c>22 it is the next old bit.
Include both possibilities. For q<256 use (y,r) as successor.
Otherwise use (1−4096−y,511−r). The [independent graph check](check_retuned_graph.py)
rebuilds the two relations from the ungrouped prefix and
digit choices and checks the column shifts by bit strings.

Put M=24815959. The [weight search](fit_suffix_graph.py) starts
with 10¹⁰ everywhere and takes 39 simultaneous updates. The
largest final weight is 10001032840. Python integer checks
verify all 8,392,704 inequalities

    m(i) v(j) ≤ M v(i)    on arcs i→j.

The minimum slack is zero. At each node bound every positive
pullback in L(vU) by using the largest successor weight.
This gives L(vU)≤(M/10⁶)vU and the claimed rate by the
[signed comparison](signed_difference.md#consequence-for-rates).
The ratio of the lower threshold at 129 to M/10⁶ is exactly
119837000000/119836266011.

## Sharpness for these costs and arcs

The [fourteen-cycle](retuned_cycle.md) alone permits 24815903.
The following nine-cycle forces a higher integer threshold.
Read the last row as pointing back to the first.

| x | q | m(x,q) |
|---:|---:|---:|
| −3141 | 70 | 24816041 |
| −1570 | 140 | 24815702 |
| −785 | 280 | 24816500 |
| −3703 | 462 | 24816251 |
| −2244 | 98 | 24815570 |
| −1122 | 196 | 24815745 |
| −561 | 392 | 24815667 |
| −3815 | 238 | 24816161 |
| −1908 | 476 | 24815994 |

Multiplying cancels the positive weights, even for real weights.
The checker verifies all nine arcs and that the cost product
exceeds 24815958⁹. Thus M is the least integer threshold for
these particular costs under the maximum-successor comparison.
The cycle supplies no lower bound on an actual endpoint rate.

Rechecking all nine displayed triples with the [direct integer
test](retuned_cycle.md#what-the-cycle-checks) gave 782,496
positive corner comparisons. In table order the minimum margins
in ticks were 669926, 805852, 319496, 430030, 966360, 889288,
734381, 597806 and 692216. Use the same direct driver as for
the fourteen-cycle samples, passing each displayed x, q and
cost followed by `--nine`.

## Reproduction

Run the [retuned input and sample checks](retuned_cycle.md#reproduction)
first. Using the same directory, signed input, dyadic table and
executable, run the following with Python assertions enabled.

```sh
set -e
OMP_NUM_THREADS=3 "$d/local" "$d/diff" "$d/gram" -4096 1 > "$d/rows"
python3 -B check_retuned_cycle.py "$d/rows"
python3 -B fit_suffix_graph.py "$d/rows" "$d/caps" "$d/weights" --retuned208 long
python3 -B check_retuned_graph.py "$d/weights" "$d/rows"
```

The local driver flushes a complete line per x. To resume an
interrupted calculation, use the same inputs and binary, discard
any incomplete final line and request only the missing range.
Concatenate the pieces in increasing x order. The graph checker
requires exactly one row per group in that order. It assumes
the local inequalities have been verified by the generating run.

SHA-256 for the complete local table and integer weights respectively

* `5cad1ce029d64296217d1c39c4b187d9b4f44a8e470945c7422d7f3c1bf46d9f`
* `4e18ccf5f263c74a33b2fda1f4aa0e4765f5f24b3c7eadadc2053cbe22343fa0`
