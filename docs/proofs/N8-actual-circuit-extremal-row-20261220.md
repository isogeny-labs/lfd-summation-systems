# N8: actual-curve extremal-row obstruction to crossing circuits

2026-12-20. Written proof, not yet Lean-checked. Extends the N8 counting refinement without replacing the proved global spread estimate. All relations below are polynomial relations over the constants, not arbitrary relations with coefficients in the Frobenius subfield.

## 1. Local geometry and sparse multiplicity

Let E be a nonsingular short Weierstrass curve over K of characteristic zero or odd prime p > 2N, N=2^k, and let R=(t,Y) with tY nonzero. Use the actual functions x=x(P) and z=x(P+R) (changing R to -R is harmless). At O the orders of x and the curve y-coordinate are -2 and -3 respectively. Since
```
 z-t = \frac{((x+t)(xt+a)+2b)-t(x-t)^2-2Yy}{(x-t)^2},
```
the numerator has order -3: the polynomial in x after cancellation of its quadratic term has order at least -2, whereas -2Yy has order -3. The denominator has order -4. Thus ord_O(z-t)=1 and ord_O(z)=0. At the pole of z, the reversed pair has the same properties by translation and replacing R by -R.

Sparse multiplicity lemma. Let h(T) be nonzero with s monomials of distinct nonnegative exponents n_i<N. At t nonzero, ord_t(h) <= s-1. Otherwise the first s powers of the Euler operator T d/dT applied to h all vanish at t (each lowers root multiplicity by at most one). The resulting system has columns (n_i^r c_i t^{n_i}) for 0<=r<s. Vandermonde invertibility holds because the exponents are distinct in K; hence all c_i vanish, a contradiction. This also proves the lemma in characteristic zero. No assumption on the degree of the translated h is needed.

## 2. Extremal-row theorem

For any nonzero constant-coefficient relation
```
 0=f(x,z)=\sum_{a\in A} x^a h_a(z),
```
with exponents in [0,N)^2 and each h_a nonzero, A contains at least two elements: a one-row relation would contradict transcendence of z. Put a_max=max A, a_next=max(A minus {a_max}), delta=a_max-a_next, and let s be the number of monomials in h_{a_max}. Then

    2 delta <= ord_t(h_{a_max}) <= s-1.

Indeed every lower row has order at O at least -2a_next, since z is a unit and each h_a(z) is regular there. The top row equals the negative of their sum, so its order is at least -2a_next. Its order is exactly -2a_max + ord_t(h_{a_max}) by ord_O(z-t)=1. Apply the sparse multiplicity lemma.

Consequences: the extreme row has at least 2 delta+1 monomials, in particular at least three; a circuit of m terms has delta <= (m-2)/2. The same holds for the other coordinate by reversal. The two extreme rows intersect in at most one monomial. If their gaps are delta_x, delta_z, this yields m >= 2(delta_x+delta_z)+1 (one more if their intersection is empty). These are bounds on the extreme gaps, NOT on total coordinate spreads. They apply to every ordinary vanishing support, hence to every constant-field circuit; no Frobenius-subfield circuit statement follows.

## 3. Two wrap-boundary exclusions

Restrict support to wt(a)+wt(b)<=w, with binary digit sum wt. Write A_j=N-2^j for the boundary of the high part. If k-j>w there is no high monomial. If k-j=w, the only possible high monomial is (A_j,0), contradicting the extreme-row theorem if present. Thus the high part is zero for j<=k-w.

For the next cut, assume 2<=w<=k-1 and j=k-w+1 (so j>=2). Every high a has the form A_j+u with 0<=u<2^j and wt(A_j)=w-1. Hence either u=0, or u has one bit and all corresponding b=0. If any positive u occurs, the greatest such a is the top row and has only one monomial, impossible. If any high monomial remains, its first exponent is therefore exactly A_j, and its second exponent is 0 or a single power of two; the top row has s<=k+1 terms.

Every lower row has first exponent at most A_j-2^(j-2). Indeed the lexicographically largest binary integer less than A_j of weight at most w retains the top w-2 one bits, clears bit j, and sets the two highest remaining bits j-1 and j-2. (The prefix is empty if w=2.) The top-gap theorem then forces 2^(j-1)<=s-1<=k. Consequently if 2^(j-1)>k, the high part is zero at this cut as well. This holds for every actual curve relation under the stated assumptions, for either coordinate.

At the conjectured FEI threshold k=4w-4, w>=2, the second-cut exclusion applies: j=3w-3 and 2^(3w-4)>4w-4 for w>=3 (w=2 is not covered). But FEI requires *all* cuts, including those with many spare bits. The preceding argument does not settle these remaining cuts or the stronger Crit_D condition, and does not improve the established global 1/13 written slope.

## 4. Check and formalization boundary

Deterministic integer control: for k=3,...,16 and 2<=w<=k-1, directly enumerate all 0<=a<A_j of weight <=w. In all 105 pairs the maximum equals A_j-2^(j-2); 68 meet 2^(j-1)>k. These controls check only the binary endpoint identity, not the function-field proof.

Proposed Lean decomposition: sparse multiplicity via Euler-operator Vandermonde; local order of companion minus t via the existing actual infinity valuation; top-row order from valuation of a finite sum; binary predecessor formula; then restricted cut theorem. The local geometry uses the non-torsion hypothesis Y != 0 and t != 0. Do not use this for t=0, Y=0, arbitrary Frobenius-subfield coefficients, or a claim that an extremal bound controls interior gaps. Independent mathematical review and kernel verification remain pending.
