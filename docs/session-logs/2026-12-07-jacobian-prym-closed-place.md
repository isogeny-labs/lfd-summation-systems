# LFD-ECC2K130-JACOBIAN — exact Prym closed-place obstruction

2026-12-07. Conditional written proof; independent scientific review pending.

## Preflight / Run report

Main be4b16bc737542af6e90b837687617795f7f1e47 at draft creation; AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, canonical note blob d42ae9cc988b49dfe33be5d7ce441fb7fd1a414a and #494 report blob c7371bb4f087e4983addc4b5f7413d203c387cba read. docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404; root rules govern. #165/#168/#173/#494 all merged; live open same-lead PR search empty, latest #494 writer released; prior superseded entries not treated as current writers. GitHub organization search returned live same-lead reports; dedicated research-KB/atlas tool not exposed. Tracking e20ae03d1981d2dee99ca09383f090d8d34b5bd6, binding 1e353374237130be843997a747a60b8819f23793, dedicated draft #495. GPT-6.2; exact build, thinking level, provider session and exposed concurrency cap unknown, peak one coordinator, zero delegates; no effort/delegation override exposed. No clone, target dispatch, randomized experiment, or new scientific computation; written argument with exact hand controls.

## Proposition

Assume the #494 higher-genus single rational integral degree-260 cycle hypotheses, so C -> Q is a geometrically connected separable double cover over F2 with anti-invariant factor A, and either r=1 (one rational wild branch, genus pair 260/130) or r=0 (etale, genus pair 261/131). Write N_X(n)=#X(F_(2^n)) and a_d(X) for degree-d closed places. Then

1. For all m>=1, N_Q(2m) >= 2 N_Q(m) - r - delta_(2m), where delta_n=N_C(n)-N_Q(n).
2. For all d>=1 the exact inert-place counts I_d are uniquely forced by the candidate base zeta function and target A:
   D_d=(1/d) sum_(e|d) mu(d/e) delta_e,
   I_d=(a_d(Q)-R_d+I_(d/2)-D_d)/2,
   S_d=a_d(Q)-R_d-I_d,
   with R_1=r, R_d=0 for d>1 and I_(d/2)=0 for odd d. All I_d,S_d must be nonnegative integers. Failure at any d excludes that particular base Weil polynomial.
3. At the first two degrees, N_Q(1) >= 1, N_Q(1) congruent 1+r mod 2, N_Q(2) >= 2 N_Q(1)+3-r, and N_Q(2) congruent 1+r mod 4.
4. In the ramified branch, neither J(Q)~A nor J(Q)~A^- (quadratic constant twist of A) is possible. In the etale branch among bases J(Q)~A^(sign) x E_t with E_t an ordinary F2 elliptic curve of trace t in {-1,+1}, only A x E_(+1) survives the degree-1/2 gate. This survivor is not a construction. Arbitrary other base isogeny classes are not excluded.

## Proof

For 131 not dividing n, delta_n=s_n where s_0=2,s_1=-1,s_n=-s_(n-1)-2s_(n-2) is the trace sequence of the pinned E. For 131 dividing n, delta_n=-130 s_n. This follows from the canonical eigenvalues alpha*zeta^j,beta*zeta^j for j=1,...,130, and the factorization J(C)~J(Q)xA. In particular delta_1=-1, delta_2=-3, delta_3=5, delta_4=1, delta_5=-11, delta_8=-31 (s_4=1 and s_8=s_4^2-2^5).

Every point of Q rational over F_(2^m) away from the branch has two distinct rational lifts over the quadratic extension F_(2^(2m)), irrespective of its splitting behavior over F_(2^m). The r rational branch points each have one rational lift. These lifts are distinct across fibers, so N_C(2m)>=2N_Q(m)-r. Substitute N_C=N_Q+delta to get (1). No approximation, separability of the ramified cover does not imply two lifts at its branch.

For (2), a base degree-d split place contributes two degree-d closed places of C; ramified contributes one of degree d; inert contributes one of degree 2d. In degree d this gives a_d(C)=2S_d+R_d+I_(d/2), with the zero convention for odd d. Subtract a_d(Q)=S_d+I_d+R_d and apply Mobius inversion to the point-count differences. Rearranging proves the recurrence and integrality/positivity gate. This is only a necessary condition on zeta functions; it does not assert existence of a curve Q, a character, or a cover.

For (3), D_1=-1 and D_2=(delta_2-delta_1)/2=-1. Set q_1=N_Q(1), q_2=N_Q(2). Then I_1=(q_1-r+1)/2; S_1=(q_1-r-1)/2. Thus q_1>=r+1 and q_1 congruent r+1 mod2. Also I_2=(a_2(Q)+I_1+1)/2=(q_2+3-r)/4 and S_2>=0 implies a_2(Q)>=I_1+1, equivalently q_2>=2q_1+3-r. Integrality of I_2 gives q_2 congruent r+1 mod4. This uses exact residue degrees, stronger than the previous individual point-count lower bounds q_1>=1, q_2>=3. At extension degrees 2,4,8, (1) gives q_2>=2q_1+3-r, N_Q(4)>=4q_1+5-3r and N_Q(8)>=8q_1+41-7r. These are necessary, not sufficient, inequalities.

For (4), twists A^+ = A and A^- have Frobenius traces at n=1 of +1 and -1 respectively, and at n=2 both +3. In dimension 130 their virtual curve point counts (q_1,q_2) are (2,2),(4,2); ramified lower bounds are respectively 6,10, excluding both. In dimension 131, ordinarity implies any elliptic factor is ordinary, hence trace t=+1 or -1 by the Hasse bound and odd trace. At n=2 its trace is t^2-4=-3. Thus for the four bases, q_2=5, and q_1=3-(epsilon+t), where epsilon=+1 for A, -1 for A^-. The exact etale lower bound is 2q_1+3. The table is:

| Q Jacobian isogeny type | q_1 | q_2 | required minimum q_2 | disposition |
|---|---:|---:|---:|---|
| A (ramified) | 2 | 2 | 6 | excluded |
| A^- (ramified) | 4 | 2 | 10 | excluded |
| A x E_(+1) | 1 | 5 | 5 | survives first two degrees |
| A x E_(-1) | 3 | 5 | 9 | excluded |
| A^- x E_(+1) | 3 | 5 | 9 | excluded |
| A^- x E_(-1) | 5 | 5 | 13 | excluded |

The table does not assume Q is isogenous to A or a twist; it excludes only the listed hypothetical base types. The actual complement's mod-2 Frobenius module does not determine its integral Weil polynomial. Do not promote this to nonexistence of either #494 configuration.

## Exact hand controls

- General ramified control: y^2+y=x on P1 over F2 has one rational branch at infinity and both curves P1; delta_n=0, q_1=3,q_2=5,a_2(Q)=1. Recurrence yields I_1=1,S_1=1,I_2=1,S_2=0. Extension inequality is equality at m=1. This verifies branch subtraction; falsely counting two lifts at the branch would reject this actual cover.
- General etale control: ordinary E:y^2+xy=x^3+1 over F2, separable Verschiebung E->E of degree two (F2 identifies Frobenius twist), etale kernel of order two. Source and base have same counts, delta_n=0, q_1=4,q_2=8,a_2=2. Recurrence yields I_1=2,S_1=2,I_2=2,S_2=0. This verifies lower-degree inert contributions and equality in the extension bound.
- Surviving target virtual base A x E_(+1): q_1=1,q_2=5, so I_1=1,S_1=0,I_2=2,S_2=0. For d=3,4,5, q_3=19,q_4=17,q_5=11, a_3=6,a_4=3,a_5=2 and D_3=2,D_4=1,D_5=-2; recurrence gives (I,S)=(2,4),(2,1),(2,0), all nonnegative. No assertion for all d or actual geometry. Negative controls are the five excluded rows; e.g. Q=A gives I_2=1 while a_2(Q)=0, hence S_2=-1.
- For any candidate Q and all d the recurrence is exact, but no exhaustive Weil polynomial enumeration or target evaluation was performed.

## Open threads

General realization and both #494 Prym configurations remain open; the closed-place gate excludes a specified subfamily of hypothetical base Weil polynomials only. Next: combine the exact inert/split recursion with the complement's forced mod-2 Frobenius and a candidate-specific rational character/class-field certificate, or derive a constraint ruling out all possible base zeta polynomials rather than assuming the base lies in A's isogeny class. The actual global theta-dual cycle existence, degree, independent review of #491–#494, authorized containment and integrated replay remain outstanding. No Rust execution, target computation, independent reviewer, or aggregate CI validation performed; no frozen-contract change, no merge requested.
