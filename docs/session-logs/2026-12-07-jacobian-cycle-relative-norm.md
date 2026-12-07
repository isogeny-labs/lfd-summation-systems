# LFD-ECC2K130-JACOBIAN — relative ramification norm bound

2026-12-07 UTC. Written conditional arithmetic certificate and same-coordinator review. No target geometry or independent scientific review.

## Preflight

Main be518e1eff8e146ca4963b35437c140fa6300629, canonical blob 8e00f5fb9f54a3391659fb7789e14fda41228ed6, root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief.py blob 3a3e94b050f1960a7ea721aea729f582f8885dfd read. docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. #165/#168/#173/#488 merged; latest #488 ACTIVE writer released; older labels on merged PRs superseded. Two live open-PR searches yielded no same-lead draft before tracking commit b5810265ae1c82c9cc4d6ee914b395b537cd50fb and #489, binding 20824e49f7dd4fae9e0d04d97743ebc50886e2cc. #488 report blob 428f75ad9866712ae21797714df61649d5b6dc62 read. Workspace #432 open draft at 9ad707bfb52420ab233ee5cba9c6acd4d0236c1d at preflight; root instructions read, scoped docs/results instructions 404. KB sources.toml blob dc0e44b72a890850c4c3573b1c71c5423f4b7269 read, organization and lead-atlas file search attempted; dedicated research-kb/atlas query service not exposed, no exhaustive novelty claim. Local git ls-remote returned Could not resolve host: github.com; rustc/cargo absent, cgroup not writable. Connected GitHub path works; no clone or target dispatch.

## Statement

Under #442/#483/#486/#487/#488, let F=Q(zeta_131,sqrt(-7))^+, L=Q(zeta_131)^+ (degree 65), and T the integral totally positive rational-cycle operator. D=Tr_F(T), M=N_F(T). If D<260, then either:

* T belongs to L, D is even and M is a square; or
* T is not in L, and the stronger bound
  (D/130)^2 >= M^(1/65) + (7/4)*131^(1/65)
  holds. In particular M<2^72, compared with the previous universal bound M<2^121.

The second branch includes all odd D and all T of even field degree, including D=233 (which moreover gives M<2^33). If the cycle normalization has genus 130, #488's v_19=0 or 26 and exceptional ell|M => M=ell^2 imply neither 19 nor ell=146505763881528721 divides M in the second branch. No statement excluding either prime from the fixed-field branch. These are necessary arithmetic conditions on a cycle, not a construction or nonexistence result.

## Relative ramification proof

F/L is quadratic, with involution sigma induced by complex conjugation on the cyclotomic factor alone, equivalently sign change on sqrt(-7) in K. Indeed Gal(K/Q)=C130 x C2 and the diagonal complex conjugation is (-1,-1). The fixed field of sigma inside F is L. At 7, inertia in K is the C2 factor since Q(zeta_131) is unramified there and Q(sqrt(-7)) ramifies; its image in Gal(F/Q) is the nontrivial sigma. L is unramified at 7. At 131, inertia in K is the C130 factor (quadratic factor unramified); its image in Gal(F/Q) has order 130, so 131 is totally ramified in F, and sigma is in inertia. Thus F/L has e=2 at every prime above 7 and at the unique prime above 131.

For T not fixed by sigma, put U=(T-sigma(T))^2/7. It lies in L and is totally positive: every embedding extends to F and sends the nonzero difference to a nonzero real number. At each prime over 7 the difference is zero modulo the prime because sigma is inertia; its square has valuation at least 2, enough to divide by 7 (e=2). At all other primes 7 is a unit. Therefore U is integral in F and hence in L. At the prime over 131 the difference again has valuation at least one in F; U has valuation at least two there, which descends to at least one in L since relative e=2. The unique prime of L above 131 has residue degree 1, so the positive integer N_L(U) is divisible by 131 and is at least 131.

Index embeddings of L by i=1..65 and their paired real embeddings of F by positive values a_i,b_i of T. Set p_i=a_i*b_i and q_i=(a_i-b_i)^2/4=(7/4)u_i. Then (a_i+b_i)/2=sqrt(p_i+q_i), product p_i=M, product q_i=(7/4)^65*N_L(U). AM-GM gives D/130 >= (product(p_i+q_i))^(1/130). For positive sequences p,q, their geometric mean satisfies G(p+q)>=G(p)+G(q): set lambda=G(p)/(G(p)+G(q)) and apply weighted AM-GM to p_i/lambda and q_i/(1-lambda) then multiply. Squaring gives the claimed inequality. No unproved distribution assumption on embeddings.

For the dyadic bound, (17/16)^16<e<3 gives (17/16)^65<81*17/16<131. Consequently M^(1/65)<4-(7/4)*(17/16)=137/64. To check (137/64)^65<2^72 exactly, (137/128)^2=18769/16384<55/48 (900912<901120), and 55^5=503284375<2*48^5=509607936. Thus (137/128)^10<2, so (137/64)^65<2^(65+6.5)<2^72. For D=233, (233/130)^2<13/4 (217156<219700), so M^(1/65)<89/64<7/5 and (7/5)^2<2, yielding M<2^33. Since T fixed implies D twice an integral trace, D=233 is in the nonfixed branch without invoking the earlier full-degree test.

If T fixed by sigma, D=2 Tr_L(T), M=N_L(T)^2, with no positive-difference argument. The unique index-two subfield of cyclic F is L, so every even-degree generated field has nontrivial sigma action. For genus-130 normalization, #488 yields 19^26>2^104 and ell^2>2^114; either exceeds the second-branch ceiling. No genus assumption is needed for the relative norm bound itself.

## Review of Frobenius kernel filtration and controls

For a finite etale p-primary kernel H of the genus-130 isogeny, H[p^i]/H[p^(i-1)] injects into J(C)[p] by p^(i-1); the injection is Frobenius-equivariant. At the good primes in #488 every simple factor of the Frobenius polynomial has the same degree f_K, so each quotient dimension is a multiple of f_K; summing gives f_K|v_p(M). At 263 the congruence is automatic; at ell parity follows from the global norm congruence after every other prime power is individually 1 mod 131. This does not invoke semisimplicity at the exceptional prime or claim genus>130 isogeny. Same-coordinator review only.

Matched hand controls: T=1 and T=2 both fixed (D=130,M=1 and D=260,M=2^130); U=0 is excluded from the nonfixed proof. A generic quadratic integer t=(31+sqrt(917))/2 is totally positive, nonfixed, trace over F=2015 and U=131, consistent with the divisibility condition and strict D cutoff. This tests the relative ramification scaling: t-sigma(t)=sqrt(917), square/7=131; it is not an endomorphism existence assertion. Positive sequences p_i,q_i proportional saturate the geometric-mean inequality, arbitrary nonproportional sequences do not need equality. Dropping the 131 inertia premise would only yield N(U)>=1, not the improved ceiling. No scientific computation, no random treatment or seed, no Rust build, no target cycle or official aggregate validator. No frozen changes or standing upgrade.

## Open threads

Integrate this conditional split into the global rational theta-dual cycle certificate, with complete numerical degree and boundary/multiplicity coverage; obtain independent review and authorized delegated containment and actual capture/replay before paired target arithmetic. Do not substitute repeated synthetic custody tests for the target geometry. General realization remains open.

## Run report

Model GPT-6.2; exact served version, thinking level, provider session ID and agent concurrency cap unknown (not exposed); one coordinator, zero delegates. No runtime override exposed. Tracking-first draft, no merge requested. Exact hand proof and boundary controls above; no scientific execution. Publication and workspace index reconciliation recorded separately in PR metadata.
