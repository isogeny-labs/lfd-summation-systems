# LFD-ECC2K130-JACOBIAN: reduced norm-witness content and local certificate

2026-12-09 UTC. Conditional on the rational parity-pullback geometry and the one-point divisor certificate of the preceding run. This is a stricter necessary constraint on the surviving high-degree 3-division witnesses and an exact reduced certificate for a concrete discriminant curve. It does not decide existence of any such curve or relation.

## Run report / custody

Draft #521, branch research/jacobian-prym-gluing-review-20261209; initial head 0c30693fe06de525fc50a3af98cb7621b350f55c, main base reported by PR 8ba95a697edbb2e0c1ebb62367c97bc800695a21. #165/#168/#173 merged; exact lead search found #521 as the newest open continuation. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief.py blob 3a3e94b050f1960a7ea721aea729f582f8885dfd retrieved; docs and session-logs scoped AGENTS returned 404. Main ACTIVE item lines all present on branch; prior #521 writer released, tracking commit e0ac062fa1deeba225a681eeb723dc597b6f14a4 before proof. Previous report blob 4d8632e6b174b24c2124b999e14b5758d405e8e5, branch canonical blob 432e55c8546cca605a1af9bba3b37e1310b5ca87. Workspace #432 initial head dfef216004418dea59d7ed880770d91b06327d3b, index blob 7e71c995d8c778d8c276d5fe46eea87bfe59472c, root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57; scoped docs and results AGENTS 404; tracking commit 755c31c649d0188250ca16509201bb05eeb45ee9. Existing workspace conflict not resolved by this focused iteration. Dedicated research-KB/atlas MCP and delegation controls not exposed; exact GitHub code search in crypto-autoresearcher returned no results, not evidence of novelty. Connector-isolated branches; no local checkout or goal_brief execution. GPT-6.2, exact build/effort/session/concurrency cap unknown; one coordinator, zero delegates; run hash not recomputed. Written proof and matched logical controls only, no new scientific computation, random experiment, actual H, independent reviewer, target dispatch, aggregate CI or frozen contract changes.

## Statement

Use the preceding report's notation: genus g=131 hyperelliptic H/F2 with rational ramified R0 at infinity, affine coordinate t of pole order two and y of pole order 263, y^2+h y+f=0. A nontrivial signed column relation from distinct split base places gives an effective D of degree d disjoint from its conjugate i(D). If it holds in J(H)(F2)/3J(H)(F2), there exists a certificate

    div(G)=3E+i(D)-(3e+d)R0,  G=A+B y,  0<=e<=131,

where E is rational, effective and contains no full finite base fiber. In particular at an inert place E has no support; at a ramified place its multiplicity is at most one; at a split place at most one of the two conjugate points occurs (possibly with multiplicity).

Define C_R as the squarefree base polynomial of ramified points in E, and C_O as the squarefree base polynomial of selected split places where E meets D itself, the orientation opposite the required i(D) residue. These factors have disjoint support. Then with monic gcd,

    C=gcd(A,B)=C_R C_O,
    gcd(B,N)=C,  N=A^2+hAB+fB^2=n_E^3 n_D,
    gcd(C,B/C)=1,
    deg C <= floor((3e+d-263)/2).

Consequently if c=deg C then

    e >= ceil((263-d+2c)/3),
    e-deg C_R >= ceil((132-d)/2).

The second inequality bounds the degree of the unramified portion of E. For d=13 and e=84, c<=1; for d=1 and e=88, c<=1. At any e<=131, d=13 requires at least 60 degrees of unramified support counted with multiplicity, and d=1 requires at least 66. These are conditional restrictions on reduced witnesses, not a bound on rational 3-rank or a contradiction.

## Proof

1. Reduction. Start with the effective representative E of degree <=g from the preceding RR proof. If E contains a full finite fiber above a closed base place p of degree k, remove that fiber. It is rational, effective of degree 2k, and linearly equivalent to 2k R0 by div(p(t)). The class [E-eR0] is unchanged. Iterate, strictly decreasing e, to a fiber-free E; equivalently divide G by p(t)^3 at each step. The relation is unchanged. The one-point noncompositeness proof continues to apply because the chosen split pair valuations differ mod 3. No assumption about rational reduced-divisor uniqueness or squarefree E is needed.

2. Content. The affine ring O(H minus R0) is free over F2[t] with basis 1,y: every regular function on the affine open belongs to some L(mR0), whose distinct even/odd pole basis was established in the prior report (or subtract highest pole terms inductively). Thus for an irreducible base polynomial p, the exponent of p in gcd(A,B) equals the greatest k with G divisible by p(t)^k in this ring, i.e. min over points above p of floor(v_Q(G)/e(Q/p)). At inert places the fiber-free E and split D hypotheses give zero. At a ramified place E has multiplicity 0 or 1, so v_Q(G)=0 or 3 and e(Q/p)=2: the content exponent is 0 or 1. At split places outside D the two valuations are (3a,0) up to order, hence zero content. At a selected split pair (P,i(P)), the valuations are (3a,3b+1), with a b=0. The minimum is one precisely when a>0 and is zero otherwise. This proves C=C_R C_O and squarefreeness. The residue field degrees do not change these valuation exponents; ramified points have the same residue field as p.

3. Exact B restriction. Write G=C G', A=C A', B=C B'. At every p dividing C, at least one point above p has valuation of G' exactly one (ramified case) or zero (split opposite case), and in the latter case the other point has strictly positive valuation (3a-1>=2). If p divides B', then G' modulo p is the base scalar A'. At a ramified place valuation would be zero when A' is a unit, or >=2 when A' is divisible, contradicting valuation one. At the split pair both valuations would be zero or both positive, contradicting the stated pair. Hence gcd(C,B')=1. For any p dividing B, the norm identity gives N=A^2 mod p, so p divides N iff p divides A. Since every such p divides C exactly once in B and has positive valuation in N, gcd(B,N)=C. The inequality c<=deg B<=floor((3e+d-263)/2) follows from B nonzero and its odd pole term. As deg C_R<=c and e<=131, e-deg C_R >= e-c >= ceil((263-e-d)/2) >= ceil((132-d)/2). These statements remain true if A=0; they then constrain B itself. In odd m=3e+d, the leading pole must be the y term, so deg B=(m-263)/2 exactly; even m does not force equality.

4. Exact reduced certificate for a concrete H. In addition to the prior polynomial norm and pole conditions, one can replace the all-place local residue checks by a finite base factorization and only the selected D orientation checks. Choose monic n of degree e<=131, require N=n^3 n_D, B nonzero, exact pole m, and factor n into base irreducibles. Require no inert prime in n and exponent at most one for ramified primes. Require monic gcd(A,B) to be the ramified part of n times a squarefree divisor C_O of gcd(n,n_D). At each selected split p in n_D require that v_{i(P)}(G) is 1 modulo 3 (and positive); the other valuation is then 0 modulo 3 by the norm exponent. Necessity follows from steps 1-3. For sufficiency, outside D a split place with exponent a in n has norm exponent 3a and zero content, so exactly one point has all the valuation, or both zero when a=0. At ramified p the norm exponent is the point valuation (residue degree one relative to base), hence 0 or 3. Inert places outside D have zero norm valuation. At D the orientation condition gives the desired residue, and the specified content 0 or 1 ensures after subtracting i(D) that at most one point has positive remaining valuation: with content one the i(P) valuation is exactly one, as the other must be positive divisible by three; with content zero the other is zero. Therefore (div(G)_finite-i(D))/3 is an effective rational fiber-free E of degree e, proving the original relation. The content and norm tests cannot be substituted for the D orientation test: i(G) has identical content and norm but exchanges residues. This is an exact certificate, not an executed solver or completeness claim for an incomplete search.

## Written matched controls

- d=13, e=83 gives m=262 and is rejected by the preceding pole floor; e=84 gives m=265 and deg B=1, so any C of degree two is newly excluded. With e=85, m=268, deg B<=2; degree-two C is no longer rejected by this bound alone.
- d=1, e=88 gives m=265 and deg B=1: a degree-two ramified support is rejected, while a single degree-one opposite overlap is not excluded by content alone. At e=131 the c ceiling is 65 for d=1 and 71 for d=13. (393+1-263)/2=65.5 and (393+13-263)/2=71.5.
- Split pair valuation controls: (3,1) yields content 1 and after division (2,0); (0,4) yields content 0. The reversed pair (1,3) has identical norm and content to (3,1) but fails the required residue at i(P). Ramified valuation 3 yields content 1, residual valuation 1; a full ramified fiber multiplicity two would yield content 3 and is not a reduced control. Inert full fibers can be removed; no inference from a non-reduced witness's content.
- No restriction on the number of distinct unramified points is inferred from the degree bound, because multiplicities and closed point degrees contribute. No forced ramification support for all witnesses is known. Thus neither case is excluded.

## Open threads

The remaining concrete input is H (and parity B) with the prescribed profiles. For a candidate H, check exact rational divisor-class images or the reduced polynomial certificate, not only a norm identity. The new content constraint rules out particular high-degree witness shapes but does not imply absence of any rational 3-division class. Seek a genuinely forced large ramified/overlap support from the geometric torsor constraints, or obtain a concrete H; independent review, global cycle and authorized containment/replay remain open. Cases I/III and general genus-130 Jacobian realization open; standing unchanged. Keep draft, no merge requested.
