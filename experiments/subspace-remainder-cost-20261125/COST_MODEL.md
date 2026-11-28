# Why the component win does not imply a single-target crossover

Let G=E(F_(2^n)), N=|G|, and let D be the fixed factor base of B **signed** points. Count unordered three-point multisets with repetition. There are M=binom(B+2,3) of them. The all-target identity is exact:

    sum_(R in G) c_D(R) = M,
    E_(R uniform in G) c_D(R) = M/N.

Each multiset contributes to exactly one target, irrespective of the curve or the distribution of sums. This identity is not an independence theorem or a coverage estimate. The frozen pilot queried targets in a prime-order subgroup H of order q, whereas D contains points of the full group. Write M_H for the number of three-point multisets from D whose sum lies in H. The exact subgroup-target mean is M_H/q, not necessarily M/N. In particular M_H <= M. The values M/N below are a full-group uniform benchmark; their agreement with two sampled subgroup-target counts per cell does not establish subgroup uniformity:

| (n,k) | B | Full-group mean M/N | Pilot subgroup-target counts |
| --- | ---: | ---: | --- |
| (23,11) | 2,087 | 180.8 | 178, 180 |
| (29,13) | 8,193 | 170.8 | 172, 187 |
| (29,14) | 16,337 | 1,353.8 | 1,372, 1,381 |

## Exact randomized-target query bound

Suppose a collection protocol samples each query target R_i independently and uniformly from H, with fresh randomness even after seeing previous relation sets. It stops after T queries when the relation rows have rank at least r. The scalar used to generate each target may be known: sampling s_i uniformly modulo q makes R_i=[s_i]G_0 uniform in H for a generator G_0. For a fixed target Q in H, Q+[s_i]G_0 is uniform as well. Query generation, failures, extraction, and verification can only add to the cost below.

Put X_i=c_D(R_i). Then E[X_i]=M_H/q, exactly. Since the decision to issue query i depends only on earlier queries, the event T>=i is independent of X_i. Summing nonnegative terms gives

    E[sum_(i=1)^T X_i]
      = sum_(i>=1) E[1_(T>=i) X_i]
      = (M_H/q) E[T].

The rank contributed by any query is at most its number of triples, including repeats and unusable rows in X_i. Therefore, if the protocol reaches rank r with probability one and E[T] is finite,

    E[T] >= r*q/M_H >= r*q/binom(B+2,3).

If M_H=0 and r>0, the protocol cannot reach that rank. This is a stopping-time counting bound, not a claim that the triples from one target are independent or useful. It remains true when the rank test and stopping rule are adaptive. It does not apply when the next target is deliberately selected from a nonuniform distribution, or when a query reports relations outside the counted triple family.

For fixed bounded cofactor and a sign-quotiented factor base with r=Theta(B) unknown logarithms to determine, the current m=3 LRF and conditional-image kernels inspect Theta(B) first factor-base points per query. Charging at least a constant times B inspections for every issued query, and at least one query, gives expected scan work Omega(max(B,q/B)). Its minimum over B is Omega(sqrt(q)); kernel candidates, root recovery, memory, sparse elimination, failed queries, and target resolution are additional. The bound is on this full-scan, uniformly randomized, full-rank architecture and on inspection work, not on arbitrary relation algorithms or on F4 solving degree.

A generic square-root method costs O(sqrt(q)) group operations, so the architecture bound offers no asymptotic scan-work advantage. It does not compare implementation constants or prove that one inspection equals one group operation. Highly nonuniform selected targets, sublinear indexed queries, target-specific resolution with only a partial row span, fewer unknown logarithms, a different group/factor-base construction, or growing arity can change the premises. Setup reuse across targets changes an amortized question, but not a cold single-target comparison.

The [cold matched receipts](COLD_TARGET_RESULTS.md) supply a finite-workload check of the cost issue: a Python generic solver finishes before the native image method's first verified query on every target tested. A future formulation intended to lower solver degree must also change at least one **total-cost** premise above. Lower degree alone is insufficient if it leaves the B-point scan and relation yield intact.
