# Monomial changes of variable with charged coordinate products

Use [the interval mask and cost model](windows.md), with N=2^k,
L=2^r, M=2^B, H=k−r+1 and D=ML. Keep the original coordinates
and budget B+r+1 throughout. Let χ be a base monomial, hence a unit,
and put Z=χX. In the grid algebra **Z^N=χ^N**.

[Recognition](recognition.md) determines compatible twists and optimizes
the charged schedule for one base block.

## Hypothesis and bound

On nonconstant fibres form the monic polynomial P in Z proportional
to q(Y,Z/χ). Assume that P depends only on b retained high bits
of the base as in [the restricted construction](reduced.md).
Inactive and nonzero constant fibres are unrestricted. Let d≥1
be the maximum nonconstant degree, ℓ=max(1,ceil(log₂ d)), and t
the number of anchors h=L,2L,…,N/2 at which the ordinary remainders
of Z^h modulo the P's are not all the same scalar.

For i=0,…,ℓ−1 split the reduced base monomial χ^(2^i)=ν_i ψ_i
into its retained and omitted bit parts. Write w_i for the binary
weight of ψ_i, and put

    J = Σ_{i<ℓ} 2^ceil(i/2) w_i.

**Claim.** Every supported f in (q) admits a derivation costing

    O(H + √(HD) + t(√(2^b d) + J))

coordinate products. With a positive active fraction this matches
the worst-target lower bound whenever the last term is O(H+√(HD)).
The coefficients and linear combinations are free in this model.
In particular J=O(wt(χ)√d) since squaring a base monomial just
shifts its bits and may drop some.

For example take one base block, χ=Y and q=(YX−1)^2. The monic X
coefficient of degree one is −2/Y and distinguishes every base point
in odd characteristic. No proper high-bit suffix suffices in X.
In Z, b=0 and d=2. The repeated root prevents a scalar shortcut, yet
the bound matches for every depth, even when H is much larger than M.

[Column propagation](columns.md) removes the twist-weight dependence
for a common transformed polynomial of bounded degree.

## Derive the twisted rows in the original algebra

Use the [ordinary X proof](windows.md) as a reference. On a nonconstant
fibre write R_h for the ordinary X remainder and W_h=X^h−R_h, imposing
the cyclic relation only after division. Denote the Z remainder by T_h.
Then

    T_h(χX) = χ^h R_h(X),      V_h = χ^h W_h.

Indeed, substitute Z/χ in the ordinary division identity and multiply
by χ^h. The remainder still has degree below the pivot. Keep V_h and
P(χX) zero off the nonconstant fibres. From q obtain the following
three rows by full low batches as in the restricted proof.

* The constant-fibre indicator E₀ is a base multiple of q.
* P(χX) is q divided on each nonconstant fibre by the leading
  coefficient of q(Y,Z/χ).
* V_L uses the ordinary nonconstant initial quotient scaled by χ^L.

For each anchor save V_h+Z^h E₀ and compute

    V_(2h) = Z^h V_h + T_h(Z) V_h + A_h(Z) P(Z),
    A_h = (T_h²−T_(2h))/P.

Here P and the multipliers on the right are evaluated at Z=χX.
The identity follows by cancellation on each nonconstant fibre.
The multipliers depend only on the retained point and have degree
below 2^ℓ. Extend them by zero on retained points without a nonconstant
fibre. When T_h is a common scalar, A_h is zero and the correction
is free. All interpolation choices commute with Galois conjugation.

At the wrap save V_N+χ^N E₀. This equals χ^N U for the ordinary
terminal row U of the full active set. Thus in the final full batch
use χ^(−h) F_h on the saved anchors and scale the ordinary terminal
multiplier by χ^(−N). The ordinary correction on q is unchanged.
These are changes to free coefficients. In particular there is no
need to divide a derived row by a base monomial.

## Charge the change of variable

Implement each high Z^h multiplication by the bits of χ^h first,
then the X bit h. The X weight of each source is at most r. The
extra cost including the constant part at wrap is

    2 Σ_{i=r}^{k−1} wt(χ^(2^i)) + wt(χ^N).

This is O(B²) since all bits disappear by i=B, hence O(√D).

For the two low multipliers, absorb the product of ν_i for the set
bits of each exponent j into its coefficient function. That product
still uses only retained coordinates, since high suffix monomials
form a subgroup. The remaining operator for bit i is ψ_i X^(2^i).
Perform the base shifts first. Until the last X bit, every partial
low X exponent is at most L−2. As in the low multiplication lemma,
both the shifted remainder and the shifted anchor have X weight
at most r. Every intermediate base shift is therefore legal even
with dense base dependence.

Set n=b+ℓ. Take floor(n/2) table bits, with odd-indexed low X bits
first in increasing order. Use the rest for folding, ending with
even-indexed X bits in decreasing order down to i=0. Fill the open
positions with retained base bits. For odd i=2j+1 there are 2·2^j
uses in the two tables. For even i=2j there are 2^j uses in the
folds. Thus the extra cost is exactly J per non-scalar step, above
the usual O(√(2^b d)) cost. The initial and final full batches use
ordinary X operations. This proves the claim.

## Why the wrap matters

Over F17 take Y^16=X^8=1 and q=YX−1. At Y=3 the value of Y^8 is
−1. The base indicator E₃ belongs to (q), since multiplying q by
E₃ times the sum of (YX)^j for 0≤j<8 gives −2E₃. Imposing Z^8=1
would instead give zero terminal remainder difference at Z=1 and
incorrectly rule out this target.

Run `python3 -B check_twist.py`. The 66 scripts include 18 with
nontrivial wrap and charge 7,402 products, with 100 non-scalar
doublings. The separate indicator witness uses 58 products. The
checker verifies the wrapped row and the final target in the original
coordinates, and rejects the untwisted zero-bit hypothesis for the
witness.
