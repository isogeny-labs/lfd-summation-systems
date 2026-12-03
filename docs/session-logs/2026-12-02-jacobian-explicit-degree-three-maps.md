# Explicit degree-three maps for the genus-three Jacobian control
LFD-ECC2K130-JACOBIAN, 2026-12-02 Pacific. Written proof, pending independent review and pinned Rust replay. Not a genus-130 realization.

## Frozen inputs and objective
Model PR #337; canonical Weil-factor note blob f514c5576f2ccdf55b4b203554d0fe1dbfd723af; geometry review 35627041cd7d69128b980f7daad377563ed430a8; arithmetic review 32c60e7557351a203cad5d7c848e0b859bff7985; Rust receipt b0895b0063dedc2a495202cc55640c93fe03a2bc. Under the #337 certificate contract three distinct archived divisors on B have normalizations F2-isomorphic to C*: v^2+v=F(u)=u+u/h(u)+1, h=u^3+u+1. Their unique rational normalization point is infinity, mapping to the cusp at O. B is the trace kernel of E over F8, E:y^2+xy=x^3+1. The split polarization has diagonal entries 3,3, so either split coordinate projection restricted to the divisors has degree 3. The goal is explicit rational maps, not a zeta-polynomial comparison.

## Map identity
In k=F2[r]/(r^3+r+1) put a=r,b=r^2,c=r^4. Then h=(u-a)(u-b)(u-c), r^3=r+1, r^4=r^2+r, r^5=r^2+r+1, r^6=r^2+1, r^7=1.
```
R = r^6*(u-r^2)^2*(u-r^4)/(u-r)
G = r^3*u + r^2/(u-r^2) + r
X = R; Z = v+G; Y = 1+R*Z
```
The exact rational function identity is R+1/R+G^2+G=F. At a,c the simple residues of R+1/R are r^2,r. At b the double and simple coefficients are r^4,r. At infinity the polynomial coefficients of u^2,u are r^6,r. Adding G^2+G cancels the two double terms, leaving simple coefficients at b and infinity r+r^2=r^4 and r+r^3=1. The finite residues t/h'(t) of F are r^2,r^4,r at a,b,c. Thus the difference has no poles. At u=0, R=r^6, R+1/R=r^5, G=1+r, G^2+G=r^4, giving 1=F(0). This proves the identity by principal parts and a regular value, without sampling.

Therefore Z^2+Z=X+1/X and Y^2+XY=X^3+1. The rational map extends uniquely across exceptional points by properness of E and regularity of C*. Its degree is 3 by the tower degree formula: R has degree 3 and both vertical Artin-Schreier covers degree 2. Infinity maps to O. The maps obtained by r->r^2 and r->r^4 have different X-pole sets on the quotient, {infinity,b} and {infinity,c}, compared with {infinity,a}; they are distinct even modulo inversion.

## Complete degree-three projection classification
For any nonconstant map C*->E over the algebraic closure sending infinity to O, the hyperelliptic involution is sent to inversion (factor through the based Abel-Jacobi map). The E quotient coordinate X is then R(u), and Z=(Y+1)/X pulls back to v+G(u) because inversion adds 1 to each. Hence the Artin-Schreier identity is necessary and deg(R)=deg(f). Infinity is a pole of R. F has precisely four simple reduced poles. Every simple pole of R+1/R survives reduction; a triple pole cannot be canceled because the highest pole order of H^2+H is even. A double pole reduces to at most a simple one. These facts exhaust the patterns for degree 3:

* Six simple zero/pole positions: six surviving poles, impossible.
* Exactly one double: four simple positions must be the four branch points, and the double position d outside them must disappear. If infinity is on the triple-simple-pole side, R=(u-a)(u-d)^2/((u-b)(u-c)), with leading coefficient 1 by the infinity residue. Cyclically relabel so a=r. At b, (b-d)^2=b/(b-a)^2, hence d=b+sqrt(b)/(b-a)=r, impossible. If infinity is the single simple pole on the other side, R=h/(u-d)^2; the residues at all three roots t require (t-d)^2=t, impossible for a monic quadratic with three distinct roots.
* Both sides 2+1: all four positions must be the branch points and both doubles must survive as simple poles after reduction. If infinity is simple, R=(u-b)^2(u-c)/(u-a)^2 (leading coefficient 1). Residue at c requires (c-a)^3=c(c-b). For (a,b,c)=(r,r^2,r^4) the sides are r^6,r^5; for (r,r^4,r^2) they are r^5,r^3. Both fail; Frobenius conjugation covers the other permutations.
* If infinity is double, R=k0*(u-b)^2(u-c)/(u-a). The simple residues at a,c force k0=a/((a-b)^3*(a-c)^2)=(c-a)^2/(c*(c-b)). For (r,r^2,r^4) these equal r^6; for (r,r^4,r^2) they equal r,r^5 and fail. The three cyclic conjugates of the accepted orientation exhaust the possibilities. The preceding identity checks the double-pole and constant conditions. For fixed R, any two G differ by H satisfying H^2+H=0, hence 0 or 1, exactly inversion.

Thus the three displayed maps exhaust basepoint-preserving degree-three maps modulo inversion, even geometrically, subject to independent review of this written proof.

## Trace-kernel map and archive matching
Weil restriction adjunction gives F_r:C*->Res_(F8/F2) E with first coordinate f_r. Its trace is zero because it sends infinity to O, factors through Jac(C*), and P_C*=(X^4-X^3-X^2-2X+4)(X^2-X+2) is coprime to P_E=X^2+X+2. There is no nonzero F2 homomorphism Jac(C*)->E. Thus F_r lands in B. Its split coordinates are the three conjugates in the order of Weil adjunction (no guessed orientation).
Its generic degree divides 3 by projection. If it were 3 the image normalization would have degree-one projections to E, so the component maps differ by an automorphism fixing O. The ordinary elliptic curve E has j nonzero and geometric automorphism group +/-1, preserving X, inconsistent with the different pole sets. Therefore the map is birational onto its image.

Under #337's existing certificate contract, each of the three distinct archived divisors has normalization F2-isomorphic to C*, whose unique rational point maps to the rational cusp at O. The composite to B is determined by its first split E coordinate via adjunction. Its degree is 3 by intersection with a projection fiber (diagonal polarization entry 3). The classification forces one of the six signed maps. Negating a map preserves its image by the hyperelliptic involution. Hence the three archived divisors are the three images of the conjugate maps as an unordered set. Individual A/B/A+B labeling and explicit exceptional-chart evaluations remain to be checked.

## Negative control: degree two to E
For degree 2 all four zero/pole positions must be distinct simple branch points. Since infinity maps to O, R=k0*(u-b)*(u-c)/(u-a) with k0=1 by the infinity residue. At a, its residue h'(a) must equal a/h'(a), so h'(a)^2=a. But h'(a)^2=a^4+1=a^2+a+1, forcing a=1, not a root of h. This excludes degree two geometrically (translate any map to arrange infinity->O). Degree one is impossible by genus.

## Run report and evidence boundary
Live GitHub reads: repo metadata, main and PR #165/#168/#173/#337, AGENTS.md, goal_brief.py, ACTIVE.md, canonical source and prior receipts. docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. Workspace lead-testing/registry.json contains no Jacobian entry; workspace results index contains older orbit and twist entries; knowledge/docs/ACTIVE.md did not expose this lead. Research-KB MCP not exposed. Prior custody/administrative tracking reconciled; #337 superseded the missing earlier execution evidence for the small control. #343 and #344 were externally marked ready before the substantive commit; no substantive push to either frozen branch. This focused successor is intended to publish the actual proof, not another empty tracker.
Validation actually performed: hand-derived residues, constant identity, two orientations in each double-pole pattern, degree-two contradiction, and checked the preceding geometry/receipt files. No Rust compiler available (command -v rustc returned no path), no Lean or new executable check; no randomized inputs, seeds not applicable, no timing or paid compute. Model GPT-6.2, exact effort/version and worker cap not exposed, actual simultaneous workers 1; no delegated-agent facility or independent new review. GitHub isolated branch publication, no local checkout. No new target security or complexity claim.

## Open threads
Independently review every identity and completeness case, including projection degrees and unordered archive matching. Implement pinned Rust 1.85.1 exact polynomial cross-multiplication, all six orientations and degree-two negative control, then evaluate the trace-zero coordinates against archived section columns to label images A/B/A+B and check exceptional charts. Preserve frozen upstream receipts. Genus-130 Torelli/realization remains open; small control is not a target construction.
