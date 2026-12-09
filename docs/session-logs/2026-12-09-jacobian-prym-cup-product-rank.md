# LFD-ECC2K130-JACOBIAN: geometric cup-product rank audit

2026-12-09 UTC. Conditional written negative result for the proposed transverse normal rank obstruction; not a Jacobian verdict.

## Run report / custody

Main/base 800dbdd344d6fa05e1c38dab8680b41b446d9fc6, #519 merged with canonical and residual-series proof (main blob a2eae3006264c971f30e067d7e157e0ab7477740). #168/#173 verified merged; live same-lead open search empty and #519 writer released. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd inspected, not executed; docs and session-logs scoped AGENTS 404. Isolated remote branch, tracking 5383b3a716f2bb79beed9499928616016a935e69, ownership linked 54a0492a1566be76441465431bac447a6fcba692, draft #520. Read #508 norm residue (55a98c3d77684b311e52e9f1d76615349d1779cf), explicit slices (671360cee11677cfc825c0723b4d601e4fc8a628), #509 rank and #516 conormal reports live. Workspace root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57; #432 draft head 4bd089a2f0eab3f01ffd9c7082bd7277c2a1736c and its index blob 12d3e2ebfffe267330b4bbbdf635355684ea304e read. KB sources registry dc0e44b72a890850c4c3573b1c71c5423f4b7269 and live org search recovered source notes; exact workspace atlas query empty, guessed atlas file 404, dedicated KB/atlas tools not exposed. GPT-6.2, exact build/effort/provider session/concurrency cap unknown, no overrides or delegate tools exposed, peak one coordinator zero delegates. Run hash not recomputed. No clone, Rust, randomized work, actual geometry, target dispatch, independent review, aggregate CI or frozen contract change.

## Proposition and scope

Assume the geometric hypotheses of #509 and a transverse common smooth point of the fixed theta constituents (conditionally available in the #519 branch). On the actual curve N with its etale double map pi:N->M, the geometric cup-product calculation forces the same rank <=2 as #509. It does not provide an independent lower bound in conflict with it. In fact the cross matrix is the sum of two outer products of explicit trace conormals. Thus retire comparison with the <=2 upper bound as a discriminator on this already assumed geometry; retain it as a consistency check on independently specified ppav theta equations. A stronger test would require additional geometry not implied by the four section dimensions.

## Proof

Let tau be the free involution of pi, r the commuting order-three automorphism, and L the line at the even fixed point. Nm_pi L=K_M supplies the natural tau-compatible identification L tensor tau^*L=K_N. Let T=ker(d Nm_pi) in H1(N,O_N), the tangent to the Prym. The norm differential is field trace on H1 (from first-order transition units); its dual is pullback H0(M,K_M)->H0(N,K_N), injective by separability. Hence T has dimension 390 and its dual is the quotient of H0(N,K_N) by pi^*H0(M,K_M).

For s,t in H0(N,L), the first-order lifting obstruction to s, paired with tau^*t in H0(N,K_N L^-1), is
    a_v(s,t)=<v, s tau^*t>.
This follows by deforming line-bundle transition functions g_ij to g_ij(1+epsilon v_ij); the Cech connecting cocycle for s is v_ij s, and Serre duality gives the displayed expression. On T, the sum a_v(s,t)+a_v(t,s) is zero: the sum of the product differential and its tau conjugate descends to M. The diagonal is zero because s tau^*s is invariant and descends. Invariant regular differentials descend by etale descent; no division by two is used. Thus the obstruction matrix on T is alternating.

The alternating graph matrix in the residue proof has precisely this first-order block after choosing the kernel basis and identifying the cokernel via the norm pairing: the derivative of a two-term presentation on its kernel, projected to its cokernel, is the same Cech obstruction (lift a kernel vector and differentiate the presentation). Changing kernel or duality frames changes the alternating form by congruence and a unit. Consequently its Pfaffian quadratic leading term can be computed with a_v. This is a first-order identification only, not an assertion that all higher terms are given by linear cup products.

Choose a section basis (s0,s1,u,w) of r weights (0,0,1,2), using the direct sum from #509. Let T0,T1,T2 denote the tangent character spaces, each dimension 130. The weight of v for a nonzero pairing is the negative of the sum of the section weights, by r-equivariance. With x in T0, Y in T1, Z in T2, the alternating block has entries
    a01=A(x), a23=B(x),
    a02=alpha0(Z), a12=alpha1(Z),
    a03=beta0(Y), a13=beta1(Y).
At a transverse fixed point A and B are independent by the fixed Pfaffian restriction. In characteristic two the full quadratic is
    q=A B + alpha0(Z) beta1(Y) + alpha1(Z) beta0(Y).
Therefore M_cross = beta1 alpha0^t + beta0 alpha1^t in any dual bases (up to overall nonzero normalization), so rank <=2 by factorization through a two-dimensional space. This direct geometric derivation does not use the six-dimensional polar rank subtraction of #509. If both pairs of covectors are independent the product has rank exactly two, since the map from T2 onto k^2 is surjective and the map k^2 into T1^* is injective. If either pair is dependent the rank is <=1. No higher rank can occur even on an actual transverse point, regardless of the size of the ambient normal space.

## Explicit trace covectors

The #508 shifted slice has fixed sections s0 and s1=y s0 by the global p_*O(R1+R2) basis; pull them to N. The AS function y on N satisfies tau(y)=y+1 and is r-invariant; k(N)=k(M)(y). Write u/s0=F=C+yD with C,D in k(M), uniquely, and let omega0=s0 tau^*s0, the pullback of a regular differential on M, nonzero. The quotient dual T^* can equivalently be embedded in H0(M,K_M) by trace of differentials: kernel is the invariant differential subspace in characteristic two, precisely the pullbacks. Thus covectors represented by s0 tau^*u and y s0 tau^*u correspond, respectively, to the two trace differentials
    D omega0, C omega0
(view omega0 on M in these expressions). Indeed tau(F)=C+(y+1)D, Tr(tau F)=D, Tr(y tau F)=C. The products are regular differentials because they are traces of regular products upstairs, even when C,D have poles. These covectors are supported on the required nontrivial tangent character; neither pair can vanish simultaneously for nonzero u. Their span has dimension one exactly when C,D are k-linearly dependent, equivalently F=(a+b y)G with a,b constants not both zero and G in k(M). Apply the identical formula to w for the beta pair. This is a concrete condition for rank two, but rank two is allowed by #509; establishing it would not eliminate the surviving branch. No actual target section or pole divisor was constructed.

## Written matched controls

Formal local alternating matrices with A=x1, B=x2, alpha0=Z1, alpha1=Z2, beta0=Y1, beta1=Y2 give rank two; setting alpha1=0 gives rank at most one while the same fixed transverse equation persists. The invariant negative model x1*x2+Y1*Z1+Y2*Z2+Y3*Z3 cannot come from the displayed four-section cup pairing, since its cross rank is three. In the AS rational-function identity F=G gives (D,C)=(0,G), F=yG gives (G,0), and F=(h+y)G for nonconstant h in k(M) gives two independent covectors formally; none is asserted to be an actual regular section of L. In characteristic two the trace of a descended differential is zero, not twice a nonzero differential; etaleness is essential for the kernel identification. At a nontransverse point the four-section decomposition may fail and this exact 2x2 factorization is not asserted. Same-coordinator written Cech, trace, weight and matrix checks only, no independent reviewer or executed scientific computation.

## Open threads

The #509 upper-rank gate is automatic on the assumed N geometry, including #519's transverse branch. Do not spend a new iteration trying to obtain rank >2 from that same cup-product matrix. Preserve the conditional transverse result; it is not a case exclusion. A genuinely separate next obligation: audit the inherited cyclic closure/gluing certificate against an independently specified polarization invariant, or the exceptional #519 branch R0 in E (seek a simple unramified norm root) and d=1, only if needed for a different discriminating invariant. Prefer independent review of the conditional geometry and global cycle/authorized containment-replay. Cases I/III survive, general genus-130 realization remains open; scientific standing unchanged. No merge requested.
