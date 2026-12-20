# LFD-ECC2K130-JACOBIAN — moment-support variance obstruction at (3,17)

2026-12-20 UTC. New conditional mathematical exclusion of the first retained target branch, without SCIP. Written proof and exact hand arithmetic; not independently reviewed or executed in Rust. This concerns the original exact integer root for the original-E minimum lattice; not the weaker rounded external LP, not a rejection of an actual ppav, and not general Jacobian nonexistence.

## Source custody and scope

Live #165/#168/#173 are merged; #523 is the sole matching open Jacobian draft, branch research/jacobian-signature-receipt-20261210, preflight head fdd2f0a0d63f8ce15cacaf89156c438a447e0e73, base c480975d7b83d30c0636dcdfb4b0f159aafed122. Main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01; branch canonical ec4f42ab38d8b3eed857195ca0dca1af0fb2ac6f. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief.py read; docs and session-logs scoped AGENTS 404. Released writer claim 59f33a1d9fe357d7f3dcabaaf6fcc59fe5e0ba8e. The initial choice was alternate certificate-generator audit after the [ICU obstruction](2026-12-20-jacobian-icu-cap-audit.md); inspecting the actual exact root and moment certificates led instead to the direct proof below. No re-opening of closed sparse support strata. Workspace #432 open draft, preflight 219480e9a9b69254ebd2e7da6e7aaad58ba0fa94, writer claim f5e9394b27a9dbb3f3d9715dae0845ed9d9a5173; workspace AGENTS and prior theta custody note read, results AGENTS 404. Exact-lead searches in research-kb, knowledge and crypto-autoresearcher empty, workspace docs/lead-atlas.json 404, dedicated retrieval interfaces not exposed. Public search for exact solving and determinant/variance bounds performed; no external theorem needed or novelty assertion. Local git ls-remote failed DNS; rustc/cargo not on PATH. Connected isolated branches used.

Frozen source pins: [exact kernel](2026-12-18-jacobian-exact-feasibility-kernel.rs) blob 0a747e96888806b81562fbba94c8f6538e7f8750, [moment theorem](2026-12-18-jacobian-three-pair-moments.md) a62e5ab0560709a7c7fe2a6c0136477101c1edc1, [positivity and Parseval](2026-12-18-jacobian-minimum-global-feasibility.md) 7ac388de19f79ef7e3d73c36350c29b43c52b2e2, [norm cutoff](2026-12-18-jacobian-moment-norm-cutoff.md) 6df2f993730231d426c82dfe8c1af6012dd9cc47, [coverage manifest](2026-12-18-jacobian-discriminant-coverage.txt) 8cc993ce2c351463618fc3d8b29c4f59a0851bdd (literal retained line 3 17 1 1 1). [Relaxed root transport](2026-12-19-jacobian-relaxed-root-transport.rs) 0ce8b540270aee158b53b3cd54c56bd6f82d9cdc replaces 130 spectral rows by one-sided relaxations; we do not assume the converse implication. All these sources and manifests remain unchanged.

## 1. A second-moment lower bound forced by odd ramified order

Use the inherited notation alpha^2+alpha+2=0, F=Q(alpha), z=zeta_131, g_j=A_j+B_j alpha, xi=d+sum_{j=1}^{65}(g_j z^(-j)+bar(g_j)z^j). For k odd, the first nonzero Euler moment M_k=sum j^k B_j mod 131, with all earlier odd and even moments zero, is authenticated by the frozen integer moment rows (the nonzero remainder lies in 1..130). Put m=count of nonzero B_j. The first (k-1)/2 odd moments vanish. If m <= (k-1)/2 then the first m of these form a square Vandermonde system on j^2 times nonzero diagonal j over F_131, giving all B_j=0 mod 131. Because |B_j|<=6, these are zero as integers, a contradiction to M_k !=0. Thus m >= (k+1)/2. This is the inherited moment theorem's support consequence, applied to arbitrary feasible integer tuples, not only a sparse enumerator.

The quadratic norm is
    |g_j|^2=A_j^2-A_j B_j+2B_j^2=(A_j-B_j/2)^2+7B_j^2/4.
It is a nonnegative integer, at least 2 whenever B_j!=0 (ceil(7/4)=2). Let lambda_l=xi(z->z^l), l=1..130, and lambda_0=0 by the row sum. The frozen exact spectral certificate and collision domain imply lambda_l>0. Orthogonality gives S=sum lambda_l=131*d and Q=sum lambda_l^2=131*(d^2+2 sum |g_j|^2). Hence
    Q >= Q0(d,k) = 131*(d^2+2*(k+1)).
For (d,k)=(3,17), m>=9, S=393, Q>=5895. The inherited norm cutoff gives N=prod lambda_l a positive rational integer with 131^k*ell | N, ell=146505763881528721. No actual Hom witness or integral lift is needed for these necessary facts on the original root.

## 2. Sharp continuous maximum product with a second-moment lower bound

Lemma. For n>=2, positive real x_i with sum S and sum of squares >=Q0, where S^2/n<Q0<S^2, their product is at most a^(n-1)*b, where
    t=sqrt((n*Q0-S^2)/(n-1)),
    a=(S-t)/n, b=(S+(n-1)*t)/n.
Proof: maximize product on the compact nonnegative simplex with the closed lower bound. The displayed positive vector is admissible (its squared sum is Q0), so a maximizer cannot be on a coordinate-zero boundary. If the squared sum exceeds Q0, mix the vector with the all-equal mean until it equals Q0: the squared deviations shrink by the square of the mixing coefficient and strict concavity of sum log x improves the product. Thus Q=Q0 at a maximizer. The gradients of sum and sum of squares are independent because Q0>S^2/n. Lagrange multipliers give 1/x_i=u+2v*x_i, so there are at most two distinct positive values a<b, and 2v=-1/(ab). If b occurred twice, a tangent vector e_i-e_j between two b coordinates has zero derivative of both constraints, and the Hessian of the Lagrangian sum log x-u sum x-v sum x^2 on that vector equals 2*(-1/b^2-2v)=2*(b-a)/(a*b^2)>0. This contradicts the necessary second-order condition at a constrained local maximum on the smooth equality manifold. Hence the larger value occurs once, and solving the sum/square equations gives the displayed a,b. (For n=2 multiplicity is automatic.) This proves a global upper bound; equality need not be realizable by conjugate algebraic integers.

For (3,17), n=130, Q0=5895, S=393, so
    t^2=(766350-154449)/129=611901/129.
Exact hand bounds: (344/5)^2=118336/25 < 611901/129 < 4761=69^2 (cross products 15265344 < 15297525 < 15354225). Thus 68.8<t<69, a<2494/1000, b<72. Since (2.5-0.006)^3=15.512769784<15.52=16*(97/100),
    N <= a^129*b < 72 * 16^43 * (97/100)^43.
The first four binomial terms give
    (100/97)^43 > 1+129/97+8127/9409+333207/912673
                 > 1+13/10+4/5+1/3 > 10/3.
Thus N < (27/20)*2^176. On the other hand ell>2^57=144115188075855872 and 131=128*(1+3/128), so
    N >= 131^17*ell > 2^176*(1+51/128) = (179/128)*2^176.
The rational comparisons conflict: 27*128=3456<3580=179*20. No rounding, approximate logarithms, package resolver, floating optimizer or solver verdict is used.

## 3. Disposition and matched deductive controls

Consequently (3,17), retained in the prior coverage manifest, is conditionally impossible for the original integer root. At least 416 of 585 branches are now deductively excluded, at most 169 unresolved, zero solver-certified. The frozen manifest and target CLIs are not altered; this is a new analytical overlay pending independent review and exact executable coverage. The one-sided rounded system may still be feasible even when the original is not; no claim on its infeasibility. No mathematical standing of the general genus-130 Jacobian question is upgraded.

Matched hand controls: n=3,S=9,Q0=33 gives t=3 and extremizer (2,2,5) with product 20, versus the feasible two-large vector (1,4,4), product 16. Both have sum 9 and square sum 33. The equal vector (3,3,3) has product 27 but square sum 27<33, so it is an explicit invalid application of the variance constraint. For the moment-support bound, m=8 at k=17 has eight earlier odd zero moments and an invertible 8x8 Vandermonde; m=9 is not contradicted by that system alone. Dropping collision removes the ell factor in the norm lower bound and the final contradiction is not established. Dropping exact positivity or substituting the weaker rounded spectral rows invalidates the bound's premise. These are deductive checks by the same coordinator, not executed code or an independent scientific review.

## 4. Next bounded iteration / Run report

Independent review of the continuous extremum and moment/norm binding, then pinned Rust 1.85.1 exact rational enclosure of the square root and integer cross-product bounds for each of the 170 previously retained branches, with matched equality/negative/censor controls and the original coverage manifest pinned. Use lower Q0, not an unsupported exact value of Q; if Q0>=S^2, strict positivity itself is impossible, and if Q0<=S^2/n use AM-GM. Do not infer exclusions from a failed numerical inequality; preserve all unresolved rows. No RNG needed. Retain 512 MiB and prior proof/replay caps; no dispatch until applicable gates. Any later solver-produced proof retains exact reader/root authentication and independent VIPR requirements. Separately authorized ICU treatment or alternate solver root still needed for that path; do not repeat same-root same-snapshot lock search.

GPT-6.2; exact served build, reasoning effort, provider session ID and concurrency cap not exposed. No effort override/delegation interface, peak one coordinator, zero hosted jobs/delegates. Run hash not recomputed. Source pin and manifest line inspection, hand algebra, integer comparisons and matched controls executed deductively only; no new Rust/Lean, no solver, package acquisition, target computation, independent scientific reviewer or aggregate CI. No changed frozen inputs or budgets. Keep draft; general realization open.
