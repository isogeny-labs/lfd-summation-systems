# LFD-ECC2K130-JACOBIAN: characteristic-two generic vanishing on both fixed theta slices

2026-12-08 UTC. Conditional certificate and negative obstruction result, not a target curve or a Jacobian verdict.

## Run report and preflight

Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 on main and branch; scoped docs and session-logs AGENTS 404; goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd inspected (not executed). #165/#168/#173 merged; #508 sole matching open draft at adf6db02701dd931dadd2ab1890926f741051cf6, base 41ad97ccf866407941241bcf9eba9f5645183a52, previous writer released. All main ACTIVE task lines present at preflight. Ownership-only commit 977c31c74bd7ddda863352b8c343980f86c83393. Previous slice report blob 671360cee11677cfc825c0723b4d601e4fc8a628 and branch canonical b12a59129847b36dc04738d549851ed6e875fd2b inspected. Workspace #432 draft head 9305411e212b44db7db93f1f1483a617e2133b65 index 38b2313a2c320b5b5be3126681eb2a7bd146103d; workspace AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57. KB live README 5fe9157330e77dd0cecf18aa7a2b8a2b2d8e761f and sources dc0e44b72a890850c4c3573b1c71c5423f4b7269 inspected; live atlas fallback search returned Mythos archive pointers rather than this certificate. Dedicated KB/atlas and delegation/effort controls not exposed. GPT-6.2, exact build/effort/provider session/cap unknown, one coordinator zero delegates. Connector-only isolated branch, no clone. Written checks, no new scientific computation, Rust, actual geometry, target dispatch, independent scientific reviewer or aggregate CI. No frozen contract changes.

## Recovered primary theorem and application

Raynaud, Sections des fibres vectoriels sur une courbe, BSMF 110 (1982), 103–125, DOI https://doi.org/10.24033/bsmf.1955, original PDF https://www.numdam.org/article/BSMF_1982__110__103_0.pdf. Visually checked printed pp. 103,104,107,108,109 (PDF zero-based 1,2,5,6,7). Section 0 takes an algebraically closed field without characteristic restriction; property (*) on p.104 is the generic h0 equal to max(0, chi). Proposition 1.6.2 on p.107 proves (*) for semistable bundles of rank at most two. Section 1.8 and Proposition 1.8.1(2) on p.109 establish the determinant divisor and its class for slope g-1. Thus this theorem is valid in characteristic two; no reliance on complex theta functions. The prior PDF access gap is resolved.

Retain the conditional geometry and notation of the preceding explicit-slice report: p:D->H' degree two, g(D)=261, g(H')=130, two simple ramification points R1,R2 over b1,b2, sigma acts on nontrivial order-three eta by inversion. Set M=G^65 of degree 130 and T=M(-b2) degree 129. The previous report proves W=p_*(O(R1+R2) tensor eta) semistable rank two degree zero. Recheck: a positive-degree saturated line K gives by adjunction a nonzero morphism p^*K -> O(R1+R2) tensor eta, hence deg K=1 and equality, impossible since sigma fixes the ramification divisor and inverts eta. Riemann–Roch gives degree zero: chi=-258. Tensor W with T; rank 2, degree 258, slope 129=g-1 and chi=0, semistability preserved. Raynaud gives generic h0 and h1 both zero. The ordinary theta_T also has proper support, so the intersection of their two nonempty open complements is nonempty on the integral geometric Jacobian. The inherited exact character decomposition and determinant identity therefore give

    theta_N restricted to shifted slice = 2(Theta_T + Theta_W)

as an effective Cartier divisor, with numerical class 6Theta_H'. No conditional "if proper" is needed beyond the inherited geometric hypotheses. It is not a new exclusion: parity is automatically satisfied there.

## Additional first-slice check

Use the same local Artin–Schreier basis 1,y with normalized valuations 0,-1 at R_i. A section of O_D over b_i has coefficients a,b with w(a) >=0 and w(b y)>=0, so a is integral and b is divisible by the uniformizer at b_i. Distinct valuation parity precludes cancellation. Elsewhere the monic etale equation gives the unrestricted basis. Thus as vector bundles p_*O_D=O + O(-b1-b2), not O^2 (the latter is the previous one-pole-lattice result). For generic x in J(H'), the ordinary degree-130 M tensor x has exactly one section and degree-128 M(-b1-b2) tensor x has none. Consequently h0(D,L0 tensor p^*x)=1 generically.

Put V=p_*eta. Rank two, degree -2 by chi(eta)=1-261=-260=deg V+2(1-130). A subline K of degree >=0 would inject p^*K into eta, forcing degree zero and equality; applying sigma again contradicts eta of order three. Thus every subline has degree <=-1, precisely semistability for slope -1. V tensor M has rank two, degree 258, slope 129, chi zero. Raynaud applies also to this bundle. The same argument applies to eta^-1 (or use the prior duality). On the common generic open set,

    h0(N,c^*(L0 tensor p^*x))=1+0+0=1,
    h0(N,c^*(L1 tensor p^*x))=0+0+0=0.

First slice is everywhere contained by RR and generically consists of smooth points of ordinary theta_N: at h0=h1=1 the first differential of its determinant equation is the cup-product pairing of the section with its Serre-dual section; their product is a nonzero canonical differential on the integral curve, hence a nonzero linear functional by Serre duality. This is an ambient statement, not a Cartier restriction to the contained slice. No characteristic-two Prym square theorem is assumed.

## Written controls and limits

Degrees: 2(129)=258; 2(130)-2=258; genus-261 RR for eta and eta(R1+R2) gives -260 and -258. At deg 128 generic h0=0, deg 130 generic h0=1 by line-bundle RR/duality. For eta trivial, V=O+O(-b1-b2) is NOT semistable (slope -1 but has degree-zero subline); accordingly the three character contributions could not be claimed to vanish by this argument. W in that limiting case is O^2, with proper theta equal to twice ordinary theta. Rank greater than two is not covered by the cited proposition. Generic geometric vanishing is not existence of an F2-rational avoiding twist; no rational descent of chosen slices, explicit target curve or full Prym theta identity claimed. Independent source confirmation of the missing rank-two theorem is distinct from independent scientific review of our application, which remains pending.

## Disposition and next bounded step

Close only the fixed-slice generic-vanishing gap; retire the proposed odd-multiplicity obstruction on these two explicit slices. Cases I/III, general Jacobian realization, global theta-dual cycle, independent review, authorized containment/replay remain open. Next examine the actual normal derivative / equivariant Gauss map of ordinary theta_N along the contained slice (pullback of the unique section and its dual; test whether invariant canonical forms yield a genuinely restrictive condition), or return to a base-independent Prym obstruction if this proves automatic. Standing unchanged; keep draft.
