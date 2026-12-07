# LFD-ECC2K130-JACOBIAN — strict norm ceiling and rational normalization control

2026-12-07 UTC. Written mathematical implication under the prior rational-cycle premises, not a target computation or nonexistence theorem.

## Preflight and scope

Live main 63b891dd6f94e0f50196713f5ff5dff4963c6456; canonical blob 6ff9a882660a60d826b0a4058d55abae02a72d5b; root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 and tools/goal_brief.py read; docs/AGENTS.md and docs/session-logs/AGENTS.md 404. #165/#168/#173 and #486 confirmed merged; newest same-lead ACTIVE #486 explicitly releases its writer, older merged lines superseded. No open same-lead PR before tracking-first 6df21153be5adf877cb39cd5ecd02bcabfe19b58 and draft #487; binding e8f2b5957fd4c33d0e8e7758673df88e6ee79a07. Workspace #432 open draft at b0e722c3e2391b93d1024fa6788d480a8ca5b29a at preflight. Dedicated KB/atlas tools not exposed; organization file search found prior repository logs; workspace docs/lead-atlas.md 404; no exhaustive novelty claim. Read prior orbit and norm reports (f766b03fb096aa2270babcb5f97b18a556a892f6 and 5ded826bcd1a7bb60ec6571467e7f282ca448583) and canonical #442/#483 premises. Local /sys/fs/cgroup not writable and rustc absent; no admitted target execution or frozen change. Select a mathematical proof obligation instead of further synthetic custody tests.

## Statement

Write F=K^+ for the degree-130 real field of K=Q(zeta_131,sqrt(-7)). Under #442/#483/#486, a nonzero rational effective 1-cycle has an integral totally positive operator T in F with D=Tr_F(T)=Theta.Z and M=N_F(T)>0. Then

**D<260 implies M<2^121.**

The previous lower bound M=1 or M>=263, odd and congruent to 1 mod 131, still applies. This ceiling is independent of the particular endomorphism order. In the genus-130 normalization branch of #485/#486, M is the degree of the induced isogeny phi:J(C)->A; its rational kernel over F2 is trivial and phi induces a bijection on F2 rational points. In particular the two rational points of C have distinct images, and the normalization map is an immersion in the differential sense at every geometric point (not necessarily a closed immersion). These are necessary conditions on that branch, not a proof that a cycle exists or that its normalization has genus 130.

## Proof

Use Liang and Wu, J. Aust. Math. Soc. 90 (2011), Theorem 1.1, p.342, doi:10.1017/S1446788711001030. Re-read publisher PDF and visually checked p.342: bound 1.79193 with four exception polynomials of degrees 2,3,4,4. Degree 3 or 4 does not divide 130; the quadratic exception generates Q(sqrt(5)), impossible in F since K is contained in Q(zeta_917), unramified at 5. Therefore any totally positive integral V in F other than 1 has Tr_F(V)>=233 (rational integer case >=260). This is the number-field statement from #483, not a requirement that V be a cycle operator. If T=1 then M=1 and the assertion holds. Otherwise T cannot be 2 or 3 because D<260. Set U=(T-2)^2. All its real conjugates are positive, U integral, U!=1 since T!=1,3, hence S=Tr_F(U)>=233.

Review of #486: at 131 the inertia group C_130 x {1} in Gal(K/Q) meets diagonal conjugation trivially; thus 131 totally ramified in F. All conjugates of T reduce to the same a mod the unique prime P; D congruent to -a mod 131. Consequently S congruent to -(D-260)^2 mod 131, since S congruent to -(a-2)^2 and D+2 congruent to D-260 mod 131. If D=258, S congruent to 127 and S>=233 implies S>=258. If D=259, S congruent to 130 and S>=233 implies S>=261. This uses no claim that U/anything is an endomorphism.

Assume for contradiction M>=2^121. Enumerate the 130 positive conjugates t_i of T with multiplicity and set y_i=t_i/2. Define f(y)=y-1-log(y) for y>0. It is nonnegative with f(1)=0. Then
```
L = sum_i f(y_i) = D/2 - 130 + 130 log 2 - log M
                 <= D/2 - 130 + 9 log 2.
```
The elementary strict bounds log 2<7/10 and log 9<11/5 follow from the positive Taylor series: sum of the terms through order 3 of exp(7/10) equals 12013/6000>2, and through order 5 of exp(11/10) exceeds 3 (exact numerator 36015101 / 12000000 >3); hence exp(11/5)>9. Since D<=259, L<29/5=5.8. But f(9)=8-log 9>29/5 and f is increasing for y>=1. Each summand is nonnegative, so all y_i<9.

The exact identity
```
f(y)=(y-1)^2 integral_0^1 s/(1+s(y-1)) ds
```
follows by integrating f'(y)=(y-1)/y; it holds at y=1 by continuity and for 0<y<1 as well. The integral decreases with y. For 0<y<9, it is at least its value at 9, namely f(9)/64>29/320. Thus
```
L >= (29/320) sum_i (y_i-1)^2 = 29 S/1280.
```
The strict comparisons follow with rational arithmetic:
- D<=257: L<24/5=6144/1280; lower bound >=6757/1280 (S>=233).
- D=258: L<53/10=6784/1280; lower bound >=7482/1280 (S>=258).
- D=259: L<29/5=7424/1280; lower bound >=7569/1280 (S>=261).
All contradict the assumed norm. Hence M<2^121. No numerical logarithm or floating-point optimization is needed.

For the genus-130 branch, #486 supplies deg(phi)=M and odd degree, hence finite etale. The pinned canonical P_A(1) is the prime r=680564733841876926932320129493409985129>2^129=680564733841876926926749214863536422912. Since J(C) and A are F2-isogenous, both rational point groups have order r. Any rational kernel subgroup has order dividing r and at most M<2^121<r, so it is trivial and the induced map is bijective. The canonical point counts give #C(F2)=2; using one of these points as basepoint, the Abel embedding is injective and their images under phi are distinct. The actual normalization map to A differs from phi composed with the Abel embedding by a translation; its differential is injective because phi is etale. This does not prove injectivity on all geometric points or that the image has exactly two rational points: nonrational branches may map to a rational point. No statement about the degree of phi in higher normalization genus.

## Matched hand controls and limitations

T=1 gives D=130, M=1 and U=1: handle separately, not by the S>=233 bound. T=2 gives D=260, M=2^130 and U=0: excluded by strict cutoff; cannot extend the ceiling to D<=260. T=3 gives D=390, U=1: outside range. D=258, S=127 and D=259, S=130 pass the local residue but fail the global positive-trace inequality; the next permitted residues 258 and 261 suffice for the three rational comparisons above. For arbitrary positive real conjugate lists, the arithmetic S bound need not hold, so no continuous AM-GM-only claim. For genus>130 the induced map can have positive-dimensional kernel; do not infer rational bijection. For a singular image the differential condition is not a claim that different geometric branches never meet.

Same-coordinator re-derivation and exact hand controls only. No Rust execution, randomized experiment, target cycle, independent scientific reviewer, aggregate CI or official workspace validator. No modification to previous frozen inputs or execution limits. General Jacobian realization remains open; no scientific standing upgrade.

## Run report / Open threads

Model GPT-6.2; exact served version, thinking level, provider session and worker cap unavailable; peak one coordinator, zero delegates; no override or delegation exposed. Run hash rh1-ff81d94ea8f923bf (workspace run-hash/v1 SHA256 over model=gpt-6.2, version=unknown, thinking=unknown; shell sha256sum checked). Live repository/PR reads, source and publisher theorem verification, written proof and exact arithmetic comparisons. Next independently review this shifted-square/log inequality and apply all norm and normalization checks to a globally certified rational theta-dual cycle with all components and multiplicities. Obtain authorized actual descendant containment, integrated replay and independent review before paired dimension-130 execution. No target dispatch.
