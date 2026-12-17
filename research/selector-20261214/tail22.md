# Height restrictions on the remaining high deviations

Let B be the rank-22 rate at h=2, δ=1+10⁻⁸ and η=24.815198478.
For any odd 2-adic unit w and c≥6,000,000, suppose

    δ R(1+2^c w) ≥ B.

Then w is rational of height h<2^9099. In fact if T is a
certified lower bound strictly below B with δ²η<T, then

    2^72 h > (T/(δ²η))^c.

The following are sufficient delay cutoffs. In column 1 the
two exact signs w=±1 already give δ R<T. In columns 2 and 3
the displayed hypothesis forces κ(w)>24.815 and κ(w)>24.815207
respectively. The last column rules out the hypothesis for
**every** w. A cutoff includes the indicated delay and every
larger one.

| Witness | Exact signs | κ above 24.815 | κ above 24.815207 | All excluded |
|---|---:|---:|---:|---:|
| [511](isolation22.md#a-witness-after-rank-21) | 2210541 | 644319895 | 4170356832 | 6880778651 |
| [4097](delay12.md) | 892860 | 503618425 | 1485015078 | 2761397400 |

In column 3 the [Gram restriction](height22.md#a-smaller-set-for-testing-failure-of-isolation)
therefore forces the numerator and denominator of w to agree
up to sign modulo 65536 and have distinct absolute values.
The [trace bound](trace22.md#uniform-exclusions) previously
gave 2^34 for arbitrary w. It also covers perturbations of
the other 20 excluded centers. The refinement here uses the
special center 1. No ordering before a cutoff follows from
the test.

## Height of the multiplier

Put M=9104, α=24.8059 and H=165·6.655⁶. Apply the
[three-window estimate](effective_delays.md#three-windows-without-a-rational-center)
at each multiple of eight m from M through c. In the
separated case use the [line count](gram_heights.md#counting-the-possible-displacements)
of 192 instead of 192² for the same open square of possible
sextuple displacements. The pushed sixth energy is thus at
most 192 times the original. This gives

    R(1+2^c w)^(6m) ≤ 9·192^(1/3) H α^(6m) < η^(6m)

because (η/α)^(6M)>54 H. This contradicts the hypothesis.
With no separated width the [successive short vectors](effective_delays.md#consecutive-short-vectors)
give an odd rational a/b of height h<2^(M−5) agreeing with
w modulo 2^m at m=8 floor(c/8). Take b positive.

If w differs from a/b, the [second estimate](three_windows.md)
gives the same inequality with 9·192^(1/3) replaced by
(|a|+4b+1)². Indeed |a|+4b+1<2^(M−2), H<2^24,
(η/α)^(6M)>2^29 and 29m/M>24+2(M−2). This again contradicts
the hypothesis, so w=a/b exactly. For these delays the odd
ratio (b+2^c a)/b has no common factor and height below
2^(c+9100). This bounds the height of the slope at each
such delay even before using the final cutoff.

## Using both Gram bounds

The [two factors](sixteenth_attainment.md#exact-rational-multipliers)
at p=1 use J=|a|+3b−1<4h carries. By the
[unwrapped bound](effective_delays.md#exact-centers-via-the-unwrapped-correlation)
and the [three-bit guard](endpoint_rows.md#three-digits-between-rows),

    R(1+2^c w)^(2c) ≤ J·8·28⁴ κ(w)^(c+3) ‖K_c‖₂,
    ‖K_c‖₂ ≤ 28⁴ κ(1)^(c+3).

Use κ(1)<η and κ(w)≤B<25 by taking limits along
w(1−2^j), which eventually avoid all finite exclusions.
Since 8·28⁸·25⁶<2^70, the hypothesis implies

    (B²/(δ² η κ(w)))^c < 2^72 h < 2^9171.

This proves the height lower bound. For a proposed cap U
on κ(w) the middle columns test

    c log(T²/(δ² η U)) > 9171 log 2.

For the last column instead cancel one B using κ(w)≤B and
test c log(T/(δ² η)) > 9171 log 2. The first column uses
c log(T/(δ η)) > log 7.88 as in the trace proof. The
[checker](check_tail22.py) brackets each logarithm by
rational endpoints and tests the preceding integer as well.
These thresholds are for the stated numerical inequalities.

Run the linked proofs and `python3 -B check_tail22.py`.
