# LFD-ECC2K130-JACOBIAN — direct maximal-order reciprocity audit

2026-12-10 UTC. Written proof, no target execution.

## Preflight

Current main c480975d7b83d30c0636dcdfb4b0f159aafed122; canonical draft cc3504088a8695bc6ebf216637ed9c742e4a8b0d (blob 78e284692db64cc8e7c22ae28641cc354c60213b), root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read. docs/AGENTS and docs/session-logs/AGENTS not found (404). #165, #168 and #173 merged; exact-lead PR search returned #523 as sole open draft, with released writer. ACTIVE-only acquisition e14aeaa6c8110a4e901394b1fe15f8f880cb07eb. Read lead1_polarization/REPORT.md blob 61d21ab6c55dac2602e5133c9d7920b3b79a4312, preceding group algebra proof blob 449455dcf071ad9ef88c0bfdac212926e44ffb87, and canonical theta/Abel checkpoint summaries. Connected code search returned prior theta custody and projector records; dedicated KB/atlas and delegate/effort interfaces not exposed. Workspace source registry lookup research-kb/sources.toml returned 404; workspace AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, #432 draft head 1c5c1c42c80e2e203a066d1e7d53d8ef7a794b50. Isolated connected branch, no new experiment, no checkout.

## New independent derivation of the rational-sign premise

The preceding finite group argument requires Aut_F2(B,lambda) = {+1,-1}. The inherited proof cited a full local-order parity theorem, whose sketch is broader than necessary. The following direct global ideal calculation proves just the needed premise without the local saturation enumeration, Lucas factorization, Bass-order classification, class-field existence argument, unit signature rank, or concrete polarization matrix. It is a same-coordinator alternative derivation, not independent external review.

Write K0=Q(sqrt(-7)), delta=sqrt(-7), L=Q(zeta_131), K=K0 L, F=K^+, alpha=(-1+delta)/2, pi=alpha*zeta_131. The Weil polynomial and ordinary CM type are fixed by the canonical setup. The coprime discriminants -7 and -131^129 imply O_K=O_K0 O_L; the tensor of integral bases is integral and maximal (the standard coprime-discriminant compositum theorem, or localize where at least one factor is unramified). K/Q is abelian with Galois group C2 x C130, and complex conjugation c has both coordinates nontrivial.

### 1. Ramification and different

Inertia at 7 has order 2, acts only on K0, and does not contain c. Inertia at 131 has order 130, acts only on L, and does not contain c. Everywhere else inertia is trivial. Thus K/F is unramified at every finite place (relative inertia is intersection with <c>), and at every real place it is complex.

Both ramification indices over Q are prime to the residue characteristic, so the absolute different exponents in K are 1 at each prime over 7, 129 at each prime over 131, and 0 elsewhere. The element delta has valuation 1 at primes over 7 and 0 elsewhere, since delta^2=-7 and e_7=2. At 131, K0 is inert: by quadratic reciprocity (-7/131)=(131/7)=(5/7)=-1 (nonzero squares mod 7 are 1,2,4). L is totally ramified at 131; adjoining the unramified quadratic K0 locally yields a unique prime w in K of e=130,f=2. Its restriction v to F is also unique and K_w/F_v is the unramified quadratic extension. In particular this is one inert place, not two. At all other finite inert places the sum of the absolute different exponent and delta valuation is even (at 7 it is 2; elsewhere 0).

### 2. A maximal-order Deligne lattice cannot carry a principal polarization

Suppose a target ppav has O_K in its rational endomorphism order. Its rank-one Deligne lattice I is then a fractional O_K-ideal, hence invertible. By Deligne/Howe, its principal alternating form is Tr_K/Q(b x conjugate(y)), with b purely imaginary and positive on the CM type. Unimodularity is the exact fractional ideal identity

    (b) I conjugate(I) = D_K^{-1}.

Indeed the trace dual of I is D_K^{-1} I^{-1}; taking the dual under the form gives that identity. Write b=delta*r with r in F^*. The ordinary CM type restricts everywhere to the same K0 embedding: under a fixed p-adic embedding, alpha and beta have different 2-adic valuations (roots of X^2+X+2), and roots of unity are units. Therefore the positivity condition forces r to have one uniform sign at all 130 real places of F.

At a finite inert place v of K/F, normalize valuations in K_w and F_v by uniformizers; they agree since the relative extension is unramified. The conjugate ideal has the same valuation as I. Consequently

    v(r) = -v_w(D_K) - v_w(delta) - 2 v_w(I).

This is odd at the unique v over 131, and even at every other inert finite place. The local quadratic norm character of an unramified quadratic extension is (-1)^v(r): units are norms and a uniformizer has norm valuation two. At split places it is trivial. At real places the norm character is the sign of r, so their product is +1 since 130 is even and all signs agree. Thus the product of all local norm characters of r is -1, contradicting quadratic Hilbert reciprocity for (r,-7) over F. No maximal-order fractional ideal can support a positive principal form. This excludes all ideals, not just O_K itself, and does not assume that a general nonmaximal lattice is invertible.

### 3. Rational polarized automorphisms

The simple ordinary class has rational endomorphism algebra K. For a polarized automorphism u, positivity of Rosati and commutativity imply Rosati is complex conjugation, so u*conjugate(u)=1. As an integral endomorphism u is an algebraic integer; all its complex absolute values are 1. Kronecker implies it is a root of unity. Conversely signs are always present.

The roots of unity in K have order dividing 262. Indeed an odd prime l dividing such an order would give Q(zeta_l) inside K, hence ramification at l, so l is 7 or 131. The former needs inertia divisible by 6 at 7, impossible (order 2); 131^2 needs inertia divisible by 131*130 at 131, impossible (order 130). Order divisible by 4 would ramify at 2, impossible. Thus mu(K)=mu_262. Any non-sign root of unity generates zeta_131 together with the sign. If zeta_131 were an endomorphism, then alpha=pi*zeta_131^{-1} would be one too. Since O_K0=Z[alpha] and O_L=Z[zeta_131], their coprime-discriminant product generates O_K, contradicted by section 2. Hence every ppav in the class has rational polarized group precisely signs.

## 4. Review of the previous group algebra implication

The preceding draft proof is valid as written on the standard ordinary isogeny and descent premises. B over F_(2^131) is isogenous to E^130 by eigenvalues/Honda–Tate, so all geometric Hom descend there; the faithful K0-representation has dimension 130, Galois T has T^131=1 and no invariant vector by rational simplicity. Phi_131 irreducible over K0 (unique quadratic subfield of L is Q(sqrt(-131))). Thus T irreducible. For G finite polarized group, |G|=2 mod131 and every prime Sylow has a stable conjugate. On each Sylow image algebra over C, at most 130 central idempotents occur; T fixes each, so fixes the center pointwise, excluding odd Sylow centers. The 2-group G has character Galois orbits of 2-power size and irreducible degrees powers of 2. Orbit sums give rational T-stable projections; one orbit only. Hence 130=t*d*m gives t*d <=2 and image algebra dimension t*d^2<=4. T action on it must be trivial by cyclotomic degree 130. No illicit claim that the full noncommutative algebra is central, and no Schur index assumption. Combined with the direct rational-sign proof, the geometric signs theorem follows for every ppav in the class on the standard Deligne/Howe, Honda–Tate and ordinary descent premises, without the broader inherited local-order parity theorem. The noncentral isometry discriminator remains retired. This is not a proof that a ppav is or is not a Jacobian.

## Matched written controls and references

- For ell=11, (-7/11)=(4/7)=+1, so the unique-inert-place step fails: the quadratic local factor splits, and the finite norm-character product obstruction disappears. This is consistent with maximal-order ppavs in the archived ell=11 controls; it does not establish their existence by itself.
- For ell=3, (-7/3)=(3/7)=-1, different exponent ell-2=1 and real degree ell-1=2. The same direct obstruction applies to maximal-order ideals, but does not establish all nonmaximal cases.
- An arbitrary mixed-sign r with odd negative-sign count would cancel the finite -1. Thus uniform CM positivity is essential; integrality alone is insufficient. Split primes contribute 1 independently of valuation. At 7 the delta valuation cancels the different parity, even if a place is inert.
- Source check: Howe, Principally polarized ordinary abelian varieties over finite fields, Trans. AMS 347 (1995), 2361–2401, section 4, https://ewhowe.com/papers/paper03.html and https://paperzz.com/doc/8151320/principally-polarized-ordinary-abelian-varieties-over-fin... (search text only, no claim of page-image review). Standard quadratic Hilbert reciprocity, local norm criterion, Kronecker, tame different and coprime-discriminant integral bases used as named theorems; explicit field specializations above. No external reviewer or Lean verification.

## Open threads / Run report

Model GPT-6.2; exact build/effort/session ID/worker cap not exposed, one coordinator, zero delegates; no overrides. Run hash not recomputed. Same-coordinator written proof and hand controls, no Rust, random experiments, timing, target evaluation, aggregate CI or independent scientific reviewer. Next: revisit the actual theta-dual/Abel incidence certificate of #372 and its prior toy/projector controls, seek a non-automorphism, polarization-sensitive necessary condition with a verified local representation. Do not reopen extra-isometry search. General genus-130 realization, Cases I/III, actual global cycle and authorized containment/replay remain open; no standing change. Keep draft, no merge requested.
