# Weighted rational theta-translate census
2026-12-17 UTC | LFD-ECC2K130-JACOBIAN | written necessary condition, not a target experiment.

## Scope and inputs

Continue #523 from 6640f1af549585e8cbcda40dee030a27717d84d2; tracking claim 00811a52278833033f234baee99c829c36915af9. Workspace #432 claim 02fb56eb61a0111616b11f7a27cdaeb2506790ef. The canonical source at the starting head is blob 9a4073d07d02a2256504e53fe9cc336e60a677f7. Reuse the previously proved rational theta translate intersection description (2026-12-03-jacobian-rational-theta-intersection.md) and the weighted single-theta census (2026-12-16). No change to earlier closed cover classes, evaluation-barrier retraction, or admissibility gates. New obligation: derive a necessary census on the intersection, not merely the separate theta count. Prediction: a genuine Jacobian passes the inequality below for its rational point difference; a product need not. Positive and negative controls are exact hand counts, not random or executable measurements. No exhaustive novelty claim.

## 1. Exact Riemann–Roch calculation

Let C be a smooth geometrically connected nonhyperelliptic genus g>=3 curve over F_q with distinct rational points P,Q. Put a=[P-Q]. In Pic^(g-1), let X be the intersection where L and L+a lie on theta. For any rational L set M=L(-Q), N=K_C-M-P-Q, and

    r=h0(M(Q)), s=h0(M(P)), u=h0(M), v=h0(N), m=min(r,s).

Degree M=g-2, hence h0(K_C-M)=u+1. Evaluate sections of K_C-M at P,Q. Let e_P,e_Q be the individual evaluation ranks (0 or 1), and e the joint rank (0,1,2). Riemann–Roch in degree g-1 gives s=u+1-e_P and r=u+1-e_Q; v=u+1-e.

Complete possibilities:
* e_P=e_Q=0: e=0, r=s=u+1, (u,v)=(m-1,m).
* exactly one individual rank is 1: e=1, |r-s|=1, u=v=m.
* both ranks 1 and joint rank 1: r=s=u, u=v=m.
* both ranks 1 and joint rank 2: r=s=u, (u,v)=(m,m-1).
The last case requires u>=1. Thus max(u,v)=m always. On X, each pair is either (m,m), (m-1,m), or (m,m-1). Write E_j for the number of rational points of X with m=j and unequal u,v. This uses exact section dimensions, not a guess based on theta equations. Rational line bundles exist in these Picard classes over a finite field (trivial Brauer group).

Define w_q(k)=1+q+...+q^(k-1) for k>0 and w_q(0)=0. Let B be the number of effective rational divisors of degree g-2, equivalently [t^(g-2)] Z_C(t). Abel fibers give sum_L w_q(u)=B=sum_L w_q(v), since both L->M and L->N are bijections of the rational Picard sets. Riemann–Kempf identifies r,s with the multiplicities of the respective theta divisors on X. Put I=sum_{L in X(F_q)} w_q(min(r,s)), and T=#X(F_q). Points outside X contribute zero to both sums. Then

    2 I - 2 B = sum_{j>=1} q^(j-1) E_j.                    (1)

Consequently

    B <= I,          (q+1) I <= 2 q B + T.                (2)

Indeed each unequal pair contributes w_q(m)-w_q(m-1)=q^(m-1) to the difference, and each equal pair contributes zero. Also w_q(u)+w_q(v)>=w_q(m)+w_q(m-1), so q times the sum is >=(q+1)I-T. No division by q inside a field is involved.

The two reduced components established in the prior nonhyperelliptic proof are the supports u>0 and v>0. Their complement of the overlap is the smooth locus of X; the prior tangent proof shows transverse intersection there, and the overlap is singular because two components meet. Thus E_1=S=#X_sm(F_q). The involution L->K_C-L-a exchanges M and N, so each E_j is even, including S, whether or not there are rational fixed points elsewhere on X. Over F2, (1) implies

    I = B + S/2 + E_2 + 2 E_3 + ...,
    T + S/2 = B (mod 2),
    I = B + S/2 + E_2 (mod 4).                            (3)

The equality mod 2 uses w_2(m) odd for m>0; E_j even. E_2 is defined by section dimensions on the two Abel fibers; do not infer it just from theta multiplicities. The first inequality and (q+1) bound in (2) depend only on theta multiplicities and rational membership. The smooth-count congruence needs the full reduced intersection and its smooth rational locus. Neither is a universal sufficient Torelli criterion.

## 2. Target specialization

The pinned numerator is the quotient of 1-s_131 t^131+2^131 t^262 by 1+t+2t^2, with s_1=-1. For degree 128 (<131), B is the coefficient of 1/((1-t)(1-2t)(1+t+2t^2)). The denominator expands to 1-2t+t^2-4t^3+4t^4. With c_n=0 for negative n, c_0=1, c_n=2c_(n-1)-c_(n-2)+4c_(n-3)-4c_(n-4). Written modular control: c_1..c_8 modulo 8 are 2,3,0,1,6,7,4,5; c_9..c_12 repeat 2,3,0,1. Order-four recurrence implies period eight from index 1. Hence B=c_128=5 mod 8. Check c_1=2, c_2=3, c_3=8 directly from two rational points, no degree-two places, four degree-three places.

A hypothetical Jacobian of this Weil class has exactly two rational points and is nonhyperelliptic by the inherited result. Therefore at least one nonzero a in its prime-order rational group must satisfy B<=I_a and 3I_a<=4B+T_a; furthermore T_a+S_a/2=1 mod 2. A direction violating any one is excluded as the point difference; rejection of a ppav requires ruling out every possible direction. No target count, variation inside the target class, fast evaluator, or class-wide exclusion established. This extends the existing single-theta weighted gate and two-component intersection gate with a genuinely separate intersection census; it does not resolve the open individual theta mod-four universality question.

## 3. Exact controls

Positive: reuse the prior smooth nonhyperelliptic plane quartic x^3 y+y^3 z+z^3 x=0 over F2. Its only rational points are the three coordinate points P=(1:0:0), Q=(0:1:0), R=(0:0:1), as checked by the seven projective points. B=#C(F2)=3. The two components of X are copies of C; their overlap is exactly one rational point because the line through P,Q has divisor P+3Q, leaving Q+Q after subtracting P+Q. Thus T=5, S=4. Every effective degree-two bundle has h0=1 (nonhyperelliptic); I=5, E_1=4, E_j=0 for j>=2. Check 2I-2B=4, 3I=15<=4B+T=17, T+S/2=7 odd.

Negative: take the product of three copies of E/F2 with #E(F2)=4 (trace -1), product principal polarization, all three shift coordinates nonzero. Theta multiplicity is the number of zero coordinates; shifted multiplicity the number equal to the corresponding nonzero negative shift. Both memberships imply disjoint nonempty subsets of a three-element coordinate set, hence m=1. Inclusion-exclusion gives T=I=4^3-2*3^3+2^3=18. Its virtual genus-three curve has degree-one divisor count B=3-3*(-1)=6; 3I=54>4B+T=42. This product fails the numerical inequality at every shift with all coordinates nonzero. Shifts with any zero coordinate have common divisor components and fail the earlier proper-intersection requirement. This is not an indecomposable or same-target-class negative, and failure does not demonstrate discriminatory power within the target class.

## 4. Validation, publication and next step

Written exhaustive two-point evaluation-rank cases, Riemann–Roch/Abel-fiber argument, characteristic-two intersection/smooth-locus argument inherited from the earlier written proof, hand recurrence (including initial closed-place check) and matched genus-three positive/decomposable negative controls. No new scientific computation, randomized treatment, Rust compilation, benchmark, CI, independent reviewer, or target geometry. No frozen contract, standing or dispatch change. No seed manifest needed for these deterministic written identities.

Preflight retrieved current default and PR state, root AGENTS, canonical branch and prior proof; scoped docs and session-logs AGENTS returned 404. #165/#168/#173 and old #474/#457/#436/#461/#522/#521 confirmed merged. Only compatible current same-lead draft #523 and workspace #432 used; previous released ownership markers acquired using tracking-only commits. KB registry and knowledge repository README read; dedicated research-KB/atlas endpoint unavailable and atlas script UTF-8 fetch returned HTTP 400. No exhaustive prior-art conclusion. Connected contents API used on isolated pre-existing branches; no local worktree. Main/branch workspace index comparison: 464 unique records each, nonlead records identical by id; incumbent lead record had 208 open entries including 207 preceding checkpoints. Workspace PR already not mergeable; do not overwrite other sessions or bypass eventual integration checks.

Model GPT-6.2; exact build, reasoning effort, provider session ID and concurrency cap unknown; no delegation/effort override exposed, peak one coordinator and zero hosted jobs. Independent scientific review remains open. Next: review inherited intersection and multiplicity premises and qualify the numerical inequality on identity-bound polarized controls; investigate whether any target-specific simplification of intersection counts is possible. Actual target evaluation remains subject to all existing containment/replay/authorization gates. General realization remains open; no merge requested.
