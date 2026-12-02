# Padded resultant root-product by a descending Newton basis

LFD-HIGHER-SUMMAND-GROWTH only, 2026-12-02. Written proof and producer-side algebra checks, not a kernel certificate or independent review. The classical formula itself is not new; this assembly route binds the actual padded matrix, with no quotient modules, Vandermonde denominators, distinct-root assumptions or field inversion.

## Statement
Over a commutative ring R, use the live HigherSummandPaddedProbe.paddedMatrix d e F G (formal/N8PaddedResultantProbe.lean, blob 3c5c996fd77cc1fb32c6853477670b05fb0b3c70). Let P=sum_(i=0)^d F(i) X^i and Q=sum_(i=0)^e G(i) X^i, ignoring unused coefficient tails. If P=a product_(i=0)^(d-1)(X-alpha_i), then
    R_(d,e)(F,G)=a^e product_(i=0)^(d-1) Q(alpha_i).
Repeated roots, Q degree drop, a=0 and nonunit a are allowed. Over a splitting field with exact degree P, a is its leading coefficient. All empty products are 1.

## Proof
Put N=d+e, extend alpha by zero from index d onward and set B_0=1, B_(j+1)=(X-alpha_j) B_j. Then B_j=X^(j-d)B_d for j>=d. Each B_j has coefficient 1 at j and zero at higher indices. T, the coefficient-row matrix of B_(N-1),...,B_0 in descending monomial order, is unit upper triangular, det T=1.

The live paddedMatrix M consists of descending coefficient rows X^(e-1)P,...,P,X^(d-1)Q,...,Q. For row r<e, column c the first coefficient index is d-(c-r) if r<=c<=r+d; for row r=e+s the second index is e-(c-s) if s<=c<=r. These are exactly the live guards; no reversal or transpose sign is omitted.

Change only the Q rows with U=diag(I_e,T_d), where T_d is the descending coefficient matrix of B_(d-1),...,B_0 on monomials of degree <d. det U=1. The resulting rows are a B_(N-1),...,a B_d,B_(d-1)Q,...,B_0 Q.

For j<d and 0<=k<=e, induction shows X^k B_j is a linear combination of B_j,...,B_(j+k), with coefficient alpha_j^k at B_j. Base k=0 is immediate. The step uses X B_i=B_(i+1)+alpha_i B_i, so no lower index appears and only the B_j term contributes to the new B_j coefficient. All indices are <=d-1+e=N-1. Summing with weights G(k) gives
    Q B_j=Q(alpha_j) B_j + sum_(i=j+1)^(j+e) h_(j,i) B_i.
This is an explicit algebraic equality, not an argument by distinct-point evaluation.

H, the matrix of the transformed rows in descending B coordinates, is lower triangular: first e rows are a times their coordinate unit rows; bottom rows have entries only at indices earlier than or equal to the diagonal, and diagonal Q(alpha_j). Thus U M=H T by coefficient equality. Taking determinants gives det M=det H=a^e product_j Q(alpha_j). No division, cancellation, or inverse matrix construction needed. The zero ring is trivial. For d=0 only the a diagonal remains; for e=0 only the constant Q diagonal remains; for d=e=0 both sides equal 1.

## Exact swap sign
Swapping (d,e,F,G) to (e,d,G,F) changes only the two contiguous row blocks of lengths e,d. There are de adjacent row transpositions, so R_(e,d)(G,F)=(-1)^(de) R_(d,e)(F,G). Thus if Q=b product_j(X-beta_j), R_(d,e)(F,G)=(-1)^(de)b^d product_j P(beta_j). The exponent is the prescribed d, not natDegree P. In the proposed interchange all swapped products of degrees are even.

## Hand controls, no executable tests
- P=2(X-1), Q=3X+1, d=e=1: matrix [[2,-2],[3,1]] det 8; swapped det -8; product 2*4=8. Odd-sign mutation control.
- P=2(X-1)^2, Q=3X+1, d=2,e=3: predicted 2^3*4^2=128, versus 32 if Q degree stripped. Repeated roots require no distinct-root evaluation matrix.
- Same P, Q=X-1, e=3: product and determinant zero; full degree P does not imply nonsingularity.
- Same odd-sign control over Z/6Z: det 8=2 mod 6, agrees with product and nonunit leading coefficient.
- d=0,e=2,P=3 gives 9 regardless of Q; d=2,e=0,Q=3 gives 9 regardless of P; both zero gives 1.
- Previous interchange control P=2(z-1), L=3(w-2)(w-4), Q=z+w gives 2^4*3^2*(1+2)*(1+4)=2160, versus 180 after degree stripping.

## Lean assembly map
Next smallest declaration: existence of finite coefficients supported in [j,j+k] expressing X^k B_j with coefficient alpha_j^k at j, under j+k<N. Use the explicit recurrence above; no quotient norm/eigenvalue construction. Then form H/T/U and bind the coefficient rows, det_mul, and triangular diagonal products. Separate row-block swap sign via adjacent transpositions. Pinned Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b live sources: determinant Basic blob c09346a7bda5e066e0bfc29379af5f2f26316251 (det_mul, det_permute, det_fromBlocks_zero₁₂, det_fromBlocks_zero₂₁), Matrix/Block blob 78acd25b711fea2454b610b5467d2861991b81eb (det_of_upperTriangular, det_of_lowerTriangular), RingTheory/Polynomial/Basic blob d41dee370bd3f06c84dbc393fa9e58fa25930fc2 (degreeLT, degreeLTEquiv). No new Lean declaration or kernel execution. After qualification, use the prior degree bounds 2d and 4 and universal coefficient specialization to prove interchange, then recursive symmetry/native grouping. Actual source slice, prime-field target existence, CurveModel/FEI and independent review remain open. Written slope 1/14; sharp 1/4 conjectural.

## Run report and custody
Main 3992c8168a85b5d408fcb27e6a7723276cfe099c; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; ACTIVE 20570c4dad2da660f91bead7be7ef79f915e8026. #45/#163/#171/#250/#252/#257 merged; #257 explicitly released, stale #250 ACTIVE reconciled. Open same-lead search initially empty. #262 became ready before substantive commit; no write to frozen branch. #263 tracking head 10cb69ca43775d58c9898bdba9bf77186f23888c, same bounded writer, dedicated connector branch. Scoped formal/docs/experiments/lead/root-product AGENTS and Dec2 daily session log returned 404. Live recursion f6b725b51857b834a8dec043fbb61e67656a0247, quadratic norm 73300ace471b85c49c33563ac80163e7c53b08ac and degree qualification ba93dbfa77a6d09a1bf88288fa0412291675d319 read. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0, index PR #264 open with prior qualified components; knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b. Org exact lead search returned live repo records; atlas aburan28/crypto-autoresearcher:knowledge/leads/ecdlp/README.md returned unreadable file InvalidInputException. Dedicated research-kb and Lean LSP not exposed. No foreign Conductor gate applied.

Commands executed: command -v lean lake elan rustc cargo git gh (only git); git ls-remote https://github.com/isogeny-labs/lfd-summation-systems.git HEAD (DNS failure: Could not resolve host: github.com). GitHub connector reads and tracking writes succeeded. Lean v4.19.0 pinned. Hand algebra and live source/signature inspection, no Rust/Lean execution, paid compute, RNG, or independent reviewer. GPT-6.2, exact build/effort unknown, concurrency cap unknown, peak one coordinator, no delegation interface.

Workspace index handoff: #264 records earlier qualified components. This is a written candidate, not a new qualified result; preserve standing, point to this checkpoint for next proof boundary. Lead active, bounded writer to release after publication; no merge requested.
