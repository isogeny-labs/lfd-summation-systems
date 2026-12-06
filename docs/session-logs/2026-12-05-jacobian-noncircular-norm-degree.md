# LFD-ECC2K130-JACOBIAN — noncircular exact norm and pole degree

2026-12-05 Pacific. Written algebraic certificate for the frozen dimension-two control, successor to #448; not a new target computation.

## Reconciliation and primary inputs

Main at tracking: bae1829c67d6dbf2c74b12f32ddb03a96d9571cb; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read, scoped docs/session-logs AGENTS both 404. #165/#168/#173/#436/#448 merged; stale #436 active marker is superseded. No open Jacobian PR on two searches before tracking #453 at 77abf74a247affbc2d8e5e20cb0048e240ac5e88, linked 7e80371cf6d7ba93e62de5e1e0602da22f6cb964. Isolated connector branch. GitHub search recovers older actual regular-lift receipt 6e272d993eea442bb70e3efc388aabaf8da5bbae and archive fidelity audit 91394c97c3a6f860a8569445f01636c30a0ca862 (both in main). They already establish the conditional global label bridge: prior pinned Rust run 47059435154/job 144091022953 observed 813 distinct predicted zeros and 1626 wrong-column nonzeros, and the source audit links the sections to their actual Picard/deck model. Do not repeat this arithmetic or describe it as unexecuted. Independent reviewer signoff on the assembled geometry remains open. New objective: derive the exact proper coordinate degrees of the explicit cover *without* assuming archive membership, replacing the former conditional 91-point argument by an unconditional-within-input-contract degree calculation. The original frozen 271-point acceptance gate remains unchanged.

Sources: chart/label proof 3e011a318929a95f78d740a58cd8bf58fcd7efe2, zero-bound proof dcb10aae63d5f803473319ace6a9777413633bf7, prior explicit arithmetic receipt 1ab960f03b54d5b046d8604276a462b7cc44ceb8, normalized Gauss control 40db4110e697a1453d685383e52a2f43b89749a6. Assume their explicit map identities (including trace-zero relation), E CM and Picard contracts, not unordered archive matching.

## Exact cross norm by a function-field trace

Use x=f_r, y=-f_(r^4) as maps C* -> E, based at infinity. Their induced homomorphisms J(C*) -> E have the same names. Both have degree 3 and the third conjugate y-x has degree 3 by the ordered trace-zero identity. Write alpha for Frob_E, alpha^2+alpha+2=0, eta=alpha-1, End(E)=Z[alpha] (ordinary E, discriminant -7 fundamental). Daggers denote canonical Rosati adjoints. Put B=x y^dagger. The norm identity x x^dagger=y y^dagger=[3], and (y-x)(y-x)^dagger=[3], gives B+B^dagger=[3]. Positivity bounds B B^dagger <= [9]: P=x^dagger x/3 is a Rosati-selfadjoint rational idempotent; y(1-P)y^dagger is nonnegative, hence 3-B^dagger B/3 >=0 in End(E)_Q. Equivalently this follows by positive Hermitian Cauchy-Schwarz. Write B=m+n alpha, then 2m-n=3 and norm(B)=m^2-mn+2n^2=7(m-3/2)^2+9/4. Only m=1 or 2 is possible, giving B=1-alpha or 2+alpha, conjugate and both norm 4. Merely knowing the three degrees does not distinguish the two orientations.

Let a=r,b=r^2,c=r^4 and k be the generic x-coordinate of the first E image divided by r^6. Over the function field k(E) of that first image (here k denotes the generic rational function in the polynomial below, not the ground field), the element u has monic minimal polynomial

    P(U)=(U-b)^2 (U-c)+k(U-a).

Indeed the chart expression for x-coordinate is r^6(u-b)^2(u-c)/(u-a); the other E coordinate recovers v once u is given, so u generates the separable degree-three extension. The derivative calculation P'(b)=k and P(b)=k(b-a) gives

    Tr_{C*/E}(1/(u-b))=P'(b)/P(b)=1/(b-a)

in characteristic two (sum over the three generic conjugates). By #448 the ratio of invariant differentials omega_y/omega_x is r^(-1)(u-a)/(u-b). Hence

    Tr_{C*/E}(omega_y/omega_x)
      = r^(-1)(3+(b-a)/(b-a))=0

in characteristic two. The trace on differentials is the pushforward for the finite separable map x. The Jacobian pullback/norm compatibility identifies x_* y^* omega_E with (y x^dagger)^* omega_E. Thus B^dagger has zero differential. Since d alpha=0, the two candidates for B^dagger have different differentials: d(1-alpha)=1, d(2+alpha)=0. Therefore

    B=1-alpha=-eta,  B^dagger=2+alpha=-eta^dagger.

This distinguishes the cross term with no archive divisor, numerical grid or tangent-cone matching premise.

## Exact proper degree and reduced mathematical zero bound

Use the connected degree-nine etale cover W from the frozen zero-bound proof, [3]Y'=y pi and [3]X'=([3]x+eta y) pi. Since pi has degree nine, d_Y=3 and d_X=deg([3]x+eta y). Compute using the above cross norm:

    ([3]x+eta y)([3]x+eta y)^dagger
      = [27]+[12]+3(B eta^dagger+eta B^dagger)
      = [39]-[24]=[15].

Here eta eta^dagger=4. Thus the explicit cover has exact projection degrees (15,3), independently of archive matching. The exact effective pole divisor in the frozen product trivialization M3 external tensor M15 has degree 3*15+15*3=90, so any nonzero substituted section has at most 90 distinct regular zeros. **91 distinct regular zeros suffice mathematically without the unordered archive matching premise**, conditional only on the actual explicit identities, section/pole contracts and smooth connected cover already used for the 271 proof. Do not modify the frozen 271 sample contract or retrospectively select shorter samples. The archived 271-per-column execution already exceeds both bounds. Together with the archive fidelity proof it supports the existing conditional label identification; this does not provide independent reviewer signoff.

Matched written checks: conjugating only the cross norm (holding eta and the ordered coordinates fixed) gives B=-eta^dagger and B eta^dagger+eta B^dagger=-(eta^2+(eta^dagger)^2)=-1, hence d_X=36, pole degree 153; this wrong orientation fails the differential trace gate. Both are inside the old [3,75] degree interval, so the interval cannot discriminate. Scalar cross term is impossible (trace 3 odd). Dropping the correction eta y gives degree 27, not 15. Geometric cover connectedness still required: otherwise a total pole bound across components is not a certificate that a chosen component dominates C*. For the three conjugate r the same field-trace argument applies, since a,b,c are conjugate and b-a nonzero. The prior Gauss/different invariants are compatible with these exact degrees but alone would not determine the cross norm.

## Run report and next gate

Model GPT-6.2, exact build/effort/provider session and concurrency cap unavailable; one coordinator, zero delegates, no exposed effort or delegation controls. Actual checks: read live main, PR ownership, pinned predecessor proofs, actual regular-lift execution and fidelity receipts; hand-derived trace polynomial, norm candidates, differential orientation and degree arithmetic; matched conjugate-orientation and missing-correction negatives. No new Rust computation, fresh CI pass, target run, numerical measurements, or independent scientific reviewer. Existing archived execution is not attributed to this run. GitHub KB/workspace search recovered the older custody note; direct KB/lead-atlas service not exposed. Workspace #426 open draft at 19bb2014e37b042d93a08ee40fdd8247cedccb69 before handoff; index update separate. Standing unchanged. No merge requested.

Next: independently review the assembled norm/trace and archived section fidelity; do not re-run the passing regular-lift gate. Return to independent review of the corrected target harness and authorized paired execution under existing 120s/512 MiB per invocation and 900s job caps. The explicit control now has exact noncircular degrees, but no target frame or genus-130 candidate has been evaluated. General realization remains open. Release bounded writer on publication.
