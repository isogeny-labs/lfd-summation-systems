# LFD-ECC2K130-JACOBIAN — universal nine-unit imaginary energy obstruction

2026-12-26 UTC. Written conditional proof for the original exact Gram/root branch (d,k)=(3,7), E_B=9. No claim of general Jacobian nonexistence.

## Custody and recovery
Default main afb05e386968740b5507ab8399460cbfdd5abc75; canonical c4f52829747faeb0f279a81458bcf51b61a498ff; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read, docs and session-logs scoped AGENTS 404. #165/#168/#173 merged. #722 externally closed as landed 19:11 UTC, last head 4014c0a35bae506271e9f3f975208addbfbcb87f was ACTIVE-only E_B=9 registration (created 14:33 UTC). Previous scheduled invocation completed; no open same-lead draft found. Tracking-first successor #728 at 1d2c8bcec631fd1f3ec3467341dc5ff436e50e1e, linked at 7754f0c8683baa7c067c80aad4db6ed788c1f549. Workspace #936 also merged; live index inspected, prior result preserved. KB repository README accessible, exact lead searches in KB and crypto-autoresearcher empty; dedicated live catalog/atlas query unavailable, no inference of absence. Original panel run 51890774316 queued, zero artifacts at preflight; no duplicate dispatch or frozen-file change.

Pinned premises: support fourth-moment proof blob 611e90cf838f697cf917d8360922ddce54adf450, focused moment cap proof 2c750277cedcfab19cc7c52502dc64b8afb4bc16 and terminal receipt 6653a5d2d82a5d0a72c1068ea21217d6841717e8, seven-unit Jensen/Pollard proof fdd89ccc1a5972536bc8a5dee6a4451ed667e42c. The focused receipt reports exactly two residual energy values 7 and 9 after its strict energy cuts at 11 and 17, conditional on inherited earlier coverage; its 442 retained E_B=9 magnitude histograms are not concrete vectors.

## Nine-unit extension
For d=3 the inherited polygon gives |B_j|<=1; E_B=9 therefore means exactly nine unit signed coordinates, not one coefficient of magnitude three. Let R be the nine corresponding signed residues in C_131, disjoint from -R, and F=sum(X^r-X^-r). The exact support proof applies for arbitrary unit support size e:
  Q=sum c_i^2=131*7*e/4,
  Q4=sum c_i^4=131*49*M/32,
  M=[X^0]F^4=sum_t ([X^t]F^2)^2.
The quotient Q4/Q=7M/(8e) is NOT M/8 unless e=7. For e=9, Q=8253/4 and Q4/Q=7M/72. The real trace T=393/2, positive conjugate pairs a_i +/- c_i, and necessary N>=ell*131^7 are unchanged by changing E_B within this same (d,k) branch.

For A=R union -R, n=18, let r_t=(1_A*1_A)(t). Since |[X^t]F^2|<=r_t and F^2 is symmetric, M<=sum r_t^2. Pollard's theorem (Mazur, Acta Arith. 171 (2015), Theorem 5.3, DOI 10.4064/aa171-3-2, https://www.impan.pl/shop/en/publication/transaction/download/product/91024#page=11) gives sum_t min(j,r_t)>=j(36-j) for j=1..17: 131 is prime, 36<131. For integer 0<=r<=18, r^2=35r-2 sum_{j=1}^{17}min(j,r). Since sum r_t=324, sum j=153, sum j^2=1785,
  M<=35*324-2*(36*153-1785)=11340-7446=3894.
Unsigned consecutive 18-element interval attains this bound (triangular multiplicities); it is a matched unsigned control, not an admissible signed target.

Reuse the size-biased Jensen proof at lambda=6/5: H(u)=log(2(1+sqrt(1+lambda^2*u))/lambda^2)-(1+sqrt(1+lambda^2*u)), g(u)=(H(u)-H(0))/u, continuous at zero. H''>0,H'''<0 prove g increasing and concave by integral of H'(tu). Hence log N<=lambda*T+65H(0)+Q*g(Q4/Q). For clarity, the derivative check is H'=-lambda^2/(2(1+s)), H''=lambda^4/(4s(1+s)^2), H'''=-lambda^6(1+3s)/(8s^3(1+s)^3) with s=sqrt(1+lambda^2*u).

Choose rational u0=14375/36, with s=24. Then 7M/72<=27258/72<28750/72=u0. H(0)=log(25/9)-2, H(u0)-H(0)=log(25/2)-23. Also Q/u0=74277/14375>51/10 (742770>733125). By monotonicity,
  log N <= 529/5 + 65 log(25/9) + (74277/14375)(log(25/2)-23).
Strict rational comparisons: log(25/9)<21/20 because the degree-three exponential partial sum at 21/20 equals 134121/48000>25/9 (1207089>1200000). log(25/2)<3 because the degree-three exponential partial sum at 3 is 13>25/2. Since the last factor is negative,
  log N < 529/5 + 65*(21/20) - (51/10)*20
        =1441/20=72.05 < 368/5=73.6 < log(ell*131^7).
The last lower bound is inherited from the prior exact norm proof (N0=96995990158986042179921509692731; 6*N0>7*2^106, log2>693/1000 and log(7/6)>2/13). Thus positivity plus the inherited norm lower bound is impossible for every nine-unit signed imaginary support, without enumerating real completions, even moments or trigonometric approximations.

## Scope and combined implication
This is a new written conditional E_B=9 obstruction. Together with the seven-unit proof, and conditional on the earlier exact root/energy coverage which leaves only E_B=7,9 (focused terminal receipt above), it supplies a candidate full (3,7) branch exclusion. Do not increment the archived 426/585 conditional whole-branch count (159 unresolved), 94 prior relaxed histograms or zero solver-certified branches until that coverage chain and the norm/Gram assumptions have independent review and reconciliation. No measured row count, no general ppav/Jacobian verdict. Original panel still needed for its frozen regression contract; do not reinterpret queued or censored data as exclusion.

## Validation and run report
Same-coordinator deductive check: support-to-energy identity and e-dependent quotient; Pollard multiplicity identity via successive differences (both zero at r=0, increments 2r-1); sum j and j^2 and exact unsigned triangular control; u0 and rational cross-products; two exponential Taylor lower comparisons; final rational gap. These are explicit hand arithmetic and symbolic checks, not executed Rust or independent scientific review. Pollard theorem checked against the published statement, not formally reproved; web PDF screenshot request could not resolve content type. No RNG, timing, target dispatch, or changed frozen input. GPT-6.2, exact build/effort/session/concurrency cap unknown; one coordinator, zero delegates; no runtime override exposed; run hash not recomputed. Next independently review the original norm/Gram premises and complete 7/9 energy-coverage chain, reconcile conditional branch count only after that; terminal original frozen panel and 28 prior predictions, aggregate CI and official workspace regeneration remain outstanding. Keep draft, no merge requested.
