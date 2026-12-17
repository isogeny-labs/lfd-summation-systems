# Block estimates at the endpoints

Use the [notation and guard inequality](endpoint_limits.md).
The first comparisons use the special form of the two
exact sequences. The last one gives a sufficient test for
all odd multipliers, even when the multiplier varies with
the delay.

## Three digits between rows

For either sign σ=±1 and every m≥1,

    R(1+σ·2^(m+3))^(m+3) ≥ ‖K_m‖₂ / 28⁴,
    (‖K_m‖₂ / 28⁴)^(1/(m+3)) ≤ Λ ≤ ‖K_m‖₂^(1/m).

Put q=2^m. The matrix P(y,x)=C_m(x−y)v_m(x) is similar
to K_m. Start at Y₀=0 and expand paths of P using data
words with difference Y_i−Y_(i−1) modulo q.

For σ=−1 put x_i=Y_i and take incoming carries δ_i=0.
For σ=1 take x_i=Y_i on odd rows, x_i=q−1−Y_i on
even rows, δ₁=0 and δ_i=1 for i≥2. Start at x₀=0.
Then

    x_i + σ x_(i−1) + δ_i ≡ ±(Y_i−Y_(i−1)) mod q.

For the positive sign the extra one cancels the −1 of
the complement. The squared norm weight is invariant under
complement. Exchange I,J on the rows with negative difference.
The total weight of these choices is still the path sum of P.
Write s_i=(x_i+σ x_(i−1)+δ_i−I_i+J_i)/q.

Insert three-bit guards U_i,V_i,B_i in the three streams,
starting at B₀=0. The possible s_i are −1,0,1 for σ=−1
and 0,1,2 for σ=1. Set

    h = 8δ_(i+1)−σ B_(i−1)−s_i,    U_i = V_i + B_i − h.

This is the required carry equation. In both cases
−1≤h≤8. At least three B_i in [0,7] satisfy
|B_i−h|≤3. The [three-bit argument](endpoint_limits.md#three-facts-about-the-two-digit-matrices)
excludes at most two for the x stream at threshold 1/14.
For any remaining choice, at least five V_i keep both
V_i and U_i in [0,7]. At most two fail in each of the
other two streams. Since there is no high padding here,
the factor in the norm inequality (4) improves to 1/28.
This gives the factor 28⁴ per seam without any data
adjustment. The incoming carries are prescribed and the
data can be read back, so no multiplicity factor occurs.
Taking roots as the number of rows grows proves the first
bound.

For the lower estimate on Λ use only σ=−1. Apply the
same construction across t columns as in the [rectangular
argument](endpoint_limits.md#joining-columns-to-bound-the-limit-from-below).
Each incoming carry is zero. The previous guard in the
formula now sits in the row above in the same seam, with
zero at the top. Thus the wide path uses the matrix P
at width N=t(m+3)−3. Taking the root in the number of
rows gives ‖K_N‖₂≥‖K_m‖₂^t / 28^(4(t−1)). Taking N-th
roots and letting t grow proves the second bound.

## An upper estimate on each exact sequence

For either sign,

    R(1+σ·2^m)^m ≤ √3 ‖K_m‖₂.

Let D(t)=Σ_i W_m(i)W_m(i−t) on the integers with zero
extension outside [0,q). Its periodization is C_m.
Use states (x,s) for the previous word and incoming carry
with the three carry values in the table. With y the next
word and t the outgoing carry, the usual splitting at
width m gives the nonnegative transfer

    W_m(x) D(σ x+s+y−qt) W_m(y).

Indeed the current target is σ x+s and the next one is
σ y+t. The weights of adjacent transfers supply v_m(y)
on interior words. The endpoint factor W_m(last)/W_m(0)
is bounded for this fixed m and does not change the rate.

The transfer is F*G, with columns of F and G respectively
equal to the integer translates of W_m by σ x+s and qt−y,
scaled by W_m(x) and W_m(y). At fixed s the Gram matrix
of the first family is dominated entrywise by K_m, since
D≤C_m and D is even. Thus ‖F‖₂²≤3‖K_m‖₂ by summing the
three positive operators on the common output space.
For G*G fix the two word indices. The remaining block in
the carry indices has all row and column sums at most
the corresponding entry of K_m, by summing over all
integer translates by multiples of q. Its norm is at most
that entry. The vector of input block norms then gives
‖G‖₂²≤‖K_m‖₂. This proves the estimate by taking roots.

## A sufficient test uniform in the odd multiplier

Let r=1+2^c w for any odd 2-adic w. For each chosen width
d≤c use q=2^d, a positive function φ on the residues
modulo q and

    ψ(y) = max_{s=0,1,2} φ(y+s),     f_y(x) = v_d(x) C_d(x+y).

Suppose a factor B_d satisfies for every y, every odd h
and every shift θ modulo q,

    Σ_x f_y(x) ψ(θ+h x) ≤ B_d φ(y).                                (1)

Then **for every decomposition** c=d₁+⋯+d_j into tested
widths,

    R(r)^c ≤ ∏ B_(d_i).

To prove this use the [register decomposition](reverse.md#a-single-test-for-arbitrarily-late-differences)
T=s+t+2^c z. Split the c bits of t into successive words
of these widths, low first. Use as a positive multiplier
the product of the ψ values on these words. For one step
of width d remove the lowest word y and append a word
of width d at the high end. Precisely,

    s′=(s+y−I+J+x)/q,    z′=floor((z+w x)/q),
    t′=floor(t/q) + 2^(c−d)((z+w x) mod q).

Division with floor on 2-adic integers denotes removing
the least nonnegative residue before division. For the
unique admissible J the numerator of s′ is between
1−q and 3q−1. Thus s′ stays in {0,1,2}. Substituting
gives qT′=T−I+J+rx.

The multiplier ratio is ψ(z+w x)/ψ(y). Summing over I,J
at fixed x gives f_(s+y)(x). By (1) the total weighted
step is at most B_d φ(s+y)/ψ(y)≤B_d. Frobenius
submultiplicativity bounds the full stream by these
products of word weights. The widths return to their
initial order after c digits. Repeating the comparison
and taking roots removes the fixed initial and terminal
multipliers. This proves the claim for all w at once.

In particular if B_d<λ^d for one width, write c=kd+j
with 0≤j<d. Use k copies of that width and j copies of
the trivial finite test at width one (φ=1). This bounds
all sufficiently late rates **uniformly** below λ.
Testing widths d and d+1 below their respective powers
covers every c≥d(d−1) for d≥2.

The [affine operator argument](affine_perron.md) gives
a submultiplicative version of this test and allows different
widths for different multiplier residues.

## Checking all affine substitutions together

For a real function F on the q residues let E_j(F) be the
sum of squared magnitudes of its unnormalized Fourier
coefficients at characters of exact order 2^j. The map
x↦θ+h x preserves each such energy since h is odd.
Parseval followed by Cauchy–Schwarz within each order
bounds the left side of (1) by

    (1/q) Σ_{j=0}^d √(E_j(f_y) E_j(ψ)).

For integer F all energies are integers. Compute cumulative
energy through order 2^j as

    2^j Σ_{a mod 2^j} (Σ_{x≡a mod 2^j} F(x))²

and difference consecutive values, starting with zero.
Rounding each square root upward gives a rational bound.

## Finite checks and limits

Run `python3 -B check_endpoint_rows.py`. The [checker](check_endpoint_rows.py)
uses W rounded upward to multiples of 10^(−6) for C while
keeping v exact. Use φ(y)=Σ_x f_y(x), raising φ(0) at
width two to one integer unit above the maximum in the
scaled table to keep ψ nonconstant. The following are
upper factors per block, rounded up. The direct column
uses the actual s′ in φ(θ+h x+s′). The next maximizes
the carry independently, as required by (1). Only the
last two columns are used for the uniform concatenation.

| d | Direct | Independent carries | Fourier |
|---:|---:|---:|---:|
| 2 | 3076 | 3080 | 3080 |
| 3 | 85447 | 86221 | 86241 |
| 4 | 2035864 | 2049287 | 2060355 |
| 5 | 53304886 | 53680310 | 53983400 |
| 6 | 1309939652 | 1317726062 | 1328892982 |

The test checks 48 guard intervals, 280,320 register
transitions of mixed widths, 299,584 individual word
branches and 149,792 affine substitutions. It also compares
the Fourier bound with √3 times the Perron root of the
rounded K using positive-vector bounds. These small widths
verify the construction. Their per-digit bounds exceed
3500/141 and do not settle the outstanding comparison.
