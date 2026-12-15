# Exact prices at arbitrarily large depths

Fix the monic pivot p of degree d≥1 over the odd finite field of size Q.
Keep the [stage model](stages.md) and its starting index s fixed,
with d≤2^s. Write C(k) for the minimum at depth k>s and g(k) for
the least omitted divisor. Let r_i be the dimension of the span of
powers of Z^(2^i) modulo p. Define

    J = v₂(Q²−1)−1 + floor(log₂ d),   w = ceil(log₂ d),
    K = max(J+1, s+1, max(J−1,s)+w).

**Theorem.** For k≥K, C(k)=C(K)+(k−K)r_J and g(k)=g(K). In fact
for every k>J the following formulas hold, with sums over s<i<k.

* If p divides Z^(2^J)−1, then g(k)=p and C(k)=Σ r_i.
* Otherwise g(k)=1 and C(k)=1+Σ min(2^(k−i), r_i).

The law concerns the number of shifts in one restricted model.
Computing a price for large k does not construct a derivation of
that length. The evaluator also does not assume that a pivot is
unchanged when a different underlying problem is supplied.

[The exact onset](exact_depth.md) replaces the sufficient cutoff with
the earliest possible depth and classifies ties. The [sharp uniform bound](worst.md) maximizes it over all pivots of a given degree.

## Why only finitely many ranks matter

In a splitting field a nonzero root of multiplicity e contributes
multiplicity e to its image under a power of two. The derivative
is nonzero there. At zero the multiplicity in the minimal polynomial
is ceil(e/2^i), by direct divisibility. For roots mapping to the same
image take the maximum of the contributions. These facts follow by
testing when a polynomial in Z^(2^i) vanishes modulo each primary
factor. Ranks do not change under scalar extension.

The ratio of two nonzero roots lies in the extension of degree the
least common multiple of their individual degrees. Its degree bound
for this argument is **2-adic**. The exponent of two dividing that
least common multiple is at most floor(log₂ d). For an odd integer
Q and positive n, v₂(Q^n−1) is v₂(Q−1) for odd n and
v₂(Q²−1)−1+v₂(n) for even n, by successive squaring. Therefore a
root ratio of power-of-two order has order at most 2^J. The same
holds for a single root of power-of-two order. All possible collisions
have occurred by J, and 2^J≥d also handles zero. Thus r_i=r_J for
i≥J. Individual residues can keep changing.

## Why the optimization disappears

For k>J all grid roots already satisfy Z^(2^(k−1))=1. Any allowed
omitted divisor g is squarefree, so at anchor 2^i its rank a_i is at
most m_i=2^(k−1−i). Its image values are among the m_i-th roots of
unity. Let b_i be the rank of p/g there. By the rank subadditivity
in [the scan](scan.md), a_i+b_i≥r_i. Hence

    a_i + min(2m_i,b_i) ≥ min(2m_i,r_i).

If the terminal row is nonzero, no omission can improve the price
of g=1. Otherwise g=p uniquely avoids the terminal charge, and its
own ranks are at most m_i. This proves the two formulas, including
empty sums. The proof works at any depth where p has no root of
exact order 2^k.

For I=max(J,s+1) and k≥K, all indices i<I in the sum are uncapped
because k−i≥w. The remaining terms use the constant rank r_J.
In the second case this tail sums min(2^j,r_J) for 1≤j≤k−I.
The next added term is already r_J, proving the claimed slope.

## Reproduction

Run `python3 -B check_depth.py`. The prime-field implementation
[stage_depth.py](stage_depth.py) compares both outputs with the
uncapped scan in 3,531 cases over 400 pivots. Tests include
zero roots, repeated roots, mixed and all-grid inputs and d=1.
Six checks at k=10^100 use separate formulas for Z³, (Z−1)³
and Z−1 over F5, including s=k−5. The prime is a caller assumption.

The evaluator uses the [polynomial scan](polynomial.md) for k≤J and ranks only through J
otherwise. For the constant-rank tail it sums a geometric progression
and a constant part. It never forms 2^k for large k. Integer counts
still require space and arithmetic depending on their bit length.
