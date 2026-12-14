# An upper bound for any number of summands

**Proposed theorem.** Let K be a field of characteristic different from two. Suppose 4a³+27b² ≠ 0, and let the target abscissa t be arbitrary in K. For the direct normalized S_(m+1) input together with m square chains of depth k, where k ≥ m ≥ 2,

    LFD ≤ (m−1)k + m.

Both proper ideals and the unit ideal are included. No splitting condition on K is required. For five summands this gives 4k+5. The slope drops from m to m−1 compared with the general mk+1 bound. The earlier 5k−4 argument on eight inputs is stronger when k < 9. [Combining the two](bounds.csv) improves ten of the 36 intervals in that table.

This is a written proof addressing [U1, section 2.9](../../docs/proofs/U1-upper-bounds.md). U1 proves the two-summand case and outlines two obligations for the extension. The first now follows from the repository's symmetry and nonvanishing results. For the second, any column reaching the budget is used only in linear combinations. If d = 1 the sole column is multiplied downward, and its weight is at most r. This gives a local cost of m.

**Stronger extension.** The [active-fibre argument](active.md) removes nonvanishing, allows several generators and proves an exact threshold under a pivot condition. In particular the same upper bound follows from the single-block degree constraint alone. The [local recurrence](recurrence.md) and [global saturation](saturation.md) have standalone Lean proofs under explicit hypotheses.

## 1. Work in the chain quotient

Write N = 2^k and H = μ_N. Initially take a splitting field. The quotient is the function algebra on H^m with monomial basis indexed by exponents from 0 to N−1 in each block. The filtration is the sum of binary weights. A coordinate in a block multiplies by the power with exponent 2^i, 0 ≤ i < k. Exponents are added modulo N. Multiplication increases weight by at most one.

At budget D take the least subspace containing the normalized generator and closed under coordinate multiplication of its rows of weight strictly below D. All products below respect this **source** condition. [ChainClosureBridge](../../formal/ICFallDegrees/ChainClosureBridge.lean) transfers the reduced result to the ordinary polynomial system since D ≥ 2.

We prove a slightly more general statement. Let the first blocks have a total of B binary coordinates, and call the last block X. Suppose the reduced input has ordinary X-degree at most 2^r for some 1 ≤ r < k and is nonzero as a polynomial in X on every specialization of the first blocks to their grid. Then

    LFD ≤ D = B + r + 1.

The first blocks need only be square chains. There is no restriction on how the coefficients depend on them.

## 2. Isolating a fibre costs B+r+1

For a base point α let E_α be its indicator. It is a multilinear combination of the first B coordinates, and the indicators sum to one. For example on one block of length l, the indicator of α is

    2^(−l) ∏_{j=0}^{l−1} (1 + α^(−2^j) Y_j).

Let q = q_α be the specialized input. The product E_α q lies in the budget-D closure. To see this, form each monomial multiple of the original generator used in the indicator by successive multiplications in the first blocks. At every stage the base weight is at most B. The X exponents are unchanged and have weight at most r, including the endpoint 2^r. Hence even intermediate rows have weight at most D−1. This avoids charging the input degree twice.

Let U(q) be the univariate closure of q in K[X]/(X^N−1) at budget r+1. Then E_α U(q) is in the global closure at D. Indeed the space of local rows that can be lifted this way contains q, is linear, and permits each local step because its source has weight at most B+r after lifting.

## 3. The univariate recurrence

Scale a nonconstant q to be monic and put d = deg q ≤ 2^r. Use [h] for the ordinary remainder modulo q, computed **before** imposing X^N = 1. Write ρ for reduction modulo X^N−1. For i from 0 through k and 0 ≤ j < d define

    R(i,j) = [X^(2^i+j)]
    W(i,j) = ρ(X^(2^i+j) − R(i,j)).

We show that every W(i,j) lies in U(q). All remainders have weight at most r. The first row W(0,0) is zero for d > 1 and q for d = 1.

**Across a row.** For j < d−1 the exponent j is at most 2^r−2. Its binary weight is at most r−1. Adding 2^i and reducing modulo N leaves weight at most r, including i = k. Thus W(i,j) can legally be multiplied by X. If c is the coefficient of X^(d−1) in R(i,j), monic division gives

    W(i,j+1) = X W(i,j) + c ρ(q).

The last column may have weight r+1. No further horizontal step uses it.

**Down to the next row.** For i < k write R(i,0) = Σ_j c_j X^j. The source W(i,0) has weight at most r, even when d = 1. One legal multiplication and a linear combination give

    W(i+1,0) = X^(2^i) W(i,0) + Σ_j c_j W(i,j).

The leading powers in the sum cancel the product of X^(2^i) with R(i,0). The remainder sum is [X^(2^i) R(i,0)] = R(i+1,0). This works for the wrap to i = k as well. In particular the last column appears only with a scalar coefficient.

**Terminal span.** For 0 ≤ j < d,

    W(k,j) = [X^j(1−X^N)].

These are represented by polynomials of degree below d. They span the image of the ideal (1−X^N) in K[X]/(q), since the first d powers form a basis there. Equivalently they span all polynomials of degree below d divisible by g = gcd(q,X^N−1). This is Bézout's identity. It does not require squarefree q.

Let s = deg g, and π_q be reduction modulo g. If s = 0 the terminal span contains 1. For s > 0 and j < s, subtracting the desired remainder modulo g instead of the one modulo q changes W(i,j) by a polynomial of degree below d divisible by g. The terminal span supplies that difference. Thus

    ρ(X^(2^i+j)) − π_q(ρ(X^(2^i+j))) ∈ U(q).

A nonzero constant q is simpler. Its closure contains 1, and π_q is zero. No division by a zero polynomial occurs.

## 4. From local corrections to the full ideal

On the product algebra let π act as π_q separately on each indicator summand. Its image has weight at most B+r since every local representative has degree below s ≤ 2^r. Its kernel is exactly the principal ideal of the reduced input by the fibrewise gcd description. Hence π(vπ(f)) = π(vf) for every coordinate v.

The correction 1−π(1) is available by the unit fibres. Every coordinate correction vπ(f)−π(vπ(f)) is available as well. Base coordinates act by scalars on each indicator and the last-block corrections were just derived on the basis of each local image.

For any budget T ≥ D and squarefree monomial M of weight at most T, induct on weight to derive M−π(M) at budget T. For M = vM' the source M'−π(M') has weight at most max(wt(M)−1,B+r) < T. Multiply by v and add the coordinate correction for π(M'). Linearity now covers every reduced ideal row of weight at most T. This is the projector argument of [SelectorAssembly](../../formal/ICFallDegrees/SelectorAssembly.lean) in the quotient.

For a nonsplit ground field pass to a finite splitting extension. Each budget closure commutes with field extension. In the finite-dimensional quotient, iteration consists of sums, linear images and intersection with the fixed degree filtration. These commute with scalar extension by row reduction, and iteration stabilizes. A ground-field row in the extended closure therefore belongs to the original closure. See also [SelectorExtension](../../formal/ICFallDegrees/SelectorExtension.lean).

## 5. Why the summation input qualifies

Take B = (m−1)k and r = m−1. By [N16 symmetry](../../formal/N16SummationSymmetry.lean) we may interchange the free summand and the target before specializing. The [raw input evaluation](../../formal/ICFallDegrees/HigherSummandRaw.lean) is the fixed-degree [N12 recursion](../../formal/N12SummationRecursion.lean). Its final-variable degree is at most 2^(m−1). The [N20 theorem](../../formal/N20SummationNonvanishing.lean) proves nonvanishing as a polynomial for every fixed prefix. Since 2^(m−1) < N, normalization leaves this fibre polynomial unchanged.

For clarity, the base quadratic S₃(u,v,X) can vanish identically only if u=v and both h(u) and h′(u) vanish for h(X)=X³+aX+b. Indeed its linear coefficient at u=v is −4h(u) and the constant is h′(u)²−8u h(u). At a recursive step, write the preceding polynomial as c times the product of its linear factors over the algebraic closure. If its actual degree e is below formal degree d, the padded resultant with S₃(Y,u,X) is

    (X−u)^(2(d−e)) c² ∏_{β} S₃(β,u,X),

where β runs over the roots with multiplicity. Every factor is a nonzero polynomial, even when e = 0. Keeping X indeterminate is essential.

## 6. Checks and scope

Run from this directory with Python 3.10 or later.

```sh
python3 -B check_transfer.py
git diff --exit-code -- bounds.csv
```

The [replay](check_transfer.py) checks every charged product and the remainder identities, compares the terminal rank with an independent Euclidean gcd, and tests the basis corrections. It exhausts monic polynomials through degree four over F₃ and F₅ at three depths, then adds deterministic and seeded cases through degree 32 over F₂₅₇. Of 3,078 cases, 6 were constant, 1,076 nonconstant unit, 231 full divisors and 1,765 partial gcd cases. It rejects multiplication from a saturated source. The bound table also checks the field, discriminant and depth assumptions.

The general B+r+1 bound is sharp under just its stated fibre hypotheses. Take the product of all B base coordinates and the last-block monomial X^(2^r−1). It is a unit in the quotient, has weight B+r and is nonconstant. At budget B+r the closure cannot multiply its only nonzero direction, so it misses 1. This does not assert sharpness for the summation family.

The result concerns last fall degree for the direct normalized presentation. It gives neither an operation count nor an asymptotic algorithmic improvement. The higher-summand assembly is written mathematics, not an end-to-end Lean theorem.
