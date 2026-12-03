# Independent mathematical review: valuation-aware carry pruning

Lead: `LFD-ECC2K130-NONGALOIS-COVER`.

Parent tracking PR: #335, branch `research/ecc2k130-order31-valuation-preflight-20261202`.

This review covers exact algebraic pruning, including mixed-valuation walks. It does not claim a high-degree trace computation, an independent signed factor, runtime improvement, or a new result about the required symmetric cover. The reviewer read the frozen carry source/report on main `ba16807ad249a68d7432c702e9816eeaf4f30f80` and the carry receipt on `origin/pr-334` at `580c14e3954587710722b8f037f798f40492b7f3`. The root AGENTS instructions apply; the subagent shares the parent's task line and PR and makes no remote writes.

## 1. Exact hypotheses

Let `k>=2`, `K=k-1`, and `q=2^K`. Work over `R=Z/(2^k)`. The digit polynomial is

    G = product_j f_j^(2^K) mod 2^k,

where the f_j are integral polynomial lifts after the selected zero-coordinate restriction. Multiplication and coefficient cancellation are performed before defining the nonzero support. Let `g_e` be the nonzero coefficient at exponent vector e and let `v(e)=v_2(g_e)`, so `0<=v(e)<=K`.

Use the carry convention of the frozen source:

    M[c,d] = g_(2d-c),     c+e=2d.

The state box is the coordinate hull of the nonzero support of G. The empty polynomial has zero positive-power traces and is handled separately. Distinct digit exponents give distinct matrix entries for a fixed source state. All statements below concern positive powers, not `tr(M^0)`.

## 2. Coefficient-lattice property

For `1<=t<=k`, G modulo `2^t` is a polynomial in the variables `x_i^(2^(k-t))`. Consequently

    v(e)=v < k  implies  e in 2^(K-v) Z^r.                 (1)

Proof: for any integral polynomial H, `H(x)^2=H(x^2) mod 2`. If `A=B mod 2^a` with `a>=1`, then `A^2=B^2 mod 2^(a+1)`. Repeated squaring therefore gives

    H(x)^(2^K) = H(x^(2^j))^(2^(K-j)) mod 2^(K-j+1)

for `0<=j<=K`. Put `j=k-t`. Products preserve the asserted exponent sublattice. Taking `t=v+1` proves (1). This proof allows arbitrary integer coefficients and remains valid after restriction to a coordinate stratum. It is not permissible to assign valuations using uncancelled monomial contributions instead of the actual reduced coefficient.

## 3. A potential inequality valid for every edge

For an integer vector c, define `nu(c)` as the minimum of the 2-adic valuations of its coordinates, with `v_2(0)=infinity` and `nu(0-vector)=infinity`. Define the deficiency

    s(c)=max(0,K-nu(c)) in {0,...,K}.

Thus the odd core `q Z^r` consists exactly of states of deficiency zero. The deficiency depends only on the vector modulo q.

Every valid edge `c->d`, of coefficient valuation v, satisfies

    v >= 1_{s(d)>0} + s(c) - s(d).                         (2)

Proof: if `v<s(c)`, (1) says every coordinate of e is more divisible by 2 than the least-divisible coordinate of c. Hence `nu(c+e)=nu(c)`, and division by 2 gives `s(d)=s(c)+1`. If `s(c)=K`, this case would give a nonintegral destination and cannot be a valid edge. Otherwise the right-hand side of (2) is zero. If `v>=s(c)` and d is outside the core, the right-hand side is at most `s(c)`. If d is in the core, the alternative `v<s(c)` was impossible, so again (2) holds.

The vector-zero convention is essential: zero is in the core and has deficiency zero, not maximal deficiency.

## 4. Full closed-walk restriction, including mixed excursions

For any directed path `c_0->...->c_m` with total coefficient valuation W, sum (2) to obtain

    W >= #{i in 1..m : c_i outside the odd core}
         + s(c_0)-s(c_m).                                 (3)

For a closed walk, the potential terms cancel. Therefore

    number of noncore positions, counted with multiplicity <= W.  (4)

In particular a closed walk whose product can survive modulo `2^k` has at most `k-1` noncore positions. Every surviving closed walk of length `m>=k` must visit the odd core. The all-odd result from #334 is the special case `W=0`.

Repeated vertices and short repeated cycles cause no exception: the count in (3)-(4) is a count of positions in the walk, and valuation is accumulated with multiplicity.

One also has the coarser lattice restriction

    c_i in 2^(K-W) Z^r   for every carry of a closed walk with W<k. (5)

Indeed each digit is divisible by this power, and the periodic carry equation is

    (2^m-1)c_j = sum_(t=0)^(m-1) 2^t e_(j+t mod m).

The denominator is odd. A more detailed, position-dependent form is

    nu(c_j) >= K-max_(0<=t<m)(v(e_(j+t))-t).

This verifies the orientation of the power-of-two weights used in the predecessor. Formula (4), obtained directly from the local potential, avoids any indexing ambiguity and is stronger than merely bounding the global minimum carry valuation.

## 5. Noncore block bounds and what they do not justify

Let N be the principal block of M on states outside the odd core. A length-L path internal to N satisfies

    W >= L+s(start)-s(end) >= L-(K-1).

Thus

    N^(2k-2)=0 mod 2^k,                                   (6)
    tr(N^m)=0 mod 2^k for every m>=k.                       (7)

These statements are different: (6) applies to every entry but needs the larger exponent; (7) uses closedness. A core-free surviving closed walk has length at most `k-1`.

The path-length threshold before forced termwise vanishing is sharp under the present hypotheses. For `G=(1+x)^(2^K) mod 2^(K+1)` and `K>=2`, follow the noncore path

    2^(K-1) -> 2^(K-2) -> ... -> 1
             -> 2^(K-1) -> ... -> 1.

All descending edges use digit zero and coefficient 1. The middle edge uses digit `2^K-1`, whose coefficient is `2^K`. The path has length `2K-1` and total valuation K, so its individual weight is nonzero. Other paths with the same endpoints could cancel it; this is not a claim that the entrywise nilpotence exponent is attained for every K. For `K=1`, the noncore loop at 1 has weight 2 modulo 4 and supplies the corresponding path example.

These bounds permit a finite noncore resolvent: `(I-TN)^(-1)=sum_(j=0)^(2k-3) T^j N^j`. They do not by themselves justify deleting all noncore vertices. The core-to-noncore-to-core terms must still be retained. Also, nilpotence over `Z/(2^k)` does not imply `det(I-TN)=1`; the scalar N=2 modulo 4 is an immediate counterexample. No Schur-complement or high-degree trace computation is claimed in this preflight.

### Counterexamples to an odd-core-only restriction

For `k=2`, `G=(1+x)^2 mod 4=1+2x+x^2`. The noncore state 1 has a loop of weight 2. Full `tr(M)=0 mod 4`, whereas the core-only block on states 0 and 2 has trace 2. An odd-core-only restriction therefore fails to preserve all positive-power traces.

Mixed core/noncore walks can also have nonzero individual weights: for `G=(1+x+x^2)^2 mod 4`, the cycle `2->1->2` uses digits 0 and 3, with coefficient valuations 0 and 1. Its product is 2 modulo 4. Its two rotations cancel in the full length-two trace. This example deliberately distinguishes nonzero walk weights from nonzero traces; support survival does not establish a nonzero weighted sum.

## 6. Sound residue return-cost pruning

Project carry states coordinatewise modulo q. Construct a finite residue graph with all `q^r` residue vectors. Include an edge `a->b` whenever some actual nonzero digit coefficient satisfies

    2b-a = e mod q,

and assign the minimum valuation among such digit coefficients as the residue edge cost. This graph may include transitions or intermediate residue states that have no realization inside the actual state box. Such extra transitions are a conservative overapproximation.

For residue vertices b,a, let `d_res(b,a)` be the minimum nonnegative path cost, with the empty path allowed when `a=b`. Distances can be saturated at k; no distinction between infinity and a cost at least k is required for this filter.

Retain an actual matrix edge `c->d` of actual coefficient valuation v only if

    v+d_res(d mod q,c mod q) < k.                          (8)

Every actual return path projects to a residue path whose summed minimum costs are no greater than the original costs. Hence if an actual edge fails (8), every closed walk containing that edge has total valuation at least k and contributes zero modulo `2^k`. Removing all failing edges simultaneously preserves `tr(M^m)` for every integer `m>=1`: each removed walk term was individually zero in the original expansion. No cancellation argument or fixed-length assumption is needed.

Important details:

* Use the actual edge valuation in (8), not only the minimum cost of its projected residue edge.
* Allow an empty return for a residue self-loop even when the actual endpoints differ. This may retain extra edges, but remains sound.
* Outside-box ghost paths only decrease the lower bound and weaken pruning. They cannot cause false deletion.
* A retained edge need not lie on an actual low-cost cycle, and the retained graph's weighted traces may still cancel to zero.
* Reducing modulo q loses some parity/lift information. The congruence definition above must include all possible destination residues, not choose one arbitrary half of `a+e`.

The deficiency inequality (2) also holds for every residue transition. In this residue graph the entire odd core is the single residue-zero vertex. Any shortest path of cost less than k can be chosen without repeated vertices, since costs are nonnegative. It visits residue zero at most once, and (3) bounds its length by `2k-2`. Therefore a relaxation restricted to `2k-2` edges captures every distance below k. This bound is optional if a correct all-pairs shortest-path implementation is already present. It does not bound return lengths in the original graph, where there may be many distinct core states.

## 7. Exact retained-edge census without scanning the old graph

For each digit e, enumerate source residue classes a modulo `2q` with coordinatewise parity `a_i=e_i mod 2`. There are `q^r` such classes before dropping classes absent from the box. For the class a:

    source residue = a mod q,
    destination residue = ((a+e)/2) mod q.

These are well-defined because parity was checked before division. Every actual source in the class has these projected endpoints. Apply (8) once to the class. If retained, add the exact number of sources in the box congruent to a modulo `2q`, which is a product of one-dimensional interval counts.

The coordinate-hull argument guarantees that each integral destination `(c+e)/2` remains in the box, because both c and e are in the coordinate hull. Every original matrix entry is represented exactly once by its source and digit. Thus this procedure counts exactly the entries retained by the residue criterion, without materializing the original support graph.

This is not an exact census of all entries that contribute nontrivially to some trace: residue relaxation can retain false positives. Allocation and operation caps must be checked against the actual chosen generation procedure and retained counts. A forward/reverse CSR array payload is not an RSS bound and does not include any new weight storage.

## 8. Review standing and validation boundary

Mathematical disposition: pass for (1)-(8), the mixed-walk bound, noncore nilpotence, conservative residue pruning, and residue-class edge counting, under their stated hypotheses.

The proofs are exact deductions from the frozen carry recurrence and polynomial congruence. No novelty claim is made. The review does not establish that a full precision-3 or precision-6 trace calculation fits resource limits, and does not authorize raising existing caps.

The reviewer has not independently executed the new instrument in this review file. Source-bound execution receipts, test counts, implementation review, retained-edge measurements, and any CI status must be supplied separately by the parent and implementation worker. There are no randomized treatments or seeds in this mathematical review. Exact serving build, runtime run hash, and hidden resource controls are not inferred from the model-family label.
