# SCC-resolved determinant image and multiplicity screens

Lead LFD-ECC2K130-NONGALOIS-COVER only. Successor to merged #433, head 2b69c3ac737a9776c5e8fc734efd28ea1b7f049c. Main a1cac3a5a8da626c6abc7406760874602ded26cb. Tracking #435, b6cb760ca6e4a5080f8fd8462866a1faff874789; association 0c409c3c3f0f9d2fee85c65eb46e1f66baf47bdb. Prior checkpoint 9366adaae4b833ae1e08f9a58aec4396b06e0f20; #433 report ea0e8edbf8ade60e8918f9022faad14bcdc3ef28. #433 has no submitted reviews; this is same-coordinator written analysis, not independent review.

## Source boundary

In actual_carry.rs blob df32250cdd61f35ebabcba9c7a8e55bdcb90f512, lines 1190–1335, the final scan increments core count at s[v]==0, rejects every edge with ids[v]!=ids[w] before coefficient handling, then accumulates arm lanes and projected destinations. Thus every retained two-arm excursion belongs to one original graph SCC. A permutation putting original SCCs in topological order makes the full core matrix block triangular; diagonal blocks are the core vertices of the original SCCs (not necessarily SCCs of parity support). Removing cross-original-SCC entries preserves the determinant; an internal change cannot affect a cross-block cycle. Do not infer this for an arbitrary refinement by parity SCCs: allowed perturbations need not preserve that refinement. Counts-only output does not supply the per-SCC parity matrices or their characteristic polynomials. The core count also includes singleton SCCs with no arms. Keep their determinant factors, including x factors in reversed polynomials.

## Exact image with active SCC blocks

Assume the fixed-support, fixed-core and fixed-deficit conditions of #431/#433. Let c=sum c_i>0, A_i be the diagonal parity core blocks of dimension c_i>0, P_i=det(xI-A_i), m_i their monic minimal polynomials, and P=product P_i. Let S be any certified superset of the original SCCs where ambiguous arm perturbations may occur. For a block perturbation Delta_i in S, differentiation of the block determinant product gives exactly

    L(Delta)=sum_{i in S} (P/P_i) tr(adj(xI-A_i) Delta_i).

This holds even if the full matrix has off-diagonal blocks. For unrestricted independent Delta_i the exact image is

    (P/M_S) F2[x]_{<deg M_S},   M_S=lcm_{i in S} m_i.

Proof: apply #433's adjugate identity to each diagonal block. Equivalently take the direct sum of active A_i, whose minimal polynomial is M_S, and its characteristic polynomial P_S=product_{i in S} P_i. The span of tuples (A_i^j) has dimension deg M_S by the definition of simultaneous annihilation; the direct-sum trace pairing is nondegenerate, so the first deg M_S moment functionals are independent. The same unit-triangular coefficient argument as #433 applies to the direct sum with block-diagonal perturbations, yielding (P_S/M_S) times all polynomials of degree <deg M_S. Multiply by P/P_S. Alternatively the image is the sum of the component subspaces; inclusion follows from divisibility, equality follows from this moment rank argument. S empty means M_S=1 and image={0}. Actual arm image remains a subspace: no claim of arbitrary realizable changes.

This gives a necessary screen without a minimal-polynomial computation if the individual P_i are available: set C_S=lcm_{i in S} P_i. Since M_S divides C_S, require

    P/C_S divides R(x)

for the normalized reversed discrepancy R of #433. If only one block is active, the entire product of unchanged block polynomials must divide R. Repeated factors across SCCs are not cancelled merely because every block is cyclic. With all blocks active and each cyclic, C_S=M_S and this polynomial-only gate is exact for unrestricted diagonal-block perturbations.

## Coarser certificate without individual block polynomials

If only global P and an upper bound K>=max_{i in S} c_i are known, then for each monic irreducible f of degree h and multiplicity a=v_f(P), every active m_i has f-exponent <=floor(K/h). Consequently

    f^max(0, a-floor(K/h)) divides R.

For S empty require R=0. This is weaker than the block-polynomial screen but does not require factoring each block or finding m_i. Also if h exceeds the largest core block dimension over *all* original SCCs, f cannot occur in P at all (degree constraint on the P_i). This last test is independent of the discrepancy. Do not replace K by a largest parity SCC size without proving block preservation, nor by a maximum observed toy size. A certified upper bound on full graph SCC sizes would be safe but potentially weak. If a proposed mod-8 target T is known, a necessary parity match determines P=x^c T(1/x) mod2, with reversal padded to c, provided the noncore factor is 1 mod2 and T uses the same determinant orientation and normalization. This does not supply D_base mod8 or R.

## Matched hand controls

1. Two singleton zero blocks, both active: P=x^2, C_S=M_S=x, image {0,x}. R=1 excluded even though each block individually cyclic. Coarse K=1 gives the same exclusion.
2. Singleton zero and identity blocks: P=x(x+1), both active, M_S=P; image all polynomials degree<2. With only zero block active the image is {0,x+1}; R=x excluded and R=x+1 reachable by a unit on that block. This demonstrates the unchanged-factor gate.
3. Two singleton zero diagonal blocks with an off-diagonal 1: same determinant image under diagonal-block changes {0,x}; unrestricted perturbations of the full nilpotent Jordan matrix can yield 1 via the reverse off-diagonal unit. Thus using the full triangular matrix's minimal polynomial rather than the retained diagonal blocks can lose the obstruction; allowing arbitrary cross-block perturbations changes the premise. This also shows why a parity-SCC refinement must be proved safe.
4. Two active companion blocks for f=x^2+x+1, dimension 2 each: P=f^2, M_S=f and image f times polynomials degree<2. K=2 yields exponent >=1; R=1 fails, R=f passes the unrestricted screen. For a single companion block for f^2 (dimension 4) P is unchanged but M_S=f^2, no nontrivial divisor. All controls are generic hand identities, not observed frozen graph instances.

## Budget and disposition

No new graph or determinant was computed. The pinned scan has original SCC IDs live but the published count-only output omits the exact core-per-SCC histogram and P_i. At the optimistic prior residual 4454, a separately charged dense c-by-c initialization with archived c=1080 costs 1166400 (already excluded), and a separately charged full vertex scan with n=137241 exceeds residual by 132787 even if free downstream. These are conditional ledger screens, not a measured cost of this polynomial gate. No qualified extraction, global P, baseline, R, active-block certificate or complete disjoint ledger; do not test a frozen target or infer any new candidate exclusion. The next discriminating step is a source-bound proof of whether a core-block size bound can be collected during the existing core branch without extra full scan, and a separately priced matched small control of the block product image. Independent review remains required. Keep all seven old-layout negatives, PR84/159/176, operation cap and scientific standing intact. No full lift, Weil match, target action, evaluatable map, yield or transfer cost certified.

## Run report

GPT-6.2; exact serving build, effort, session ID and agent cap not exposed; peak one coordinator; no independent reviewer/delegation. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; scoped research AGENTS paths and session index 404; live canonical PRs 84/159/162/176/178/433 merged, no open same-lead writer at startup. Latest source and session records checked, org code search returned repository evidence, not live KB/atlas. Local git DNS failed; rustc/rustup/gh absent; isolated remote branch used. Checks: source lines, product rule, simultaneous annihilator and trace pairing, four hand controls, arithmetic, no new Rust execution or random seeds, no paid/frozen execution. Retain draft, release bounded writer upon publication; official index validation and independent review pending.
