# LFD-ECC2K130-JACOBIAN — small-prime conductor certificate for a geometric label

**Correction (2026-12-11 UTC):** the elliptic q-Frobenius scalar is -1 modulo 263, not 110 (110 is the different Weil-factor alpha C scalar). The original signed and x-only tests below are superseded by [the corrected rational twist certificate](2026-12-11-jacobian-twist-conductor-correction.md). Preserve the historical text for audit; do not execute the old predicate.

Written conditional certificate, 2026-12-11 UTC. No evaluated candidate, target execution or Jacobian verdict.

## Custody and scope
Main c480975d7b83d30c0636dcdfb4b0f159aafed122, canonical main blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs and session-logs scoped AGENTS 404. #165/#168/#173/#436/#474/#522 closed; live open draft #523 at 1c0e14a40424437b7276e35c3ee9c833228d03ff, bounded writer released; tracking claim 641b322daccca10a710a9b7de1382a0c173450e7. Workspace #432 draft at 6c22f285431027919894551ae7935371aa9e8bf0, writer released, claim 07578aadcadfedd53efd8c874720357ff5718595. Workspace root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, scoped docs/results AGENTS 404. Direct research-KB/lead-atlas not exposed; knowledge exact lead search empty, workspace atlas search historical only (not a novelty assertion). Prior branch canonical b124b026664cd0abf992e350835f24346b952c5c, intrinsic-label proof blob 19a3b50fdccb91a61c430b34c7a61fa20be88963, local arithmetic receipt 816a40af46b4d5426041a9c6f7970f5c3103a4e9. Continue actual geometric label authentication, not another toy pairing or closed automorphism route.

## 1. Exact small-prime test

Write q=2^131, r=263, ell=146505763881528721, U=r*ell=38531015900842053623, t=-22283658519494248867. The archived Lucas arithmetic gives alpha^131=A+U alpha, alpha^2+alpha+2=0, A=(t+U)/2=8123678690673902378, and A mod r=110. These are the inherited trace and Frobenius scalar, not new executed arithmetic. R=Z[alpha]=O_{-7} has class number one. Let D/F_q be a nonsingular ordinary elliptic curve with independently certified trace t (or -t after quadratic twist). Choose the identification of its rational endomorphism algebra sending q-Frobenius pi_D to alpha^131 (or its negative for trace -t). Its endomorphism ring is O_f=Z+fR for f|U by the ordinary endomorphism order theorem; every geometric endomorphism is defined over F_q.

Claim: for a trace-t candidate the two tests
    j(D) != 1,
    pi_D | D[r] = [110]
are necessary and sufficient for j(D)=j(E/L) for a cyclic ell-line L of the original E. For trace -t use scalar -110, or use the sign-insensitive test below.

Proof: for either prime p|U, pi_D-[A] annihilates D[p] iff it factors through the separable [p] quotient, iff (U/p)alpha belongs to O_f, iff f divides U/p. Thus the r-scalar test is equivalent to f|ell. The maximal order has only one geometric j (1) by class number one; excluding it leaves f=ell. Conversely a cyclic ell-isogeny from E with inert ell cannot be horizontal (there is no invariant R/ell line), so the quotient has order O_ell. Every D of that order with trace t admits the unique ascending ell-isogeny to the maximal order, whose geometric j is 1. The dual supplies the required cyclic ell-line of E; the trace-t model at j=1 is the base E over F_q because t is nonzero and the two ordinary twists have opposite trace. This uses the usual ordinary prime-to-characteristic isogeny order theorem and unique ascending edge, not a computation of a class polynomial. Source checked: A. V. Sutherland, Isogeny volcanoes (2013), DOI 10.2140/obs.2013.1.507, pp. 515–516 (Lemma 6 and §2.11), https://msp.org/obs/2013/1-1/obs-v1-n1-p25-p.pdf . The ordinary conductor statement and unique ascent apply also in characteristic two (ordinary j is nonzero; no extra automorphisms); short-Weierstrass coordinate formulas from that exposition are not used.

In particular a supplied candidate j in F_q, j !=1, with certified trace magnitude and this small-prime test suffices to authenticate its minimal polynomial as a factor of the previous geometric M_ell, without computing M_ell, any degree-ell map, or a generator of E[ell]. Since 131 is prime and j !=0,1 (ordinary excludes 0), its exact degree is 131. The prior fixed-stratum classification then labels a separately named polarized class. This does not authenticate the original archived v or provide a geometric membership oracle.

## 2. Deterministic x-only certificate with bounded polynomial degree

For a supplied D use the squarefree monic x-coordinate division polynomial d_r(X) of its nonzero r-torsion modulo sign. Its degree is (263^2-1)/2=34584. In F_q[X]/(d_r), verify

    X^q = x([110]P) mod d_r,

where the right side is the rational x multiplication map in X with denominators certified invertible on the torsion scheme (110 is nonzero modulo 263). Frobenius powers are computed by repeated squaring in this quotient algebra; no enumeration of torsion points is required. This condition is invariant under quadratic twist. Proof: for every nonzero v in the 2-dimensional r-torsion space, pi_D(v) equals either +110 v or -110 v. Two independent v,w cannot have opposite signs because v+w must itself satisfy the same test and r is odd. Hence pi_D is globally one of the two scalars; trace t modulo r is 220, not -220, so the trace-t sign is +. Trace -t gives the other sign. The equivalent full-point version needs two independent r-torsion points, with exact order and nontrivial pairing or equivalent independence evidence. A single point is insufficient: a nonscalar Jordan block can have one correct eigenline. An independently certified point count or trace is mandatory; j degree and the congruence alone cannot bind the isogeny class.

This is a verification cost reduction, not a measured runtime or a method to find candidate j. Generating the degree-34584 polynomial, trace certificate and modular evaluation remain unexecuted.

## 3. Recoverable unique geometric line, and negative controls

When f=ell, pi_D-[A] on D[ell] is nonzero by the same factorization criterion, but its square is zero by the repeated characteristic root modulo ell. Thus its kernel is the unique Frobenius-stable ell-line and is the kernel of the ascending isogeny. The dual descending map then selects the original first-coordinate line in E, unambiguously up to the same-field embedding and sign. This describes a recovery interface, not a computed map. In particular the conductor authentication alone does not replace actual K0, frame and theta-section binding.

Written matched controls using the four possible conductor values:
- f=1: scalar test passes but j=1 rejects.
- f=r: scalar test fails, despite j !=1.
- f=ell: scalar test passes, j !=1 accepts.
- f=r*ell: scalar test fails; the repeated Frobenius eigenvalue alone would incorrectly pass.
The nonscalar Jordan example also rejects an invalid single-point substitute; a global negative scalar from a quadratic twist passes the x-only test but not the signed trace-t test. These are symbolic controls, not observed curves or executed tests.

## Open threads
Obtain a concrete candidate D with independently certified trace magnitude and run the degree-34584 authentication test, or authenticate original archived v by an explicit comparison. If the label passes, recover the ascending kernel and bind the same geometric K0, accepted Z, theta linearization and first jet under existing paired-frame containment and immutable replay gates. No actual candidate, factor, map, line, frame, theta section, target dispatch, independent review or aggregate CI. No kernel-field evaluation barrier asserted. General realization, cases I/III and actual global cycle remain open; standing unchanged.

## Run report
GPT-6.2; exact build/version, reasoning effort, provider session ID and concurrency cap unknown/not exposed, peak one coordinator, zero delegates; no effort override or agent controls available. Same-coordinator written divisibility, conductor, sign, Jordan and four-order controls; primary-source page images checked. No new scientific Rust execution, random seed, timing, paid runner, target dispatch or independent scientific review. Run hash not recomputed. Lead-specific remote branch via GitHub contents API; keep draft and release bounded writer after checkpoint/index.