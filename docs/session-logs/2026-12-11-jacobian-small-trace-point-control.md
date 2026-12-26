# LFD-ECC2K130-JACOBIAN — exact small trace descent point control

2026-12-11 UTC. Written hand qualification of the division-free point equality and binary normal transport interface; no target dispatch or target verdict.

## Preflight and ownership

Live main c480975d7b83d30c0636dcdfb4b0f159aafed122, canonical main blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01, AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd. Scoped docs/AGENTS and docs/session-logs/AGENTS returned 404. #165/#168/#173 closed; #523 open draft, prior head 4ded0a9a4fb82242bce116a16953749f5d2a1a8d, canonical blob 0186582fa0453fb3913616155584083795bc67cf, previous proof blob f8f50720a45ebd49626e09e400748234e97b3885. Apparent active older #474/#436 both closed. Claimed existing draft via ACTIVE-only commit c82451a8055c3d6f0148c4f8b7a34cdb8983c26c. Workspace #432 open draft at 145beb3b0032ac099311d13aab546e6ec7da2d22, existing index blob 4cb0a32c071a190b1547f486ba4a4f0dcf686cd3, released writer claimed via d0a64fed9d8eab991fb6a0cf7b16ff0e792fceb9. Dedicated research-kb/lead-atlas services not exposed; connected org file search returned historical Jacobian projector/custody notes and cross-lane assessment; no exhaustive novelty claim. Local git ls-remote failed DNS (Could not resolve host github.com); rustc and gh absent on PATH, so use connected GitHub for isolated branch publication and a written mathematical control, not executable science.

## 1. Frozen hand instance and predicted distinctions

Work on the ordinary elliptic curve E: y^2+xy=x^3+x^2+1 over F2, field F8=F2[t]/(t^3+t+1), arithmetic coordinate Frobenius s(x)=x^2. This is deliberately the trace +1 curve, not the original trace -1 curve: the degree-three control needs a nontrivial odd quotient kernel. Use consecutive difference embedding q(u,v)=(u,v-u,-v) and rotation (last,first,second), C=[[0,-1],[1,-1]]. The rationality action in split coordinates is S=C s. Fixed inputs below, no sampling, seeds not applicable; compare exact point equality in the quotient with tuple rotation and literal subgroup tests, and contrast a same-order wrong kernel and a nonrational torsion point. No paid compute, no timing measurements.

Count E(F2)=2 (O and T=(0,1)); trace 1, s_2=-3, s_3=-5, so E(F8) has 14 points. Set P=(t,t^2+1). Since t^3=t+1, t^4=t^2+t, substitution gives both sides t^2+t. For this curve doubling uses l=x+y/x, x'=l^2+l+1, y'=x^2+(l+1)x'. At P, l=t^2+1, so Q=2P=(t+1,t+1). Q is nonzero and [7]Q=0 by the group order, hence exact order seven. At Q, l=t; 2Q=(t^2+t+1,t^2+t+1). At 2Q, l=t^2+t; 4Q=(t^2+1,t^2+1)=s(Q). These equalities use only the displayed field relation. T has exact order two since negation sends (x,y) to (x,x+y).

In the Q-coordinate subgroup (Z/7)^2, S=4C. Define k=(Q,3Q), w=(Q,5Q). Then Ck=4k, Cw=2w, Sk=2k, Sw=w, and k,w are independent (determinant 2 mod 7). In particular K=<k> and K'=<w> are distinct order-seven subgroups stable under S, so both give rational quotient abelian varieties B=A/K and B'=A/K' of the degree-three trace kernel A (notation identifies subgroups via q). K is etale; no claim about a principal polarization on either quotient. K is a non-pointwise-rational kernel, since Sk=2k. The test uses subgroup membership, not a rational generator assumption.

## 2. Actual point controls

Choose odd coordinate frame Z=[[1,1],[0,1]], integral and unimodular, with binary reduction U=Z mod 2. This is a coordinate-frame control, NOT an accepted orthogonal polarization frame. Let u=(Q,Q); Zu=(2Q,Q)=w+k. Then SZu=(3Q,4Q)=w+2k. Thus

    C Z s(u)-Zu = k

since Z is rational. This difference is nonzero but lies in K; the descended point in B is rational and nonzero because w is independent of k. The exact same input in B' is not rational: k not in K'. Both kernels have identical order, and [7]k=0, so replacing exact membership with annihilation gives a false positive. The source coordinate Frobenius also does not fix u (s(u)=4u), so testing coordinate rationality gives a false negative on B.

Independent coordinate check within this written calculation: q(Zu)=(2Q,6Q,6Q). Squaring elliptic coordinates sends these to (Q,3Q,3Q); rotation gives (3Q,Q,3Q). Subtract the original tuple to obtain (Q,2Q,4Q)=q(k), matching the split-coordinate test with the forward, not inverse, shift convention. Using C inverse instead, the difference is S'Zu-Zu with S'=4C^-1; S' fixes k and sends w to 2w, giving w instead of k. In this particular pair it swaps acceptance between K and K'. Thus both sign/orientation and membership are discriminated by matched positive and negative examples.

For a second control take v=(T,0), so Zv=(T,0). S acts on its coordinates as C since T is F2-rational. The difference at e=1 is (-T,T)=(T,T), a nonzero point of order two, not in either odd kernel. At e=3, C^3=I and s^3 fixes F8, giving equality. Hence the quotient points have exact period three by the prime-divisor test, even though v has rational source coordinates. This is a point-equality control, not a theta fiber point.

## 3. Normal transport controls

Over F2, U=[[1,1],[0,1]]=U^-1, C2=[[0,1],[1,1]], A1=U^-1 C2 U=[[1,1],[1,0]]. Take the nonzero split coframe row b=(t,t^2). Then s(b)=(t^2,t^2+t)=b C2 exactly. Its frame row a=bU=(t,t+t^2) satisfies s(a)=(t^2,t)=a A1. It is rational as a descended projective row despite not being coordinate-rational: t^2/t=t and t/(t+t^2) differ (equivalently t^2*(t+t^2)=t+1+t^2+t=t^2+1, not t^2). A negative row a'=(1,0) has s(a')=(1,0) while a'A1=(1,1), not projectively equal. These are actual finite-field tangent covectors in the model, not first jets of a theta section; no target normal or theta-smoothness claim.

## 4. Disposition and next action

The division-free point interface now has a nontrivial hand-worked elliptic-coordinate example with exact order, exact nonzero coset equality, a wrong-kernel false positive and inverse-shift failure, plus matched period-three and binary covector controls. This does not qualify the archived target Z, K0, theta section or any accepted orthogonal frame. It is not an independent reviewer receipt, executed Rust test, or a Jacobian obstruction for the target. The field and curve choice was made to obtain a discriminating odd kernel and is not a new target treatment. General realization, prior cases I/III, actual global cycle and authorized containment/replay remain open, standing unchanged.

Next: independently replay this fixed small instance in Rust (pin 1.85.1 per prior receipts, exact field polynomial and inputs above; no random seeds), with literal enumeration of both seven-element subgroups and matched positive/negative tests; then bind actual accepted target frame, elliptic-coordinate quotient kernel and nonzero theta first jet under inherited containment/replay gates. Do not infer target feasibility from the small control.

## Run report

Model GPT-6.2; exact build/version, effort, provider session ID and concurrency cap not exposed; peak one coordinator, zero delegates, no effort/delegation override interface. Run hash rh1-ff81d94ea8f923bf recomputed using sha256sum on the frozen run-hash/v1 text with version/thinking unknown. Same-coordinator hand verification (field substitution, doubling, group order, independent tuple rotation, wrong-kernel and inverse-shift controls, projective normal checks); no scientific computation executed, no Rust compilation, target point or theta section, independent reviewer or aggregate CI. No existing frozen treatment changed; no target dispatch, no merge requested.
