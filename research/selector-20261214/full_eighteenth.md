# The eighteenth distinct minimum on the real octave

**Theorem.** At h=2 the sixteenth, seventeenth and
eighteenth distinct minima of the infinite-depth
exponent on [1,2] are attained uniquely at

    257/256,   255/128,   127/64,

respectively. Each gap below applies to **every**
larger exponent. Write R=G·2^(−d) as in the
[direct comparisons](sixteenth_slope.md).

| Rank | Winner | Strict lower bound for the gap in d |
|---:|---|---|
| 16 | 257/256 | log₂(1+2⁻¹²⁸) |
| 17 | 255/128 | log₂(8100000/8099399) |
| 18 | 127/64 | log₂(206006000000/206005925301) |

In particular the predictions of 127/64 and 129/128
for ranks 16 and 17 both fail. The exact finite scores
at widths 12 and 16 are separate quantities. The
[census and tie counts](sixteenth_slope.md) through
8191 are unchanged.

## Proof

Use the [first sixteen](full_sixteenth.md) and the
[seventeenth theorem](full_seventeenth.md). The
[restricted proof](restricted18.md#exhaustion)
already includes every slope except the two exact
families of odd parts 2^c±1 at 22≤c<49130.
For all slopes outside the first seventeen and
127/64, use the following bounds.

* For every exact sign at **all** c≥22 use
  [the nine-bit comparison](gram22.md), giving
  R≤24.817001. This also replaces the weaker
  asymptotic estimate on the two infinite tails.
* At c=20,21 the [common weights](suffix21.md)
  give R≤24.816790.
* The remaining cases in the restricted proof
  have R≤24.8169. These include all other exact
  competitors, the ordinary and delayed residues,
  [nonexact high multipliers](high18.md) and
  irrational real slopes.

These bounds are uniform in the delays. In particular
no sequence among the remaining slopes can approach
the rate of 127/64. The [lower](quartic_grid.md#a-sharper-lower-test)
and [upper](nine_cycle.md#independent-upper-bound-at-127)
comparisons at 127 give

    24.817001 < 206006/8301 < R(127) < 248171/10000.

Thus 127/64 is the sole winner after the first seventeen.
Dividing the lower threshold by 24.817001 gives the
rank-18 ratio in the table. For rank 17 divide the
[lower bound](full_seventeenth.md) 8910/359 for 255
by 248171/10000. The rank-16 gap is unchanged.

## What could prevent an isolated nineteenth value?

Let B be the supremum of R outside the first eighteen
values. There is a nineteenth minimum with finitely
many winners and a uniform positive gap to every larger
exponent **if and only if**

    B > Λ = κ(1).

Indeed B≥R(129)>9703/391>24.8059. Every rational
odd unit p has κ(p)≤B by taking the limit along
p(1−2^c), whose normalized slopes eventually avoid
the finite exclusions. In particular B≥Λ. If B=Λ
the endpoint sequences attain this supremum in the
limit along distinct remaining slopes. This rules out
the three properties holding together, even if many
rates coincide.

Conversely if any of the properties fails, there are
distinct remaining slopes with rates tending to B.
The [limit theorem](rational_limits.md) gives a
subsequence from a fixed family, with

    B = L(p,u) ≤ √(κ(p)κ(u)) ≤ B.

Hence κ(p)=κ(u)=B. By [strict comparison](shifted_cycles.md#strict-comparison-with-the-multiplier-itself)
both coefficients have R>B and must represent excluded
slopes. The [sharper twists](sixteenth_attainment.md#sharper-bounds-away-from-the-endpoints)
give κ<24.8104 for every nonendpoint winner through
rank 17. At 127 use the [one-change test](thirteenth_slope.md)
with finite delay c>8 and w=−127 to get
κ(127)≤24.815307<9703/391 by taking the limit.
Only the endpoint odd part 1 remains. This forces B=Λ.

The [new 208-ray bound](retuned208.md) proves R(129)>Λ.
Consequently the nineteenth minimum exists, with finite
multiplicity and a uniform positive gap. The [next theorem](full_twenty_first.md)
identifies the unique winners at ranks 19–21 and sharpens
the rank-18 gap. The [individual comparisons](endpoint129.md)
prove that 1025/1024 is the unique next winner among
the two exact families after the first eighteen, followed
by 129/128. Hence 129/128 is at best twentieth on the full
octave. This argument leaves the other families open.

Run the commands in the linked proofs and
`python3 -B check_graph22.py "$d/v22" "$d/rows22"`
for the final integer graph, cycle and threshold ratios.
