# Growth of the parity constants near weight one

Keep [the parity constants](weighted.md), with fixed odd Q and
h=2^(v₂(Q²−1)−3). Use the coefficient norm
‖F‖_r=Σ_n |[z^n]F| r^n, allowing Laurent series when specified.
Set

    B_k(z)=∏_{0≤j<k}(1−z^(2^j))^h,    S_k=‖B_k‖_1,
    λ_h=inf_{k≥1} S_k^(1/k),           α=log₂ λ_h.

**Theorem.** For either parity ε, as W decreases to one,

    C_ε(W) ≍_Q (W−1)^(−α),     (√3)^h ≤ λ_h ≤ 2^h.

The comparison means upper and lower bounds by positive constants.
It does not assert a limit for the rescaled constant. For h=1
unique binary expansion gives S_k=2^k exactly, hence α=1.

## Polynomial sections

On the h-dimensional space of real polynomials of degree below h,
define linear operators A_0,A_1 by

    (1−z)^h p(z)=(A_0 p)(z²)+z(A_1 p)(z²).

These operators have no common nonzero proper invariant subspace.
Indeed suppose U is invariant of dimension m. The space
U(z²) ⊕ zU(z²) has dimension 2m and contains (1−z)^h U(z).
Its image modulo (z−1)^h has dimension at most m. Use the local
coordinate t=z²−1, with z the truncated square root of 1+t at 1.
The image is V+√(1+t)V, where V consists of the polynomials
p(1+t) for p in U modulo t^h. This V already has dimension m.
Hence V is stable under the square root, and therefore under t.
As an ideal of the truncated polynomial ring it equals (t^(h−m)).
If 0<m<h then all of U vanishes at 1 and U contains (z−1)^(h−m).
Every member of the doubled space then vanishes at −1. Its member
(1−z)^h (z−1)^(h−m) contradicts this.

For a length-k binary word v let A_v be the corresponding product
of sections. Splitting by residues modulo 2^k repeatedly gives

    P_k(p) := ‖p B_k‖_1 = Σ_{|v|=k} ‖A_v p‖_1.

The orbit of any unit vector p under words of length below h
spans the space, since a plateau in successive spans would give
an invariant subspace. Express 1 as a linear combination of those
vectors. The coefficients can be bounded uniformly in p by solving
on a nonsingular minor locally and covering the compact unit sphere.
Thus for a constant C depending only on h,

    S_k ≤ C Σ_{i<h} P_(k+i)(p) ≤ C P_k(p) Σ_{i<h} S_i.

The second inequality splits the binary product after k terms.
Consequently c S_k ‖p‖_1 ≤ P_k(p) ≤ S_k ‖p‖_1 with c>0.
Applying this to the length-l sections of 1 gives

    c S_k S_l ≤ S_(k+l) ≤ S_k S_l.

Subadditivity of log S_k gives the root limit λ_h. Iterating
the lower inequality at multiples of k gives S_k≤λ_h^k/c.
The opposite bound follows from the infimum. Evaluating B_k at
a primitive cube root gives the stated lower bound on λ_h. The
upper bound follows by multiplying coefficient norms.

## The infinite product and analytic multipliers

Let B be the infinite product in the open disk. For r approaching
one from below choose D=2^k with 1≤−D log r<2. Then

    ‖B‖_r ≍ S_k ≍ (1−r)^(−α).

Indeed B(z)=B_k(z)B(z^D), and both B and 1/B have bounded norms
at r^D≤exp(−1). Also r^deg(B_k)≥exp(−2h).

For every nonzero function g holomorphic on an annulus about the
unit circle one has ‖gB‖_r ≍ ‖B‖_r. The upper bound follows by
multiplication. For the lower bound now choose a **fixed** D=2^k
with D/2 exceeding the number of zeros of g on the unit circle.
Write

    g(z)B_k(z)=Σ_{0≤a<D} z^a L_a(z^D).

The sections are holomorphic in an annulus about the circle and
have no common zero on it. Otherwise all D roots of some unit
complex number would annihilate gB_k. At most D/2 can annihilate
B_k since those must satisfy z^(D/2)=1. Put
L_a^*(y)=conj(L_a(1/conj y)). On a smaller annulus the functions

    M_a=L_a^* / Σ_b L_b L_b^*

are holomorphic with uniformly bounded coefficient norms near the
circle and Σ M_a L_a=1. This gives

    ‖B‖_(r^D) ≤ C Σ_a ‖L_a B‖_(r^D) ≤ C' ‖gB‖_r

by disjoint residue classes. Since ‖B‖_r≤S_k ‖B‖_(r^D), this
proves the assertion.

Finally write the ε part of S(w) from [the Laurent formula](weighted.md)
as w^ε G_ε(w²). Both G_ε are nonzero and analytic on a unit annulus.
With g(z)=(1−z)^h G_ε(z) the parity constant is precisely
W^(−ε/2) ‖gB‖_(1/W) for W sufficiently close to one. This proves
the theorem.

## Finite enclosures

Let L_k be the minimum of P_k(p) over the real unit sphere in
coefficient ℓ¹. The section identity makes L_k supermultiplicative
and c S_k≤L_k≤S_k. Therefore

    L_k ≤ λ_h^k ≤ S_k.

Taking k-th roots gives converging lower and upper bounds.
[endpoint_bounds.cjs](endpoint_bounds.cjs) computes L_k exactly.
Partition the sphere by the signs of the input and output
coefficients. On each resulting compact polytope the objective
is linear. A minimizing vertex lies on h−1 independent homogeneous
sign planes together with the unit normalization. Enumerating all
such rays by signed minors suffices. This can be expensive even
for moderate h and k.

For example h=2, k=10 gives 59304≤λ_2^10≤107216. Run
`node check_endpoint.cjs` to compare 60 section identities with
direct products, check 25 finite enclosures and verify the minimizing
witnesses. The finite enclosures do not rely on fitting a growth rate.
