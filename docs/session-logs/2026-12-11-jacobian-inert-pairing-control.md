# LFD-ECC2K130-JACOBIAN — executed small inert spectral-line pairing control

2026-12-11 UTC. Deterministic toy qualification, not a target polarization or Jacobian verdict.

## Preflight
Live default main search snapshot c480975d7b83d30c0636dcdfb4b0f159aafed122; root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, default ACTIVE 1e2f616d4f6df346c1d81f85dfeeb5409dd9860b, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd. Scoped docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. #165/#168/#173 merged; #523 open draft, prior head e3f8b39212f4d8a92aa3159c21a070bd1e1b5890; previous writer released, tracking claim eaaecad27d15ed46a03277b6a6576c159c9daf72. Read actual prior kernel certificate blob 7dd73b0638145709ebf018144c0b7abd40aae221 and constructor blob fa31f60ac18861703c82733c260043c218a03c09; no new target computation. Workspace #432 open draft, prior head 81a3e3ffedffd6615918436b04c55dbdadb711a6, root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57, scoped instructions 404, tracking b78aecf57572c53d49a67b3db5f5798901b72da6. Knowledge exact lead search empty, historical atlas scope note retrieved; live dedicated KB and atlas unavailable. No novelty claim.

## Frozen matched control and proof
Use the ordinary E/F2: y^2+xy=x^3+1 (four rational points, trace -1), and p=3. Frobenius alpha on E[3] has irreducible polynomial X^2+X+2 over F3, and alpha^4=-1, alpha^8=1. Hence E[3] is entirely defined over F256. Base-change to F4 and let rho=alpha^2; rho^2=-1, and rho has no F3 eigenline. Use a degree-four cyclic split trace model with three coordinates (this is a toy, not the prime-degree target); the shift C maps (a,b,c) to (-c,a-c,b-c). For scalar s=1, rho C w=w iff w=(P,P+rho P,rho P). Indeed first-coordinate recurrence gives b=P+rho P and c=P+rho P+rho^2 P=rho P, and the first equation follows from rho^2=-1. Thus nine spectral tuples and four distinct three-element lines, all with the SAME scalar and annihilator. Projection to coordinate zero is bijective. This controls exactly the inert ambiguity, unlike the prior split order-seven test.

For nonzero distinct flexes P,Q, the tangent line f_P=y+y_P+(x_P+y_P/x_P)(x+x_P) has divisor 3(P)-3(O) and leading coefficient one at O in characteristic two (local parameter x/y). The Weil pairing identity test is f_Q(P)/f_P(Q)=1, with no pole/zero at the evaluated distinct flex; the inverse convention is equivalent for identity. Handle equal points and O by alternation. Reference: https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/mit18_783_f25_lec23.pdf#page=15, Theorem 23.30 (normalized Miller functions; inverse convention also in https://docs.magma-maths.org/ArithmeticGeometry/EllipticCurvesOverFiniteFields/pairings.html). By nondegeneracy this test selects exactly {O,Q,-Q}. In particular rho Q is not on that line but its tuple satisfies the same spectral equation. Frobenius equivariance gives e(alpha P,alpha Q)=e(P,Q)^2. This is a direct actual-coordinate toy control, not an archived target calibration.

Frozen source docs/session-logs/2026-12-11-jacobian-inert-pairing-control.rs, commit 59297d3967d1cf2d67e3751be0e67000758a0422 blob 428e9749c6dfaf7f958500d1477f1127d6578176. GF256 modulus 0x11b; exhaustive enumeration of all 65536 affine coordinate pairs; no seeds. Independently literal subgroup membership is matched with pairing, including eight wrong-reference rho Q controls. Frozen expected counts 9 torsion points, 9 spectral tuples out of 729, 24 accepted and 48 rejected membership decisions for eight nonzero references, 729 associativity triples and two bilinearity identities per triple; 81 Frobenius pairing identities. No timing comparison.

## Executed receipt
Workflow commit 155b8b2649a4511066d1960f8e823e8f7dc6aaee, .github/workflows/jacobian-small-inert-pairing.yml, copied existing bounded small-trace workflow pattern with separate path filter; initial candidate text had incorrect source path and was rejected before any write, corrected before dispatch. Ubuntu 24.04; Rust 1.85.1 (4eb161250 2025-03-15), rustc +1.85.1 --edition=2021 -O source -o binary, 120s build and execution timeouts, execution virtual-memory limit 524288 KiB, job timeout five minutes. No target dispatch. GitHub Actions run https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/48721628202, job 149769168403, completed success; all steps success. Logs verified source blob and exact output:

    reference=Some((13, 150)), wrong=Some((177, 144)), pairing=188
    reference=Some((13, 155)), wrong=Some((177, 33)), pairing=188
    reference=Some((81, 149)), wrong=Some((236, 129)), pairing=189
    reference=Some((81, 196)), wrong=Some((236, 109)), pairing=189
    reference=Some((177, 33)), wrong=Some((13, 150)), pairing=188
    reference=Some((177, 144)), wrong=Some((13, 155)), pairing=188
    reference=Some((236, 109)), wrong=Some((81, 149)), pairing=189
    reference=Some((236, 129)), wrong=Some((81, 196)), pairing=189
    torsion=9 spectral=9 pairing_accept=24 pairing_reject=48

All assertions passed; pairing outputs 188/189 are polynomial-basis byte encodings, not target values. Artifact 16488944712, size 1662, SHA256 29a4f90ce2cdbda9985f2086bb4a029fec63ec5f1b5dfef79c96129bab5eaf5e, not expired. Logs and metadata verified, archive bytes not independently downloaded. No independent scientific review or aggregate CI.

## Open threads
Inert pairing toy qualification now executed; actual archived inert comparison is still missing. Obtain authenticated first-coordinate line from the original construction (or explicitly choose and label a different fixed-form representative), then bind accepted orthogonal Z and same kernel/section under the existing target containment and replay gates. Do not infer geometric identity from scalar or annihilator, and do not claim a Jacobian obstruction from the toy. No target witness, accepted complete frame, actual theta first jet or general realization verdict. Standing unchanged.

## Run report
Model GPT-6.2; exact build/version, effort, session ID and concurrency cap not exposed; one coordinator, zero delegates, no override, one bounded CI job. Run hash not recomputed in this invocation. Local command -v rustc cargo gh git returned git only; git ls-remote failed DNS exit 128; connected GitHub used. Written derivation and pinned executed toy controls above; no target computation or independent reviewer. Keep draft, no merge requested.
