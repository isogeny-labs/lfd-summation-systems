# LFD-ECC2K130-JACOBIAN — local norm certificate for rational cycles

2026-12-07 UTC. Written proof and hand controls, not a target computation or a general nonexistence theorem.

## Preflight and ownership

Live main 65f5677363f26ae05f0ac74987649dce0fac9b78; canonical blob a734260096bb60a8ece131a6143e887b6a5550f5, root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and tools/goal_brief.py read. docs/AGENTS.md and docs/session-logs/AGENTS.md 404. #165/#168/#173/#436/#474/#485 confirmed merged; #485 writer released; older active lines superseded. No open same-lead research PR before tracking-first 43ae9c1fc263fe8bc2322751fc151837865abdca and dedicated draft #486, PR binding 4e50c005a92edc5618543a045b8669e706c61849. Separate workspace index #432 open draft, #426 review-frozen. Live KB/atlas dedicated tools not exposed; docs/lead-atlas.md 404; organization search returned repository/old index hits, not a dedicated catalog. No exhaustive novelty claim. Read prior #483 and #485 proof blobs 10c4ae8e9ab76f1d1c1690b97f5a1a84fcbfa529 and f766b03fb096aa2270babcb5f97b18a556a892f6, and canonical #442/#445 premises. Prior actual delegated containment and independent review remain outstanding; choose a proof obligation without target dispatch.

## Claim

For the integral totally positive rational-cycle operator T of #442/#483, write F=K^+, D=Tr_F(T), M=N_F(T)>0. This notation M is distinct from any frame quotient degree. The following are necessary, independent of the particular endomorphism order:
- M is odd whenever D<260.
- More generally, if M is even, then D=260 or D>=466.
- M mod 131 is zero if 131 divides D, and one otherwise.
- M mod 7 is in {0,1,2,4}.
- For 0<D<260, the earlier gap removes D=131. Thus M=1 or M>=263, with M odd and M=1 mod 131. This is a restriction on the norm, not on the theta-degree itself.

For a geometrically integral rational cycle whose normalization C has genus 130, the induced map phi:J(C)->A is an isogeny and deg(phi)=M. Consequently for D<260 it is separable of odd degree, indeed prime to 131, and is either an isomorphism of unpolarized abelian varieties or has degree at least 263. A degree-one map need not respect the given principal polarizations unless T=1. For a higher-genus normalization M is not the degree of phi.

## Proof

The prior rational-cycle theorem supplies T in End_F2(A), integral and totally positive in F, and D=Tr_F(T). Integrality puts T in O_F even if the endomorphism order is nonmaximal. K=Q(zeta_131,sqrt(-7)), G=Gal(K/Q)=C_130 x C_2, and F is the fixed field of the diagonal complex conjugation c=(-1,nontrivial). Thus Gal(F/Q) is cyclic of order 130. Ordinary simplicity and rank-one Tate representation are inherited premises, not new computations.

At 2, Q(sqrt(-7)) is split: the integer polynomial x^2+x+2 has two distinct roots modulo 2 and discriminant -7. In Q(zeta_131) the Frobenius is 2 mod 131. Its order is exactly 130: Fermat gives order dividing 130, while 2^10=107 mod 131, 2^26=53 mod 131 and 2^65=-1 mod 131 (Euler criterion since 131=3 mod 8). These check 130/13, 130/5, 130/2. Thus Frobenius in G is (2,1), of order 130. Its cyclic subgroup has trivial intersection with <c>, so the image in Gal(F/Q) has order 130. The unramified prime 2 is inert in F. The unique prime over 2 is 2 O_F and has norm 2^130. Hence v_2(M)=130 v_(2)(T). If M is even, T=2U with U in O_F totally positive. AM-GM and integral norm give D>=260. Moreover the #483 totally-positive trace bound (including its exclusion of finite exceptions) applies to U as an algebraic integer of F, independently of whether U is an endomorphism or cycle operator. Either U=1 and D=260 or Tr_F(U)>=233 and D>=466. This uses the number-field trace statement, not an unjustified division in End(A).

At 131, inertia in K has order 130 and is C_130 x {1}, since the quadratic field is unramified there. Its intersection with <c> is trivial; its image is all of Gal(F/Q). Thus 131 is totally ramified in F, with a unique prime P, residue field F_131, ramification degree 130. For any integral T, all conjugates reduce to the same a=T mod P. D=130 a=-a mod 131 and M=a^130 mod 131, equal to 0 if a=0 and 1 otherwise by Fermat. In particular v_131(M)=v_P(T), with the discrete valuation normalized by P.

At 7, inertia in K is {1} x C_2, because the cyclotomic factor is unramified at 7 and the quadratic factor has discriminant -7. Its image in Gal(F/Q) has order 2. For each prime of F over 7 the conjugate residues occur in inertia pairs. Equivalently reduction of the integral multiplication determinant along the prime-power filtration of O_F/7 O_F gives the product of squared finite-field norms. Thus M mod 7 is a square (including zero), regardless of whether T is a unit there. This uses no assertion about residue degrees at 7.

If D<260 then #483 gives D=130 or 233<=D<=259; in particular 131 does not divide D. Odd M with M=1 mod 131 has smallest positive value 1 and next value 263 (132 even). The square condition at 7 is an additional filter; 263 mod 7=4 is not excluded by it. AM-GM also gives M<2^130, consistent with inertness. These necessary conditions are not a sufficient existence test.

For the normalization map in #485, basepoint independence gives a rational homomorphism phi from J(C) to A (using the induced map on Pic^0/Albanese, no rational basepoint assumption). Its image is nonzero and is all A by F2-simplicity, so genus(C)>=130. For equality of dimensions phi is an isogeny. The principal polarizations identify the adjoint with the dual, and deg(T)=deg(phi phi^dagger)=deg(phi)^2. The rank-one Tate representation over K yields deg(T)=N_K(T)=M^2 (valid also for inseparable isogenies). Both degrees positive, so deg(phi)=M. Prime-to-2 degree is finite etale, including the degree-one case. For genus>130 this degree argument does not apply to phi. No geometric cycle has been produced.

## Exact hand controls

2^10=1024=7*131+107; 2^13=8192=62*131+70; 2^26=4900=37*131+53; 2^65=-1 from quadratic reciprocity supplementary law. Check T=1 gives D=130,M=1; T=2 gives D=260,M=2^130, with M=1 mod 131 and square mod 7. T=3 gives D=390,M=3^130 odd and square mod 7. T=131 gives D=17030 divisible by 131, M=131^130 divisible by 131. Hypothetical genus-130 certificate D=233,M=132 fails parity and square mod 7; M=133 fails 131 congruence; M=263 passes all local checks but is not claimed attained; M=787=1+6*131 is odd but 787 mod 7=3 nonsquare and fails. A proposed D=300 with even norm fails the stronger even-norm gap; D=260 is the boundary, not a construction. For comparison, a split rational prime would not force v_2(M) in multiples of 130; the trivial intersection with conjugation is essential. No randomized experiment.

## Run report / Open threads

GPT-6.2, exact served version, effort, provider session and worker cap unavailable; peak one coordinator, zero delegates, no runtime override/delegation tools. Run hash not recomputed. Checks: live repository/ownership/PR and previous proof reads; exact hand field/inertia/norm/degree derivation, matched arithmetic controls. No Rust execution, target computation, independent external review, aggregate CI or official workspace validation. Prior cgroup/containment and actual capture-to-replay still unresolved; no new admission, resource or frozen contract changes. Next add the local norm checks to the independent review of a complete rational theta-dual cycle degree and (if genus 130) the induced isogeny degree; before paired dimension-130 arithmetic obtain actual authorized descendant containment, integrated replay and independent review. A local norm pass does not prove realization. General Jacobian question open; scientific standing unchanged.
