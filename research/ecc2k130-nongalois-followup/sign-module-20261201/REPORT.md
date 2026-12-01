# Frobenius-equivariant sign-lift module gate

Lead: LFD-ECC2K130-NONGALOIS-COVER. PR #191. Bounded continuation of merged #186, #176, #178, preserving #84 and #159. Written proof and exact hand controls, not independently reviewed or compiled. No claimed construction or cryptanalytic speedup.

## Frozen hypothesis and next obligation

E/F2: y^2+xy=x^3+1. Assume C/E is a geometrically connected separable natural geometric and arithmetic S_131 degree-131 cover with J(C) isogenous to Res E as in #186. D is the sign quotient, Y the normalized C x_E D. Focus on the explicit candidate D: z^2+z=x^128 y, g(D)=131, its only branch O rational with jump 259. The endpoint equality in #176 gives transposition-only inertia, so Y/D is etale of degree 131, Y/C is ramified quadratic, with 129 geometric branch points above O. No assertion of existence. A genuine A_131 Galois closure over D would be an etale torsor; Y/D is its degree-131 intermediate quotient, not itself a torsor. The gate concerns that intermediate quotient.

## 1. General ramified quadratic cohomology lemma

Use H(X)=H^1_et(X over Fbar2,F2). F denotes geometric Frobenius. Let p:X'->X be a geometrically connected separable quadratic cover with nonempty reduced geometric branch set S. Let sigma be the involution, N=1+sigma on H(X'). Then N^2=0, and canonically, Frobenius-equivariantly,

    im N = p^* H(X) ~= H(X);
    ker N / im N ~= F2^S / F2.

Proof: set j:U=X-S -> X. The stalkwise exact sequence of etale sheaves is

    0 -> F2_X -> p_*F2_X' -> j_!F2_U -> 0.

On the etale locus the injection is diagonal and the quotient is sum of the two entries; on a ramified geometric point the injection is identity and quotient zero. Finite proper base change gives R^i p_*F2=0 for i>0 (geometric finite fibers). H^0(j_!F2)=0 since S is nonempty and X is connected. H^2(X,F2)=0 by the Artin-Schreier sequence: coherent H^2=0 and F-1 is surjective on finite-dimensional H^1(O) over the algebraically closed field. The long exact sequence gives 0 -> H(X) -> H(X') -> H^1(X,j_!F2) -> 0. The second exact sequence 0 -> j_!F2 -> F2_X -> F2_S -> 0 gives 0 -> F2^S/F2 -> H^1(X,j_!F2) -> H(X) -> 0. The composite H(X')->H^1(X,j_!F2)->H(X)->H(X') is N: on stalks the composition of sum and diagonal equals 1+sigma, including zero at ramified points. This proves both assertions, with the induced F action on the branch quotient coming from permutation of geometric points. The nonempty-branch hypothesis is essential; the unramified case is not being asserted.

References for background: Stacks Project, Etale Cohomology, Artin-Schreier sequence and proper base change, https://stacks.math.columbia.edu/tag/0A3J (section Artin-Schreier); alternatively derive H^2 vanishing directly as above. All identities here are obtained by sheaf exact sequences, not assumptions about ordinarity of D.

## 2. Odd-degree split and the endpoint module

Write g:Y->D, q:D->E, p:Y->C, h:C->E. Since g is etale of odd degree, trace g_* splits g^*: g_*g^*=131=1 over F2. Thus H(Y)=g^*H(D) direct sum W, where W=ker g_* is stable under F and N, since the two quadratic involutions commute with the maps. By the lemma on D/E and Y/C, rank N on W is f(C)-f(E)=130. Its image is canonically H(C)/h^*H(E): im N on Y is p^*H(C), and im N on the D summand is g^*q^*H(E)=p^*h^*H(E). The equality follows from commutativity of the square; no unproved trace-base-change formula is needed.

For the single branch D, ker N_D/im N_D=0. Hence

    dim W = 388; rank N = 130;
    im N ~= H(C)/H(E);
    K := ker N/im N ~= F2^129 / F2.

The last isomorphism is Frobenius-equivariant; the 129 coordinates correspond exactly to the unramified sheets over O in C/E. The transposition orbit in C is rational, and does not contribute to the quadratic ramification of Y/C. The unramified sheets are permuted by the residual Frobenius at O. Therefore K is the quotient by the constant line of a genuine permutation module on 129 letters. Since 129 is odd, the constant line splits via the sum map. This is stronger than the characteristic polynomial identity of #186.

For any ramified sign genus, the same rank N=130 follows if the odd-degree pullback/trace splitting is available; this report proves the endpoint case via the etale trace and makes no assertion about a general normalized ramified trace. All lower-g(D) routes retain #176 conductor slack 2(131-g(D)).

## 3. Exact elementary-divisor and local point-count rejection test

Let a_l count cycles of length l in the 129-letter permutation. Then sum_l l*a_l=129 and K plus a trivial one-dimensional summand is isomorphic, as an F2[t]-module (t acts by F), to

    direct sum over l of (F2[t]/(t^l-1))^a_l.

For l=2^s b with b odd, t^l-1=(t^b-1)^(2^s), with t^b-1 squarefree. Consequently:

* Every elementary divisor of F on K is a power of an irreducible polynomial with exponent a power of 2 (including 1).
* For any odd d and exponent 2^s, the multiplicities of blocks for all irreducible factors whose roots have exact order d must agree. After restoring one trivial block (d=1,s=0), call this common number M(s,d). Then M(s,d)=sum_{b odd, d|b} a_(2^s b). Recover all a_(2^s b) by descending subtraction over multiples, or Mobius inversion. They must be nonnegative integers, with weighted sum 129. This reconstruction uses elementary divisors, not just the characteristic polynomial.
* For every m>=1, dim ker(F^m-1 on K)=sum_l gcd(m,l)*a_l-1, whereas the count of unramified rational sheets over O after base extension m is sum_{l|m} l*a_l. These are different observables. The ramified pair contributes one more point to C(F_(2^m)). In the frozen Weil class, #C(F_(2^m))=2^m+1 whenever 131 does not divide m. Thus necessarily sum_{l|m} l*a_l <= 2^m for such m. For m=1,2,3,4 the upper limits are 2,4,8,16. This is only a fiber upper bound, not a sufficient global point-count test.

This provides a concrete geometric lifting obstruction for candidate cohomology modules even when the frozen mod-2 zeta identity passes. In particular any block of exponent 3, 127, or other non-power-of-two in K rejects the proposed single-branch endpoint lift.

## 4. Primitive-131 component: exact extension alternatives

From #186 and the pinned Weil polynomial, the characteristic polynomial of F on im N is Phi_131 (irreducible degree 130). K has no Phi_131 factor, since no cycle length <=129 is divisible by 131. Thus W_Phi, the primary component for Phi_131, has dimension 260, N rank 130, and ker N=im N there. Its F2[t]-module is an extension of F2[t]/Phi_131 by itself. Exactly two possibilities for its elementary divisors exist:

1. Two blocks Phi_131: F^131=1 on W_Phi, and dim ker(F^131-1)=260.
2. One block Phi_131^2: F has order 262 on W_Phi, and dim ker(F^131-1)=130. Moreover N is a unit times Phi_131(F), hence im(F^131-1)=im N and ker(F^131-1)=ker N. Proof: W_Phi is cyclic in this case; its F-commuting endomorphism ring is F2[t]/Phi_131^2. A nonzero square-zero element must generate its unique nonzero proper ideal. F^131-1=(F-1)Phi_131(F), and F-1 is invertible there.

These are necessary alternatives, not a proof that either is geometrically realized. A Frobenius polynomial alone cannot decide which extension occurs. The relative primitive factor in #186 survives this re-derivation, with multiplicity exactly two; no independent review of the entire predecessor geometric control is claimed. The prior branch counting and genus endpoint assumptions were checked algebraically, and the cubic rows for extensions 1,2,3 were cross-checked by hand using root counts; no fresh executed field enumeration or degree-four replay.

## 5. Matched exact controls (hand evaluation; no Rust execution)

The two 129-letter profiles (128,1) and (64,64,1) both pass the first four fiber upper bounds and give charpoly (t+1)^128 on K. Yet their fixed dimensions at F and F^2 differ. A synthetic nilpotent Jordan profile (127,1) of F-1 on a 128-dimensional module has the same characteristic polynomial, but cannot be K for any such lift. It has a forbidden exponent 127. In the first two cases a fixed letter allows the quotient by constants to be represented by the remaining 128-dimensional permutation space.

| K model | dim ker(F-1) | dim ker(F^2-1) | dim ker(F^64-1) | necessary verdict |
|---|---:|---:|---:|---|
| 128-cycle plus fixed letter | 1 | 2 | 64 | locally admissible |
| two 64-cycles plus fixed letter | 2 | 4 | 128 | locally admissible |
| synthetic J_127 plus J_1 | 2 | 3 | 65 | rejected |

These numbers follow exactly from gcd for permutation cycles and min(m,block length) for a unipotent Jordan block when m is a power of two. A fourth negative control is K with F identity (129 fixed letters): it has the same characteristic polynomial and allowed elementary exponents but violates the rational fiber limit (129>2). This separates the point-count gate from the module gate. None of these abstract profiles is a constructed curve.

For a minimal analogue of the primitive factor use Phi_3=t^2+t+1. Set A=[[0,1],[1,1]], N=[[0,I],[0,0]] in 2x2 blocks. F=diag(A,A) and F=[[A,I],[0,A]] both have charpoly Phi_3^2, commute with N and have rank N=2. F^3-I has rank 0 and 2 respectively. The same F with N=0 passes the characteristic-polynomial test but fails the required N rank. The supplied deterministic Rust verifier encodes these controls with packed u128 columns and exact elimination; no random seeds, timing or paid computation.

## 6. Disposition / run report

Source main pinned ae32ae880a31b0fedefa4137a1b553ac3a1e3dab; #84,#159,#176,#178,#186 all verified merged; #186 head 32e242d4a40b41352a85b8b0d8924b41b56d8d66, report blob 2751de67187cbce039ea14aeaf458e1b861d42ca, checkpoint blob 51f104354e9155cd2d9d5b9594a16f86aa9bab44, frozen Weil doc blob acaeb99e68f2c4e87ebbbd6eecaba857206a4a72. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; recursive tree complete, no scoped AGENTS under research/docs. ACTIVE showed previous bounded writer released; no same-lead open PR before tracking. Separate branch and tracking draft #191 created. No local git checkout due to github.com DNS failure, connected GitHub path used. Workspace root instructions inspected; live index lacks previous result ID; PR #260 open and pending. Research-KB repository root reachable, live KB and lead-atlas MCP services not exposed; attempted crypto-autoresearcher/contents/lead-atlas returned 404 (not evidence of absence). No exhaustive novelty claim.

Actual run: command -v rustc and local toolchain paths checked, none; curl -I --max-time 5 https://static.rust-lang.org/dist/channel-rust-1.90.0.toml returned code 6 (DNS). git ls-remote https://github.com/isogeny-labs/lfd-summation-systems.git HEAD failed DNS. No Rust tests executed this run; controls are proposed, hand-evaluated only. Pinned replay: rustc +1.90.0 --edition=2021 -C overflow-checks=yes -D warnings --test controls.rs -o /tmp/sign-module-tests && /tmp/sign-module-tests --nocapture. Use installed exact-version rustc directly if available. No independent reviewer or Lean kernel available. Model GPT-6.2, effort/serving build and concurrency cap not exposed; peak actual one coordinator. Keep draft. No paid resources, no timing result.

Next: obtain or compute the actual Frobenius and involution module of an etale candidate Y/D (or a small actual nonabelian geometric lift beyond the existing cubic), reconstruct branch splitting via elementary divisors, and test the primitive extension and fiber counts. Do not rerun sign-genus enumeration or treat abstract module examples as cover existence. Full required Weil class, target action, evaluatable transfer/map degree, relation yield and all costs remain open. No target action or map evaluation has been measured.
