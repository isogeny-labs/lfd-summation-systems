# Separate sharp onsets for the two grid classes

Keep [the uniform notation](worst.md). Write G for the maximum onset
among degree-d pivots eventually dividing a grid, and H for the
maximum among those never dividing a grid. Both classes are nonempty.
The [individual onset](exact_depth.md) controls both the price and
the least divisor. In degree one

    G = max(s+1,v₂(Q−1)),    H = s+1.

In degree d≥2 the answer is

    G = max(s+1, J+[d>n and J≥s+2]),
    H = max(s+w, J+w−2+δ−ε),    ε=[d=5 and Q+1 is a power of two],

except that H=s+1 when d=2 and Q−1 is a power of two.

For example, at Q=31, d=5, s=3 the answer is (8,7). The tempting
formula without ε predicts (8,8). The never-grid pivot

    (Z²+3Z−1)(Z−1)³

has prices 3,7,12,15,18,21 for k=5 through 10. It attains H=7.
An orbit of order 2^7 together with the root 1 attains G=8.

## Bounds

For G use the grid proof in [the uniform result](worst.md), keeping
the condition that a delay at J needs an intermediate anchor.
Its binary expansion construction attains G even for large s.

For H the transient bound there applies without the grid term.
Two refinements are needed.

* In degree two, a merger after the start requires distinct nonzero
  roots with identical odd components. This common component is
  rational because Frobenius permutes the pair. If Q−1 is a power
  of two the component is 1, forcing an eventual grid pivot.
* Suppose d=5 and Q+1 is a power of two. Now n=4. A drop at J
  has rank at J−1 at most two by the bound d−n+b in the uniform
  proof. A transient rank at J−2 needs a root of depth at least
  J−1. Such a root has orbit size two or four, and its odd component
  cannot have degree two. If that component has degree four, its
  four conjugates stay distinct forever under squaring and cannot
  meet the remaining rational root. Otherwise the odd component is
  rational. A quadratic orbit at depth J−1 then has a single image
  at J−2. A quartic orbit at depth J has at most two images there,
  since the dyadic components become primitive fourth roots.
  In either case r_(J−2)≤4. Thus this index gives at most J, and
  earlier indices give at most J−3+w=J.

## Never-grid witnesses

Use Z for d=1 and (Z−1)^d for the baseline s+w when d≥2.
In the following cases assume the transient term wins strictly,
so the indicated index exceeds s.

For n≥8, or n=4 with Q+1 not a power of two, use the two orbits
with common odd component of degree n/2 from the uniform construction.
They work whenever the transient term beats s+w, regardless of G.

For n=4 with Q+1 a power of two take a primitive dyadic orbit of
depth J−1 and add d−2 copies of 1. At J−2 the rank is d−1 and
then drops. Its logarithmic delay is w except for d=5, where it is
w−1. The repeated root excludes eventual grid membership.

For n=2 choose a rational odd-order γ, nontrivial in degree two
and equal to 1 in degree three. For Q equal to 1 modulo 4 take
γζ and d−1 copies of γ with ζ primitive of order 2^(J−1) in F_Q.
For Q equal to 3 modulo 4 take the quadratic orbit of γζ with ζ
primitive of order 2^J, adding the zero root in degree three.
In the latter construction the two dyadic images at J−2 are the
two primitive fourth roots interchanged by Frobenius. In both
constructions rank d at J−2 drops at the next index.

## Verification

Run `python3 -B check_classes.py`. It checks 360 class maxima from
58,418 pivots and 8,064 constructed witnesses in 21 odd fields, plus
the F31 example using the original scan. For each witness it verifies
the degree, Frobenius invariance and class. When an earlier depth is
in the domain it checks sharpness by pricing the neighboring depths
directly, enumerating optional orbits for partial grids. The certificate
format extends the [cyclic labels](stage_worst.py) by None for zero.
