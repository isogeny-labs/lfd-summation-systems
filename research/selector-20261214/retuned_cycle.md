# A different local cost table for the fourteen-cycle

The directed cycle in the [nine-bit proof](gram22.md) forces
a threshold strictly above 24.817 for its original table.
On the [retuned 208-ray mesh](retuned208.md) the very same
cycle has a geometric mean of local caps strictly between
24.815902 and 24.815903. Thus this particular necessary
condition now permits the target 24.8161 for comparison
with [129](endpoint129.md). The conclusion concerns the
fourteen inequalities alone. Other cycles can impose larger
thresholds, and a lower bound on the threshold of a table
gives no lower bound on the exact rate. The [full graph check](retuned_graph.md)
finds a stronger obstruction and verifies all arcs at 24.815959.

## Signed parent on 208 rays

Use the [signed test](signed_parent.md), retaining both
12-dimensional word matrices, the two ellipsoids, quadratic
basis, carry range and prefix normalization. Refit the local
table with the retuned rays. There are now 21,736 unordered
pairs and 65,208 local rows. The [positivity check](check_signed_parent.py)
verifies all rows with the same two-sided bounds. On the
two ellipsoids the tests of 4,095 products give block image
bounds .992715 and .992001. The entries used for the
[symmetrized difference](signed_difference.md) obey the
same bounds as before, including a strict parity sum below
.218 at each pair. The [independent projection check](check_retuned_input.py)
uses the coordinate on the square boundary and a binary
search. It verifies 416 projections, 253,305 active weights,
94,471 padding slots and 28,169,856 symmetrized coefficients.

The [local Gram argument](gram22.md#two-recurrences-for-every-prefix)
uses only these bounds, the same depth and the same word
data. In particular the error of each fixed-point recurrence
is still below 781001 units at scale 2⁵⁸. The word and Gram
tables are unchanged, with all 178,688 dyadic floors checked.
The parallel recurrence writes disjoint ray pairs after
the child arrays are complete. In the angular calculation
each thread accumulates its own 512 upper bounds, then the
threads take the componentwise maximum. No dot product is
split between threads. The original binary64 assumptions
and the guard against arithmetic errors still apply.

## What the cycle checks

In the [listed cycle order](check_retuned_cycle.py) the costs
in millionths are

    24815211 24815386 24816211 24815517 24816452 24815371 24817097
    24815198 24815329 24816211 24815501 24816471 24815367 24817307.

The integer checker reconstructs all fourteen arcs and
places the product strictly between 24815902¹⁴ and 24815903¹⁴.
Multiplying the arc inequalities cancels all weights. On the
cycle alone this is sufficient as well, by choosing successive
weights with equality until the last arc.

The [direct test](check_alltails.cpp) reconstructs every
carry and prefix having the specified group index at each
depth. It verifies that they give the same two children and
digit parities for each incoming digit. It evaluates the
needed groups from depth zero upward, retaining just two
layers. It uses a single rate and the [integer tail test](alltails.md)
in place of the two rates and Gram bounds. Each row below
passed 86,944 corner tests covering both twists.

| x | q | Cap in millionths | Minimum ticks |
|---:|---:|---:|---:|
| −255 | 127 | 24817307 | 23173 |
| −254 | 383 | 24814246 | 1652880 |
| −4096 | 103 | 24817149 | 5470 |
| −4000 | 250 | 24815386 | 1070591 |
| −4065 | 63 | 24814496 | 1637346 |

## Reproduction

Use the [nine-bit environment and error checks](gram22.md#reproduction).
The retuned signed fit uses different arrays from the
three-slot trace fit. Two runs gave the same signed file
with SHA-256
`3d43eac80a82c524f24e34b7ce2a2d4ee4fd49d76bc31f788532f6fbaff4c61a`
and prepared file with SHA-256
`7f2d5ddccab16809160c94bab6101ed2b98731f1c1b6da5f23c58dc6a53b3d2b`.
The particular integer costs above refer to those inputs.

```sh
set -e
d=$(mktemp -d)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B fit_signed_queue.py "$d/signed" --retuned208
python3 -B check_signed_parent.py "$d/signed" --retuned208
python3 -B prepare_signed_difference.py "$d/signed" "$d/diff" --retuned208
python3 -B check_retuned_input.py "$d/signed" "$d/diff"
python3 -B prepare_gram22.py "$d/signed" --retuned208 > "$d/gram"
python3 -B check_gram_tables.py "$d/diff" "$d/gram"
g++ -std=c++17 -O3 -march=native -mprefer-vector-width=512 -fopenmp -fno-math-errno -ffp-contract=fast -DRETUNED_208 check_gram22.cpp -o "$d/local"
for x in -4065 -4064 -2033 -2032 -1017 -1015 -509 -508 -255 -254 -127 -126 -64 -62; do
    OMP_NUM_THREADS=3 "$d/local" "$d/diff" "$d/gram" "$x" "$x"
done > "$d/cycle"
python3 -B check_retuned_cycle.py "$d/cycle"
python3 -B prepare_alltails.py "$d/signed" --retuned208 > "$d/tails"
g++ -std=c++17 -O3 -march=native -fopenmp -DRETUNED_208 check_alltails.cpp -o "$d/direct"
for triple in "-255 127 24817307" "-254 383 24814246" "-4096 103 24817149" "-4000 250 24815386" "-4065 63 24814496"; do
    "$d/direct" "$d/diff" "$d/tails" $triple --nine
done
```
