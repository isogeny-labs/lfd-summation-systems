# LFD-ECC2K130-JACOBIAN — ramified discriminant cutoff

2026-12-18 UTC. Written conditional theorem; no new executable experiment or solver verdict. Scope: the existing frozen minimum-only feasibility problem, not Jacobian nonexistence.

## Custody and choice

Live main base c480975d7b83d30c0636dcdfb4b0f159aafed122; main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01; branch predecessor 3c1f0c50f74bcb5c5e4c249eca810cadc69e3fa2, canonical 8c93dda66d6e4d43c0699c976d8675d76c45c128. Main/branch AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd consulted; docs and session-logs scoped AGENTS returned 404. #165/#168/#173 merged; #523 sole matching open draft, ACTIVE released writer claimed at a0042ffade02f696727d3f61f250be9d41f442ce. Workspace #432 prior cb5074271826ae66291060868f38bea21c354a75, claim b5eee86fcb8216c67dec45a8fd93e0b403e6c88c; AGENTS/ROUTER consulted. Exact lead searches in research-kb and crypto-autoresearcher empty; dedicated retrieval services not exposed, not novelty clearance. Public literature search on trace/discriminant methods (Aguirre–Peral, https://assets.cambridge.org/97805217/14679/excerpt/9780521714679_excerpt.pdf, search excerpt only; no PDF full analysis). Local git ls-remote failed DNS, rustc/cargo absent on PATH. Connected isolated branches; no local worktree. Choose a deductive check of the intended solver branch (3,19) before solver implementation.

## Distinct conjugates and ramified discriminant divisibility

Retain the exact hypotheses of the moment-norm and centered-norm cutoff: F=Q(sqrt(-7)), K=F(zeta_131), xi integral and fixed by complex conjugation, 130 strictly positive relative conjugates counted with multiplicity, trace 131*d, unique totally ramified P over the inert prime 131 of F, normalized v_P(131)=130 and v_P(xi)=k. The inherited frozen integer moment and spectral certificates supply these hypotheses. Set L=K^+, the real field of degree 130. Since F is imaginary, K=FL and Gal(K/F) acts on L with order 130.

Let r=[K:F(xi)], m=130/r. The subextension is totally ramified at P (the entire extension K/F is), so restriction of v_P to F(xi) is r times its normalized valuation. Hence r divides k as well as 130. In particular gcd(k,130)=1 implies r=1, m=130, and the 130 conjugates are distinct. In general the m distinct conjugates are the roots of the monic minimal polynomial of xi over Q, since F is linearly disjoint from the real field L. Their sum is S=131*d/r. Every conjugate has P-valuation k. Every nonzero difference therefore has valuation at least k. The positive integer discriminant Delta of the minimal polynomial satisfies

    v_P(Delta) >= k*m*(m-1)
    v_131(Delta) >= ceil(k*m*(m-1)/130)
    Delta >= 131^(ceil(k*m*(m-1)/130)).                 (1)

The full-degree case is Delta >= 131^(129*k). Do NOT use a discriminant of a list containing repeated roots: it vanishes. This restriction is essential for branches divisible by 5 or 13. No new collision-prime or norm-witness assumption is used.

## Sharp real simplex upper bound (proof)

For m>=2 distinct nonnegative real numbers with positive sum S, maximize Delta=product_(i<j)(x_i-x_j)^2 on the compact ordered simplex. A positive maximum exists (choose distinct points); collisions cannot maximize. At a maximizer the least root is zero, since subtracting a strictly positive minimum and rescaling to sum S would strictly increase all differences. Write the other s=m-1 roots as y_i>0. The stationarity equations of log Delta are

    2/y_i + 2*sum_(j!=i) 1/(y_i-y_j) = c.

Multiplying by y_i and summing shows c*S=s*(s+1). For monic P(X)=product(X-y_i), P''(y_i)/P'(y_i)=2*sum_(j!=i)1/(y_i-y_j), hence XP''+(2-cX)P'+csP=0: its degree is at most s-1 and it vanishes at s distinct roots. After scaling by c, the resulting monic Q_s satisfies XQ_s''+(2-X)Q_s'+sQ_s=0. This is the monic generalized Laguerre polynomial of parameter 1, unique by coefficient comparison, with c=m*(m-1)/S. Thus every maximizer has this same discriminant.

For completeness the monic generalized Laguerre polynomials Q_j^a have coefficients (-1)^(j-i)*j!/i!*binom(j+a,j-i) at X^i (here a=1). Direct coefficient comparison gives Q_0=1, Q_1=X-(a+1),

    Q_j=(X-(2j+a-1))*Q_(j-1)-(j-1)*(j+a-1)*Q_(j-2)
    X Q_j'=j Q_j+j(j+a) Q_(j-1).

Their root product is product_(i=1)^j(i+a). The recurrence evaluated at roots of Q_(j-1) gives abs Res(Q_j,Q_(j-1))=product_(i=1)^(j-1)[i(i+a)]^i. Evaluate the derivative identity at the roots of Q_j and divide by their product to obtain abs disc(Q_j)=product_(i=1)^j i^i*(i+a)^(i-1). In our application the roots are distinct by the maximizer argument. With the zero root included the discriminant is multiplied by the squared product of the positive roots, (m!)^2 at c=1. Consequently

    Delta <= (S/[m(m-1)])^(m(m-1))
             * m^m * product_(j=1)^(m-1) j^(2j).      (2)

This is an exact rational bound: (1) and (2) can be compared with integers after clearing denominators. It is independent of Fourier support. For the original strictly positive roots equality cannot occur, but non-strict (2) suffices.

## Three hand-certified new branches

For m=130, put f(t)=t log t, f(0)=0. Integral over [0,1] is -1/4, total variation 2/e. The difference of the right-endpoint Riemann sum multiplied by m and the integral multiplied by m is at most total variation, by bounding the error on each subinterval by its variation. Since f(1)=0, sum_(j=1)^(m-1) f(j/m) <= -m/4+2/e. Taking logs in (2) and rearranging gives

    log Delta/[m(m-1)] <= log(S/(m-1))
          + [log m - m/2 + 4/e]/(m-1)
       < log(131*d/129) - 58/129.

Here log 130<5 and 4/e<2. Meanwhile (1) gives lower bound k log(131)/130. Use log131>19/4: e<11/4 implies e^(3/4)<9/4 (cube/fourth power comparison), so e^(19/4)<(11/4)^4*(9/4)<131. Also e>8/3 implies e^5>130. Elementary positive exponential Taylor partial sums establish log(393/129)<9/8 (through term 4), log(524/129)<141/100 (through term 5), log(655/129)<33/20 (through term 5). Thus each following strict rational comparison proves contradiction:

| d | k | upper bound | lower bound | full degree |
|---:|---:|---:|---:|---|
| 3 | 19 | 9/8-58/129 | 19*19/(4*130) | gcd(19,130)=1 |
| 4 | 27 | 141/100-58/129 | 27*19/(4*130) | gcd(27,130)=1 |
| 5 | 33 | 33/20-58/129 | 33*19/(4*130) | gcd(33,130)=1 |

For each row the upper bound is strictly less than the lower (cross-multiply positive denominators). They are precisely the top previously retained branches for these degrees in the centered coverage receipt. At least 401/585 branches are conditionally theorem-excluded and at most 184 remain; only these three additional exclusions are claimed, not an exhaustive new partition. Zero solver-certified exclusions. No modified generator or prior manifest. The intended (3,19) solver instance is now conditionally impossible by this independent discriminant argument; (3,17) is the next unexcluded branch by the explicitly checked coverage, not established feasible.

## Controls and limitations

For m=2 the formula is Delta<=S^2, with maximum (0,S), exactly as direct computation. For m=3, S=6, Q_2=X^2-6X+6 gives roots 3+-sqrt(3), squared product 36 and squared difference 12, hence Delta=432, agreeing with (2). A rational xi has only one distinct conjugate and k multiple 130; the full-degree discriminant argument cannot be applied. More generally k divisible by 5 or 13 needs separate subdegree cases. These are written mathematical controls, not target tuple tests; no random inputs or seeds. No scientific execution, no Rust/Lean/solver, no timing or aggregate CI, no independent scientific reviewer, no actual target H or geometry. The result relies on inherited moment, positivity and field certificates; no claim that short-norm absence implies non-Jacobian.

## Open threads / Run report

GPT-6.2; exact build, effort, session ID and concurrency cap not exposed; no effort/delegation interface, peak one coordinator and zero delegates or hosted jobs. Run hash not recomputed. Next verify the exact integer comparison (1)-(2) across all 585 frozen branches using pinned Rust under unchanged caps, covering every possible r dividing gcd(k,130), only then choose first remaining branch and implement manifest-bound external certificate parser; preserve censors. Independent review and direct target matrix remain open. General realization open, standing unchanged. Both drafts, no merge requested; no target dispatch.
