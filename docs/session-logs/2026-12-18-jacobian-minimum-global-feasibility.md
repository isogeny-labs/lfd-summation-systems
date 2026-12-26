# LFD-ECC2K130-JACOBIAN — exact finite minimum-only spectral feasibility

2026-12-18 UTC. Conditional written proof for the original-E geometric Hom lattice, not an executed integer feasibility search or a general ppav obstruction. New support-independent separation certificate: fixed dyadic spectral precision suffices on the entire arithmetic relaxation, and products of two binomial multipliers supply additional exact linear cuts.

## Custody, scope and ownership

Main c480975d7b83d30c0636dcdfb4b0f159aafed122, canonical main blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 read on main and branch, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read, scoped docs and session-logs AGENTS 404 on main. #165/#168/#173 merged; live open Jacobian search returned only #523, draft head 7edd79cda2f35ccedd62bc8032a4f01a20cc5339, reviews empty; ACTIVE released writer line claimed in 98c7cdfc44be90b03338b4fe6cdf6a2b4a92d741. Old Dec-6 ACTIVE qualification entry is historical, superseded by current PR chain, not a live separate writer. Full Hom certificate 5b8ad2ad254407ace737a6a734fc74794e21a9f5, prior collision filter 035d16d691baa7a48bfd17567bdb4bf48b52236b, ramified moment proof a62e5ab0560709a7c7fe2a6c0136477101c1edc1 and prior Voronoi proof c71676de4f7db767f4f37bb6c5e395ec59e5d5d0 read. No unpublished prior artifact recovered. Workspace #432 draft 3b8143d169b5adb5ba32c51e2ce850a1f22aa0ca, ACTIVE claim 2e3771c3bbfc0a1e4b7b0555c3664c1eeb39ba33; AGENTS f424667ae419767404f759858daeb9c525eabc59 and ROUTER 60de984b7fbd18fef83409ebda94f9564abc01e4 read, index prior 7691df5bf0db9ad00d7852d5b7287df29a72be60. Exact lead search in research-kb returned no hits; org lead_atlas.py search found wrapper references, not a live atlas result. Dedicated retrieval/delegation controls not exposed. Public search on cyclotomic minimum forms found Sigrist, JTNB 12 (2000), https://numdam.org/item/JTNB_2000__12_2_519_0/ (bibliographic abstract only); no novelty or dependence on its theorems. Connected isolated branches, no local checkout/target dispatch.

## 1. Algebraic sign gap on the WHOLE minimum-only relaxation

Retain F=Q(alpha), alpha^2+alpha+2=0, R=Z[alpha], K=F(z), z=zeta_131 and T=P^(-1). The inherited positive integral form gives d=h(v,v), g_j=h(v,z^j*v)=A_j+B_j alpha. Write x_j=2A_j-B_j, y_j=B_j. Use g_0=d, g_(131-j)=bar(g_j), and x_(131-j)=x_j, y_(131-j)=-y_j. At fixed 3<=d<=11 impose the prior minimum-only polygon (V): |x_j|<=d, |x_j|+7|y_j|<=4d, x_j=y_j mod 2; row sum d+sum_{j=1}^65 x_j=0. The inherited polygon gives |g_j|^2<=4d^2/7.

Define F(X)=d+sum(g_j X^-j+bar(g_j) X^j), xi=F(z), and the real Fourier values lambda_k=F(z^k), 1<=k<=130, under alpha=(-1+i sqrt(7))/2. Include lambda_0=0 by the row sum. No lambda_k with k nonzero can be zero: multiplying F(X) by X^65 yields an R-polynomial of degree <=130, so a zero at a primitive 131st root implies it is a constant multiple of Phi_131(X) over F, by the inherited degree-130 field premise. Evaluation at 1 gives 131 times that constant=0, hence F=0, contradicting d>0. This holds even for indefinite tuples.

The product N=prod_{k=1}^130 lambda_k=N_{K/F}(xi) is an algebraic integer in F, real, hence a nonzero rational integer. The zero row sum makes xi vanish at the ramified prime over 131. The inherited inert collision congruence makes xi vanish at the selected prime above ell=146505763881528721. The relative norm product includes xi; reducing it at each selected prime shows N divisible by both rational primes (their contractions to Z). Thus |N|>=131*ell; no positivity assumption, no odd-valuation assumption, no split-263 filter.

Discrete Parseval on all 131 roots gives exactly

    sum_(k=1)^130 lambda_k^2 = 131*(d^2+2*sum_(j=1)^65 |g_j|^2)
                            <= 131*d^2*(527/7).

The factor 527/7 is 1+130*(4/7). For any fixed k, the arithmetic-geometric mean inequality on the 129 other squared values gives

    prod_(l!=k) |lambda_l| <= (131*527/(7*129)*d^2)^(129/2)
                            < (9*d)^129,

since 131*527=69037 < 7*129*81=73143. Hence

    |lambda_k| > 131*ell/(9*d)^129 > 2^(-796).          (G)

For the last bound use 131*ell > 2^64 (131>128, ell>2^57) and 9*d<=99, 99^3=970299<2^20, so (9*d)^129 <=99^129<2^860. This is a rigorous uniform gap, not a measured minimum eigenvalue. No support restriction is used. If collision is omitted, the same proof gives |lambda_k|>2^-860 from |N|>=1. Norm divisibility and exact Parseval, not heuristic conditioning, are essential.

## 2. Exact spectral linear constraints at one frozen precision

For theta=2*pi*j*k/131, lambda_k=d+sum(x_j*cos(theta)+sqrt(7)*y_j*sin(theta)). Choose integers C_jk,S_jk such that |C_jk/2^810-cos(theta)|<=2^-810 and |S_jk/2^810-sqrt(7)*sin(theta)|<=2^-810. A pinned outward rational Machin/Taylor implementation and integer sqrt interval can certify these approximations; they are specified, not generated or verified in this run. With |x|<=11, |y|<=6, the error in each approximated Fourier value is at most 65*(11+6)*2^-810=1105*2^-810 <2^-799. By (G), this is less than one eighth of the sign gap. Thus on the integer polygon/row/collision domain the following 130 exact integer linear inequalities are EQUIVALENT to strict positivity at all nontrivial roots:

    2^810*d + sum_j(C_jk*x_j+S_jk*y_j) >= 1,  k=1..130.       (S)

There is no spectral uncertainty case if the certified dyadic coefficients and exact arithmetic are used. A floating-point solver with large rounded coefficients is NOT a valid implementation of (S). It is permissible to use a floating relaxation only to propose candidates or cuts, and validate all conclusions by exact rational/integer certificates. Do not force split-263 residue zero. If the collision assumption or precision changes, the bound must be recalculated; the 810-bit choice does not certify the collision-free domain.

## 3. Additional support-independent product-multiplier cuts

For p=1+epsilon*z^j with epsilon=+/-1, 1<=j<=65, put D=h(vp,vp)=2d+epsilon*x_j and

    g'_k=h(vp,z^k*vp)=2g_k+epsilon*(g_(k+j)+g_(k-j)).
    x'_k=2x_k+epsilon*(x_(k+j)+x_(k-j)), y'_k likewise,
    with x_0=2d, y_0=0 and cyclic indexing.

Every p*q is nonzero for q=1+/-z^k, 1+/-alpha*z^k, 1+/-bar(alpha)*z^k. The true minimum property is h(vp*q,vp*q)>=d, not >=D. Expansion gives the additional six linear inequalities per (epsilon,j,k), equivalently

    |x'_k| <= 2D-d,
    |x'_k|+7|y'_k| <= 6D-2d.                               (P)

The first comes from 2D +/- x'_k; the latter from 3D +/-(-x'_k +/-7y'_k)/2. These are sound for every candidate minimum even when vp is not minimal. Replacing d by D on the right of the original degree lower bound would be unsound. When D=d, (P) is exactly propagation of the original polygon to the newly discovered minimum. There are at most 2*65*65*6=50700 linear rows, including redundant rows; no support patterns are enumerated. The product q is never a cyclotomic zero because z^k is not in F. Step reversal of p changes it by a norm-one monomial/sign, so restricting j to 1..65 is safe; q sign/alpha/beta covers reversed k.

## 4. Finite exact relaxation contract (written, not executed)

At each d=3..11 take 130 integer coordinates x_j,y_j, with parity using A_j=(x_j+y_j)/2. Include (V), exact row sum, (P), all geometric interval cuts from the preceding proof (2<=m<=130, nonzero k), and (S) with certified coefficients. Encode inert collision as d+sum(c_j A_j+e_j B_j)=ell*t, with c_j=Tr(z0^-j), e_j=Tr(alpha*z0^-j) represented by integers 0..ell-1 in F_ell, z0=(bar(alpha)/alpha)^66 from the frozen collision checker. Here t is an integer, bounded by the coordinate box. For ramified parity use a finite disjunction over odd k=1,3,...,129: all prior Euler moments vanish mod 131, M_k has remainder in 1..130. The archived Vandermonde proof ensures every nonreal candidate has a first nonzero moment; all-real tuples excluded. Each congruence is a linear equality with a bounded integer quotient; each nonzero remainder is a bounded integer variable. Include >=4 nonzero coefficient pairs if using inherited exactly-three-pair closure, or leave it out as a more conservative relaxation. No case is discarded merely because a solver times out or returns unknown.

A genuine original-E short vector implies a feasible minimum tuple. Certified infeasibility at all nine degrees would exclude such a short vector in this T, conditional on inherited premises, NOT reject a ppav or settle the general realization question. A feasible tuple needs exact inert-ell odd valuation, all remaining ideal parity, fractional class allocation and direct H verification; passing (V),(I),(P),(S) is not sufficiency. A new bounded checker must preserve the 512 MiB/120 s existing execution caps or seek explicit changed admission, report censors and use pinned Rust for exact verification; no solver execution/novel resource allocation requested here. No arbitrary precision MILP solver availability assumed.

## 5. Matched deductive controls

* Actual separate positive trace form b=2(2-z-z^-1), T=O, v=1: d=4, g_1=g_130=-2, all other g=0. The cyclic coefficient difference argument gives minimum 4 since a nonconstant cycle has at least two nonzero differences. Both old and new multiplier cuts hold, including p=1+z which has D=4 and g'_2=-2 (boundary equality). Its Fourier values are 4-4cos(theta)>0 and the exact relative norm is 2^130*131. It deliberately fails target ell collision and has even ramified valuation; it is a geometry-free control, not a target witness.
* Formal four-pair integer tuple at d=8: g_1=-4, g_2=g_4=g_5=1+2alpha, others zero. It satisfies exact row sum, (V) and all (I): the only nonzero real x is x_1=-8. For any nonzero k and m=2..130, at most one a in 1..m-1 hits each of +/-1 mod 131; if both appear their a indices sum to 131. The sum of their weights (m-a) is <=m-1 (if both, 2m-131<=m-1); hence (I). Odd M_1=22 mod131. For p=1+z, D=8 and g'_2=2g_2+g_1+g_3=-2+4alpha, so x'_2=-8,y'_2=4. The left side of (P) is 36>32; the appropriate second binomial with alpha or beta formally gives degree 24-18=6<8. Thus the product cuts remove a tuple surviving the prior linear, row, and ramified moment constraints, independent of support. No assertion that this tuple passes collision or spectral positivity, or is realized by a lattice vector.
* Zero spectral control: a Laurent polynomial identically zero has d=0; constant multiple of Phi_131 after clearing shifts has row sum 131 times its coefficient. Neither can pass nonzero d and exact row sum, so the sign-gap proof never divides by zero. Dyadic error control: 1105<2048, 2^-799=2^-796/8; both positive and negative signs are preserved. No coefficient table or interval evaluator has yet been generated.

## Open threads / Run report

New conditional result: an exact finite linear encoding of total positivity with a uniform algebraic sign gap, plus up to 50,700 product-multiplier cuts. This completes the mathematical specification of the proposed minimum-only relaxation, not its execution. No higher-support stratum closed; no actual witness, independent scientific review, target matrix execution or ppav rejection. Next: freeze and implement a bounded Rust generator/verifier for the 810-bit dyadic table and cuts with exact small controls; certify solver proof format before any global infeasibility claim; preserve all unknown/censored results. If the relaxation does not discriminate under existing cap, return to the authenticated geometric discriminator. No repetition of sparse strata or further B factorization.

GPT-6.2; exact served build, effort, provider session ID and concurrency cap not exposed; no override or delegation interface found, peak one coordinator, zero workers/hosted jobs. Run hash not recomputed. Written checks: polynomial nonvanishing, real integral relative norm and divisibility, exact DFT Parseval and AM-GM integer constants, dyadic error, product expansion, matched controls. No Rust/Lean/CI execution, no RNG or seed manifest needed for deterministic proof, no timing claims. Independent reviewer, aggregate CI, target H binding, workspace merge reconciliation pending. Both drafts remain open, no merge requested. General realization open, standing unchanged.
