# A finite candidate set on the full real octave

**Theorem.** At h=2 the sixteenth, seventeenth and
eighteenth distinct minima all exist. Each is attained
only by finitely many rational slopes. Each has a positive
gap to all larger exponents.

The following list of odd parts suffices to determine all
three ranks, including ties. Divide each odd part by the
unique power of two that puts it in (1,2).

    257, 255, 127,
    2^c−1 and 2^c+1 for 22≤c<49130.

There are 98,219 entries and no duplicates. The
[uniform signed comparison](full_sixteenth.md) now
identifies 257/256 as the unique winner of this list.
The [mixed comparison](full_seventeenth.md) then
places 255/128 uniquely at rank 17. The [full eighteenth theorem](full_eighteenth.md)
now selects 127/64 uniquely from the final 98,217 candidates.

## Exhaustion and gaps

Write δ=1+10⁻⁸ and T=206006/8301. By the
[restricted ranking](restricted18.md), the [endpoint bound](affine_cells.md)
and the [two-delay tests](high18.md), every slope outside
the first fifteen ranks and the displayed list has

    δ R(r) < T < R(127) < R(255) < R(257).

Indeed the nonexact and other finite comparisons use
24.8169 or less, including [both delays 20 and 21](suffix21.md).
This cap is below T/δ. The longer exact
sequences use the endpoint bound directly. All the
rational slopes in the list are outside the first
fifteen by their odd parts. Equal normalized slopes
would require the ratio of two odd integers to be a
power of two, forcing equality. The nearest two consecutive
powers in the new range differ by more than two, so
the listed odd integers are distinct.

In particular the list has at least three distinct rates
above T. Its three largest distinct rates give exactly the
required ranks on the full octave. Every minimizing tie
must occur inside the list. The gap in exponent to every
unlisted slope of larger exponent is greater than log₂ δ.
For each rank the remaining competitors of larger exponent
inside the list form a finite set. Its minimum positive
difference, if the set is nonempty, gives a gap together
with log₂ δ. This argument proves positivity without a
numerical lower bound on the differences within the list.

## Smaller lists for the earlier ranks

The thresholds above can be separated by rank. Write
η=24.8162930378. For each row below, use every exact center
2^c±1 with 22≤c<C and only the named smaller odd parts.

| Through rank | Smaller odd parts | Threshold T | C | List size |
|---:|---|---:|---:|---:|
| 16 | 257 | 9605/387 | 12,452 | 24,861 |
| 17 | 257, 255 | 9927/400 | 29,181 | 58,320 |
| 18 | 257, 255, 127 | 206006/8301 | 49,130 | 98,219 |

The smaller odd parts in a row already supply the required
number of distinct rates above its threshold by the
[direct comparisons](sixteenth_slope.md). For the first
two rows the omitted smaller odd parts lie strictly below
the corresponding threshold. In each row the
[integer checks](check_affine_rates.py) give

    (C−1) log(T/(δ η)) < log(4.132525) < C log(T/(δ η)).

Thus δ R(2^c±1)<T for c≥C. The strict comparisons on the
left only concern the sufficiency of the boundary estimate.
They give no counterexamples at C−1. The list size is twice
(C−22) plus the number of smaller odd parts.

## Accumulation and twists

For any sequence of distinct slopes on the octave,

    limsup R ≤ 24.8169.

After discarding a finite set, only the exact endpoint
tails might exceed this cap. Along any infinite subsequence
of those tails, c tends to infinity and both signs have
the same limit κ(1)<24.8162930378. Thus the bound follows
even though the individual tail comparison used T/δ.

Consequently κ(p)≤24.8169 for every rational odd unit p.
Use the [limit formula](rational_limits.md) for p(1−2^j).
The normalized slopes are distinct, since the odd parts
2^j−1 have pairwise ratios which are not powers of two.
This excludes the earlier hypothetical obstructions to
attainment at ranks 17 and 18.

## The last finite comparison

Let E be the exact centers in the list, excluding 257,255,127.
These three are the unique winners in that order if and
only if max_{p∈E} R(p)<R(127). By the
[integer enclosure](center_enclosure.md) this is equivalent
to the existence of one width n with

    max_{p∈E} U_n(p) < L_n(127).

At every width the uncertainty in each log₂ rate is
less than 17712/n since b≤49130, using the stronger
bound (25+9b/25)/n. This establishes a
finite-witness criterion for the strict conjecture. It
does not give a practical bound on the required width
or exclude equality. A reversed strict comparison at a
single center refutes the conjecture. The [nine-bit test](gram22.md) instead
settles the last comparison simultaneously over all delays
from 22 onward, including the entire finite list.
