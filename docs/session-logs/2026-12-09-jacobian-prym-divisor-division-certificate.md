# LFD-ECC2K130-JACOBIAN: exact one-point 3-division certificate and short-witness obstruction

2026-12-09 UTC. Conditional on the inherited rational parity-pullback geometry. This is a restriction on certificates for the divisor relations required by the torsor filter, not a nonexistence theorem for the divisor relations, the Prym or the genus-130 Jacobian.

## Run report / custody

Reuse draft #521, research/jacobian-prym-gluing-review-20261209. Initial live head 8f45662d36105fcbe8fde200266b01510985eb84; main 8ba95a697edbb2e0c1ebb62367c97bc800695a21. #165/#168/#173 confirmed merged; exact lead PR search and branch ACTIVE identify #521 as the released continuation. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd read; scoped docs and session-logs AGENTS 404 (previously checked on branch as well for docs). All main ACTIVE item lines present on branch before tracking; tracking-only commit 593ee6d6c4af086bedb8466e46852b37154afc4a precedes proof. Read main and branch canonical source and previous divisor-rank filter blob 45721da680148d51e7401a12157d836b7aede294, trace filter 03442800786a24f181990e395d5d502b7a8fd578, twist rank 67a000065176d18a4305c8ff002b9872da9dae16. Workspace #432 initial head 327d5bafd31d13c60c334eee9412e0c9655717d5, index blob 99293ae9414336564571594523fb9ae64bc2ba0b, root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57 read, scoped docs/results and docs AGENTS 404; workspace tracking 967dcc128eb0ffe0b7a14621fa8ef41ce848902b. Existing workspace ACTIVE divergence/merge conflict not resolved here. Dedicated KB/atlas and agent delegation controls not exposed; attempted KB README and repository PR search, not a novelty certificate. Connector-only isolated task branches; no clone or goal_brief execution. GPT-6.2, exact served build, effort, session ID, concurrency cap unknown; peak one coordinator zero delegates. Run hash not recomputed. Written proof and same-coordinator matched logical controls only; no scientific executable computation, randomized experiment, actual H, independent reviewer, dispatch, aggregate CI or frozen contract changes.

## Proposition

Let H/F2 be a smooth genus-g=131 hyperelliptic discriminant curve with its rational ramified point R0 above the rational base point t0, as required by the surviving rational S3 closure. Let T be finitely many distinct split closed base places away from t0, and choose one of their two degree-d_t points P_t on H. For coefficients c_t in F3, not all zero, choose for each nonzero coefficient P_t for +1 or i(P_t) for -1, where i is the hyperelliptic involution. Let D be the sum of these chosen closed points and d=deg D. Then the corresponding column relation in J(H)(F2)/3J(H)(F2) holds if and only if there exist e with 0<=e<=g and a nonzero F2-rational function G such that

    div(G) = 3E + i(D) - (3e+d)R0,

where E is an effective F2-rational divisor of degree e avoiding R0. In every such certificate,

    3e+d >= 2g+1 = 263,
    e >= max(0,ceil((263-d)/3)).

In particular the small-degree trace-filter relations cannot be proved by a short reduced 3-division witness. This strengthens the previous generic divisor-plus-function certificate with an exact one-point pole bound and a polynomial norm check. It does NOT show that any relation fails in the full quotient: the required high-degree E may exist.

## Proof

### 1. Normalize signed columns and represent a 3-division class

Choose the coordinate t on the base with t0 at infinity. The degree-two map gives div(t) a pole of order two at R0 (the zero divisor depends on the coordinate); for every split place, P_t+i(P_t) is linearly equivalent to 2d_t R0. Thus the signed sum of the columns is [D-dR0] modulo 3. The signs are realized by conjugation, not by permitting negative coefficients in D. All places used are distinct and split, so D and i(D) have disjoint support and all coefficients of D are one.

If the relation holds, [D-dR0]=3L for some L in J(H)(F2). Since H has a rational point, the rational Jacobian class L is represented by a rational line bundle. Riemann-Roch applied to L(gR0) gives a nonzero section over F2, hence an effective rational divisor of degree g representing L after subtracting gR0. Remove its R0 multiplicity to obtain E away from R0 of degree e<=g with L=[E-eR0]. No genericity or assumption on 3-rank is used. Then [3E+i(D)-(3e+d)R0]=0 because [i(D)-dR0]=-[D-dR0]. This rational principal divisor has a rational defining function (equivalently use the isomorphism of the two rational line bundles, or Hilbert 90). Conversely such a function immediately gives the asserted 3-division relation. Riemann-Roch can also produce non-reduced E; the bound applies to every E with the stated effective and support conditions, including any reduced representative.

### 2. Noncomposite one-point pole obstruction

The finite divisor of G is effective, and its only pole is at R0 of exact order m=3e+d>0. For a chosen split place with coefficient one in D, the valuations at its conjugate pair are respectively 0 and 1 modulo three, since contributions from 3E are multiples of three. They are unequal. Therefore G is not invariant under i, and cannot lie in the base field F2(t). This remains true if E meets either point of the pair.

The functions 1,t,...,t^g are independent and lie in L(2g R0); Riemann-Roch gives l(2g R0)=g+1 since its degree exceeds 2g-2. They are consequently a basis. Thus every function having no pole other than R0 of order <=2g is composite. The exact pole order of G must be >=2g+1. This gives the ceiling inequality, independent of ordinaryness or characteristic-two ramification beyond the degree-two map and rational branch assumption.

For comparison a coarse bidegree argument applied to a function with arbitrary poles only gives a noncomposite degree lower bound g+1. It is the forced single pole after replacing signs by conjugates that provides the stronger 2g+1 bound. This is not a bound on the degree of arbitrary representatives of L with signed divisors, and is not a running-time lower bound.

### 3. Exact polynomial certificate for a concrete H

Choose a rational y of pole order 2g+1 at R0 and no other poles; l((2g+1)R0)=g+2 guarantees one. Even pole orders of t^a and odd pole orders of t^b y are distinct and, by induction on pole order or Riemann-Roch, give a basis for L(mR0). In particular write

    G=A(t)+B(t)y,
    deg A <= floor(m/2), deg B <= floor((m-263)/2), B != 0.

The zero polynomial is allowed for A; require exact pole m. Write h(t)=y+i(y), f(t)=y i(y), polynomials since they are base functions regular away from infinity. In characteristic two the norm is A^2+hAB+fB^2. For an effective rational divisor V avoiding R0, let n_V(t) be the monic polynomial defining its pushforward to the affine base (multiplicity includes residue-degree factors). Since pi_* i(D)=pi_*D and pi_* R0=t0, the norm identity is

    A^2+hAB+fB^2 = n_E(t)^3 n_D(t).

There is no scalar ambiguity over F2. The polynomial on the right has degree 3e+d=m. This is a necessary norm equation, not a sufficient test by itself: valuations at the two points above a split place can distribute differently while giving the same norm. An exact certificate checks that at every finite place the divisor of G minus i(D) is effective and every coefficient is divisible by three, together with pole order m and e<=g. Then E is reconstructed by division of that finite divisor by three. Conversely the previous proof yields such a function for every relation. The exact norm check is a filter before the local valuation checks, not a substitution for them.

### 4. Apply the bound to the pending trace-filter rejection certificates

Use the exact n<=3 zero columns of the earlier trace filter. A relation making the required nonzero e_+ vanish on the forced-zero space has at most one t+ (degree one), at most one u (degree two, zero only in III) and at most one degree-three split v+ (zero in the indicated row). In case I d<=4 and e>=87; in III d<=6 and e>=86. In either case a relation e_+ identically zero on all characters (no forced-zero columns used, d=1) needs e>=88. The earlier degree-four both-negative split row requires distinct zero statuses for g_y and g_z. A relation g_y=+/-g_z modulo the earlier forced-zero columns uses two degree-four places and possibly the zero columns of degrees two and three. Thus d<=13 in III and <=11 in I, giving e>=84 in either case. For a relation g_y=+/-g_z with no earlier zero column used, d=8 and e>=85. Distinctness is essential and holds because the degrees and labeled base values are distinct. Coefficients modulo three are reduced to 0,+1,-1, so no repeated point weights are needed.

These bounds are actual uniform obstructions to low-degree witnesses for these particular rejection mechanisms. They rule out treating low-degree 3-division searches as complete rejection/acceptance tests. They do not determine whether the columns are dependent; in particular no contradiction in the target trace system has been established. The class-number rank ceiling r<=83 and fixed-factor count from the prior report are unchanged.

## Matched written controls / limitations

* For d=1, e=87 gives m=262, so Riemann-Roch forces G composite, contradicting its split-pair valuations mod 3; e=88 gives m=265, outside this obstruction, not an existence claim. For d=8, e=84 gives m=260 and is rejected; e=85 gives m=263 and is not excluded. For d=13, e=83 gives 262 and is rejected, e=84 gives 265 and is not excluded. These are exact integer checks, not an executed experiment.
* The nonzero coefficient and distinct split place hypotheses matter: a trivial relation formed by P+i(P) is composite (base fiber polynomial) and may have a short witness. For D with a multiple of three at every point, choosing E=i(D)/3 or the corresponding conjugate relation may allow a short witness; the unequal mod-3 valuation argument does not apply. No extension of the bound to those controls is claimed.
* Norm-only control: the conjugate i(G) has the same norm as G but the finite valuations mod three exchange at every chosen split pair. It therefore fails the specified i(D) residue condition. This is why local checks cannot be omitted even with a passing norm identity.
* This is a written same-coordinator proof, not independent scientific review, a concrete H/B, a measured rank, a proof of a conflicting relation, a target execution or a new exclusion of either case. No executable scientific computation or randomized seed input was used.

## Open threads

For a concrete discriminant H, obtain the rational divisor-class images or solve the norm-plus-local-valuation certificate with e in the surviving degree range (e.g. 84..131 for the degree-four rejection). A witness below the new floor is a failed certificate, while absence after searching only low degrees is censored/incomplete. No H supplied yet. For a uniform obstruction independent of H, derive a constraint on these high-degree witnesses or use another invariant. Independent review of the inherited cyclic closure, graph orbits and point profiles, actual global cycle and authorized containment/replay remain open. Cases I/III and the general Jacobian realization remain open; standing unchanged. Keep draft, no merge requested.
