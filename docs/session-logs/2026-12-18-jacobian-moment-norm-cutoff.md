# LFD-ECC2K130-JACOBIAN — support-independent ramified-moment norm cutoff

2026-12-18 UTC. Written conditional proof; no solver or target computation. This is an additional exclusion of high moment-order branches of the existing integer relaxation, not a change to the frozen root generator or a Jacobian verdict.

## Source custody and scope

Default main as reported by #523 base c480975d7b83d30c0636dcdfb4b0f159aafed122; live main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01, branch checkpoint blob 9e3b36cda7517e6e3b2dcd5df5b1383218bd716f. AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 on main and branch, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read. Scoped docs and session-logs AGENTS returned 404 on branch. #165/#168/#173 merged; #523 open draft, previous head 695962e446ae75e546d4772adf9a7cf57a2abfa6, released ACTIVE writer claimed by b057005e661eca7661d6660f9d1a6ed8b27d16c3. Live lead PR search reconciled prior chain. Workspace #432 open draft at c7440382480df6da55fb3113a7910beb33cc1a24; ACTIVE claim f10df063d01dd0a2166ddbd476e9bf9cee074e42; AGENTS f424667ae419767404f759858daeb9c525eabc59, ROUTER 60de984b7fbd18fef83409ebda94f9564abc01e4 and historical recovery blob 7a79fe33ca29674af5a3462223e3b2acd8cc269f read. Exact lead search in research-kb and crypto-autoresearcher returned no hits; dedicated KB/atlas interfaces not exposed, not a novelty clearance. Public search rechecked VIPR and LeanVIPR (https://github.com/scipopt/vipr and https://hocdot.github.io/assets/papers/song2026leanvipr.pdf, abstract only); neither used as a verifier. Local git ls-remote failed DNS, rustc/cargo absent on PATH; connected isolated lead branches used, no local checkout.

Frozen premises: [ramified moment proof](2026-12-18-jacobian-three-pair-moments.md) blob a62e5ab0560709a7c7fe2a6c0136477101c1edc1; [minimum global feasibility](2026-12-18-jacobian-minimum-global-feasibility.md) 7ac388de19f79ef7e3d73c36350c29b43c52b2e2; [dyadic table and contract](2026-12-18-jacobian-dyadic-table-certificate.md) b3ee8bff8c2e4dd6be3b12a446c679d7a6e715dc; [root kernel receipt](2026-12-18-jacobian-exact-feasibility-kernel.md) 387210e3a3982fd0792dd11e2f1d27f8f551cdb5, source 0a747e96888806b81562fbba94c8f6538e7f8750. Earlier short-norm orbit proof (6d87ab791846b320f05b1ab99f65230dd1ff28c5) gives the AM-GM bound on a witness norm; here apply it directly to the exact moment disjunction of the later relaxation, even for tuples not known to arise from a witness.

## Exact norm cutoff

Let F=Q(alpha), alpha^2+alpha+2=0, K=F(z), z=zeta_131. Let xi=d+sum_{j=1}^{65}(g_j*z^(-j)+bar(g_j)*z^j). A root tuple has d in 3..11, integer A_j,B_j, g_j=A_j+B_j*alpha, row sum zero, the inherited inert collision at ell=146505763881528721, and first nonzero Euler moment at odd k in 1..129. By the inherited exact moment theorem, v_P(xi)=k at the unique prime P over 131, with v_P(131)=130. The extension K/F has degree 130 and P is invariant under its entire Galois group. For the relative norm N=N_(K/F)(xi), every conjugate has the same P-valuation k; hence v_P(N)=130*k and v_131(N)=k (N is a rational integer by integrality and conjugation symmetry). The collision also implies ell|N by the preceding norm proof, with ell distinct from 131. Thus 131^k*ell divides N, not just 131*ell. This argument uses the *first* nonzero moment, and does not assume a primitive witness, an integral lift, or exact valuation at ell.

By the archived dyadic gap certificate, the frozen spectral rows are equivalent to strict positivity on the integer collision domain. All 130 nontrivial eigenvalues are positive, their sum is exactly 131*d (DFT orthogonality, including the zero trivial-root value), and their product is N. Therefore

    131^k * ell <= N <= (131*d/130)^130.                  (C)

This is a necessary exact integer comparison, equivalently 131^k*ell*130^130 <= (131*d)^130, for *every feasible root tuple*. No positivity of an arbitrary indefinite tuple is assumed. No need to add the split-263 congruence (not present in the frozen root relaxation) or any ideal-class constraints. The root generator remains unchanged. A separate manifest can cover removed branches by this deductive contradiction, not by marking them solver-checked.

## Conservative hand-certified branch partition

The following deliberately coarse partition uses only short integer comparisons; it is not claimed optimal. Since 131^4=294499921<300000000, 131^8<90000000000000000<ell. Put a=131*d/130. From (C) we have 131^(k+8)<a^130. For each degree band the following strict upper bounds hold:

* d=3: a<31/10, and 31^4=923521<131*10^4=1310000. Thus a^130<131^(65/2), so k+8<65/2, k odd implies k<=23.
* d=4,5: a<101/20, and 101^3=1030301<131*20^3=1048000. Thus a^130<131^(130/3), so k+8<130/3, k odd implies k<=35.
* d=6: a<7 and 7^5=16807<131^2=17161. Thus a^130<131^52, k+8<52, k odd implies k<=43.
* d=7,8: a<17/2; (17/2)^3=4913/8<615, and 615^3=232608375<131^4=294499921. Thus a^130<131^(520/9), k+8<520/9, k odd implies k<=49.
* d=9,10,11: a^2 <= (131*11/130)^2 <131 since 131*121=15851<16900=130^2. Thus a^130<131^65, k+8<65, k odd implies k<=55.

| d | max retained odd k | retained per degree | excluded per degree |
|--:|--:|--:|--:|
|3|23|12|53|
|4,5|35|18|47|
|6|43|22|43|
|7,8|49|25|40|
|9,10,11|55|28|37|

Total 12+36+22+50+84=204 retained, 585-204=381 excluded, on the inherited exact positive integer relaxation. No candidate enumeration or solver execution; the 381 excluded branches are the mathematical consequence of (C), not 381 observed solver results. The exact comparison (C) may cut more branches; those are not counted here. This does not imply any retained branch is feasible. The overall degree range, original-E lattice and other geometric sources remain unchanged.

## Deductive controls and next proof boundary

* Nonzero relative norm and exact valuation: row sum plus degree-130 minimal polynomial exclude zero xi as in the frozen proof. At a unique totally ramified prime, the valuation calculation applies to every conjugate. In contrast, at split primes a single selected prime's valuation does NOT automatically equal the whole norm valuation. The proof only uses divisibility at ell.
* Positive control, prior toy d=4 with g_1=-2 and all other pairs zero: xi=2(2-z-z^-1), N=2^130*131^2 (the factor 131^2 follows from the two conjugate factors 1-z and 1-z^-1). Exact moment valuation is even and the toy fails the ell collision. Thus applying the ell-enhanced lower bound to it is invalid. This also corrects the illustrative 131 rather than 131^2 norm factor in the earlier minimum-global-feasibility control; the positive toy and actual sign-gap theorem do not depend on that illustrative norm value.
* At d=3 the first excluded odd k=25 has k+8=33>65/2; k=23 has k+8=31<65/2 and is deliberately not excluded by this band. At d=11 k=57 has k+8=65, contradicting the strict bound; k=55 is retained. These are matched boundary controls of the proof, not target tuple tests.
* A zero spectral value or a negative eigenvalue would invalidate the AM-GM step; no extension to indefinite tuples. The certificate relies on exact positivity, not floating-point output.

Next: freeze a coverage manifest that separately records the 381 deductively closed branches and 204 retained branches (or check the sharper exact integer comparison under pinned Rust). Do not silently change the existing 585-branch generator or claim parser acceptance. Independently replay collision/moment coefficients and manifest binding; then use bounded exact certificates for retained branches under the unchanged 512 MiB/120s caps. A simple independent collision-coefficient check can use the trace recurrence T_(j+1)=Tr(z0)*T_j-T_(j-1) for each sequence Tr(z0^-j) and Tr(alpha*z0^-j), with independently evaluated j=0,1 controls; no recurrence replay executed here. The parser, solver, independent review, actual H witness and aggregate CI are still absent. Even total short-norm absence would not reject the ppav or construct a Jacobian. General realization remains open; standing unchanged.

## Run report

Model GPT-6.2; exact served build, reasoning effort, provider session ID and concurrency cap unknown/not exposed; no effort override or delegation interface exposed, peak one coordinator, zero hosted jobs/delegates. No randomized work, benchmark, new Rust execution, Lean execution, solver verdict or independent scientific review. Hand arithmetic, valuation, AM-GM, boundary and count checks only. Run hash not recomputed in this proof. Dedicated KB/atlas lookup incomplete; workspace reconciliation remains premerge. Both drafts stay open; no merge requested or target dispatch.
