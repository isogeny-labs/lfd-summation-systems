# A counterexample to extending the height-4094 winner

At h=2 write R=G·2^(−d) and B for the highest rate outside
the [first 21 ranks](full_twenty_first.md). Then

    B ≥ R(4097) > 24.8152561,
    R(4095) < 24.8152478,    R(511) < 24.8152434.

The [upper test at 511](isolation22.md#a-witness-after-rank-21)
and the lower test below prove that **4097/4096 beats 511/256**
by an exponent gap greater than

    log₂(248152561/248152434) > log₂(1+5·10⁻⁷).

Thus 511/256, the unique rank-22 winner through odd height
4094 starting at height 1025, cannot win at any height from
4097 onward or on the full real octave. The comparison between
4095 and 511 alone remains open at heights 4095 and 4096.

## A unique winner for heights 4097 through 8190

Retain the real irrationals and all rational slopes of reduced
odd height at most N. For every 4097≤N≤8190 the unique
twenty-second minimum is at **4097/4096**. Its exponent gap to
every larger exponent is greater than

    log₂(248152561/248152478) > log₂(1+3·10⁻⁷).

Indeed the [residue proof](classes22.md) gives a cap of
24.815207 on all remaining rates except 511, 4095 and 4097
in this range. Every nonexact high deviation has odd parts
x+y≥65536, and the next exact center is 8191. The three
direct bounds above now give the claim. Both the gcd count
and the [odd-divisor recurrence](check_classes22.py) give
13,592,333 pairs at N=8190.

On the larger region x+y<65536, containing 435,156,651
reduced pairs, only seven candidates for rank 22 remain.
Their odd parts are 4097, 8191, 8193, 16383, 16385, 32767
and 32769. Every possible global winner has signed key 1
modulo 4096 in the [finite models](saturated22.md).
The [new cutoffs](tail22.md) leave 4097, the exact signs
at delays 13 through 892859 and nonexact perturbations
at delays 16 through 2761397399.

## What failure at the next rank would require

The [nonexact comparison](nonexact22.md) now excludes
the obstruction below and proves rank 23 is isolated.

Remove **all** rank-22 winners. They are a finite set by
[isolation](trace22.md). The new supremum is at least R(511)
because the strict comparison leaves 511 available.
If rank 23 fails to exist with finite multiplicity and
a positive gap, the [criterion](isolation22.md) forces
some rank-22 winner u to satisfy κ(u)≥R(511)>24.8152219.
Indeed none of the first 21 has so large a Gram rate.

By the [Gram restriction](height22.md#a-smaller-set-for-testing-failure-of-isolation)
and [height bound](gram_heights.md) at M=9208, the reduced
odd parts x,y of this particular winner must satisfy

    x ≠ y,    x ≡ ±y modulo 65536,    max(x,y) < 2^9203.

Here we keep the prefactor before rounding it up to 2²⁰,
as in the [rational limit proof](rational_limits.md). With
H=165·6.655⁶ the exact check gives

    (24.8152219/24.8059)^(12M) > 27·192·H².

In particular its delay is between 16 and 9203. This conclusion
concerns a possible obstruction. It does not locate the winners
or prove isolation of rank 23 unconditionally.

## Verification at delay 12

Use the [sparse comparison](sparse_endpoint.md) with radius
1260 and the [nested lists](delay12.hpp). There are 1408
fine rays, 136 coarse rays and 3520 refined rays after adding
preimages and removing duplicates. The comparison tests the
symmetric extension on every angular cell. It covers the full
infinite-depth exponent.

| Odd part | Test | Ordinary sweeps | Corrected sweeps | Comparisons | Bound in ten-millionths |
|---:|---|---:|---:|---:|---:|
| 3 | Lower | 64 | 30 | 12,393,920 | >249729680 |
| 15 | Lower | 64 | 30 | 49,575,680 | >248526349 |
| 15 | Upper | 72 | 0 | 7,935,488 | <248526684 |
| 4095 | Upper | 80 | 0 | 2,031,484,928 | <248152478 |
| 4097 | Lower | 80 | 30 | 12,697,571,040 | >248152561 |

### Storage

The [verifier](check_sparse_endpoint.cpp) stores a row for
each folded target. Before a sweep it knows the last target
using each old row from the four child indices in the transfer.
After processing a batch in parallel it releases all rows
whose last use fell in the batch. The barrier comes before
release. No proposal depends on another from the same sweep.

* The lower search keeps double precision rows in batches of
  32 targets. For the new mesh only, store the correction
  entries as single precision. There are at most 2049+33
  double rows and 2049 correction rows for 4097. With
  1408·136 triples per row these arrays occupy under 13.3 GiB.
  Normalize as before to a maximum entry magnitude of 10⁹,
  converting one row at a time to a signed integer row.
* The compact upper search keeps integer proposals. Start
  at 2²⁸ times the identity. Expand the needed rows as
  doubles, perform one ordinary update and round the three
  entries to nearest integers in the default environment.
  Use batches of 16 targets and check the range before
  storing in signed 32 bits. Copy the symmetric overlap and
  use the final integers directly, widening to signed 64 bits
  before any verification arithmetic.

Only the final integer inequalities establish the bounds.
In the upper test 2³¹ is below the previous 4·10⁹ limit.
Both tests retain the [same absolute bounds](sparse_endpoint.md#search-and-verification)
on interpolated parent and image entries, the same difference
scaling and the same determinant tests. The total number of
comparisons uses signed 64-bit counts. The largest flat
correction index is less than 392,358,912.

### Checks and reproduction

The [independent check](check_sparse_delay12.py) rebuilds the
meshes using determinants, checks the last reads against the
unfolded carry equations and compares one synthetic ray pair
at every full target for 511, 513, 4095 and 4097. It checks
36,880 branches with 110,640 scalar evaluations. These are
sample checks of the implementation.

The first sample command rechecks the original mesh. The other two use the new mesh.

```sh
set -e
d=$(mktemp -d)
python3 -B check_sparse_delay12.py
g++ -O3 -std=c++17 -march=native -mprefer-vector-width=512 -fopenmp -ffp-contract=off check_sparse_endpoint.cpp -o "$d/sparse"
export OMP_NUM_THREADS=4
"$d/sparse" --sample
"$d/sparse" --sample12
"$d/sparse" --compact
"$d/sparse" --upper4095
"$d/sparse" --lower4097
```
