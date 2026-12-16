# A prefix comparison cannot separate the exact signs from 127

At h=2 the [two-state obstruction](cycle_obstruction.md)
leaves open whether a sharper lower bound on R(127) would
suffice for the same comparison. A longer cycle and an
independent **upper** comparison at 127 settle this question.

## Statement

Use exactly the symmetrized parent h, gauged transfer L,
128 linear rays and queue convention of the
[signed comparison](signed_difference.md). Fix either
twist, depth d≥0 and queue length c≥d+33. Set U=L^d h
and write the queue as P b W with |P|=d and a single
marker bit b. Let α>0 depend on the carry, P and b.
It may also depend on every bit of W after its first
32 bits. For d≥24 allow arbitrary dependence on the
linear ray pair as well. These functions can be different
at every d, c and twist.

**Theorem.** The pointwise inequality L(αU) ≤ λ αU
on the entire state space implies

    λ > 24.81710 · (1+2·10⁻⁷) > R(127).

Thus even a comparison with the exact rate at 127 would
fail at every fixed depth for sufficiently long queues.
The obstruction also applies to certain weights using
the first 32 bits of W, as specified below. This gives
no lower bound on either actual endpoint rate. In
particular it leaves [rank 18](finite18.md) open.
A different parent, other suffix weights, or d closer
to c may avoid the obstruction.

## Nine classes

Normalize the marker to zero by the usual reflection,
including complementing all bits if b=1. All classes
include both original marker choices. For n=2^d let

    pᵢ(d) = floor(n · 2^(9−i) / 513),  0≤i≤8.

In class i the normalized prefix has low-bit-first
value pᵢ(d). The normalized W begins with Qᵢ, given by
the eleven bits in the table in queue order followed
by 21 zero bits. Its remaining bits are arbitrary.
Set τᵢ=(24816940+tᵢ)/10⁶.

| i | Initial bits | tᵢ |
|---:|:---|---:|
| 0 | 00110100000 | 581 |
| 1 | 00100000000 | −113 |
| 2 | 01110100000 | 239 |
| 3 | 01010000011 | −461 |
| 4 | 00110100000 | 755 |
| 5 | 00010000000 | −84 |
| 6 | 00011111101 | 98 |
| 7 | 00010000011 | 142 |
| 8 | 11011111110 | 331 |

For every such word and carry the form (τᵢ−L)U has
a negative direction at some ray pair. For d≥24 it is
negative definite at every pair. We prove this below.

On a forward step at fixed d the normalized prefix
drops its oldest bit and gains the zero marker. The
new marker is the first bit of Qᵢ. For i<8 the next
prefix is floor(pᵢ(d)/2)=pᵢ₊₁(d). In the last class
renormalization complements the child, giving

    n−1−floor(p₈(d)/2) = p₀(d)

since 513 does not divide n. The formulas include d=0.
Write i+1 cyclically from here on. Let Tᵢ be Qᵢ without
its first bit, complementing the remaining 31 bits if
that first bit was one. Every child has normalized W
starting Tᵢ z for some bit z. The step need not produce
the prescribed word Qᵢ₊₁.

## A necessary change in the weights

In each such child replace the normalized first 32 bits
of W by Qᵢ₊₁, keeping all other indices and the rest
of the word unchanged. Undo normalization to evaluate
α on this replacement. Suppose the new weight is at
most D times the actual child weight, with D≥1. The
hypotheses of the theorem give D=1.

Let aᵢ be the minimum of α in class i, considering
both representations before normalization. This is
a minimum over finite sets. At a minimizing state choose
a ray pair with the negative direction above. For
d<24 the weight is independent of this choice. For
d≥24 every pair works. Each actual child weight is at
least aᵢ₊₁/D by the replacement rule. No replacement
is made in the evaluation of U or LU. By positivity
of U and L, on the chosen direction we have

    λ aᵢ U ≥ L(αU) ≥ (aᵢ₊₁/D) LU > (aᵢ₊₁/D) τᵢ U.

Multiplying around the cycle and cancelling the
positive weights gives

    (λD)⁹ > ∏ᵢ τᵢ > (24.81710 · (1+2·10⁻⁷))⁹.

The last comparison uses integers. Thus even weights
using the whole suffix would need a relative increase
greater than 2·10⁻⁷ under some replacement to reach
24.81710.

For a more explicit family with D=1, view the 32 bits
as a vector over the two-element field. The 18 vectors

    (Tᵢ z) ⊕ Qᵢ₊₁,   i=0,…,8,  z=0,1

span a space of dimension ten by binary elimination.
The weight may depend arbitrarily on the coset modulo
this space, or equivalently on 22 independent invariant
linear combinations. For d≥9 the nine prefix values
are distinct since n≥512 and the smallest two floors
are already distinct at n=512. For n≥1024 consecutive
unrounded values differ by more than one. Hence the
receiving prefix identifies i and one can instead use
the quotient by just the two vectors for that i. They
are independent, permitting 30 invariant combinations
at each receiving prefix. All these statements refer
to the particular subspaces specified here.

## Certificate for the cycle

Use the [same difference recurrence and trace enclosures](cycle_obstruction.md#verifying-the-negative-directions).
At depth zero use the numerator 24816940+tᵢ with
divisor 25000000 for τᵢ/25. The largest numerator
times 4·2⁵⁸·22200000 is less than 2¹⁰⁹. The local
allowance is unchanged, so 20000000 ticks of 2⁻⁵⁸
still cover depth 24.

At each depth d>0, shortening the prefix by one
**at the smaller depth** preserves i, because
floor(pᵢ(d)/2)=pᵢ(d−1). This is distinct from the
cyclic transition at fixed depth. The [generator](check_signed_difference.cpp)
therefore needs only three carries at the previous
level. The [checker](check_nine_cycle.py) verifies
the transitions, the two binary ranks, the product
inequality and the following signed tests. As a separate
check, [direct digit enumeration](check_cycle_seeds.py)
reproduces 216 rows at depths zero and one without
grouping by the prefix index. All 93,312 integer entries
agree.

* At depth 24 all 9·3·8256 = 222,912 forms satisfy
  the strict negative definiteness test using the
  entire 32-bit product and the arbitrary continuation
  enclosure, including both twists and the empty continuation.
* At depths 0 through 23 all 648 class, carry and depth
  combinations have a negative direction at a tested
  pair, using the same enclosure. The search takes every
  41st pair starting at zero and stops at a witness.

For d>24 the shortened prefix keeps the marker and
the 32 specified bits of W. A bit is appended at the
far end. The exact positive transfer with invertible
quadratic substitutions thus propagates strict negative
definiteness by induction. This proves the required claim
for every c≥d+33.

## Independent upper bound at 127

Use the [folded column comparison](sixteenth_slope.md#separating-255-and-257)
with radius 384 and scale S=5·10⁹. Form a candidate by
64 ordinary iterations. There are 64 folded targets,
1,536 rays and 3,820 refined directions. The
[integer verification](check_close.cpp) checks the
positive parent and all 467,079,040 inequalities

    248171 P − 10000 C ≻ 0.

This gives R(127)<24.81710. The bounds
1284·384² S < 2⁶⁰ and 257·384² S² < 2⁹⁰ suffice
for the iteration. Before checked narrowing each
difference entry has magnitude at most
(4·248171+256·10000)384² S < 2⁷². Independent checks
cover 11,460 projections, 512 branches and 25,088
small expanded comparisons.

## Reproduction

Use the [same preparation](cycle_obstruction.md#reproduction)
through generation of the cycle executable and input.
Then run in a Bash shell

```sh
for i in {0..8}; do /tmp/cycle /tmp/diff.bin "$i" > "/tmp/nine$i" || exit 1; done
python3 -B check_cycle_seeds.py /tmp/diff.bin /tmp/nine{0..8}
python3 -B check_nine_cycle.py /tmp/nine{0..8}
g++ -std=c++17 -O3 -ffp-contract=off -march=native -mprefer-vector-width=512 -fopenmp check_close.cpp -o /tmp/close384
OMP_NUM_THREADS=4 /tmp/close384 --upper127fine
```
