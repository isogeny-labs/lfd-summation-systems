# LFD-ECC2K130-JACOBIAN — source-bound CRT and minor-controlled odd frame

2026-12-04. Conditional written construction and unexecuted Rust qualification source. No Jacobian verdict or claim of practical theta evaluation.

## Preflight and custody

Live main canonical source, AGENTS (16dce767a08cc83c1157f1f9f2465051ba118615), ACTIVE (132a05e8cd8698548ba99d2c777860b42cb17f48), goal_brief and recovery PRs #165/#168/#173 (merged) checked. Current matching draft #399 at 966c6d4ad6004e3aa143757c61454d6933b06a57, prior bounded writer released; claimed with ACTIVE-only 8e909226e9d971ba7b011124a678ce96285e90fb. Scoped docs and session-logs AGENTS return 404. Prior odd-frame proof blob 7e3127d939f481f688cab42c81c596bedef26347. Source pinned at main reference 7702125b435df2dfbe67700a894fd2d6e256644c: explicit_ppav.json blob 8b81c7415eafe7dc98d05ba4b84bd616a13b5333; constructor fa31f60ac18861703c82733c260043c218a03c09; explicit ppav note 16616e3bf70a845d61181a3d767974508a556741. Direct research-KB and crypto-autoresearcher searches for exact lead returned zero hits; live catalog/atlas not exposed, not a novelty result. Workspace #356 checked; scoped index AGENTS 404. Local git ls-remote failed DNS, rustc/cargo absent. Connected GitHub writes authorized. No frozen treatment changed.

## 1. Source-bound formula modulo two

Let n=130, R=Z[alpha], beta=-1-alpha, z=zeta_131, G=Cartan(A_130). In consecutive-difference coordinates the source form is H=G mult_(u*m), where the archived JSON gives u and m_numerator=131*m in the basis 1,alpha over powers of z. Modulo two the denominator 131 is one. In S=F2[z]/(1+...+z^130), put u_e=u evaluated at alpha=e, e=0,1. The two m components satisfy

    (z+z^-1) m_0=z^-1,  (z+z^-1) m_1=z.

The multiplier z+z^-1 is a unit: z is a unit, and the only possible root of z^2+1 is 1, whereas Phi_131(1)=1 in F2. The mod-two Cartan matrix J has zero diagonal and ones on the adjacent diagonals. Its determinant is one: the path determinant recurrence is D_n=D_(n-2), D_0=1, D_1=0. For the multiplication operator L(v) on S,

    H_e=J L(u_e) L(m_e).

The unit u remains a unit in both components, so both matrices are invertible, and Hermitian symmetry gives H_1=H_0^t. For C=H_1^-1, the integral lift T0=beta I+alpha C (C entries represented by 0 or 1) has CRT components (I,C). Thus (T0^* H T0)_0=C^t H_0=I and the second component H_1 C=I. This identifies the exact source-dependent lift without relying on an arbitrary mod-two diagonal pivot.

Source-bound checker [Rust](2026-12-04-jacobian-target-mod2.rs), commit f5c12a18923a8429f44967d53eae95cf4d142ad5, blob 99265f765b38e4d11ffae451941b37acc3f13ef0, parses only coefficient arrays (decimal parity, no integer narrowing), constructs matrices via repeated z multiplication and independent cyclic convolution, checks both m identities, Hermitian transpose, both inverse identities, and dumps H_0,H_1,C for downstream custody. Controls: identity, even path, odd path and singular diagonal, plus zero-column mutation of C on the identical target. No random draws, no seed manifest needed. No execution results yet.

Pinned replay from repository root:

    git hash-object experiments/ecc2k130-weil-factor/explicit_ppav.json
    # require exactly 8b81c7415eafe7dc98d05ba4b84bd616a13b5333 before executing
    rustc +1.85.1 --edition=2021 -C opt-level=2 docs/session-logs/2026-12-04-jacobian-target-mod2.rs -o /tmp/jacobian-mod2
    timeout 120 /tmp/jacobian-mod2 experiments/ecc2k130-weil-factor/explicit_ppav.json > /tmp/jacobian-mod2.stdout
    sha256sum /tmp/jacobian-mod2.stdout

Retain compile/run statuses and stderr; require exit zero and all three complete matrices before accepting a receipt. Existing hosted gates not changed in this iteration. Code is uncompiled and unexecuted; written checks do not qualify it.

## 2. Replace recursive scaling by principal-minor orthogonalization

Let K=T0^* H T0 (positive integral Hermitian, K≡I mod 2). Define Delta_j=det K_[1..j,1..j], Delta_0=1. These are positive rational integers (conjugation fixes the determinant in R), all odd. For j>=2 let h_j=K_[1..j-1,j] and form the column

    v_j=Delta_(j-1) e_j - embed(adj(K_[1..j-1]) h_j).

Let v_1=e_1. The first j-1 entries of K v_j vanish by K_prev adj(K_prev)=Delta_(j-1) I. Since v_i lies in the first i coordinates, v_i^* K v_j=0 for i<j. For the norm, the Schur complement determinant identity gives

    v_j^* K v_j = Delta_(j-1)^2 (K_jj-h_j^* K_prev^-1 h_j)
                = Delta_(j-1) Delta_j.

The column matrix V is upper triangular with determinant product_(j=1..n) Delta_(j-1). Thus T=T0 V is integral and odd-degree, and its diagonal d_j is exactly Delta_(j-1) Delta_j. Unlike the prior repeated scaled-Schur recurrence, the multipliers are minors of a single fixed matrix. The product of d_j is Delta_n product_(j=1..n-1) Delta_j^2, agreeing with Norm(det V) det K. These are valid certificates in R, not an asserted optimal frame.

Degree bound: choose L>=max_i K_ii. Hadamard gives Delta_j<=L^j, so d_j<=L^(2j-1) and product_j d_j<=L^(n^2)=L^16900. In the complex embedding, entries of T0 have modulus <=sqrt(2) (when both idempotent lifts occur their sum is -1), hence L=2n lambda_max(H) is an upper bound. This bound is on the pullback degree of the principal theta through the composite frame and quotient, not a bound on evaluator work or a claim of tractability. The minor representation permits fraction-free exact elimination and independent verification by K_prev adj(K_prev)=Delta I, with no division by two. We have not extracted integer minors or measured their bit lengths.

Matched written controls: for K=I all minors and d_j equal one. For K=[[3,2],[2,3]], Delta_1=3, Delta_2=5, v_2=(-2,3), d=(3,15), det(V)=3; direct multiplication gives off-diagonal zero and degree product 45=9*5. Without CRT, K=[[2,1],[1,2]] has odd determinant but even first minor, so the same formula gives an even-degree frame; singular mod-two input cannot be repaired by an odd-degree congruence. These controls establish the algebraic scope only, not a target numerical result.

## Open threads

Execute pinned CRT checker; independently verify and archive its three matrices, then derive actual integer K and fraction-free minors with coefficient-size/resource caps and report all timeouts. Compare with primitive-column division only when each exact divisibility and oddness is checked. The quotient translation linearizations and evaluatable theta section remain open. Independent review of inherited polarization and Torelli gates remains open. No obstruction or construction of a genus-130 Jacobian is established.

## Run report

GPT-6.2; exact build, reasoning setting, provider session and agent cap unavailable; peak one coordinator, zero delegates, no exposed effort controls. Prior run hash rh1-ff81d94ea8f923bf not recomputed; no invented new identifier. Written checks: CRT source formulas, unit/path determinant argument, Hermitian congruence, adjugate orthogonality, Schur determinant, Hadamard bound and matched 2x2 controls. Rust source inspected and published, not compiled or executed; no CI pass, no independent reviewer, no timing or paid compute. Keep draft; bounded writer released on final checkpoint. 
