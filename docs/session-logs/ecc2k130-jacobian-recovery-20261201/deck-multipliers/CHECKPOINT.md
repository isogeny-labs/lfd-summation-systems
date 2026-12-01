# LFD-ECC2K130-JACOBIAN — canonical deck multipliers for the intrinsic theta control
Date: 2026-12-01. Scope: written mathematical preparation only, with no repository writer, admission receipt, new native run, or genus-130 verdict. Proposed dedicated successor branch `research/ecc2k130-jacobian-hermitian-gluing` (not created); prior branch `claude/index-calculus-root-finding-e95kd6` returned 404.

## Source and custody
Live GitHub default branch main, latest listed commit f1e92db5cac58765cf688dbe9ebbd38111a3e4a7. Read canonical note blob acaeb99e68f2c4e87ebbbd6eecaba857206a4a72, explicit ppav note 16616e3bf70a845d61181a3d767974508a556741, AGENTS.md 16dce767a08cc83c1157f1f9f2465051ba118615, CLAUDE.md 1f4bf62001e214f4724c2d87df2058e98f4c2685, docs/ACTIVE.md, latest previously identified session log docs/session-logs/2026-11-28.md be9ac2050694067e1efa57bf9b6704c9ca39bb8f, and experiments/ecc2k130-weil-factor/round2/jacobian-obstructions/REPORT.md 34315f553356a9ea3586488a7e1404bf031fe30b. docs/AGENTS.md returned 404. PRs 57,72,73,74 confirmed merged. Open PR search for Jacobian returned no results (not exhaustive); no superseding exact deck-action result identified. Read workspace AGENTS.md 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0, ACTIVE fe9a3b9096a2c3792364a41f7a34038c9f0fe21f and docs/results/index.json 418a8fe17f13640d3d12c931894d37ce306b51b5. Lease search found planning references, not an ownership acquisition. Research-KB sources.toml c35589d6b4295774af0b2ff3b7eae32c135da9c1; live KB MCP inaccessible. Broadened atlas search found actual older carrier lead protocol at crypto/research/lead_sweep_20261110/LEAD-ICB-ecc2k130-jacobian-carrier/PROTOCOL.md, blob a4e4ab0a41d4287a8c3be146b7c869d877065b44. It concerns point-count tests and a rarity heuristic, not this theta representation; no duplicate experiment. Prior intrinsic-theta checkpoint SHA256SUMS replay passed all three files. Git transport failed DNS; cannot establish isolated repository worktree, acquire shared lease, verify no other writer, or obtain Conductor admission. No remote changes, PR, paid compute, or workspace index mutation. Local isolated written proof does not authorize native experiments or bypass the tracking-first workflow.

## Frozen input and next obligation
Use exactly the preceding dimension-two control E: y²+xy=x³+1, P=(0,1), O identity, c=alpha-1=beta², H=[[3,c],[bar(c),3]], det H=5. The previous written checkpoint defines a symmetric bundle N with a two-torsion correction and the separable degree-nine pullback T(X,Y)=(X-cY,[3]Y), with T* N isomorphic to M3 external tensor M15, where Md=O_E((d-1)O+P). The kernel is the graph K={(cU,U): U in E[3]}. Prior result gave explicit bases of sizes 3 and 15, but not canonical deck-action multipliers. This iteration derives a closed rational-function formula for every deck action and a symbolic projector, not a numerically constructed 45x45 matrix. All arguments over an algebraic closure or a field splitting E[3]; no claim that T itself descends through the F8 cyclic twist.

## 1. Divisor-correct translation multiplier
Write D_d=(d-1)[O]+[P], d in {3,15}. For R a nonzero 3-torsion point let a=x(R), b=y(-R). Thus -R=(a,b) and a is nonzero. Put

    L_R(X)= y(X)+b+(a+b/a)(x(X)+a)
    J_R(X)= y(X)+1+((b+1)/a)*x(X)
    V_R(X)= x(X)+1/a.

L_R is the tangent at -R, J_R is the secant through P and -R, and V_R is the vertical line through P-R. The tangent slope follows from the implicit derivative of the given curve. The addition formula gives x(P-R)=1/a: for slope m=(b+1)/a, m²+m=a+1/a, hence x(P-R)=m²+m+a=1/a. Since -R is a flex, the exact divisors are

    div L_R = 3[-R]-3[O]

The third secant intersection is -(P-R)=P+R, not P-R. Thus

    div J_R = [P]+[-R]+[P+R]-3[O]
    div V_R = [P-R]+[P+R]-2[O].

Consequently div(V_R/J_R)=[P-R]-[P]-[-R]+[O]. Therefore

    f_{d,R}=L_R^(d/3)*V_R/J_R,
    div f_{d,R}= (d-1)[-R]+[P-R]-(d-1)[O]-[P]
                = t_R^*D_d-D_d.

This proves that s(X) -> f_{d,R}(X)s(X+R) maps H^0(M_d) isomorphically to itself. Unweighted translation fails: x(X+R) has a pole at -R outside D_d. The divisor identity is an exact function-field calculation, not a numerical sample.

## 2. Canonical normalization without an unknown trivialization scalar
Let I be inversion on H^0(M_d), I(s)(X)=s(-X), since D_d is symmetric. For a nonzero R define

    F_{d,R}(X)=f_{d,R}(X)/f_{d,R}(R),
    F_{d,0}=1,
    A_{d,R}s(X)=F_{d,R}(X)s(X+R).

This denominator is nonzero. At R, L_R(R)=J_R(R)=a, V_R(R)=a+1/a. Thus

    f_{d,R}(R)=a^(d/3-2)*(a²+1).

R is neither O nor P; a != 0,1. Indeed the x-coordinates of nonzero E[3] satisfy a⁴+a³+1=0, obtained by x(2R)=x(R) and the doubling formula x(2R)=a²+a^-2. The derivative is a² and the polynomial has no repeated root. This is an independent control for the evaluation denominator. The fixed point of X -> -X-R is R, as 3R=0. Divisors imply f_{d,R}(X)f_{d,R}(-X-R) is constant, so evaluating at R shows the constant equals f_{d,R}(R)^2. Therefore I A_{d,R} I = A_{d,R}^-1. Conversely two inversion-compatible lifts of the same translation differ by a scalar lambda with lambda²=1, so in characteristic two they are identical. This proves that the formula is the unique inversion-compatible lift. The canonical pullback deck linearization of a symmetric N is inversion-compatible. Under ANY chosen line-bundle isomorphism T*N ≅ M3 external tensor M15 it remains so: the two inversion lifts on the isomorphic bundle agree up to a scalar of square one. Thus the normalization determines the actual deck action on the displayed function-space model without calculating the comparison trivialization.

Negative normalization control: at d=3, f_{3,R}(R)=(a²+1)/a cannot equal 1. Otherwise a²+a+1=0 implies a³=1, and the 3-division equation reduces to a=0, a contradiction. The unnormalized one-factor lift therefore fails inversion compatibility. This is a control of the normalization, not an assertion that every pair of unnormalized factors fails by the same scalar.

## 3. All nine deck actions and the symbolic projector
For U in E[3], on a tensor-section s(X,Y) put

    D_U s(X,Y) = F_{3,cU}(X) F_{15,U}(Y) s(X+cU,Y+U).

The identity term is D_0=1. Because c has degree 4, it is invertible on E[3]. The operators are the inversion-compatible lifts for all nine graph points, hence coincide with the canonical pullback deck representation and satisfy D_U D_V = D_(U+V).

Independent group-law cross-check: the commutator pairing for Md on E[3] is e3 raised to d/3, with a common possible inversion depending on convention. The degree-four isogeny c multiplies the Weil pairing exponent by 4. Thus the product commutator on K is e3(U,V)^(4+5)=1. The graph lifts commute. A product of commuting inversion-compatible lifts is inversion-compatible and uniqueness proves the same group law. This uses the standard theta-group commutator theorem and Weil pairing functoriality; it does not use any sampled coordinates or assume a new genus-130 property.

The explicit rational-function projector is

    Pi(s)(X,Y)= sum_(U in E[3]) F_{3,cU}(X) F_{15,U}(Y) s(X+cU,Y+U).

In characteristic two 9=1 in the coefficient field, so the factor 1/9 is exactly 1. Group law gives Pi²=Pi and invariance; image is H^0(N) by finite etale descent. Its exact rank is 5 by RR (det H=5). No matrix was built. Do not infer integer rank from trace computed in characteristic two.

A second rank argument, conditional only on the standard commutator formula: choose a symplectic basis U,V of E[3]. Each one-factor normalized lift has order three, since its cube is a scalar, inversion compatibility forces that scalar squared to be one, and char 2 implies it is one. Over a field containing the third roots of unity, the U-lifts on the 3- and 15-dimensional factors have the three eigenspaces of respective dimensions 1 and 5, because the V-lifts cycle their eigenvalues (pairing exponent nonzero mod 3 in each). The U-invariant subspace of the product is a direct sum of three dimension-five paired eigenspaces. The combined V cycles these three summands, commutes with the combined U, and has cube one. Its fixed vectors on the sum are in bijection with one dimension-five summand. Hence rank=5 independently of the dimension computation on N.

## 4. Verification, limits and next step
Written checks completed: tangent/secant/vertical divisor identity including the third-intersection sign; denominator nonvanishing via the independent doubling identity; inversion normalization and its negative control; group law by descent and by pairing; rank by descent/RR and by the eigenspace argument. This is author self-check, not independent reviewer signoff. No Rust binary/toolchain, native timing, field-coordinate evaluation or exact matrix computation. The projector formula is a concrete symbolic operator, not a direct divisor evaluation on the genus-130 ppav. It closes the missing written canonical multiplier obligation on the same toy control only. General Jacobian existence, compression on the 130-dimensional candidate, explicit section evaluations and all transfer costs remain open. No change to previous scoped closures or heuristic status.

Next admitted iteration: pin a Rust toolchain and exact deterministic splitting-field representation of E[3], construct the 45x45 matrices using the existing 45 section basis and independently selected evaluation/interpolation points (skip poles with explicit reasons). Verify the complete nine-operator group law, Pi²=Pi, rank=5 over the field (not trace), and held-out divisor evaluations; include the unweighted and unnormalized negative controls and record all failures. Retain the original frozen control; if source custody or admission is missing, do not claim the matrix gate passed. Then determine whether the intrinsic model extends without materializing large product bases. No paid compute proposed.
