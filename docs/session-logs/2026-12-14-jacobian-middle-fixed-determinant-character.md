# Middle scroll: exact correlated full-degree lower-column count

LFD-ECC2K130-JACOBIAN, 2026-12-14 UTC. Written conditional theorem. No target construction, general obstruction or new scientific computation.

## Custody
Research #523 open draft at c714db49be5031ef6b229c2b035ab2436d90c0bd, base c480975d7b83d30c0636dcdfb4b0f159aafed122; ACTIVE-only claim 2d6605c20c143782c3eb23b1a5adc0e0b4196187. #165/#168/#173 merged; sole exact-lead open draft in live PR search. Historical same-lead active flags #474/#436 map to merged PRs. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, docs and session-logs scoped instructions 404; goal_brief read. Canonical branch blob 5de4e7abbd4dfc05c1cb91ee3a795172ad308364. Workspace #432 prior 6ca286d6621a9f30c61362f11bba9a0fc5d08ff3, ACTIVE claim c8c979ef35246e37844587d9fc56503e6f91cc1d; live root instructions read. Prior proof blobs c09f8724cbfe184786fac21ca7ef3411dce2bb7f (fixed P), 8926467562cf4d9e5d1554536f59cbdc18dbb1cc (infinity), 27d09644445d6c0d28651dc0ffece8524a2ce455 (aggregate); execution receipt 5ad41ae8f4188a58e410cee2090dc84d3dbc7e77. Live knowledge/research-kb READMEs read; workspace docs/lead-atlas.md 404; dedicated KB/atlas interface not exposed. Local git ls-remote DNS failure, rustc and gh unavailable. Connected isolated branches; no frozen edits.

## 1. Scope and polynomial-part normalization
Take the archived middle scroll (n,m)=(65,67), r=63,s=69,k=4, fixed monic irreducible P of degree 131. Consider exactly the delta=0,v=1 stratum: V monic of degree r, gcd(V,L)=1, L=t^4+t, q=t^2+t+1. All surviving first columns in this stratum are uniquely B=b+Vg, deg b<r, b a unit modulo V, deg g<=2. Let e be the reduced representative of P b^{-1} modulo V. All second columns are E=e+Vh, deg h<=4, and D=(P+BE)/V. Indeed deg P+BE<=132, hence deg D<=69; no further degree restriction. There are eight g for each b.

At a finite unramified place the normalized monogenic cubic is w^3+a w+c, c=P/V^2 and a=(B/V)^2+E/V. Put f=(b/V)^2+e/V and j=g^2+h. The finite coefficient is a=f+j, and h->j is a bijection of polynomials of degree <=4 for every g. At infinity use z=1/t: reversed V has constant 1, the monogenic local cubic has coefficients z^4 a(1/z) and z^6 c(1/z). The latter has simple zero with derivative 1. Since f vanishes at infinity, the former has constant j4 and derivative j3. For smooth wild (2,1), j4=1 and j3=0: constant one gives roots 0 and repeated 1, and the derivative at the repeated root is j3+1, which must be nonzero. Constant zero instead gives total ramification, not the prescribed profile. This independently checks the archived first-jet gate in this stratum. Thus the joint problem is exactly j=t^4+j2 t^2+j1 t+j0; no product assumption.

## 2. Exact trace coupling and per-V count
Let alpha be either root of q in F4. Define l(f)=f(0)+f(1)+Tr_F4/F2 f(alpha). For a polynomial of degree <=4 this linear functional equals its t^3 coefficient (sum over all four F4 elements). The affine eight j with j4=1,j3=0 map bijectively to the eight evaluation triples (j(0),j(1),j(alpha)) satisfying l(j)=0: injectivity follows because differences have degree <=2, and a nonzero polynomial of degree <=2 cannot vanish at all four points. Thus inert rational fibers force a(0)=a(1)=1, and the only remaining restriction on a(alpha) is
    Tr a(alpha)=l(f).
Each such allowed quadratic residue gives precisely one j, hence eight marked tables across g.

Write N(V)=3 if c(alpha)=1, else 1, and sigma(V)=-1 if c(alpha)=1, else +1. When c=1, inert coefficients are the three nonzero elements, one of trace zero and two of trace one. When c!=1 the sole inert coefficient is zero. Consequently the number of passing j for each b is exactly
    (N(V)+sigma(V)*(-1)^l(f))/2.
This is an integer in {0,1,2}; in particular a first column can have no passing lift even though both finite and infinity gates separately have positive counts. Summing yields the exact number for fixed V:
    T_V = 4*(N(V)*phi(V)+sigma(V)*K_V(P)),
    K_V(P)=sum_{b in (R/V)^*} (-1)^[ell_V(b)+ell_V(P/b)] ,
where ell_V(x)=sum_{u in F4} x(u)/V(u) in F2 using the degree<r representative. Indeed sum of squares equals the square of the sum, which is the same element of F2. Hence l(f)=ell_V(b)+ell_V(e). These are integer finite sums, not random-model estimates.

Let W_r have its previously archived definition (totient-weighted N(V)). The exact contribution of the full-degree V stratum is
    2^65 W_63 + 4 sum_{deg V=63,gcd(V,L)=1} sigma(V) K_V(P).
The delta=1,v=1 stratum remains independently counted by the archived CRT formula, exactly 2^66 W_62. Delta=1,v=0 contributes zero. The delta=0,v=0 stratum is not resolved here. The K correction cannot be dropped merely because its signs may vary.

## 3. Intrinsic character and CRT factorization
For x reduced modulo V, let F=x/V mod L (degree <4), G=x/L mod V (degree <r). Then x=FV+GL exactly: the difference is divisible by VL but has degree <r+4. Comparing degree r+3 gives F3=G_(r-1), and F3=sum_{u in F4} F(u). Therefore
    ell_V(x)=[t^(r-1)] (L^{-1} x mod V).
The top-coefficient pairing on R/V is nondegenerate: for nonzero y of degree d<r multiply by t^(r-1-d), so the product has degree r-1 and leading coefficient 1 without reduction. Multiplication by L^{-1} is invertible. Thus ell_V is a primitive additive character in the sense that its sign is nontrivial on every nonzero ideal (apply the pairing to any nonzero element of that ideal). CRT over prime powers V=prod p_i^a_i yields the exact product K_V(P)=prod K_i(P), with induced primitive characters ell_i from the CRT embeddings. The proof needs no squarefree hypothesis.

A useful exact zero criterion: if p^a divides V with a>=4 and P' is nonzero modulo p, then K_V(P)=0. In R/p^a, group unit arguments by additive shifts y in ideal p^ceil(a/2); y^2=0. The phase changes by ell_i(y*(1+P/b^2)). Summing over shifts cancels unless 1+P/b^2 lies in p^floor(a/2): nondegeneracy on ideals gives the annihilator exactly. Hence any noncancelled coset must have b^2=P mod p^2. Differentiating b^2-P divisible by p^2 in characteristic two implies p^2 divides P', impossible if P' nonzero mod p. This is a sufficient vanishing criterion, not a necessary one. It removes a correlation term, not all corresponding polynomial tables.

## 4. Matched written controls
For local V=t^3+t+1, L mod V=t^2, L^{-1}=t^2+t+1; ell_V on basis 1,t,t^2 is (1,1,0). For P mod V=1, the inverse-pair signs for (t,t^2+1), (t^2,t^2+t+1), (t+1,t^2+t) are +,+,-, and the self-inverse 1 has sign +. Thus K=3. The two choices c(alpha)=1 or c(alpha)!=1 give counts 4*(3*7-3)=72 and 4*(7+3)=40 respectively, versus product-only 84 and 28. These are matched formal residue controls (independent choices via CRT), not claims of concrete irreducible target P or executed small-box enumeration. Trace classes at q explicitly give the matching counts: trace zero permits 1 and 1, trace one permits 2 and 0, respectively. For a prime-power negative control take p=t^3+t+1, P mod p^4=t (unit, derivative 1); cancellation gives K=0. For positive control P mod p^4=1, the obstruction does not apply (no assertion of nonzero K). Written checks only.

## Open threads
Next pin Rust small-box direct table enumeration against this correlated formula and CRT prime-power control, then resolve the remaining delta=0,v=0 middle stratum. The balanced box, higher-degree finite profiles, finite branch smoothness, mod-2 Frobenius, full integer Weil polynomial and general realization remain open. No target dispatch, independent scientific reviewer, aggregate CI acceptance, randomized experiment or standing change. GPT-6.2, build/effort/session/concurrency cap unknown, no delegation or effort override exposed; peak one coordinator. Keep draft.
