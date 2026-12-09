# LFD-ECC2K130-JACOBIAN: fixed-H anti-invariant torsor trace filter

2026-12-09 UTC. Conditional written theorem within the rational parity-pullback branch, not a general Jacobian obstruction.

## Run report / custody

Reused open draft #521, initial head 17edd03cf5b05418e8808877978c00313bf8311b; live base 8ba95a697edbb2e0c1ebb62367c97bc800695a21. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd read; scoped docs and session-logs AGENTS 404. Main canonical and branch canonical e1f7a8ac7e9096c1d59ce1f3281280d85c5c3810, last cover-count report ecf340360c08087b818c39cf892d3f19b872cadc, fiber gate 9dc6fe52594dc6570a1826509e39d822c12184ce, mod-3 resolvent 892a9acaced2f8735e2e5e49e2cfbe2b8a31af76 read. #165/#168/#173 merged. Open lead search returned #521; branch writer released, no main ACTIVE rows missing at preflight. An older Dec 6 multi-step witness row marked in progress concerns a different obligation; no witness work attempted. Tracking commit ba97f63d42aa4051e588da15215e65073f28d8e1 records this bounded writer before proof. Workspace #432 open draft, initial head 4b6e0fbb073b2da27dba5f614c4750c00d35a95f, root AGENTS a5f308e46747341cedbd1ce42659dd0d22075e57 read; results AGENTS 404, tracking commit 7f722d8994889777ea08dcc68ff218b715912e97. Dedicated research-KB and lead-atlas services not exposed; repository research-kb README 5fe9157330e77dd0cecf18aa7a2b2d8e761f and exact lead search in knowledge/crypto-autoresearcher checked (empty search, not a novelty certificate). Connector-only isolated task branch, no clone or goal_brief execution. GPT-6.2; exact served build, effort, provider session ID and concurrency cap unknown/not exposed, no override/delegation tools found; peak one coordinator, zero delegates. Run hash not recomputed this iteration. Written proof and same-coordinator hand controls only, no Rust, randomized experiments, actual H or A geometry, independent review, aggregate CI or target dispatch. No frozen contract changes.

## Proposition

Retain #508 rational parity-pullback, no-total-fiber and #521 fixed-factor premises. Fix X=H' and the hypothetical polarized A. Let B be an admissible genus-zero parity cover and H=X*B its quadratic character product. The constant C3 torsor M/H lies in the anti-invariant subspace of H^1(H,F3) under the hyperelliptic involution. Its geometric restriction determines it uniquely; the three arithmetic twists counted previously do NOT all admit the required rational S3 action. For fixed H there is an explicit trace filter using linear Frobenius evaluation maps on that anti-invariant subspace. In both surviving cases the rational 3-rank r of H is <=85, and the number of admissible parity covers over fixed X is <=2. The required nonsplitting at t+ alone gives a uniform bound of 2*3^84 on fixed-factor polarized classes admitting the specified presentation, with further rank-dependent restrictions below. No actual graph is identified or excluded individually.

## Proof

### 1. Anti-invariant torsors and evaluation

Let i be the hyperelliptic involution of H. The S3 extension M/P1 has a rational transposition conjugating its C3 generator to the inverse, so the class c of M/H satisfies i^*c=-c in H^1(H,F3). Hochschild–Serre gives an exact sequence with arithmetic kernel H^1(F2,F3) of dimension one and geometric-invariant quotient W of dimension r=dim J(H)(F2)[3]. The action on the kernel is +1. On the geometric quotient it is -1 because i acts as [-1] on J(H): the sum of a point and its conjugate is a fixed fiber divisor, giving the assertion on degree-zero divisors, and the Abel map identifies geometric H^1. Since 2 is invertible over F3, the sequence decomposes into eigenspaces; restriction identifies the minus space U with W. Hence each nonzero geometric class has exactly one anti-invariant arithmetic lift. Forgetting the generator gives at most (3^r-1)/2 covers, not (3^(r+1)-3)/2. This sharpens, rather than contradicts, the earlier count of ALL constant torsors.

For any closed point P of H define e_P:U->F3 by restriction to H^1(k(P),F3) and evaluation at arithmetic Frobenius of k(P). It is linear; for the conjugate point e_{i(P)}=-e_P (residue field isomorphisms preserve arithmetic Frobenius). At a point fixed by i as a closed point, e_P=0. In particular a branch point of H/P1, and the unique closed point over any inert base point, have zero evaluation. A rational branch R0 above t0 provides an alternative normalization: each arithmetic twist changes its evaluation by a distinct element of F3, and the anti-invariant lift has e_R0=0. This assertion does not mean an inert BASE point splits in the cubic pencil.

### 2. Exact local trace filter on a fixed H,B

For each closed base value t other than t0 of degree d, put chi_t in {+1,-1} according as B is split/inert. If H splits at t, choose either degree-d point P_t over t and let z_t(c)=1 when e_{P_t}(c)=0, and 0 otherwise. This is independent of the choice of P_t and of the torsor generator. For n with d|n put k=n/d. The number q_t(k) of F_(2^n) points in the cubic fiber per geometric base point is exactly:
* H split: q_t(k)=3 when 3|k, and 3 z_t(c) otherwise. Frobenius in S3 is even and is identity exactly for zero evaluation.
* H inert: q_t(k)=1 when k is odd, 3 when k is even (a transposition).
* H ramified: q_t(k)=2. Inertia is a transposition, its normalizer is itself, and the two support points both have residue degree one over k(t). No totally ramified fiber is permitted by #508.

At t0 the cubic fiber is P+2R, the P lift to C is ramified, and the R lift has residual quadratic sign epsilon. The contribution of t0 to N_C(n)-N_Q(n) is epsilon^n. At other t the quadratic cover is etale, so the exact target trace filter is
    delta_n = epsilon^n + sum_{t != t0, d|n} d * chi_t^k * q_t(k).
Here delta_n=-Tr(F^n|V_l A) is inherited. This gives weighted equations in zero indicators of linear functionals on the single F3 space U, not independent Bernoulli variables. For a constructed candidate with the inherited genus/different profiles, comparing n=1,...,260 determines its degree-260 quotient zeta numerator by Newton identities in characteristic zero. This is a spectral membership test for a torsor over a specified H and B; not a test of an arbitrary abstract gluing graph, nor sufficient for polarized realization of A. Ramified H away from t0 is distinct from ramified B at t0, which has the separate epsilon term.

### 3. Small-degree forced linear constraints

Use the earlier #508 fiber table with case II removed. Denote by t+, t- the split and inert rational values of B, and u the unique degree-two closed base value. In case I H splits at both t+,t-, and both cubic fibers are irreducible: require e_+ !=0 and e_- !=0. At u H is ramified and no choice is introduced. In case III H splits at t+, H ramifies at t-, and H splits at u (the cubic fiber fully split over F4): require e_+ !=0 and e_u=0. The other rational and degree-two contributions are fixed by the profile.

There are two degree-three base places v+, v-, respectively split and inert in B. Write (x,y) for their cubic fiber point counts over F8. In case I the equation x-y=2 permits only (2,0) or (3,1); in case III x-y=1 permits (1,0),(2,1),(3,2). The local rules imply the following exact additional constraints for a fixed H:
| case | (x,y) | H types at (v+,v-) | added constraint |
|---|---|---|---|
| I | (2,0) | ramified, split | e_{v-} !=0 |
| I | (3,1) | split, inert | e_{v+}=0 |
| III | (1,0) | inert, split | e_{v-} !=0 |
| III | (2,1) | ramified, inert | none |
| III | (3,2) | split, ramified | e_{v+}=0 |

The H types uniquely distinguish the listed rows in each case; any other type pair rejects that fixed H,B. A zero functional where a nonzero evaluation is required rejects it too. Let U0 be the intersection of kernels of the required zero evaluations; let s=dim U0. If the required e_+ vanishes on U0 there are no torsors; otherwise at most 3^(s-1) unoriented classes have e_+ nonzero. For two required nonzero forms whose restrictions are independent, exactly 2*3^(s-2) classes satisfy both; for proportional nonzero restrictions the count is 3^(s-1). These counts apply to the specified constraints only and can be reduced further by other places. No independence of the evaluation maps is presumed. The next discriminating step is an actual rank/linear-dependence certificate for these maps (via class groups of a concrete H), not assuming random evaluation.

### 4. Sharper uniform r bound and at most two parity covers

Case I: H has 5 F2 points (one branch, two split rational base values) and 7 F4 points (the degree-two value is ramified). Case III: H has 4 F2 points (two branch, one split) and 8 F4 points (the degree-two value is split). Thus compared to the universal degree-two fiber cap N_m<=2(2^m+1), the first two log-series contributions lose at least (6-5)/2+(10-7)/8=7/8 in I, and (6-4)/2+(10-8)/8=5/4 in III. Use the previous convergent series proof at T=1/2 through m=16, but H_16<17/5 rather than 7/2, tail <1/4. Then
    ln #J(H)(F2) < 132 ln 2+17/5+1/4-7/8
                 < 132*(694/1000)+17/5+1/4-7/8
                 = 94.383 < 86*(1098/1000)=94.428 < 86 ln 3.
Hence r<=85 in either case. This uses no unknown point counts past m=2 beyond the hyperelliptic cap and Weil tail.

For fixed X=H', the rational X fiber profile from #508 is: case I one split value (t+) and two inert values (t0,t-); case III two split values (t0,t+) and one ramified value (t-). They are disjoint profiles. In I choose t0 among the two inert values, in III among the two split values. Each choice determines t+ and t- and therefore the unique B with branch t0, split at t+, inert at t-: the two AS constants over F2 exchange the split and inert values. Hence at most two B per X across both cases, not four. Each B determines H, and each M/H determines N/M and its unmarked polarized Prym as in the previous report. Every B requires e_+ nonzero, so at most 3^(r-1)<=3^84 classes per B (if r=0 the count is zero). Overall N_geom<=2*3^84. Combining the prior conditional abstract orbit lower bound (3^130-1)/524 gives fraction <=1048/(3^46*(1-3^-130)), strictly below 2*10^-19. For example 3^23=94143178827>9*10^10, so 3^46>81*10^20 and 1-3^-130>9/10; then the fraction <10480/(729*10^20)<2*10^-19. This is a deterministic fixed-factor bound for this specified presentation only, not a probability of Jacobian existence.

## Written controls and limitations

- Constant twist control: adding nonzero arithmetic class to an anti-invariant c fails i^*c=-c since its arithmetic component is fixed and 2 !=0. For r=1 there is one unoriented anti-invariant cover rather than three arithmetic twists; if e_+ is zero on U it is rejected, otherwise exactly one passes that test. No geometric connectedness of zero class.
- Split H, e=1: q(1)=q(2)=0, q(3)=3. Split H, e=0: q(k)=3 for every k. Inert H: q(1)=1, q(2)=3, even though e at its degree-2d H point is zero. Ramified H: q(k)=2, not three. These are exact local controls, not actual curves.
- In case I n=3, (x,y)=(2,0) and (3,1) both give x-y=2; (1,0) fails. In case III (2,1) needs no evaluation constraint at these places; it is retained, not silently dropped. If e_u and e_+ coincide in III, the required zero and nonzero conditions contradict; if e_u is identically zero it contributes no rank. These matched linear controls show why no unproved generic independence assumption is valid.
- H_16=2436559/720720<17/5; rational subtraction and log bounds inherited, 132*694/1000+3.4+.25-.875=94.383 and 86*1098/1000=94.428. The reduction in r comes from the actual conditional profiles, not an arbitrary general curve. The fraction bound compares fixed-factor families and does not estimate total Jacobians.
- No actual H, B, torsor, polarized graph, independent review or executable scientific test supplied. No novelty assertion; a successful spectral filter is not enough to show a specific graph is geometric or A a Jacobian.

## Open threads

Obtain a concrete admissible H or derive a uniform relation in its rational degree-zero divisor class group that makes the required e_+ vanish on U0 or conflicts with the other nonzero evaluations. Alternatively derive additional exact indicator equations from delta_n for n>=4 and bound their feasible dimension without assuming independence. Review inherited characteristic-two and orbit-count proofs independently. Cases I/III, general realization, actual global cycle, authorized containment/replay remain open; no standing change, no merge requested.
