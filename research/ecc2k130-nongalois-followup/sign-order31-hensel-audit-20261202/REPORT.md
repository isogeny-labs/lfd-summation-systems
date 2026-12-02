# Independent mod-four positive factor and negative-factor audit

Lead LFD-ECC2K130-NONGALOIS-COVER only. #84/#159/#162/#176/#178 and #311 verified merged; #311 final head dcc42e2652d21ed3f225c71a61fabe6b32785b68, merge/main 254d0e5c730ca4736c516a9aef82eb977b10b18d. Main ACTIVE retained #307's released writer; exact open-lead search empty before tracking #313, which was externally marked ready before evidence. Same writer recovery #314. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; scoped research/lead/twist/docs/session AGENTS returned 404. Latest twist checkpoint ed731d6bfc13c824aa4a53a87de0c3ab5fadfb99, report 1421c65c7e22f54adb4c23da4174a53b2998f80e, controls 83a32aabcac195806a89689f2aeeb78cebc02ed2 and session dbea0b5cf7a65e19a99410dc5575f340e7245ce0 read on main. KB README b4b845e3151e764c7542c0b82c29b13f653b236c read; live KB/atlas interface not exposed. Workspace #260 open draft. No novelty claim.

## Independent positive unit-root factor modulo four

Exact hand arithmetic using only the existing #277/#283 source-bound point-count receipt, not the Hasse-Witt matrices or predicted scalar. Receipt blob 3ef1aaa5337feff155de71eb7ce8167eb549c1ef, CI job 143468142486. For genus-11 C, coefficients of L_C(T) from degrees 0 through 11 are [1,1,2,0,5,4,4,-7,18,28,52,-4]. Functional equation a_(22-i)=2^(11-i) a_i gives a_12=104 and every coefficient of degree >=13 divisible by 4. Hence
L_C mod 4 = 1+T+2T^2+T^4+T^7+2T^8.
Exact product:
L_C = (1+T+T^2+T^3+2T^4+T^5)(1+T^2+2T^3) mod 4.
For f=1+T+T^2+T^3+T^5 and b=1+T^2, (L_C-f b)/2 mod 2 = T^3+T^5+T^8 = T^4 b+T^3 f mod 2. The factors reduce to coprime f and b. Reversing the first gives the unique monic Hensel factor of X^22 L_C(1/X) reducing to h=0x3d:
H_+(X)=X^5+X^4+X^3+X^2+2X+1 mod 4.
Removing E does not change this factor since L_E has no h-primary.

Under #307/#311 integral-lattice hypotheses, the two special negative factors are explicit:
original splits: H_-=X^5+X^4+X^3+X^2+2X+1;
constant twist splits: H_-=-H_+(-X)=X^5+3X^4+X^3+3X^2+2X+3 mod 4.
They differ by 2(X^4+X^2+1), agreeing with the previous c=1 discrepancy. Other lifts give neither twist split. Prior #300 nullity excludes original split conditional on geometry; the actual H_- and c are unknown.

## Independent negative-factor gate

Let Q(T)=L_Y L_E/(L_C L_D) be the sign-twisted relative Artin numerator, degree 60 (genus contribution 30) under the earlier representation/trace decomposition. Q mod 2 = R K = (1+T) f (1+T^5+T^10) from #283/#300. Set A=X^60 Q(1/X), h0=X^5+X^4+X^3+X^2+1 and B0=X^44(X+1)(X^10+X^5+1). A=h0 B0 mod 2 with gcd(h0,B0)=1 mod 2. For D=(A-h0 B0)/2 mod 2, the unique monic lift of h is h0+2u, deg u<5, where u=D*(B0 inverse mod h0) mod h0 over F2. Proof: expand (h0+2u)(B0+2v) mod 4; reduce half-error modulo h0 and solve for u; then v=(D-uB0)/h0 has required degree. This avoids reciprocal normalization ambiguity. Positive correction u+=X, so delta=u+X over F2; compare to c*0x15 mod h. For signed point counts s_m=-(#Y(F_2^m)+#E(F_2^m)-#C(F_2^m)-#D(F_2^m)), use integer Newton recurrence j a_j=-sum_{m=1}^j s_m a_(j-m). Counts through 30 determine the first half exactly; functional equation gives a_31=2 a_29, higher coefficients zero mod 4. Do not divide by even j in Z/4. Sufficient data requirement, not minimality or an admitted enumeration. No new counts; naive degree-30 enumeration not authorized under bounded resource cap.

## Run report and next step

#311 controls and pinned CI step present on main (workflow blob f5275e6bc18a7d88a2bd2e7100cbfcb8b884ae6c). Workflow-run lookups for science head c53d995f9ff7d6eaebabe5b06ca1f954d96619eb, final head dcc42e2652d21ed3f225c71a61fabe6b32785b68 (pull_request), and merge 254d0e5c730ca4736c516a9aef82eb977b10b18d (push, twice) returned empty arrays. Missing receipt, not proof of no execution or failure. Local rustc/cargo/rustup/gh not on PATH; git ls-remote failed Could not resolve host github.com. No new Rust execution, no RNG, no new experiment, no timing or paid compute. Exact hand product, functional equation and Hensel proof checked by coordinator; independent review pending. GPT-6.2 serving build/effort unknown, no configurable effort or delegation controls exposed, cap unknown, peak one coordinator. Isolated GitHub branch; no local checkout needed for written audit. Proposal standing. Preserve #84 affine closure, #159 complement constraints, #176 endpoint transposition-only inertia and conductor slack 2(131-gD). S131 lift, frozen Weil, action, evaluation, yield and transfer cost remain open. Next: recover source-bound #311 execution (scalar and direct/deck twist checks); if unavailable locate authorized pinned replay. Seek bounded exact negative-factor zeta or p-adic computation rather than large enumeration. Do not repeat negative screens. Writer released upon publication.
