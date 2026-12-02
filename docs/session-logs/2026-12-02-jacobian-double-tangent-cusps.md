# LFD-ECC2K130-JACOBIAN — cubic cusp certificate
2026-12-02 UTC. Written proof for frozen dimension-two nonprincipal control only. General genus-130 realization open.

## Inputs and scope
F8 coefficient receipt #270 blob 9cced54a84e533205039e9e6152ec07978c7196d; executed origin jets #289 blob 06a94ad7bfe1a39ec9140ff0e7d55bb89380945f; local-coordinate audit b83693cd3b178942268569dcd63e7fa22af863c9. Target claims conditional on archived global section identification and geometric action. Both orientations retained as matched controls.

## Cubic expansion
On E:y²+xy=x³+1, u=x/y, A=u²x satisfies A²(A+1+u)=u⁶, A(0)=1, hence A=1+u mod u⁶. Also u³y=A and u²z=u+u⁴/A for z=(y+1)/x. The local representative on the source of T is U²V¹⁴ times the rational section. Outer normalized basis is (U²,A(U),U+U⁴/A(U)); inner normalized basis for x^j (0<=j<=7) is V^(14-2j)A(V)^j, for x^k y (0<=k<=5) is V^(11-2k)A(V)^(k+1), and for z is V¹³+V¹⁶/A(V). Flat index 15i+j.
For ids 1,2,3 coefficients a22,a28,a37,a43 vanish identically in archived vectors; a27 also vanishes. Quadratic is a7 U²+a21 V². Cubic contributions are outer index zero times inner x^7 or x^5 y, outer index one times inner x^6 or x^4 y, and outer index two times inner x^6. A^7=1+V mod V², A^6=1 mod V². Thus cubic is (a7+a13) U²V+(a21+a36) UV²+a27 V³. Retain the y-basis contribution a13; it is invisible to second-order jets.

## Exact arithmetic
Field encoding t³+t²+1=0; powers t^0..t^6 are 1,2,4,5,7,3,6; addition XOR. Columns 0,1,0+1 give ids 1,2,3. r from executed receipt satisfies r²=a21/a7. Set b=a7+a13, c=a21+a36, k=b r²+c r.
|orientation|id|a7|a13|a21|a36|r|b|c|b r²|c r|k|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|M|1|5|3|6|3|3|6|5|4|2|6|
|M|2|6|5|3|5|5|3|6|7|4|3|
|M|3|3|6|5|6|6|5|3|2|7|5|
|inverse|1|6|3|5|3|4|5|6|1|2|3|
|inverse|2|5|6|3|6|2|3|5|1|7|6|
|inverse|3|3|5|6|5|7|6|3|1|4|5|
All k nonzero by powers table (exponents add mod 7). Tangent restriction has order exactly three. Nonvanishing is intrinsic: a unit contributes a multiple of the quadratic to the cubic; in characteristic two a square of a linear form has no cubic correction under quadratic parameter changes.

## Local proof
Over the algebraic closure put W=U+rV. F=a7 W²+k V³+other cubic terms divisible by W+terms of degree >=4. Blow up W=VZ; strict transform G=F(VZ,V)/V² restricts to a7 Z² on V=0 and partial derivative in V at (0,0) equals k!=0. Sole point over origin is smooth, no other tangent direction/chart. Germ is reduced and unibranch since every branch meets that single smooth point. Z is a uniformizer, V has order two with leading term (a7/k)Z², W has order three. Delta blowup formula gives delta=binomial(2,2)+0=1. This is a cusp in the sense of multiplicity two, unibranch, delta one; no characteristic-zero analytic normal form asserted. Comparison W²+V⁵ has zero cubic restriction and needs further resolution. Both orientations give cusps, so cubic nonvanishing is NOT an orientation discriminator; only inverse orientation passed archived tangent covariance.
Common-cover proof blob 3ad266b67cad27f61e5b5bccffff5982ac2e5889: direct multiplication with c=alpha-1, c+bar(c)=-3, c bar(c)=4 verifies T B=S T[3], T=[[1,-c],[0,3]], S=[[0,-1],[1,-1]], B=[[c,-5],[1,bar(c)]]. T etale by triangular form and [3] etale in characteristic two. Conditional on Pic/section identification cusp transfers to target. Does not independently certify deck normalization or global descent.
N type (1,5), self-intersection 10, arithmetic genus six by adjunction. If any preferred descended divisor is geometrically integral its normalization has genus at most five, equality only if no other geometric singularities. Integrality and other singularities untested. Not a principal theta divisor and no genus-130 verdict.

## Run report
Initial main 5f6c95efc36fc03f3b1e69e52affc29a32789874; canonical acaeb99e68f2c4e87ebbbd6eecaba857206a4a72; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, CLAUDE 1f4bf62001e214f4724c2d87df2058e98f4c2685, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, ACTIVE fe483a51952b783c1c3c3d30ebed453fcc477d0f. Scoped docs/session-logs AGENTS 404. #165/#168/#173/#289 merged, #289 explicitly released writer, open same-lead search empty at start. #295 externally frozen tracking-only, #296 externally merged tracking-only before precommit check; same bounded writer recovered through focused successor, isolated connector branch. Knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b, KB sources c35589d6b4295774af0b2ff3b7eae32c135da9c1, exact lead search empty, broad atlas fallback no specific cusp result; direct KB/atlas not exposed, no novelty claim. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0; index #265 preflight dd13d1dbfea05b2ed9775885e9e90b81db0c98a3. GPT-6.2, build/effort/cap unknown, peak one coordinator zero delegates, rh1-ff81d94ea8f923bf (same unknown fields), provider session ID unavailable. Checks performed: live source/PR reads, manual coefficient extraction/XOR, cubic expansion, twelve field products, blowup proof and common-cover identity. No Rust execution, CI pass, paid compute or external signoff. Prior cancelled CI retained.
## Open threads
Active; bounded writer released following publication. Freeze deterministic Rust 1.85.1 cubic replay pinned to receipt/source hashes; compare six cubic expansions with formal series, require six k values and W²+V⁵ zero-cubic control. Keep prior degree-two criteria. Independently review global section identification and test non-origin singularities and integrality before assigning normalization genus. Keep workspace standing measured-unverified. No merge requested.

Publication branch research/jacobian-cusp-publication-296-20261202, PR #297, base 160885a06c3f23e1163530e35d98a0a84852e46d, tracking ac07f1b6f39544433935caeaee0b5fb81dda96fd.
