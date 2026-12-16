# A uniform comparison by propagation of positive rows

**Theorem.** At h=2 the sixteenth distinct minimum on
the real octave is attained uniquely at **257/256**.
Every slope a outside the first sixteen satisfies

    d(a) > d(257/256) + log₂(1+2^(−128)).

The new estimate is R(2^c±1)≤24.81912 for every c≥18.
The proof below also establishes a [limitation of this
parent](#a-persistent-obstruction-for-the-same-parent)
at smaller caps.

Work at h=2 with the [positive parent](signed_parent.md)
on 128 rays and the symmetrization, gauges, auxiliary
matrices, normalization and bit order of the [signed
difference](signed_difference.md). We retain the
[direct tests of three-bit words](signed_triples.md).

## Positivity at variable depths

Set λ=24.81912. For a prefix P of length d followed by
a zero bit and a word W, use the matrix triple

    C₀ = (λ H F₀ − B₀ H)/25,
    C(P) = 25^(−d) B_P C₀.

With the ray pair and carry implicit, we have

    tr(J^ε C(P) F_W) = 25^(−d−1) ((λ−L)L^d h)(P 0 W).

For each d=9,…,14, call a row certified if the quadratic
form on the left is positive definite for **both** ε
and **all** |W|≥17−d. The row index consists of the
unordered ray pair and x=s−value(P) in [−2^d,1].
[Complementation](signed_difference.md#the-table-and-the-symmetry)
covers a one in place of the zero when all rows at a
common depth have passed.

Test all rows at d=9. For greater d, use any of the
following two proofs per row.

* Directly check the four angular corners by the
  [three-bit recursion](signed_triples.md#a-suffix-test-with-exact-short-products)
  starting at m=17−d with cost 80. The cap on the recursion
  is 15 splits. An inconclusive corner leaves the row pending.
* Use the certified rows at d−1. Write P=b P′ in queue
  order. For each i,k the digit j and new group y satisfy

      x+1+k−i = 2y+j,   y=s′−value(P′),   j∈{0,1}.

  Thus only floor(x/2) and floor(x/2)+1 occur. The new
  word is P′ 0 W (k xor ε). Its suffix has length at least
  18−d, exactly the minimum required one level down.
  If every contributing child ray pair in these groups
  passed, the exact transfer is a sum of pullbacks of
  positive definite forms with nonnegative coefficients.
  The digit maps are invertible and at least one weight
  is positive. So the new form is positive definite.
  Swapping the two rays swaps i,j and preserves y.

The [program](check_signed_difference.cpp) uses inheritance
first, including even the unused stencil slots in the child
check. It stores certifications separately from rounded
matrices. The implication uses positivity on actual words.
The individual auxiliary entries can have either sign.
Three tagged groups per level suffice. Before using both
children the program checks their tags. The outer loop
enumerates every group at depth 14, where even one pending
row rejects the proof.

## A sharper bound on propagated rounding errors

Retain the [local allowance](signed_difference.md#integer-error-budget)
of 640 ticks in units of 2⁻⁵⁸, including the initial
conversion. The parent factor is now 2481912/2500000.
Its signed numerator is bounded by
2481912·4·2⁵⁸·22200000 < 2¹⁰⁶. The other local
integer bounds are unchanged.

For an error array E of auxiliary matrices of quadratic
forms let M(E) be the maximum over ray pairs, groups and
auxiliary columns j of

    sup_{z≠0} ‖(Eᵢⱼ(z))ᵢ‖₂ / Q(z),
    Q(x,y)=x²+y²−7xy/8.

M bounds each scalar coefficient error. Use the coordinate
axes for the diagonals. For the mixed entry take the
difference of the evaluations at (1,1) and (1,−1) and
divide by four. The two Q values sum to four.
Conversely an entrywise bound of 640 gives M<8000 by
Q(z)≥9‖z‖²/16 and √12·1280·16/9<8000.

Let A₀(x,y)=(x,x−2y) and A₁(x,y)=(y−2x,y). Then

    800 (5.14 Q(z) − Q(A₀z) − Q(A₁z)) = 12x²+2xy+12y² ≥ 0.

Both auxiliary Fₖ have spectral norm below 1.15, by exact
positive pivots of 1.15² I−FₖᵀFₖ. For each k the sum of
exact gauged interpolation weights including division by
25 is below .219. For any fixed z, apply the norm bound
to the column evaluated at Aₖz, then multiply on the left
by Fₖ and sum. Hence each exact step amplifies M by at
most .219·1.15·5.14 < 1.30.

Through depth 14 the local errors therefore contribute

    Δ ≤ 8000 Σ_{i=0}^{14} 1.30^i < 1,338,291 ticks.

At each initial corner use the minimum suffix length three
for the worst-case rounding estimate. In units of 2⁻³⁸
the normalized trace error satisfies

    (3Δ/2²⁰+1)(4+11·1.064) < 76 < 80.

All later costs and the integer bounds on the exact short
products follow from the [ten-step test](signed_triples.md#integer-verification).
The [rational checks](check_deep_bounds.py) include the
two matrix norms and the ungrouped carry transitions.

## Full comparison

The integer run gave the following counts. A direct test
means one row submitted to the corner test. At depths
above nine all other rows inherit positivity.

| Depth | Groups | Groups with direct tests | Direct tests | Scalar visits | Pending |
|---:|---:|---:|---:|---:|---:|
| 9 | 514 | 514 | 4,243,584 | 1,218,575,809 | 17,957 |
| 10 | 1,026 | 184 | 599,637 | 146,604,435 | 5,370 |
| 11 | 2,050 | 70 | 30,641 | 6,131,038 | 1,296 |
| 12 | 4,098 | 10 | 15,443 | 2,918,450 | 0 |
| 13 | 8,194 | 0 | 0 | 0 | 0 |
| 14 | 16,386 | 0 | 0 | 0 | 0 |

Thus already L¹³ h ≺ λ L¹² h at every c≥18. The positive
parent and the [rate argument](signed_difference.md#consequence-for-rates)
give the claimed upper bound for both signs, uniformly in c.
All larger depths retain the inequality by positivity.

## The real octave

Since

    (9605/387)/24.81912 = 120062500/120062493 > 1+10⁻⁸,

the bound excludes every remaining exact center from
rank 16 with an exponent gap greater than log₂(1+10⁻⁸).
On the rest of the octave the [restricted theorem](restricted18.md)
already gives uniqueness and the smaller stated gap,
using the [comparison with 255/128](sixteenth_slope.md#separating-255-and-257).
This argument accounts for every slope, including all
irrationals and both endpoints. The [next comparison](full_seventeenth.md) uses
sharper bounds on selected queue states to settle rank 17.

## A persistent obstruction for the same parent

**Proposition.** At λ≤24.81810 this particular h fails
the pointwise inequality L^(d+1) h ≤ λ L^d h at **every**
d≥0 and c≥max(45,d+31), for both twists.

At λ=24.81810, d=14 and each x in {−14848,−14847},
take W=Q₀ R where Q₀ consists of 001 followed by 27 zeros
in queue order. R is arbitrary, including the empty word.
The [integer test](check_negative14.py) proves that all
16,512 rows have **negative definite** differences.

Here are details of this independent suffix test. Write p
for the product of the 30 integer digit matrices in Q₀,
with their common scale retained. Let A denote the stored
2⁻⁵⁸ ticks of one coefficient of C(P) and B=A p. Put
G=F_R/(F_R)₀₀. By the [product bounds](signed_queue.md#uniform-control-of-the-remaining-word)
and the [Schur estimates](signed_difference.md#controlling-all-suffixes)
the upper-right and lower-left blocks of G have norms
below .26 and .25. Its lower-right block has Frobenius
norm at most .26·.25+3.317=3.382. The entrywise absolute
sum is below 41. Both bounds allow R empty.

After dividing out the positive digit scales, use a
common denominator 2⁵⁸ p₀₀. The numerator of the
normalized trace is enclosed about B₀₀ with radius

    .25 ‖B₀₁‖ + .26 ‖B₁₀‖ + 3.382 ‖B₁₁‖_F
      + 41·1338291·max_j Σᵢ |pᵢⱼ|.

The first three terms are Cauchy–Schwarz on the off-center
blocks of tr(J^ε B G). The last term propagates each entry
error through p and then G. The checker scales the entire
interval by 1000 and rounds all norms upward. For the
three resulting centers a,b,c and radii α,β,γ it checks

    −a−α>0,   −c−γ>0,   (−a−α)(−c−γ) > (|b|+β)².

If x and x+1 have this property then 2x and 2x+1 have it
at the next depth. Their two child groups are exactly
x and x+1. The extra appended bit extends R and preserves
the required prefix. The pullbacks and positive weights
preserve negative definiteness. Induction gives failure
for all d≥14 with c≥d+31. For d<14, success at the
same c≥45 would imply success at depth 14 by positivity
of L. Finally h and all its images are positive definite,
so decreasing λ preserves the obstruction.

This rules out uniform use of this parent at any fixed
depth for these smaller caps. It gives no lower bound on
R(2^c±1). It leaves open comparisons at depths near or
beyond the queue length, other parents and bounds using
more than one step.

## Reproduction

Use the [signed comparison preparation](signed_difference.md#reproduction)
through the generation of `/tmp/diff.bin` from
`/tmp/signed.bin`. On the same little-endian machine run

```sh
export OPENBLAS_NUM_THREADS=1
python3 -B check_deep_bounds.py /tmp/diff.bin
g++ -std=c++17 -O3 -march=native -fopenmp -DSELECTOR_SIXTEENTH check_signed_difference.cpp -o /tmp/deep
OMP_NUM_THREADS=4 /tmp/deep /tmp/diff.bin
OMP_NUM_THREADS=1 /tmp/deep /tmp/diff.bin --sample > /tmp/rows16
python3 -B check_difference_bounds.py --sixteenth /tmp/rows16 /tmp/signed.bin
g++ -std=c++17 -O3 -march=native -fopenmp -DSELECTOR_OBSTRUCTION check_signed_difference.cpp -o /tmp/negative
OMP_NUM_THREADS=1 /tmp/negative /tmp/diff.bin > /tmp/negative.bin
python3 -B check_negative14.py /tmp/negative.bin
```

The full positive run also used GCC's
`-mprefer-vector-width=512`. The sample passed with
undefined-behavior sanitization. The Python checks include
3,145,704 ungrouped branch transitions, 27 exact short
rows and 27 deeper samples at depths 9, 12 and 14.
These samples used 6,496 angular tests and 32,720
individual short traces.
