# LFD-ECC2K130-JACOBIAN — exact collision valuations of both degree-eleven survivors

2026-12-18 UTC. Written deductive audit; no new executable scientific computation. Both candidates remain necessary only, not actual short homomorphisms.

## Preflight

Main base c480975d7b83d30c0636dcdfb4b0f159aafed122, root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, main canonical 969c27251551f75bcf1c494cf0d72c4b5fc42a01, branch canonical b5ce585f54cfd223fbcf691db5e49034c44512a4 read. Scoped docs/AGENTS and docs/session-logs/AGENTS returned 404. #165/#168/#173 merged; #523 sole matching open draft returned by search, review list empty; head c2e077805c879eecb567ba9a5b602f2c86918fb9, prior bounded writer released. ACTIVE-only claim 7b50ff0fe3538dd929c70452485786d09187e168. Prior degree-eleven receipt blob b439e694a71d7ebf342f486b8b4382271020b569; full Hom certificate 5b8ad2ad254407ace737a6a734fc74794e21a9f5; original trace certificate 6d87ab791846b320f05b1ab99f65230dd1ff28c5; inherited residue implementation 3e66b47f72d8d2d480a822b5a49765dbfef76a27 reread. Workspace #432 head e6f940faac92584071f705803e10b49c76f13cfc, main base 1c1166fd3a1bad5e3e086aca791dfe57375112e3; workspace AGENTS, ACTIVE and index read, docs/results/AGENTS 404; workspace claim 81a0131e192f4312eb674b11b58383fd8b9122a7. KB README read; exact GitHub search of research-kb, knowledge and crypto-autoresearcher empty; workspace lookup found historical recovery and adjacent survey only. Live KB/atlas tools not exposed, novelty not asserted. Public search for CM local norm valuation returned https://openmaths.org/courses/NT-LOC/NT-LOC-05.html; proof below is elementary and does not depend on external search. Local git ls-remote failed DNS; rustc/cargo/gh absent on PATH. Connected isolated branches used.

## Exact identity, rather than a lifted residue computation

Let alpha^2+alpha+2=0, beta=-1-alpha, s=alpha-beta=2alpha+1, z=zeta_131, w=z^2, r=beta/alpha=(alpha-1)/2. Then r^-1=(-2-alpha)/2, r+r^-1=-3/2, r-r^-1=s/2 and s^2=-7. For either degree-eleven survivor define the Laurent polynomial
    X(W)=11+sum_{(j,A,B)} [(A+B*alpha) W^(-j/2)+(A+B*beta) W^(j/2)].
All shifts are even. X(w)=xi. Let C_k=r^k+r^-k, U_k=(r^k-r^-k)/(r-r^-1). Both satisfy the recurrence H_(k+1)=(-3/2)H_k-H_(k-1), with C_0=2,C_1=-3/2,U_0=0,U_1=1. For k=j/2 and h=2A-B, the contribution to X(r) is (h/2) C_k-B(C_(k+1)-C_(k-1)). Its logarithmic derivative contribution, divided by s, is k[(h/4)U_k-(B/2)C_k]. These follow by expanding the paired coefficients (h +/- Bs)/2 and using (r-r^-1)(r^k-r^-k)=C_(k+1)-C_(k-1).

Hand recurrence transcript:
k | C_k | U_k
0 | 2 | 0
1 | -3/2 | 1
2 | 1/4 | -3/2
3 | 9/8 | 5/4
4 | -31/16 | -3/8
5 | 57/32 | -11/16
6 | -47/64 | 45/32
7 | -87/128 | -91/64
8 | 449/256 | 93/128
9 | -999/512 | (not needed)

A = (4,-2,0);(6,-3,-2);(10,-1,1). Its exact value is
    X_A(r)=11-1/2-9/4-171/64-70/16-77/64=0.
Its logarithmic derivative divided by s is 3-3/8-15/8=3/4.

B = (4,-2,1);(10,0,1);(16,-3,-1). Its exact value is
    512 X_B(r)=5632-320-456-2245-1344-616-651=0.
Its logarithmic derivative divided by s is 7/2-115/32-1/4=-11/32.

Thus both have an exact SIMPLE root at r, not merely a mod-ell collision. The derivatives are units at every prime over 263 and ell=146505763881528721: r and s are units there and neither rational coefficient has numerator or denominator divisible by these primes. The identities hold in R[1/2]; multiplying X by a power of W turns it into a polynomial without affecting these unit-root valuation statements.

## Exact local valuations conditional on the inherited squarefree collision ideal

The archived b=t*u*m has b=-u*(z-1)*(F-V)/(z+1), F=alpha*z,V=beta/z. The inherited codifferent certificate gives valuation one of F-V at the two split collision primes above 263 and the conjugation-fixed inert collision prime above ell. At each such prime alpha,z are units and F-V=(alpha/z)(w-r). Hence v(w-r)=1. Polynomial division/Taylor at r gives X_i(w)=(w-r)(X_i'(r)+(w-r)G_i(w)) with G_i(w) integral locally; the derivative is a unit by the exact transcript. Therefore for BOTH candidates
    v_P(xi)=1 at P_ell, P_263 and bar(P_263).
This avoids Hensel lifting, relies on the inherited squarefree certificate (not independently re-established here), and gives exact valuation, not just parity. At P_131 the prior moment certificate gives 1 for both. Since v_P(b)=1 at these four primes, q=xi/b is a unit at all four. Away from them b is a unit by the inherited ideal factorization; xi is integral, so q is integral everywhere. In particular M0=(q)*P*bar(P) is integral and has exponent exactly one at each selected 263 prime, zero at P_ell and P_131. No requirement that a norm witness v itself be integral: v_P(v)=-1 and v_bar(P)(v)=1 is still allowed.

Matched deductive controls: at a collision prime X(W)=W-r has valuation one, (W-r)^2 has valuation two despite identical zero modulo the prime, and 1 has valuation zero. The actual derivatives exclude the square-root multiplicity failure of the second control. Away from the four primes, integrality follows from the support of (b), but even valuation at other conjugation-fixed primes is NOT automatic. The same value/derivative identities apply to the conjugate embedding at the other split prime, without selecting one by residue norm.

## Disposition and exact next iteration

Both candidates pass the full support-of-b local valuation tests and integrality, conditional on the inherited certificates. They are not actual norm witnesses: factor (q) away from the collision support, test all conjugation-fixed valuations for evenness; then seek an integral M with M*bar(M)=M0 and [M]=[P] using the existing conditional unit-norm premise. At 263 the two allocations of the exponent-one pair are P or bar(P), not a forced principal choice. If retained, recover v explicitly and check direct H and split-line membership. No ppav or degree-eleven stratum exclusion, no new geometric construction, no whole-class result. Higher supports and general realization remain open. Do not re-enumerate the closed strata.

## Run report

Model GPT-6.2; build/version, thinking level, provider session and concurrency cap unknown/not exposed; run hash not computed without verified runtime fields. No worker delegation/effort override interface exposed; peak one coordinator, zero hosted jobs. Deterministic written exact algebra and matched deductive controls only; no RNG, Rust execution, benchmark, independent scientific review, aggregate CI or target dispatch. No change to frozen experiment contracts. No merge requested; keep draft.
