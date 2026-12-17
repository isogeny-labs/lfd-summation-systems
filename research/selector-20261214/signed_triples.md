# A ten-step comparison for both exact signs

**Theorem.** At h=2, for every finite c≥16,

    R(1±2^c) ≤ 248212/10000.

Use the [signed queue](signed_queue.md), the [positive
parent](signed_parent.md) for c≥16 and the [nine-step
proof](signed_difference.md). The new test starts with
a shorter unknown suffix. Its key change is to evaluate
all eight three-bit words directly at difficult rows.
This leaves a suffix of length at least three even after
further splits. Both twists are checked.

## Transfer

Take exactly the same 128-ray mesh, symmetrized integer
candidate h and conjugated operator L as in the [earlier
comparison](signed_difference.md#the-table-and-the-symmetry).
The two sign choices have twist J^ε for ε=0,1. The reflection
still allows the bit after the prefix to be fixed at zero.
Set λ=248212/10000. For every word P 0 W with |P|=10 the
[same difference identity](signed_difference.md#exact-difference-before-rounding)
gives, at each carry and ray pair,

    C₀ = (λ H F₀ − B₀ H)/25,
    C(P) = 25^(−10) B_P C₀,
    tr(J^ε C(P) F_W) = 25^(−11) ((λ−L)L¹⁰ h)(P 0 W).

Here H is the local coefficient table of h and the trace
is taken separately on each of the three quadratic coefficients.
The [prefix grouping](signed_parent.md#grouping-the-remaining-prefixes)
uses x=s−value(P), now −1024≤x≤1. There are 1,026 groups
and 8,256 unordered ray pairs per group. The suffix W has
length at least five because c≥16. Both this lower limit
and the new cap matter in the test.

## A suffix test with exact short products

Use the [four corners and Schur bounds](signed_difference.md#controlling-all-suffixes)
of the earlier proof. Let A be a computed corner matrix
in units of 2^(−38) and h₀ the current absolute error
allowance in the same units. At a node of minimum length m
prove for both twists and **all** words W of length at least m

    tr(J^ε A F_W) > h₀ (F_W)₀₀.

The initial values are m=5 and h₀=32768. Try the same
sufficient bound as before with e(m), in particular
e(3)=1.064, e(4)=.719 and e(5)=.463. If this fails and
m>3, test the two possible first bits, sending A to A F_t
and m to m−1, with rounding as below.

At m=3 and an inconclusive bound proceed as follows.

1. Test the desired inequality directly for all eight words
   of length exactly three, with both twists. Reject if any
   exact comparison fails.
2. Try the sufficient bound at m=4 on this same A. Success
   covers all longer words.
3. Otherwise, write each longer word as t W′. Test both
   A F_t with **m=3** for W′. The explicit length-three
   tests justify keeping this minimum at the child.

More generally the split has child minimum m′=max(3,m−1).
The error allowance at the child is

    ceil(1.023 h₀) + 4 + ceil(11 e(m′)).

Indeed the first term uses the [same normalization ratio](signed_difference.md#integer-error-budget)
for F_t F_W′. The remaining terms cover the entry truncations
on multiplying A by F_t, using the lower bound m′ on |W′|.
The recursion rejects any unresolved node at level 15.
Consequently induction from the leaves proves the test for
unbounded lengths. The recursion never assumes that a test
at a larger level holds without checking it.

## Integer verification

The transfer uses units 2^(−58) and the same local rounding
allowance of 640 ticks, since λ/25 decreases and the candidate
and interpolation are unchanged. In the initial combination
use 248212/250000 for λ/25. The absolute numerator is at most
248212·4·2⁵⁸·22200000<2¹⁰³. The other [signed arithmetic
bounds](signed_difference.md#integer-error-budget) still apply.
At depth ten the accumulated error is

    Δ = 640(4¹¹−1)/3 = 894,784,640 ticks.

After taking a corner and converting to units of 2^(−38),
the normalized trace error is bounded by

    (3Δ/2²⁰ + 1)(4 + 11 e(5)) < 32768.

The allowance stays below 47000 through 15 levels.
Each tested matrix A has entries of magnitude at most 2³⁶.

Let G be the **integer** product of the three auxiliary
matrices at scale S=10⁷, so G/S³ is the actual product.
The checker forms G in signed 128 bits. Its 00 entry is
positive and its largest absolute row sum is at most
21700000³. For ε=0,1 the required test is

    Σᵢⱼ Jᵢᵢ^ε Aᵢⱼ Gⱼᵢ > h₀ G₀₀.

The absolute sum is bounded by 12·2³⁶·21700000³ < 2¹¹³,
and the right side is below 2⁸⁹. The implementation first
tries a sufficient comparison at lower precision. Put

    Tᵢⱼ = trunc(2²² Gⱼᵢ/G₀₀).

Here truncation is toward zero, the numerator is below 2⁹⁶
in magnitude and Σ|Tᵢⱼ|≤43,557,699<2²⁶ on these eight
products. Replace Gⱼᵢ by Tᵢⱼ on the left and the right
side by 2²² h₀ + Σ|Aᵢⱼ|. This is sufficient since each
coefficient changes by less than one unit. The absolute
sum is below 2⁶² and the right side below 2⁴⁴. If this
test is inconclusive, use the full integer products.

## Result

All **8,470,656** rows passed, with 597,536,802 calls to
the scalar suffix test. The deepest split used seven bits.
At this cap a nine-step attempt with the earlier suffix
rule failed. The ten-step attempt without the direct short
products also missed rows. Those failures only concern
sufficient tests.

The resulting inequality L¹¹ h ≺ λ L¹⁰ h gives the claimed
growth bound by the [positive comparison](signed_difference.md#consequence-for-rates).
The original parent is positive for every c≥16. Its ten-step
image is positive as well, since each ray has nonzero images
and both quadratic substitutions are invertible. No passage
to a limit in c is required.

## Reproduction

Use the same candidate file in both verifiers. Begin with
the [product, parent and preparation commands](signed_difference.md#reproduction)
through the preparation of `/tmp/diff.bin`. Then run

```sh
g++ -std=c++17 -O3 -fopenmp -march=native -DSELECTOR_FOURTEENTH check_signed_difference.cpp -o /tmp/diff14
OMP_NUM_THREADS=3 /tmp/diff14 /tmp/diff.bin
OMP_NUM_THREADS=1 /tmp/diff14 /tmp/diff.bin --sample > /tmp/rows14
OPENBLAS_NUM_THREADS=1 python3 -B check_difference_bounds.py --fourteenth /tmp/rows14 /tmp/signed.bin
```

The reported full run also used GCC's `-mprefer-vector-width=512`.
The [independent checks](check_difference_bounds.py) include
16,383 products, all eight normalized transposes, 27 exact
short-prefix comparisons and nine depth-ten samples. The
samples used 882 angular tests and 5,040 individual traces
computed without the truncated transposes. A sample build
with undefined-behavior sanitization passed. The default
nine-step verifier reproduced its previous sample output.
