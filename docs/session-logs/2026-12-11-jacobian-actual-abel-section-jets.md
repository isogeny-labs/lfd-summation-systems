# LFD-ECC2K130-JACOBIAN — actual local Abel-theta section jets

2026-12-11 UTC. Written exact mathematical evaluation, not a new executable replay. Existing #523, preflight head 4773f2dd334a45ff363ef2543b1130e637926e61, ACTIVE claim 13f9eca6eb8bc192af4b1dde62d45d0e5c8834ec, main c480975d7b83d30c0636dcdfb4b0f159aafed122. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; docs and session-logs scoped AGENTS absent (404). #165/#168/#173 merged; #523 only open exact-lead search hit, previous writer released. Frozen references: Klein controls blob 3f08182c2f0c265c8941624d33f5077677384fec, matrices c1516f9fb8b0127a245d8949c64f3860a13fbcba, adapter 9f1afa9e00ffe4ca374e47fe5ab412f949e5138d. KB and knowledge READMEs accessible, exact-lead code searches in research-kb and crypto-autoresearcher empty; dedicated catalog and atlas interface unavailable, no exhaustive prior-art assertion.

## Actual local section, not inversion of the expected answer

On the same smooth plane Klein quartic C and at each frozen effective degree-two D, choose a third point S with nonzero value of the canonical normal differential. The map from the formal neighborhood of (D,S) in Sym^2 C x C to Pic^2 C, sending (D',S') to O(D'+S'-S), is etale: the two Abel tangent columns are independent (h0(D)=1), and the third is outside their span. Therefore in its completed local ring a local equation of W_2 is precisely the third parameter w at S. Indeed w=0 parametrizes the smooth Abel theta germ, and the etale chart identifies its reduced Cartier ideal. Translation to the symmetric theta does not change invariant derivatives. No global theta trivialization or target section is constructed. This gives a genuine section germ with specified unit gauge, not mixed coefficients chosen to match B.

Let q=(u,v,w) be these local parameters and M(q) be the matrix expressing the pulled-back invariant canonical coframe in dq. Let N=M(0)^(-1). At the origin D_i q_j=N_ji, a=row_3(N) as a covector, and differentiating M(q)^(-1) yields
  H_ij = sum_s N_si [a (partial_s M)(0) N_col_j]
in characteristic two, for the actual equation f=w. This comes from differentiating D_j w and inverse matrices, not differentiating the canonical Gauss line or assuming any expected restricted matrix. Mixed frame normalization: first set X=M(0)q, then replace X_k by X_k+sum_(i<j)(D_iD_j X_k)(0) X_i X_j. By the earlier normalization lemma, f in the resulting coordinates has linear coefficients a_i and mixed coefficients m_ij=H_ij, pure-square coefficients not needed. All derivatives below are formal first-order coframe expansions; the actual section germ is w exactly.

## Frozen A: transverse secant Q+R

Q=(0,0,1), R=(r,r,1), r^3+r^2+1=0; use y at Q and x-r at R. Choose auxiliary S=(1,0,0), parameter z in x=1. The canonical coframe in the three charts follows from adjunction: (x,y,1)dy/F_x at Q, (x,y,1)dx/F_y at R, (1,y,z)dz/F_y at S. In char 2 signs agree. At Q and S the other local coordinate vanishes to order 3, hence the coframe columns and their first derivatives are
  M1=(0,0,1), M1'=(0,1,0);
  M3=(1,0,0), M3'=(0,0,1).
At R, F_y=1, y'=r^2, (F_y)'=r^2. Thus M2=(r,r,1), M2'=(r^2,1,r^2), using r^3+r^2=1. Each column depends only on its own parameter. N has rows (0,1/r,1), (0,1/r,0), (1,1,0). The coefficients a.M_s' are 1, r^2+1, 0. Therefore H=sum_s (a.M_s') N_s^t N_s, giving
  a=(1,1,0), H=[[0,0,0],[0,1,1/r],[0,1/r,1]].
Actual normalized mixed tuple (m01,m02,m12)=(0,0,1/r). The earlier reconstructed tuple (0,1/r,0) differs by gauge b=(0,0,1/r), not by a geometric discrepancy. With the unchanged T columns (0,0,1),(r,r,1), direct multiplication gives B=diag(1,r^2+1), rank 2. The diagonal is also the independent Cartier prediction.

## Frozen B: doubled flex 2P

P=(0,1,0), parameter t=x in y=1, z=t^3+O(t^10), F_z=1+t z^2. Use unordered root coordinates u=t1*t2, v=t1+t2, so the divisor is t^2+v t+u=0; choose auxiliary Q=(0,0,1), parameter w=y there. For any regular differential h(t)dt, the invariant Abel pullback on the distinct-root locus has du coefficient (h(t1)+h(t2))/(t1+t2) and dv coefficient (t1*h(t1)+t2*h(t2))/(t1+t2). These symmetric divided differences extend regularly to the doubled divisor; the formula is an identity of regular differentials by density. In the canonical coframe h=(t,1,z)/F_z, only terms through t^3 contribute to the first-order u,v coefficients: the higher terms begin at t^7 or higher, and symmetric divided differences of those have ordinary (u,v)-degree >=2. For h=t the coefficients are 1,v; for h=1 they are 0,1; for h=t^3 they are v^2+u,v^3. The actual pulled-back coframe modulo (u,v,w)^2 is consequently
  M(q)=[[1,v,0],[0,1,w],[u,0,1]].
M(0)=I and f=w. The inverse to first order has the same off-diagonal terms. Thus a=(0,0,1), H=diag(1,0,0), mixed tuple (0,0,0), and T=e_x,e_y gives diag(1,0). In this chart mixed frame derivatives already vanish at the origin. This computes the actual section derivative in the symmetric repeated-divisor chart, independently of the earlier flex normal calculation. An ordered coincident-point chart would not be etale and is not substituted.

## Frozen C: bitangent U+V

U=(s,1,s+1), V=(s+1,1,s), s^2+s+1=0. Work over F4 here, not F8: these support points are not F8-rational. Use x as parameter on y=1 at each point; F_z(U)=s, F_z(V)=s+1, both nonzero. M1,M2 are the respective canonical coordinate columns divided by these nonzero derivatives. Both are annihilated by a=(1,1,1) and are independent. Auxiliary Q, w=y, supplies M3=(0,0,1), M3'=(0,1,0), so a is exactly the third row of N. Because the line x+y+z is tangent at both support points, its value in the local parameter vanishes to order two; the unit denominators do not change the vanishing of its first derivative. Thus a.M1'=a.M2'=0, a.M3'=1. H=a^t a, the all-ones matrix. Actual mixed tuple (1,1,1) is defined over F2, even though the derivation uses F4. With T=(1,1,0),(0,1,1), B=0. Earlier reconstructed tuple (0,1,0) is gauge equivalent via b=(0,1,0). The chart computation distinguishes support-field custody from coefficient-field custody.

## Frozen D: product

At the actual smooth product theta point (O,W,T) in the inherited E'^3, choose f a first-factor uniformizer scaled to first invariant derivative 1. The other two factors are units locally, so the theta ideal is precisely (f). The ordinary toral invariant square is the identity on the rational basis, hence a=(1,0,0), H=diag(1,0,0), mixed tuple zero; the tangent restriction is zero. This is a genuine local equation, not a reconstructed mixed input.

## Validation, disposition, next step

Hand derivation of etale chart, actual local equation, inverse derivative, residue coframe, symmetric divided differences, field arithmetic, gauge differences, all four restricted matrices and Cartier diagonal checks. No new scientific program run; no randomized treatment, seeds, timing or resource change. These are exact written same-coordinator checks, not independent reviewer certification or a new hosted execution. Prior hosted run 48848480001 inspected: dedicated Jacobian job 150207483027 success, Python and Lean cancelled, aggregate check job 150208635277 failure. Prior adapter replay remains qualified only on its reconstructed inputs. This iteration supplies independently derived actual local section inputs for those controls, but does not yet execute the adapter with them. No target quotient/frame/section, no target dispatch, no general obstruction or construction. Next append actual-input tests in pinned Rust 1.85.1, including gauge equivalence and explicit F4 support-field distinction, without modifying the frozen earlier tests; then bind accepted target K0/Z/section under unchanged containment/replay and independent review gates. Keep all prior open obligations and standings unchanged.

## Run report

Model GPT-6.2, exact build/effort/session ID and concurrency cap not exposed; no effort override or worker delegation, peak one coordinator. Connected GitHub branch writes, no local worktree or executable scientific computation in this iteration. Run hash not recomputed. No merge requested. Remote publication verification and workspace reconciliation separately recorded.
