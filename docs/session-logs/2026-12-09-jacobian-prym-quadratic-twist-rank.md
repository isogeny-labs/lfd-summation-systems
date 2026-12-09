# LFD-ECC2K130-JACOBIAN: quadratic-twist rational 3-rank ceiling

2026-12-09 UTC. Conditional deterministic bound for the rational parity-pullback geometry, not a general Jacobian nonexistence theorem.

## Run report / custody

Reused open draft #521, branch research/jacobian-prym-gluing-review-20261209, preflight head 7c488c2ee39f158d30e10a0880913deba0304c6a, base 8ba95a697edbb2e0c1ebb62367c97bc800695a21. #165/#168/#173 merged; exact lead search returned #521 only. Read current main and branch canonical notes and ACTIVE, AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd; docs/AGENTS.md and docs/session-logs/AGENTS.md both 404. All main ACTIVE item lines were present on research branch; released same-lead writer in #521, no duplicate writer on this obligation. Read preceding trace report blob 03442800786a24f181990e395d5d502b7a8fd578 and superseding divisor-rank report blob 45721da680148d51e7401a12157d836b7aede294 (proof c850119c937b1463f643022fef90f5a43a7ee308); this iteration does not repeat degrees four/five. Tracking commit c9bade75da17aacdd7090988b1edb849fed525b9. Workspace #432 open draft, initial head 284ccddea5d388f85721d6b92ff479b2e7596773, AGENTS read, results/AGENTS 404; tracking b2a2f4462fbb2f538a2a4201da3686fb461d44da. Pre-existing workspace ACTIVE divergence (44 main lines not literally present) and merge conflict are not resolved by this focused index continuation; retain branch content and do not merge. Research-KB README retrieved, dedicated KB/atlas tools not exposed; repository PR searches for exact lead in knowledge and crypto-autoresearcher empty, not a novelty certificate. Connector-only isolated branches, no local clone or goal_brief execution. GPT-6.2; exact served build, thinking setting, provider session ID, concurrency cap unknown; no effort override or delegated worker control exposed, peak one coordinator zero delegates. Run hash not recomputed. Local command -v rustc/cargo returned no path. Written derivation and same-coordinator hand controls, no executable scientific computation, randomized experiment, actual target geometry, dispatch, independent reviewer or aggregate CI. No frozen contract changes.

## Proposition

Keep the inherited #508 rational parity pullback, #521 fixed-H and no-total-fiber hypotheses, and the previous exact local trace profiles. Then every surviving genus-131 hyperelliptic discriminant H in case I or III has rational 3-rank r <= 83 (previous ceiling 85). In particular, for fixed hypothetical H' and polarized A, the number of fixed-factor abstract polarized graph classes admitting this specific geometric presentation is <= 2*3^82, at most one ninth of the prior numerical ceiling, and the fraction of abstract graph classes admitting it is <2*10^-20. These are upper bounds on a conditional finite set, not probabilities, actual counts or exclusions of either case.

## Proof

### 1. Twist has exactly the same rational 3-rank

Let i be the hyperelliptic involution, and H^tw the nontrivial constant quadratic twist by i over F2. On J(H)[3], Frobenius F is a similitude of multiplier 2 for the perfect alternating Weil pairing. In particular F is conjugate to 2*(F^t)^(-1) by the pairing matrix. Therefore dim ker(F-1)=dim ker(F-2): the transpose has the same ranks, and multiplication by invertible F does not change rank. This does not require semisimplicity. The twist identifies its geometric Jacobian with J(H) and has Frobenius -F, since i acts as [-1]. Hence dim J(H^tw)(F2)[3]=dim J(H)(F2)[3]=r. In particular 3^r divides #J(H^tw)(F2). This applies even to a nonordinary Jacobian, as 3 is prime to 2.

Write N_m=#H(F_(2^m)), T_m=#H^tw(F_(2^m)). For even m, T_m=N_m; for odd m, T_m=2(2^m+1)-N_m. Fiberwise, at odd m every unramified quadratic fiber has its split/inert status reversed while a ramified fiber contributes one on both; at even m the twist is trivial. Both hyperelliptic curves have cap C_m=2(2^m+1). Thus the deficit D_m=C_m-T_m equals N_m for odd m and C_m-N_m for even m. Bounding the twist class number is useful because the original required splitting produces deficits on odd degrees in the twist.

### 2. Explicit deficit bounds from existing profiles and one new degree-six equation

Case I: N_1=5, N_2=7, and N_3 is either 14 or 11. The two degree-three H types from the trace filter are (R,S) or (S,I), with R ramified, S split, I inert. The latter has only two H lifts at degree three, not three: in this row N_3=5+3*2=11; in the former row N_3=5+3*3=14. Use the uniform lower bound N_3>=11. Therefore D_1=5, D_2=3, D_3>=11.

Case III: N_1=4, N_2=8. The degree-three types (I,S), (R,I), (S,R) respectively give N_3=10,7,13. Therefore D_1=4,D_2=2,D_3>=7, and D_3>=10 outside (R,I).

For degree four in III, the earlier complete fixed-H table implies total H lifts at the three degree-four base places <=5. An S contributes two, R one, I zero: both-negative S with positive I gives four; mixed S with remaining R gives five; positive-only S gives two; negative-only S with other R,I gives three; no S gives at most three; all S is excluded. Thus N_4<=8+4*5=28 and D_4>=6.

For degree five in III, the prior signed cubic count difference is -2 with three positive and three negative parity places. If all H places were inert, cubic counts would all be one and the difference would be zero. If total H lifts were exactly one, precisely one place would be ramified and the difference would be +1 or -1. Consequently the total is at least two, even when one or more split places have nontrivial cubic evaluation. This gives N_5>=4+5*2=14 and D_5>=14.

It remains to handle the worst degree-three row (R,I) in III. Target delta_6=s_6=9, from s_4=1, s_5=-11 and s_n=-s_(n-1)-2s_(n-2). The lower-degree contribution is exactly 15: t0 contributes +1, t+ contributes +3 (3 divides 6), t- contributes +2 (even extension), the degree-two u contributes -6 (k=3 and B inert), and the degree-three R,I pair contributes +3*(2+3)=15 (k=2). Thus the signed degree-six count difference is (9-15)/6=-1. There are nine degree-six base places, since (64-8-4+2)/6=9. For completeness the parity B has four split and five inert among them: B(F64)=65, lower-degree contributions are five rational lifts, zero from the degree-two inert place, and twelve from both degree-three places at even relative degree, leaving 48=6*2*4. If all nine H places split, every cubic count is 0 or 3 and the signed difference is a multiple of three. This contradicts -1, so at least one H place is not split. The degree-six places then contribute at most 6*(8*2+1)=102 H points. Lower-degree H contributions are four rational, four degree-two (split u), and nine degree-three (ramified v+ and inert v- now split over the quadratic residue extension). Thus N_6<=119 and D_6>=130-119=11. This is a uniform conditional deficit, not an observed point count.

### 3. Rational class-number inequality

By the Weil zeta series at T=1/2 for the genus-131 twist,
    ln #J(H^tw)(F2) = 131 ln 2 + sum_{m>=1}(T_m-2^m-1)/(m*2^m).
The series converges absolutely by Weil. For m<=16 the cap gives an upper bound H_16 + ln 2 - sum D_m/(m*2^m), where the finite geometric-log sum is <= ln 2. For the tail use |T_m-2^m-1|<=262*2^(m/2); as sqrt(2)>140/99 and m>=17,
    tail <= (262/17) sum_{m>=17} 2^(-m/2)
         < 262*99/(17*256*41) < 146/1000.
Here H_16=2436559/720720 < 3381/1000. The elementary rational inequalities ln 2<6932/10000 and ln 3>10986/10000 follow from the positive series ln x=2 sum_{k>=0} ((x-1)/(x+1))^(2k+1)/(2k+1): for ln 2 sum k=0..3 and bound the remainder by 2/(9*3^9)/(1-1/9); for ln 3 the partial k=0..6 already exceeds 1.0986. These yield the common strict bound
    ln #J(H^tw)(F2) < 95.0294 - sum D_m/(m*2^m)
using only the explicitly justified deficit terms.

In I the upper bound is 95.0294-5/2-3/8-11/24 <91.697 <84*1.0986=92.2824. In III outside (R,I) it is 95.0294-4/2-2/8-10/24-6/64-14/160 <92.182 <92.2824. In the worst III row (R,I), include the new degree-six deficit:
    95.0294-4/2-2/8-7/24-6/64-14/160-11/384
      = 95.0294 - 2 - 1/4 - 7/24 - 3/32 - 7/80 - 11/384
      < 92.278 < 92.2824.
The margin is small but strictly positive using rational constants, no float rounding premise. In all cases #J(H^tw)(F2)<3^84. Divisibility from section 1 yields r<=83.

### 4. Consequence for fixed-factor presentation counts

The previous unique anti-invariant arithmetic lift and required e_+ nonzero give at most 3^(r-1) unoriented torsors per B, with zero if r=0. At most two admissible B for fixed H' across both cases. Hence <=2*3^82 presentation classes, versus the earlier upper bound 2*3^84. Under the previously established conditional abstract orbit lower bound (3^130-1)/524, the fraction is <=1048/(3^48*(1-3^-130))<2*10^-20. For a simple rational check use 3^23=94143178827>9*10^10, hence 3^48>729*10^20, and 1-3^-130>9/10. This does not identify a particular geometric graph, and leaves many possible torsors.

## Written controls / limitations

- Pairing control: F=diag(1,2) on a symplectic plane has multiplier two; the two kernels have equal dimension and twisting interchanges them. The rank argument remains valid for Jordan blocks. At multiplier one this argument would not force equality between 1 and -1; the multiplier two in F3 is essential.
- Twist fiber control: split 2/inert 0/ramified 1 pairs with 0/2/1 on odd extensions, and remains unchanged on even extensions. No assumption of independence among H places or torsor evaluations.
- Corrected case-I degree-three row arithmetic explicitly uses 11 rather than 14 as uniform lower bound (the S,I row has only two H lifts). Both satisfy the rank conclusion. Degree-six III worst row: contributions 1+3+2-6+15=15; all split implies divisibility by three and fails; allowing at least one ramified place yields the conservative 119 upper bound. A non-split inert place only lowers the count further.
- Class-number rational check: 132*(6932/10000)+3381/1000+146/1000=95.0294; the final worst row deficit is 2+1/4+7/24+3/32+7/80+11/384, strictly greater than 95.0294-92.2824=2.747. The first six nonconstant terms of the ln 3 lower series give 1/12+1/80+1/448+1/2304+1/11264+1/53248 > .0986 by rational truncation. These are written checks, not executable scientific tests.
- No actual H/B, torsor, target graph, rank measurement, independent reviewer, Rust scientific computation, aggregate CI or target dispatch. Conditional on the inherited genus/profile and graph-orbit premises. Does not exclude I or III, prove nonexistence of a Prym, or resolve the genus-130 Jacobian question.

## Open threads

Seek a concrete H or a uniform rational divisor relation modulo 3 inconsistent with the required local evaluation statuses. The new ceiling reduces the conditional character-space dimension by two but does not prove such a relation. Independently audit inherited cyclic closure, orbit classification and the small-field trace profiles; actual global cycle and authorized containment/replay remain pending. General realization and cases I/III open, standing unchanged. Keep draft, no merge requested.
