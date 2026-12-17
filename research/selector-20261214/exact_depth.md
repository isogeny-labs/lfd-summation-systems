# The first affine depth and all optimal divisors in the tail

Keep [the stage notation](depth.md). Write R for the eventual rank
r_J and L(n)=max(1,ceil(log₂ n)) for positive n. The first depth
below means the smallest K>s from which the cost is affine with slope
R and the least minimizing divisor is constant. In fact the cost alone
has the same first depth. All formulas concern one fixed pivot p.

## Case 1. The pivot never divides a grid polynomial

This includes a zero root, repeated roots, or a root of order with an
odd factor. The answer is

    K = max( s+L(R),  max_{i>s, r_i>R} (i+L(r_i)) ).

Ignore an empty inner maximum. Only i<J need be examined. On this
tail the least minimizing divisor is 1, and the price equals

    P(k) = 1 + Σ_{s<i<k} min(2^(k−i), r_i).

To see where P becomes affine, count the contribution of each rank
level j≥1. The ranks are nonincreasing because each next power
generates a subalgebra of the previous one. With ℓ_j the last i>s
having r_i≥j (infinite for j≤R), the level contributes

    max(0, min(k−L(j), ℓ_j) − s).

Levels above r_(s+1) never occur. The permanent levels agree with
their affine extensions from s+L(R) onwards, and each transient
level becomes constant at ℓ_j+L(j). This gives K as displayed.

It remains to justify that optimizing the divisor does not move the
onset. Suppose k≥s+2 and both signs 1 and −1 occur as images of
grid roots under the power 2^(k−1). The rank at k−1 is at least
three. Indeed the pivot has either a root off this grid, contributing
a different image, or a repeated grid root whose multiplicity is
preserved. The signs merge at the next power, so r_(k−1)>R.
The formula forces K≥k+1. Thus for k≥K at most one sign occurs.
At every intermediate i the grid images consequently occupy at most
m_i=2^(k−1−i) points. The no-omission price wins by the same
subadditivity argument as in [the depth bound](depth.md). For
k=s+1 there is only the terminal charge.

If transient levels occur, K>s+L(R). At K−1 all permanent levels
agree with their affine extensions but some transient level is
short. The optimum is at most P(K−1), strictly below the extrapolated
line. If there are no transient levels, a sign merger is impossible
throughout the domain, so P is always optimal. When K−1 is in the
domain, a permanent level would extrapolate to a negative count there,
while its actual count is zero. Thus the threshold is exact.

## Case 2. The pivot eventually divides a grid polynomial

Let v be the least nonnegative index with p dividing Z^(2^v)−1.
The least divisor is p for k≥v. The exact answer is

    K = max(s+1, v + [v≥s+2 and r_(v−1)>1]).

The bracket is evaluated only when v≥s+2. For k>v every rank fits
its cap m_i and r_i=1 for i≥v. The price is the sum of the intermediate
ranks, with slope 1. At k=v, if v≥s+2 the last images are among
the two signs. Both signs give a strict loss at the cap m_(v−1)=1.
With only one sign, every rank fits already. If there is no intermediate
anchor, the price is zero and agrees with the extrapolation at v=s+1.

For sharpness in the one-sign case with v≥s+2, all roots have exact
order 2^v, so none is on the grid at k=v−1. At this depth every rank
fits its no-omission cap since r_(v−1)=1 and ranks at most double
going backwards. The unit terminal charge places this price one above
the extrapolated line. In the two-sign case, the loss at v itself
already proves sharpness.

## Ties after onset

[Full stabilization](full.md) determines the first depth from which the entire minimizing set is constant and the price is affine.

In Case 2 the minimizer is unique. In Case 1 use [the scan's](scan.md)
optional part S and fixed part F at the requested depth. For k=s+1
every divisor of S is optimal. Otherwise the only possible additional
minimizer is S itself. It occurs exactly when S≠1, F has no grid
roots and the rank of the last intermediate power modulo F is one.

Indeed a nonempty omission contributes one at the last anchor. To
tie a price of at most two there, the remaining part must have rank
one and its single image must differ from the grid image. No grid
factor can remain, including repeated ones. Conversely the stated
condition makes the earlier two ranks individually at most m_i
by backwards doubling. Their image sets are disjoint since they
remain disjoint after powering to the last anchor. Their ranks add
without truncation, so the omission ties throughout.

Run `python3 -B check_exact_depth.py`. The computed onset agreed with
800 complete scan profiles, improving the sufficient cutoff in 410.
Exhaustive enumeration verified 2,015 minimizing sets including 346
ties. The implementation requires an odd prime field. The argument
extends to arbitrary odd finite fields.
