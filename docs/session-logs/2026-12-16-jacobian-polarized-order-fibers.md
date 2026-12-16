# Jacobian lead — polarized order fibers over maximal saturation classes

2026-12-16 UTC. Conditional written classification/count, not a Jacobian bound. This extends the preceding two proofs by auditing the necessity of the full conductor ideal equation (not merely the parity) and quotienting the entire space of local self-dual graphs. No new scientific computation.

## Source and custody

Main/default AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, goal brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, scoped docs and session-log AGENTS 404. #165/#168/#173 merged; stale active markers #474/#436 refer to merged PRs. #523 open draft head b948015e31d5341b879148f2d0d5b45819643dac before ownership commit bb762c174ca8552f533252bb336f4466478926a6; workspace #432 open draft head f3381e5887d5338f898452022f19c0911abc8b6c, ownership commit cca00332d34b658944d90b134d9d44f74f14d401. Prior local necessity proof blob 667c07e5427cd822de4f74946f6a4cf8ced98e36; global sufficiency blob 55d05cb733bf2ad9de70c51edb4c326c8b9ffaa5; canonical blob 83724fd50534cbe1e9b7273ca2de8b036655e513. Earlier fixed-form unit orbit and executed rank-129 signature certificates are cited in the canonical source. Knowledge README blob 4940005baa03a770032dbb82d131a17548a83831 fetched; dedicated research-KB service unavailable, workspace docs/lead-atlas.md 404. No exhaustive novelty claim.

## 1. Strengthening the necessary ideal identity

Use the same K, F=K^+, O, original Deligne order R, q=p=263 or l=146505763881528721, conjugation, CM orientation and residue blocks as the two preceding notes. Let T be any principal positive Deligne lattice, S=OT its saturation, R'=End(T), c its O-conductor, D the absolute different, and lambda the anti-real trace parameter. Locally write S=tO and b=lambda*t*bar(t). At a conductor prime q the normalization T/t contains qO, and each residue projection is nonzero, by O-saturation. In the inert self-glued line the projection is only a one-dimensional F_q-subspace, not the entire residue field; the argument needs only a vector with unit projection.

Fix one coordinate of the product of unramified local fields. Choose y in T/t whose conjugate-coordinate projection is a unit, and test integrality against all vectors qx supported in the chosen coordinate. The perfect unramified trace pairing, and multiplication by that unit, force v(b) >= -1 in that coordinate. This is stronger than a determinant sum alone. For a free coordinate its full local O factor belongs to T/t and the corresponding conjugate factor is also free, so unimodularity forces v(b)=0. For a retained inert self block determinant zero forces v(b)=-1, and for a retained paired inert graph it forces the sum of its two valuations to be -2; the just-established lower bounds force both to equal -1. For a retained split self-conjugate block there are two equal valuations and codimension one, hence both are -1. For two exchanged split graph blocks the four valuations occur in conjugate pairs; their sum is -4 (codimension two), hence all are -1. At all other primes the maximal lattice is a fractional O ideal and the trace dual identity holds directly. Thus for EVERY such T the exact fractional ideal identity is
    (lambda) S bar(S) = (D c)^(-1).
This includes non-invertible R-lattices; no Bass assumption. The initial draft overstated projection surjectivity in the inert self-glue; corrected to the unit-projection criterion (which follows from saturation). The determinant-only false-positive (-2,0) for a retained inert graph is rejected by the qO test above. The local argument assumes conductor exponent one and unramified conductor primes, as in the inherited arithmetic.

## 2. Fixed saturation ideal and fixed form: exact local count

Fix any admissible R', a particular fractional O-ideal S and one positive lambda satisfying the identity. Write a for the number of retained conjugation-orbits of collision blocks at p (0..65) and b for the number at l (1..65, including the mandatory inert self block). Full factors are forced. Each retained orbit has exactly:
* p split self: p-1 noncoordinate lines in F_p^2, all isotropic;
* p exchanged split blocks: p-1 nonzero slopes for the first graph, with the second uniquely prescribed by cross orthogonality;
* l inert self: l+1 lines over F_l in F_(l^2), all isotropic;
* l paired inert: l+1 nonzero slopes in the prescribed norm fiber, since the finite-field norm has kernel of order l+1.
All listed subspaces have exact prescribed multiplier and full projections; conversely the block classification and integrality exhaust all possibilities. CRT gives exactly (p-1)^a (l+1)^b distinct lattices with fixed S, lambda and R'.

An F2-polarized isomorphism in this rational Deligne class acts K-linearly because Frobenius generates K. Preserving S forces an O-unit u; preserving lambda forces u*bar(u)=1. Such units are precisely the roots of unity mu_262 by Kronecker and the inherited root-of-unity certificate. The scalar -1 acts trivially. The remaining cyclic group of order 131 acts freely on every allowed local tuple: at the mandatory inert self place a nontrivial power of zeta_131 has order 131 modulo l (l !=131 and Phi_131(1)=131), and cannot belong to F_l^* since l=-1 mod131. Hence it fixes no F_l-line. Consequently the number of F2-polarized isomorphism classes at fixed S and lambda is exactly
    (p-1)^a (l+1)^b / 131.
This already gives a per-order lower bound without the unit signature premise.

## 3. All positive forms and saturation classes

Given S and c satisfying the ideal equation for some positive lambda0, every other positive lambda differs by a totally positive real unit of O_F: the ideal identity gives a unit in O, its quotient is real, and the shared CM positivity sign fixes total positivity. The inherited executed real-unit signature rank 129 in degree 130 proves |O_F^{*,+}/(O_F^*)^2|=2 (unit group modulo squares has dimension 130, including -1). The inherited explicit CM unit with nonsquare positive norm therefore proves N(O^*)=O_F^{*,+}. Multiplication by an O-unit transports all local lattices as well as the form, so all choices of lambda reduce to one fixed-form fiber. Only norm-one units identify two representatives within that fixed fiber; this does not assert that all principal polarizations on an individual underlying R'-lattice are equivalent.

For each R' the preceding global proof gives the required narrow norm ideal class. Put h0=|ker(Cl(K) -> Cl^+(F))|. The admissible saturation ideal classes are a nonempty fiber of that homomorphism, of cardinality h0. Conversely a given class satisfying the norm condition admits the ideal equation and all the above graphs. Distinct saturation ideal classes cannot be F2-isomorphic, because a K-linear isomorphism multiplies S by a field element. Changing a representative within one class is only a relabeling of T and lambda. Thus, conditional on the inherited arithmetic, CM-unit and signature certificates, the exact number of F2-polarized isomorphism classes with each specified R' is
    h0 * (p-1)^a * (l+1)^b / 131.
Summing over the 65 independent p choices and 64 optional l choices yields the class-wide polarized count
    h0 * (l+1)/131 * p^65 * (l+2)^64.
The integer h0 has NOT been evaluated. This is not a count of Jacobians, geometrically distinct classes or a probability model; the count alone does not supply a nonexistence bound. In particular the previous 2^129 counts orders, not ppavs. Without the signature/norm equality the displayed per-order and total expressions are lower bounds, not exact counts.

## 4. Written matched controls and limitations

Minimal order gluing (a=0,b=1): (l+1)/131 per admissible saturation class; agrees with the prior coordinate-line fixed-form count per saturation. Adding just the p split-self glue multiplies by p-1=262, recovering 2(l+1) per saturation (prior mixed-line stratum). Removing the mandatory inert glue invalidates the freeness argument and global norm condition, so do not apply the formula to that control. Wrong slope or wrong norm fails integrality, and determinant balance alone does not imply integrality; v(b)=-2 tested against qO is a concrete countercontrol. The sum follows by binomial expansion, no class group enumeration. No fresh Rust, randomized experiment, target dispatch, independent reviewer, or aggregate CI. Local git DNS failed, rustc absent on PATH; connected isolated branches used. Exact served model version, thinking level, session ID, worker cap not exposed; no delegation interface, peak one coordinator, zero hosted jobs. GPT-6.2 run hash rh1-ff81d94ea8f923bf recomputed by SHA256 of the frozen schema.

## Open threads

General genus-130 Jacobian realization remains open. Independently review the exact ideal identity and global norm/signature inputs; then seek a genuinely polarization-sensitive geometric condition or admissible membership certificate. The count is a classification improvement, not another conductor-order obstruction or heuristic Jacobian exclusion. No merge requested.
