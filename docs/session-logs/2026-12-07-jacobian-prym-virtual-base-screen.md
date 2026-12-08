# LFD-ECC2K130-JACOBIAN — surviving virtual Prym base passes the entire closed-place gate

2026-12-07 local / 2026-12-08 UTC. Written conditional arithmetic; independent review pending.

## Preflight and Run report

Main 2668b7339e57c7783d93aadc7d71e0ea1586060a; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs and session-logs AGENTS 404. Read goal_brief.py, canonical source, ACTIVE eeb3d62dccff6db0eb5af6425c31d9c2e45a16c0, #500 session log 02e55fd381d2e3315126fe4f951982e04c11320d, #165/#168/#173/#500 merged states; open same-lead PR search empty, #500 writer released. Tracking-only #501 (eeb2366d7f8ebffbdf18de4bcaf09c1133d0f585) externally merged before substantive publication; successor #502 tracking e10e8d13d54f870112944d4a370e500b28c18480, base 64e69c5a076e3249b60c3d8bc3ac323d3f8d174b. Workspace #432 draft at 15e0a6c020d48c7d6ba50bd57ced9ae6536ff27b, instructions read, index 397 records. Knowledge/workspace search found only recovery pointer. Dedicated research-KB/atlas, delegated worker and effort controls not exposed. Local git ls-remote failed DNS exit 128; rustc/cargo absent. Connector isolated branch. GPT-6.2, served build, effort, session/cap unknown, peak one coordinator zero delegates. Run hash rh1-ff81d94ea8f923bf via sha256sum frozen normalization. Exact written arithmetic only; no target dispatch, scientific code or random sampling.

## Formal identity and negative result

Under #494/#495/#500 take the surviving hypothetical etale base of genus 131 with J(Q)~A x E_+, where E_+ is ordinary elliptic of trace +1. Write L for reciprocal Weil numerators and Z_E=L_E/((1-T)(1-2T)). Then L_Q=L_A L_E+, and the formal inert Euler product of #500 is exactly H(T)=L_Q/((1-T)(1-2T)L_A)=Z_E+(T).

The entire inert sequence equals that of a connected etale degree-two Lang cover of E_+ (F-1 has kernel E_+(F2) of order two, separable; source and target have the same zeta function). This is a geometric matched control, not a construction of Q or C. By uniqueness of the Euler exponents all I_n are nonnegative integers at EVERY degree, including multiples of 131. Equivalently N_Q(n)-delta_n=N_E+(n) for all n. No further formal inert inequality can reject this candidate.

For split counts, S_n=a_n(Q)-I_n. The mod-2 condition of #500 holds since L_E+=1-T+2T^2=1-T mod2. Its uniform bound proves strict positivity for n>=20. Only the exact finite table remains.

## Exact hand table

Canonical E trace -1: s_0=2,s_1=-1,s_n=-s_(n-1)-2s_(n-2). For n<131, delta_n=s_n, t_n(E_+)=(-1)^n s_n, N_Q=2^n+1+s_n-(-1)^n s_n, N_E+=2^n+1-(-1)^n s_n. For n=2^k m with m odd, 2n I_n=sum_(e|m) mu(m/e) N_E+(2^k e). Also n a_n=sum_(e|n) mu(n/e) N_Q(e). Hand arithmetic, not executed code.

|n|s_n|N_Q|N_E+|a_n|I_n|S_n|
|--:|--:|--:|--:|--:|--:|--:|
|1|-1|1|2|1|1|0|
|2|-3|5|8|2|2|0|
|3|5|19|14|6|2|4|
|4|1|17|16|3|2|1|
|5|-11|11|22|2|2|0|
|6|9|65|56|7|4|3|
|7|13|155|142|22|10|12|
|8|-31|257|288|30|18|12|
|9|5|523|518|56|28|28|
|10|57|1025|968|101|48|53|
|11|-67|1915|1982|174|90|84|
|12|-47|4097|4144|335|172|163|
|13|181|8555|8374|658|322|336|
|14|-87|16385|16472|1159|588|571|
|15|-275|32219|32494|2146|1082|1064|
|16|449|65537|65088|4080|2034|2046|
|17|101|131275|131174|7722|3858|3864|
|18|-999|262145|263144|14532|7308|7224|
|19|797|525883|525086|27678|13818|13860|

## Matched checks and disposition

First five entries reproduce #495. Alternate #495 recursion spot checks: D_6=(9-5+3-1)/6=1, I_6=(7+2-1)/2=4; D_12=(-47-9-1-3)/12=-5, I_12=(335+4+5)/2=172; D_18=(-999-5-9+5)/18=-56, I_18=(14532+28+56)/2=7308. For d=15, a_15=(32219-11-19+1)/15=2146, I_15=(32494-22-14+2)/30=1082. For d=19, a_19=525882/19=27678, I_19=525084/38=13818. Matched Lang control d=1,2,5: actual E_+ closed places a=2,3,4 and I=1,2,2; virtual Q has the same I but S=0,0,0. Negative control from #495 ramified Q~A has I_2=1,S_2=-1 and is still rejected.

All S_n>=0; this candidate passes the entire formal closed-place gate. Since S_1=S_2=S_5=0, any actual compatible character must be inert on every degree 1,2,5 place (1,2,2 places). This is a concrete divisor-class condition for the unique twisted Lang pullback of #497, not a formal polynomial rejection. No actual Q or C, Rust execution, independent reviewer or aggregate validation.

## Open threads

Stop formal closed-place screening of this particular candidate. Next assess the geometry of a genus-131 base with J(Q)~A x E_+, specifically the degree and ramification of its optimal elliptic quotient or actual character on forced inert classes. An arbitrary base polynomial and the ramified branch are not excluded. Both Prym configurations, general realization, global cycle existence/degree, authorized containment/replay, independent review and aggregate validation remain open. No target dispatch or merge requested.
