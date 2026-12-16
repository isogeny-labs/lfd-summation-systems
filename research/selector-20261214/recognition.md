# Which twists work?

This gives a recognition test for [monomial changes of variable](twist.md)
on product grids. Input data are specialized coefficients over the
base splitting field. The method may examine every base point. It
does not require a separate trial for every possible twist.

## Compatibility and a deadline

Fix the retained highest bits in each block. Ignore inactive and
constant fibres. Normalize nonconstant pivots in X before comparison.
Let c_(α,j) denote coefficient j of the monic degree-d pivot at α.
In the monic pivot in Z=χX this coefficient becomes

    χ(α)^(d−j) c_(α,j).

Group the points by their retained coordinates. Within each group
choose a representative β. The degree and support must agree throughout.
For each other point α and each nonzero coefficient below the leading
term, require

    χ((α/β)^(d−j)) = c_(β,j) / c_(α,j).

These conditions suffice by direct substitution, even if the set of
occupied points is irregular.

Optionally require a common scalar at h=2^i. Compute X^h modulo each
pivot by i ordinary modular squarings, starting from X reduced modulo
that pivot. A nonconstant remainder cannot become constant by twisting.
If the remainders are scalars u_α, all zero succeeds and mixed zero
and nonzero fails. Otherwise compare with a **single** reference β
across all groups and append

    χ((α/β)^h) = u_β / u_α.

Indeed the transformed scalar is χ(α)^h u_α. This test concerns
ordinary remainders, before the terminal grid relation is imposed.

## Count and construct solutions

Write the grid as a product of cyclic groups of orders 2^m_j. Take
W=2^m with m at least the largest depth, and use a primitive W-th
root in the splitting extension to index the sites. With no base
bits the only twist is trivial. Each equation χ(g)=u requires u^W=1.
Given cyclic labels, put the labels of g in one matrix row, with
right side the label of u. The unknowns are the exponents of the
base monomial. Solve first modulo W in every coordinate.

In the remaining matrix choose a nonzero entry of smallest 2-adic
valuation. Move it to the diagonal and multiply its row by an odd
unit to make it a power of two p. Every remaining entry is divisible
by p, so invertible row and column additions clear its column and
row. Apply row operations to the right side and retain the column
transformation for a witness. Repeat. Each pivot equation requires
a right side divisible by p and has p solutions. A zero row requires
a zero right side. Each free column contributes W choices. Divide the
result by the product of W/2^m_j over the blocks, since each exponent
can be reduced modulo its own block size with exactly that multiplicity.

For a feasibility test without labels of u one may instead apply
row operations multiplicatively to the field values. At a pivot p
require the transformed value raised to W/p to be 1, and at a zero
row require 1. This follows from cyclicity. The F17 checker uses
the explicit 16-element multiplication table for the nonzero field
elements. No complexity bound on obtaining input data is assumed.

Pairwise feasibility alone fails. On Y⁴=1 over F17 use X+1 at 1
and 4, X−1 at 16, and zero at 13. Each pair of nonconstant sites
admits some twist. Together they would require χ(4)=1 but χ(16)=−1,
contradicting 16=4².

## Minimum cost in one base block

For one block of depth B the solution set, if nonempty, is a
residue class modulo 2^s for some 0≤s≤B. This follows directly
from the diagonal form. Choose its least nonnegative representative.
All other representatives add only high bits. This choice minimizes
every weight of 2^j times the exponent reduced modulo 2^B or modulo
2^(B−b), by bit deletion. It therefore minimizes all twist-dependent
charges in [the replay](check_twist.py) at a fixed b and fixed
number of non-scalar steps.

Try each retained depth b and each deadline i=r,…,k−1, plus an
unconstrained option scored as i=k. For each feasible trial charge
the least representative for i−r non-scalar steps. This is an upper
bound on its actual cost, since after the first scalar all subsequent
remainders are scalars. For a globally cheapest schedule, its true
deadline (or the unconstrained option) is among the trials. At that
deadline the least representative's score cannot exceed the optimum.
Thus the minimum score is exact and attained by its candidate.
The unconstrained option must not require a scalar at N.

Optimality here concerns only the stated script, including charges
on zero rows. It does not apply to arbitrary certificates or to
choosing least-weight solutions for several base blocks.

Run `python3 -B check_recognition.py`. The checker compares 600
recognition and count results with direct substitution, including
132 feasible cases. It tests the incompatible triple above and
checks 24 one-block optima against 345 feasible candidate replays.
