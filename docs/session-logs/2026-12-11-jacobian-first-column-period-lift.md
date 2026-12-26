# LFD-ECC2K130-JACOBIAN — bounded first-column non-torsion-period lift

2026-12-11 UTC. Written conditional certificate for the frozen frame treatments, not an evaluated theta witness.

## Custody

Main c480975d7b83d30c0636dcdfb4b0f159aafed122, canonical main blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01, root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615. Scoped docs and session-logs AGENTS 404. #165/#168/#173 merged, #523 sole open exact-lead search result, previous head 02837f332685c6d71f1431d75a3719773e1f5094, canonical c8ef31039b103bd94eea09aa08c61159112e823d. Prior writer released, tracking claim c841e018e8685d2ff604fe91246c40e4e11e6c31. Workspace #432 draft previous head 83de6604343112880fd9b6032e760750664f12a8, claim f54110378280910a230971fecc73091ce8a5e612. Read previous frame existence report blob 6d8602c9313b34a2960102ee2c4cef39a84e8968, trace-frame descent blob f8f50720a45ebd49626e09e400748234e97b3885, bounded PLU proof blob 91a3dbbeb27d0ad0b4b337ffe3a5014784e818e2, canonical #415 original-lattice content and #422/#470 lift receipts. Research-kb README accessible, connected knowledge/autoresearcher exact lead search empty; live catalog/atlas unavailable. No exhaustive novelty claim.

## 1. A single usable first column is enough for the period gate

Retain the inherited ordinary E, alpha^2+alpha+2=0, R=Z[alpha], k=F_(2^131), r=680564733841876926932320129493409985129 prime and #E(k)=4r. The original b:E^130->B is a k-point bijection and sigma(b(v))=b(C sigma(v)), with C the cyclotomic shift from the archived consecutive-difference coordinates. C^131=I; each row has at most two entries of absolute value one. These are inherited premises, not newly computed.

Let Q be any nonzero point in E(k)[r]. This cyclic group has order r, alpha acts by a scalar t, and t^131=1. The ring map R->F_r, alpha->t, has kernel a prime ideal of norm r. In particular any nonzero element of that ideal has integer norm at least r, by multiplicativity of ideal norm (or the index of its principal ideal). For x=a+b alpha, N(x)=a^2-ab+2b^2 <= w(x)^2 with w(x)=|a|+2|b|. Thus an element of weight less than sqrt(r) which vanishes on Q is identically zero in R.

Let w be the first column of the archived ordered lift B0 (direct or PLU), and M=max_i w(w_i). To avoid confusing the column and the weight function write W=column, wt=weight below. The prior deterministic lift bounds give M<=3 (direct), M<=196*130=25480 (PLU); both columns are nonzero because the lift is invertible modulo two. These bounds refer to the ordered lift, not to the subsequent large frame.

The residual vector R0=(alpha C-I)W is nonzero over R. Otherwise applying (alpha C)^131 gives alpha^131 W=W, impossible since N(alpha)=2 and W!=0. Every residual entry has wt<=5M: at most two summands in C and wt(alpha)=2, followed by subtraction of W_i. Even the larger bound gives (5*25480)^2=16230760000<r. Hence at least one residual entry is nonzero modulo the prime alpha->t. The tuple WQ is not fixed by the descended Frobenius; it is nonzero and has exact period 131 because (C sigma)^131=1 on k-points. The original b is injective on those points, so b(WQ) also has exact period 131 and order r.

This is a sufficient period witness label requiring neither a full-frame determinant nor rational point surjectivity of that frame. It does not require an actual coordinate for Q to prove existence. No statement about theta membership or Gauss normal is made.

## 2. Primitive output and exact boundary

In the inherited leading-minor adjugate construction the first raw column is W, since Delta_0=1. Coordinate primitivity only changes the first column by a unit; original-lattice primitivity divides by its full nonzero content h in R, up to a unit. If h maps to zero modulo alpha->t, every entry of W does too, contradicting the nonzero residual. Thus the primitive first column W'=W/h (with any unit convention absorbed into h) has the same nonfixed property: (alpha C-I)W=h(alpha C-I)W'. The statement also holds for any nonzero scalar multiple whose residue is nonzero. Therefore, on every completed and accepted frozen direct/PLU raw, coordinate-primitive or original-primitive frame Z, the source point (Q,O,...,O) has image bZ(Q,O,...,O) of order r and exact descended period 131. The theta section and accepted full frame are still required before evaluating it; a prefix is not a completed geometric frame. No alternative CRT(2,r) treatment is required merely to obtain one such point.

If full rational coverage or a prescribed point outside this first-axis image is needed, the prior determinant-coprimality sufficient test remains relevant. Failure of the determinant test is not by itself a reason to abandon the period gate. We have not proved that the first-axis family intersects smooth theta, let alone rational Gauss normal or low rank. The claim is only a period/nonzero-order guarantee, not an obstruction to Jacobian realization.

## 3. Exact written controls

Positive sparse control: W=e_0 gives residual -e_0+alpha e_1; the -1 entry certifies nonfixed under every residue field. Scaling by any h with nonzero residue preserves that property. Negative scalar control: W'=r e_0 has zero residue despite being nonfixed over R; the norm bound fails, as required. Matched nonzero fixed-residue control: use the order-five shift on four coordinates, prime 11, alpha->4 (4^2+4+2=22 and 4^5=1 modulo 11). W=(1,5,-1,-3) gives C W=(3,4,8,2) over the integers, so 4 C W=(12,16,32,8)=(1,5,10,8) modulo 11, exactly W mod 11. The residual is not zero over R but the norm-bound premise fails. This is an algebraic split-residue control, not an actual elliptic-point experiment. A wrong exponent orientation should not be substituted for the archived C; this proof uses alpha C explicitly.

Hand checks only: norm bound and ideal divisibility, cyclotomic residual nonzero, row-weight estimate and integer square, prime-period and order, primitive division, sparse positive and both negative controls. No randomized samples, new scientific computation, Rust, independent reviewer, target dispatch, or aggregate CI. The exact archived B0 byte inputs were not re-downloaded; their bounds are inherited from the pinned construction and receipts. Dedicated KB/atlas service not exposed; peak one coordinator, zero delegates, exact model build/effort/session/cap unknown, no effort override, run hash not recomputed.

## Next gate

Retain existing identity-bound K0/Z/section, containment/replay and independent review requirements. Once the frozen frame is accepted, use the first-axis r-primary family as a mathematically certified period-131 pool without requiring a new CRT treatment. Obtain actual Q coordinates and section evaluations; no inference that a first-axis theta zero or rational Gauss normal exists. Full point coverage check remains a separate optional obligation. General genus-130 Jacobian realization open, no standing change, no merge requested.
