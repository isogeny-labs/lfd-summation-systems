# LFD-ECC2K130-JACOBIAN — centered algebraic norm cutoff

2026-12-18 UTC. Conditional obstruction for the frozen minimum-only integer relaxation, not a Jacobian verdict. No modification to existing root rows, prior coverage manifest, or polarization premises.

## Custody
Main base c480975d7b83d30c0636dcdfb4b0f159aafed122, main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01; branch prior head 297be80be6bee8a57d5565a91a1de65111eea880, canonical blob f6b6a81c31a0c3077fbc293fd0ef5cadee93b7e7. Main/branch AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read, scoped docs and session-logs AGENTS 404. #165/#168/#173 merged; #523 sole matching open draft, previous writer released; claim fbae735407b7c3949ce1a5e62c54d70f746719d3. Workspace #432 open draft prior 0febd0d2bbbcb24b8506baae77935b73c6d2838c, claim 509e49ed4d5fa91a711c8340c501a816ae91c819, AGENTS f424667ae419767404f759858daeb9c525eabc59 and ROUTER consulted. Exact lead searches in research-kb and crypto-autoresearcher returned no hits; dedicated services not exposed, not novelty clearance. Public exact solver lookup https://www.scipopt.org/doc/html/EXACT.php and https://github.com/scipopt/vipr; no external solver used. Local git ls-remote failed DNS; Rust and Cargo absent on PATH. Connected isolated branches used.

## Algebraic separation from the integer center

Use frozen xi=d+sum_(j=1)^65(g_j z^(-j)+bar(g_j) z^j), F=Q(alpha), K=F(z), z=zeta_131; all 130 relative conjugates lambda_i real, strictly positive by the inherited discrete sign certificate. By the row-sum constraint their sum is 131*d. Previous moment-norm proof gives N=product lambda_i >=131^k*ell for ell=146505763881528721.

Crucial extra constraint: xi-d is a nonzero algebraic integer. Indeed, multiplying xi-d by z^65 gives a polynomial evaluation of degree at most 130 with middle (degree 65) coefficient zero. If it vanished, irreducibility of Phi_131 over F would force the polynomial to be a scalar multiple of Phi_131. The middle coefficient forces that scalar to vanish. All g_j would then be zero, contradicting the exact row sum for d>0. Thus |N_(K/F)(xi-d)| is a nonzero integer in absolute value (it is rational by reality/conjugation, integral by integrality). In particular
    product_i |lambda_i-d| >= 1.
AM-GM gives sum_i |lambda_i-d| >= 130.

Put n=130, mu=131*d/130 and t_i=lambda_i/mu. Then sum t_i=n, and the reverse triangle inequality gives
    sum |lambda_i-mu| >= 130-130*(mu-d) = 130-d.
Consequently with D=2*131*d and S=130-d, we have sum |t_i-1| >= 2*n*S/D.
Cauchy-Schwarz applied to |sqrt(t_i)-1|*(sqrt(t_i)+1) implies
    (sum |t_i-1|)^2 <= (2*n-2*sum sqrt(t_i))*(2*n+2*sum sqrt(t_i)).
Thus (sum sqrt(t_i)/n)^2 <= 1-(S/D)^2. A second AM-GM on the positive square roots proves
    N <= (mu*(1-(S/D)^2))^130.
Combined with the frozen lower bound this gives the exact necessary integer inequality
    131^k*ell*(130*D^2)^130 <= (131*d*(D^2-S^2))^130.
No numerical spectral evaluation, support assumption, extra collision prime, or ideal-class assumption enters this step. Only the frozen integrality, positivity, field, row sum and valuation/divisibility premises are used. Strict reversal is a conditional theorem exclusion, equality is not. The shifted norm argument would be invalid for arbitrary rational LP tuples: for the uniform rational tuple lambda_i=mu, product |lambda_i-d|=(d/130)^130<1, which is precisely why the new inequality does not follow from the continuous relaxation alone.

## Coverage and controls

Exact same-coordinator JS BigInt cross-check of all 585 comparisons, retaining the previous partition separately, gives:
d=3..11 retained counts 10,14,17,20,22,24,25,27,28; 187 unresolved, 398 conditional exclusions, zero solver-certified. Exactly the former retained branches (3,21), (4,29), (5,35) are newly excluded. Their predecessor branches (3,19),(4,27),(5,33) pass this necessary comparison, not necessarily the original root system. Thus the intended (3,21) first solver branch can be closed deductively, not counted as a solver run. Use (3,19) next. The proof also establishes that no old exclusion can be lost, since S>0 and D>S over the entire frozen range.

New [Rust replay](2026-12-18-jacobian-centered-norm-coverage.rs), commit 9959759a0eb537078f1485eea3bd1c4e906b5945 blob 7374acd1346c770449e646f46ee6797f63fcd43d; [separate manifest](2026-12-18-jacobian-centered-norm-coverage.txt), commit 801b0b8c9c9aa4781f3350afdbed57800ea1dd89 blob 59dcc0f83da3f8c626c230f732e8222ad2e009f2. Source inherits the frozen exact GMP comparison and manifest, never invokes the root solver or prints large GMP integers through the inherited fixed decimal buffer. Boundary and modified-manifest controls specified. At proof publication Rust replay pending; see subsequent receipt for actual execution status. No randomized work, seeds not applicable. Same coordinator mathematical review and exact integer comparison, not an independent scientific reviewer.

## Open threads / run report
Model GPT-6.2; exact build, reasoning effort, provider session ID and concurrency cap unexposed; no delegation/effort control. Run hash not recomputed. No new target H, proof parser, solver verdict, geometry, independent review or aggregate CI. Next execute source-bound Rust coverage under existing 512 MiB/120s limits, then manifest-bound external certificate parser and first retained branch (3,19) under unchanged gates; preserve all censors. The full original-E minimum question and general Jacobian realization remain open. Even total short-norm absence is not a ppav rejection. Standing unchanged; both drafts remain open, no merge requested or target dispatch.
