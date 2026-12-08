# LFD-ECC2K130-JACOBIAN — finite, base-independent closed-place gate

2026-12-07 local / 2026-12-08 UTC. Conditional written theorem; independent review pending.

## Preflight and Run report

Main 4448854fbccacc9fd36c5616dd49603dd54f1da9; root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; ACTIVE 6c806d1d7ddbbd4dcd4ad569dead14a89202e26c; canonical 7c9abdd6aba7501fd01fa40f86656e8caaf17598. Scoped docs and session-logs AGENTS returned 404. goal_brief.py and live #495/#497 reports, #165/#168/#173/#499 merged states read. #499 released; no open same-lead PR at preflight. Tracking-first commit e5130a7f1c7aacf9a8fc6ae15505b56f49d240c0, dedicated draft #500. Workspace #432 open draft and live paths inspected; GitHub knowledge/workspace lead search returned recovery pointer, dedicated KB/atlas and delegate/effort controls not exposed. Local git ls-remote failed DNS; rustc absent. Isolated connector branch, no local checkout. GPT-6.2; exact served build, effort, provider session and concurrency cap unknown; peak one coordinator, zero delegates. Written exact arithmetic only, no new scientific computation/randomness/target dispatch. No frozen changes.

## Theorem (conditional on #494/#495)

For either remaining Prym branch let r=1 (ramified at one rational point, g_Q=130) or r=0 (etale, g_Q=131). Let L_A(T) be the fixed target weight-two Weil numerator of dimension 130. Take ANY proposed integral weight-two reciprocal Weil numerator L_Q(T) of the appropriate dimension satisfying the inherited ordinary mod-2 Frobenius condition

L_Q(T) = (1-T)^(1-r) L_A(T) mod 2.

Write N(n)=2^n+1-p_n(Q) for its virtual point counts, delta_n=-p_n(A) and a_n for the ordinary Möbius closed-place transform of N. Then the entire #495 recursion has integer-valued formal inert and split counts, and all I_n,S_n are STRICTLY positive for n>=20. Consequently the full infinite closed-place nonnegativity and integrality condition is equivalent to just I_d>=0 and S_d>=0 for 1<=d<=19. This is a uniform finite necessary gate for every proposed base polynomial, not a finite test for existence of a curve/character. The cutoff 20 is sufficient, not asserted optimal. No new particular base polynomial is excluded here.

## Proof of automatic integrality (negative result for further congruence search)

Work in Z[[T]]. Put H(T)=L_Q(T)/((1-T)^(1-r)(1-2T)L_A(T)); all factors have constant term 1. The mod-2 hypothesis gives H=1 mod 2 coefficientwise. Define F_d=(1+T^d)/(1-T^d)=1+2T^d+O(T^(2d)). Every H in 1+2T Z[[T]] has a unique expansion H=product_(d>=1) F_d^I_d with integer (possibly negative) I_d. Induct: after removing previous factors, the residual series is 1 mod 2 and its terms of degree <d vanish. Its degree-d coefficient c is even. Divide by F_d^(c/2), an integral unit congruent to 1 mod 2, to kill that term. Uniqueness follows from the first index of disagreement. The infinite product converges in the formal T-adic sense. The same leading-coefficient induction on (1-T^d)^(-1) shows the Euler exponents a_d of L_Q/((1-T)(1-2T)) are integers even for a virtual polynomial.

Taking logarithmic derivatives, if n=2^k m with m odd,

N(n)-r-delta_n = 2 sum_(e|m) (2^k e) I_(2^k e).

Thus
2n I_n = sum_(e|m) mu(m/e) [N(2^k e)-r-delta_(2^k e)].

The exponent I_n is uniquely the #495 inert count: at any actual unramified place v the difference N-r-delta counts twice the inert contributions with odd extension index; equivalently use #495 recurrence uniqueness formally. The split count S_n=a_n-R_n-I_n (R_1=r, R_n=0 otherwise) is therefore also integral. In particular N(n)-r-delta_n=0 mod 2^(k+1) for every n, including the previously known mod-4 degree-two constraint. No additional congruence obstruction from the integrality part of this entire recursion is possible once the mod-2 polynomial condition is satisfied. This does NOT exclude other class-field congruences involving actual divisor classes.

## Uniform positivity cutoff

Use the Weil reciprocal-root modulus sqrt(2): |N(j)-(2^j+1)|<=262*2^(j/2), |delta_j|<=260*2^(j/2) for both branches. Standard zeta/Weil reference J. Voight, Curves over finite fields with many points: an introduction, Theorem 2.1 and Corollary 2.2, p.4, https://jvoight.github.io/articles/pointscurves-moscow.pdf (page visually checked; the last displayed absolute-value line has an apparent sign typo; use the preceding point-count formula and triangle inequality). These bounds hold for a virtual Weil numerator as well.

For n>1 odd, Möbius inversion and the inert formula give
2n S_n = sum_(e|n) mu(n/e)[N(e)+delta_e+r].
For n even (k>=1), separating squarefree even and odd divisors in the Möbius formula for a_n gives
2n S_n = sum_(e|m) mu(m/e)[N(2^k e)+delta_(2^k e)+r-2N(2^(k-1)e)].
For all n>=20 the top term in either S formula or the I formula is bounded below by
L(n)=2^n-524*2^(n/2)-524*2^(n/4)-2.
Indeed in the even S case the main term is 2^n-2*2^(n/2)+(r-1) and the error is at most 522*2^(n/2)+524*2^(n/4); odd S and I have no subtraction of N(n/2) and satisfy the same weaker bound.

All other summation terms have index j=2^k e<=n/3 because m/e is an odd integer >=3. Their absolute values are bounded by
B(n)=3*2^(n/3)+1048*2^(n/6)+6.
For the even S term this follows by adding the absolute upper bounds on N(j), delta_j, r and 2N(j/2), and using 2^(j/4)<=2^(j/2), 2*2^(j/2)<=2*2^j; I and odd S are smaller. There are at most n proper terms. For n>=20, n<=2^(n/4) (true at 20, preserved since (n+1)/n<=21/20<2^(1/4)). Thus after dividing by 2^n the upper bound on total subtracted error (including top-term errors) is
524*2^(-n/2)+530*2^(-3n/4)+2*2^(-n)+3*2^(-5n/12)+1048*2^(-7n/12).
Every term decreases with n. At n=20 this is at most
524/1024 + 530/32768 + 2/1048576 + 3/256 + 1048/3072
< 9/16 + 1/32 + 1/128 + 1/64 + 3/8 = 127/128 < 1.
Here 2^(35/3)>3072 follows from 2^(2/3)>3/2 by cubing; 2^(25/3)>256. So 2n I_n and 2n S_n are strictly positive for all n>=20. No reliance on asymptotic approximation, actual base geometry, or a specific complement. The case m=1 has no proper summation terms and the proof still applies.

## Matched hand controls and scope

* H=1 gives all I_d=0; H=F_1 has I_1=1, all later zero; H=F_1^(-1) has I_1=-1 and all later zero. Hence integrality alone does not imply positivity. H=1+T violates the required mod-2 condition and gives nonintegral first exponent.
* Ramified P1 control y^2+y=x, delta=0,r=1: H=1/(1-2T), its first coefficients 1,2,4; I_1=1, I_2=1 by the odd-divisor formula. Etale elliptic control of #495 has N(1)=4,N(2)=8,delta=0,r=0, giving I_1=2,I_2=2, S_1=2,S_2=0. These check the ramification and even-index subtraction; neither control is a target base.
* Target hypothetical base A x E_(+1): N(1)=1,N(2)=5,delta_1=-1,delta_2=-3; I_1=1,I_2=2. Excluded ramified Q~A: N(2)=2,delta_2=-3,r=1 gives I_2=1,S_2=-1. These show the finite positivity gate retains the prior rejection and does not promote the survivor.
* Exact arithmetic for the boundary inequality and symbolic proof only. No Rust, actual target curve/cover, independent scientific reviewer, exhaustive base polynomial enumeration or aggregate CI. The 19-degree test is only for formal closed-place conditions given the mod-2 and Weil hypotheses; the separate 130-trace gate #497 is still required for a concrete character.

## Open threads

General realization and both Prym configurations remain open. Stop spending effort on additional inert/split integrality congruences or degrees >=20 as independent polynomial rejection tests under the stated hypotheses. Next: screen the remaining explicit candidate A x E_(+1) through degrees 6..19 with pinned Rust if admitted, or derive additional actual divisor-class/character or base-geometric constraints not captured by the finite positivity gate. Independent review, global cycle existence/degree, and authorized containment/replay remain pending; no target execution or merge requested. Bounded writer released after publication.
