# A two-state obstruction to weighting longer prefixes

At h=2, can the [weighted proof of the seventeenth
minimum](full_seventeenth.md) reach the current lower bound
7321/295 for R(127) by taking more steps or changing the
weights? For the same signed parent and weights based on the
observed prefix the answer is **no**.

## Statement

Use the [symmetrized table](signed_difference.md) h and the
gauged positive operator L on the 128-ray mesh. Fix either
twist, an integer depth d≥0 and a queue of c bits. Set
U = L^d h. Write the queue in order as P b W, with P
of length d and b the next bit. Let α be any strictly
positive scalar function of the carry s, P and b. Allow
different functions at different c, d and twists. It
need not respect reflection symmetry.

**Theorem.** A pointwise comparison L(αU) ≤ λ αU on
all states necessarily has

    λ > √(24.81680 · 24.81711) > 7321/295

in each of the following ranges.

| Depth d | Queue length | Permitted dependence of α in the theorem |
|---|---|---|
| 0–12 | c≥19 | s, P, b |
| 13–23 | c≥d+11 | s, P, b |
| ≥24 | c≥d+21 | s, P, b and the linear ray pair |

In particular every fixed depth fails at the target for
all sufficiently large c. This concerns comparisons of a
specific positive test on the whole state space. It gives
**no lower bound on the true endpoint rate**. Other
parents, weights depending on W and depths close to the
queue length remain possible. The [nine-state cycle](nine_cycle.md) strengthens the
obstruction beyond the actual R(127) for c≥d+33.

## Two prefix values

Set n=2^d. Normalize the marker b to zero by complementing
the word if necessary, negating the carry, reflecting the
linear ray indices and swapping quadratic coordinates.
This is the [symmetry](signed_difference.md#the-table-and-the-symmetry)
of U and LU. It is used to choose witnesses for each
original state, without transforming the weight function.

Take two classes of states, defined by the low-bit-first
value of P after normalization. The last column specifies
a witness prefix for W, in chronological order.

| Class | Prefix value | Threshold τ | Witness |
|---|---:|---:|---|
| A | floor(4n/5) | 24.81680 | 001 followed by 17 zeros |
| B | floor(2n/5) | 24.81711 | 11101111101 followed by 9 zeros |

For any carry in A one can choose W starting with zero
so that (τ−L)U has a strictly negative direction at some
ray pair. In B one can do the same with W starting with
one. For d≥24 the difference is negative definite at
**every** ray pair for the indicated W. The integer
proof is given below. Both classes include both original
marker choices.

Under a forward step at fixed d the normalized prefix
gains the zero marker at its high end and drops the oldest
bit. In A the new marker is zero. In B it is one, so
complement the child to normalize it again. Writing A_d,
B_d for the two prefix values, we have

    floor(A_d/2) = B_d,
    n−1−floor(B_d/2) = A_d.

The identities follow by division by five, since 5 does
not divide n. Thus for the chosen witnesses **every**
child of A belongs to B and conversely. When d=0 both
classes coincide and the child prefix is empty.

## Why no scalar weights work

Let a and b′ be the minima of α in the two classes,
including all representations before normalization. These
minima exist since there are finitely many indices.
At a minimizing index in A use the witness above.
The unobserved W can be chosen freely. At d<24 the
choice of ray pair is also free because α is independent
of the rays. Every child weight is at least b′.
Since U is positive definite and L is positive, evaluation
on the negative direction gives

    λ a U ≥ L(αU) ≥ b′ LU > b′ τ_A U.

The same argument at a minimizing index in B gives
λ b′ > a τ_B. Multiplication proves the first inequality.
The exact product exceeds (7321/295)² by
126276811/435125000000.

## Verifying the negative directions

Use the [signed difference](full_sixteenth.md#positivity-at-variable-depths)
with the threshold of the current class in place of λ.
All three carries are kept separately. The low-bit-first
prefix in a class shortens to the prefix of the **same**
class at depth d−1, since floor(A_d/2)=A_{d−1} and
likewise for B. Thus each computation needs only the
previous layer of three groups. In contrast, the preceding
forward steps between A and B kept d fixed.

The [integer recurrence](check_signed_difference.cpp)
uses the same local costs and the same
[column error bound](full_sixteenth.md#a-sharper-bound-on-propagated-rounding-errors).
The two parent factors have numerators 2481680 and
2481711 with divisor 2500000. Up to depth 24 use

    Δ = 20000000 > 8000 Σ_{i=0}^{24} 1.30^i

ticks of 2⁻⁵⁸. All three carries, both thresholds and
both twists are included.

At depth 24 take all 8,256 pairs per carry. For W starting
with the specified 20 bits use the [arbitrary suffix
enclosure](full_sixteenth.md#a-persistent-obstruction-for-the-same-parent)
with Δ above. Thus if p is the integer product for those
bits, K one computed coefficient matrix and M=Kp, the
trace after removing common positive scales has center
M₀₀ and radius

    .25 ‖M₀₁‖ + .26 ‖M₁₀‖ + 3.382 ‖M₁₁‖_F
      + 41 Δ max_j Σᵢ |pᵢⱼ|.

The [checker](check_cycle_obstruction.py) uses integer
upper square roots and a factor 1000 throughout.
For centers a,b,c and radii r,s,t set u=−a−r, w=−c−t.
It checks u,w>0 and uw>(|b|+s)². All 49,536 rows
passed. This includes the empty remaining suffix.

For any larger d and c≥d+21 use the same 20 initial
bits of W. On shortening to d−1 the child suffix gains a
bit at the end. It still begins with those 20 bits.
The child remains in the same class at the shorter depth.
Positive interpolation and invertible quadratic pullbacks
preserve negative definiteness, proving the assertion by
induction at fixed c.

At depths 0 to 23 it suffices to find one ray pair per
carry for which some direction is negative. Test every
41st pair starting at index zero, stopping at a witness.
It suffices that u>0, w>0 or

    uw < max(0, |b|−s)².

Indeed unless a diagonal is already negative, the product
of the two diagonals is at most uw and the square of the
mixed coefficient is at least the right side.
All 144 shorter-depth cases have such a witness for
arbitrary continuations of the 20 bits.

For the shorter W allowed by the table, truncate the
specified 20 bits to exactly |W|. Test both twists
separately. If G is this integer word product, use the
exact trace against G with twist and charge Δ Σᵢⱼ|Gᵢⱼ|
per coefficient. All 2,568 finite cases passed.

## Reproduction

Use the [signed preparation](signed_difference.md#reproduction)
through generation of `/tmp/diff.bin` and the
[depth and product checks](full_sixteenth.md#reproduction).
Then run

```sh
g++ -std=c++17 -O3 -march=native -fopenmp -DSELECTOR_CYCLE check_signed_difference.cpp -o /tmp/cycle
/tmp/cycle /tmp/diff.bin A > /tmp/cycleA
/tmp/cycle /tmp/diff.bin B > /tmp/cycleB
python3 -B check_cycle_obstruction.py /tmp/cycleA /tmp/cycleB
```
