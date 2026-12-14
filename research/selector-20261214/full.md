# Stabilizing the entire minimizing set

For one pivot let T be the first depth from which both the affine
price law and the **set of all minimizing omitted divisors** hold
unchanged, with the price increasing by the eventual slope. Write
K for the [least-divisor onset](exact_depth.md). Then T≥K, and the
inequality can be strict even when the price is affine throughout.

An eventual grid pivot has T=K. Otherwise write D for the monic
product of all distinct irreducible factors of p whose roots have
power-of-two order. It is the grid gcd at J. Let R=r_J.

* Suppose R=2, D≠1 and gcd(D,p/D)=1. Let v be the first index with
  D dividing Z^(2^v)−1. Put T=max(K,v), then increase T by one
  if T=s+1 and D is reducible. The final set is {1,D}.
* Otherwise T=K, increased by one only if K=s+1 and the optional
  part S at K is nonconstant. The final set is {1}.

## Proof

Consider k≥max(K,s+2). If D=1 there can be no tie. With D≠1
a never-grid pivot has R≥2. Either a root outside D contributes
another eventual image or a repeated factor contributes multiplicity.
Thus r_(k−1)=R, since a larger rank would be transient and at least
three, forcing K≥k+1. This argument needs the hypothesis D≠1.
Over F7 the pivot Z²+Z+3 at s=1 has K=3 and ranks 2,2,2,1,1.

All roots of D therefore have the same image at k−1, since they
eventually coalesce and there are no further rank losses. Either
all of D is on the k-grid or none of it is. Once present, it gives
a tie exactly when all its factors are simple and the remaining
part has rank one at k−1, by the [tail criterion](exact_depth.md).
In the simple case the two parts have disjoint images there, so this
rank condition is precisely R=2. This proves the result for all
nonterminal depths in the affine tail.

At K=s+1 every divisor of the current optional part is optimal.
Equality with a final singleton requires that part to be 1. Equality
with {1,D} requires D to have arrived and to be irreducible. When
v>K the terminal set cannot already contain D. These tests give
exactly the stated corrections.

[DepthLaw.full_onset](stage_depth.py) tests irreducibility here
without factoring. If v=0 then D=Z−1. Otherwise all roots must
have order 2^v, equivalent to the minimal polynomial at v−1 being
X+1. In that case every orbit has degree ord_(2^v)(Q), which equals
1 for v≤v₂(Q−1) and 2^max(1,v−c) otherwise by the valuation formula
in [the uniform proof](worst.md). One orbit is equivalent to D
having that degree.

[The delay spectrum](gap.md) classifies all possible T−K and counts the pivots with each pair separated by at least two depths.

## Sharp worst cases

The grid maximum stays G from [the class theorem](classes.md).
So does the never-grid maximum H except in degree two, where it is

    max(H, v₂(Q−1)).

Indeed for d≥3 the formula for H already covers both J and s+2.
The possible corrections above cannot exceed those bounds. For d=1
the never-grid pivot has no grid roots. In degree two a simple grid
root in a never-grid pivot must be rational and its partner must be
zero or of order with a nontrivial odd part. The tie then starts
at the first depth in the domain containing that root, even at the
terminal-only depth. A repeated grid root gives no tie. Taking
Z(Z−ζ) with ζ of maximal dyadic order in F_Q attains the added term
whenever it wins. Since G covers this term, the overall sharp maximum
[W](worst.md) is unchanged in every degree.

For example over F65537 take ζ=3, of order 2^16, with s=1.
K=2 and T=16. The price is 1+2(k−2) throughout, but Z−3 first
ties with 1 at k=16.

Run `python3 -B check_full.py` for 2,940 profiles in four prime
fields and 6,088 comparisons of exhaustive minimizer sets with the
eventual set. In 163 profiles T>K. Additional checks exercise three
delayed ties and the irreducible versus split terminal distinction.
