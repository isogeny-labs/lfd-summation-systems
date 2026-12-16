# A finite precision bound for the exact centers

Let p be a positive odd integer with R(p)≤25. This includes
every remaining exact center 2^c±1 for c≥16 as well as 127,
255 and 257, by the [first fifteen ranks](fourteenth_slope.md).
For n≥1 let q=2^n and use the [word norms](reverse.md#reduction-to-four-upper-bounds)
W(I)=‖A_I‖_F for n-bit words. Compute the integer

    A_n(p) = Σ ceil(W(I)) ceil(W(J)) W(K)²,
                    I−J−pK ≡ 0 mod q.

Set b=ceil(log₂ p), D=5·2^b and H=2725/16. Then

    L_n(p) = 48·4 A_n(p)/(9 H D 25³) ≤ R(p)^n ≤ 2 A_n(p) = U_n(p).

The resulting interval for log₂ R(p) has width strictly
below **(b+21)/n**. Indeed 2·9·5·H·25³/(4·48)<2²¹.
The cost in precision from the size of p is additive in
its bit length. The number of terms of the direct sum is
still 4^n.

## Three extra digits per join

Write S_n for the same sum with exact norms. Every W is
at least two by the determinant bound W²≥2·2^n.
Thus S_n≤A_n≤9 S_n/4. The upper bound follows from
R(p)^n≤2 S_n. For the lower bound concatenate independent
blocks of n digits from S_n. Keep the J,K words of every
block and use a three-bit guard in each stream between
blocks. Start at target zero.

Suppose the current target is t∈[0,p]. For the three guard
words U,V,X in [0,7] and the next block I,J,K put

    t + pX + V = U + 8s,
    s + J + pK = I′ + q t′,

with U and I′ the remainders. Use I′ in place of I in the
first stream. Both s and t′ are in [0,p], by bounding the
two dividends by 8(p+1)−1 and q(p+1)−1. This is precisely
the target recurrence. We recover every original I from
J,K and recover all guards at their fixed positions.

Uniformly in s we have W(I′)≥W(I)/D. Indeed I′=I+s
modulo q. When n>b, changing the low b digits increments
the upper word by at most one cyclic step. Its Frobenius
norm loses a factor at most √6 by the [neighbor bound](endpoint_limits.md#three-facts-about-the-two-digit-matrices).
The old low product has operator norm at most √2·2^b and
the new one has least singular value at least 1/√2 by
the digit norm and determinant estimates. Thus the total
loss is at most 2√6·2^b<D. When n≤b use the same argument
with n low digits and no upper word.

## Summing the guards

For a new data matrix F and an accumulated matrix P,
normalize a row f of F and a column z of P. Select each
independently with probability proportional to its original
squared norm. For a guard word Y we have

    ‖F A_Y P‖_F² / (‖F‖_F² ‖P‖_F²) = E |f A_Y z|².

The square root of the left side is therefore at least
E |f A_Y z|. Use this linear bound for the first two
streams and the equality for the third. A guard is good
for a given pair if its absolute evaluation is at least
1/√H. At most two of the eight words are bad, by the
[three-bit identity](endpoint_limits.md#three-facts-about-the-two-digit-matrices)
using its exact squared norm bound H in place of 14².

For the first stream F depends on s. Draw one normalized
row for each possible s using the corresponding matrix
A_(I′). Keep its column from the accumulated product
fixed. All selections on different streams are independent.
For any realization of these draws, fix X.
At most two V are bad for J. As V varies, U runs through the eight words once and s takes
at most two consecutive values. For each such s at most
two U are bad for its selected first row and column. Thus
at least two V are good in both streams. This gives
a total contribution at least 2/H from the first two
evaluations for **each** X.

For the third stream retain the full sum of squares.
For unit f,z write a=(f₀z₀,f₀z₁,f₁z₀,f₁z₁). Then
Σ_X |f A_X z|² = aᵀMa with

    M = [108  −40   20  −56]
        [−40   44    8   20]
        [ 20    8   44  −40]
        [−56   20  −40  108].

Add 36(a₀a₃−a₁a₂)=0 and subtract 24‖a‖². The remaining
matrix commutes with reversing the four coordinates.
On the symmetric and antisymmetric subspaces respectively,
in normalized paired coordinates, its blocks are

    [ 46  −20]    [122  −60]
    [−20   10]    [−60   30].

Both have determinant 60 and positive leading entry.
Thus the third sum is at least 24.

Sum and take expectations in this order, bounding the
first data norm below by W(I)/D before counting. The
total weight of all extensions by this block is at least
the current weight times the original data weight times
48/(H D). Iterating over k blocks (no guard before the
first) gives

    S_(kn+3(k−1)) ≥ S_n^k (48/(H D))^(k−1).

Taking roots yields R(p)^(n+3)≥48 S_n/(H D), proving
the stated lower estimate.

## What this can decide

For any nonempty finite list E of exact challengers,
R(127)>max_{p∈E} R(p) holds **if and only if** some n
satisfies L_n(127)>max_{p∈E} U_n(p). Sufficiency follows
by comparison. Necessity follows by simultaneous convergence
of the bounds after taking nth roots. A successful test gives
an exponent separation of at least

    log₂(L_n(127)/max_{p∈E} U_n(p))/n.

A reversed strict comparison can likewise certify a
counterexample. Overlapping intervals do not decide ties.
For 2^c±1 and n≤c the integer mass is identical to that
at 1 by congruence and sign. In particular those widths
cannot prove the desired upper comparison since 2A_n(1)
is at least R(1)^n and R(1)>25.07. This limitation concerns
the present mass test. The [finite models](sixteenth_slope.md)
use different scores.

Run `python3 -B check_center_enclosure.py` to verify the 56
incidences, both quadratic blocks, 988,672 guard examples
including both possible carry groups, the width constant and small mass examples.
These [checks](check_center_enclosure.py) do not evaluate
the interval criterion on the full remaining list.
