# Exact local coefficient provenance and selective-recovery boundary

Lead LFD-ECC2K130-NONGALOIS-COVER only. Successor to merged #426, final head ede169942f4f23aefcadf5d4a415f540cca07604. Main pinned 5794df3cb0dab4495bbc450c17b17f26d90b1c12, root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, main ACTIVE 204c85621f63ed9a8bb1d7d7c8b1e96440db7eb1; exact lead open search empty and prior bounded writers released before tracking. #428 tracking 72b55a4d13942c1946d05568a8a5596b91965ddf and association 9f4c6d99dd294bc5324a2c0a0dc4e39ca220a6bb. #84/#159/#162/#176/#178 merged; sign checkpoint ae4ed7f45879d1a037311d56ddfb317db1185af2 and report d69aec842ab33b75c478ae9feec54b58cd3706c4 read. Scoped AGENTS 404. Prior checkpoint a6dee7e12dfa7ac2e10c0494bb05458f43849592, weighted payload report e599a260e95420d141581913bbea53f707bc4e87, session records e63c8e67649cebfc9356a28aed714c9d704303ed and ce113e3d3dfd3784d5b6b8d575d3443154c74c47 read. KB registry dc0e44b72a890850c4c3573b1c71c5423f4b7269 read; org search returned repo/session files, not live KB/atlas. Dedicated live catalog and atlas not available in this runtime; no absence/novelty claim.

## Scope and exact local table

Use the source-bound k=3 same-SCC arm predicate in actual_carry.rs blob df32250cdd61f35ebabcba9c7a8e55bdcb90f512 and the normalization in #379 WEIGHTED-BC.md blob e6b6c5b09b0bbc542c694d87454c7828801c6bd0. For noncore deficit s>0, incoming B has r=v2(x)+s-1; outgoing C has r=v2(x)-s, with x the canonical nonzero residue mod8. Captured arms satisfy 0<=r<2. Thus the exhaustive local possibilities (not a census of actual reachable coefficients) are:

|s|direction|r|raw x|normalized mod4|
|--|--|--|--|--|
|1|B|0|1,3,5,7|1,3,1,3|
|1|B|1|2,6|2,2|
|1|C|0|2,6|1,3|
|1|C|1|4|2|
|2|B|1|1,3,5,7|2,2,2,2|
|2|C|0|4|1|

For s>=3 B has r>=2 and C cannot have nonnegative slack (v2(x)<=2). No other captured arm cases. Derivation: substitute v2(x)=0,1,2 into the two formulas, and normalize b=2^(s-1)x or c=x/2^s as appropriate. In particular the odd unit ambiguity from #426 occurs only at s=1 and r=0. It is not present at s=2 C r=0 even though that lane is odd. Knowing the lane *and* the deficit suffices in the other four rows. If deficit information is lost, this classification cannot be used at the boundary.

## Exact relevance test for the weighted BC interface

For a fixed noncore vertex j let b,c be normalized incoming column and outgoing row over Z/4. Write b=b0+2b1 and c=c0+2c1 with binary planes, using the actual endpoints and aggregating any duplicate contributions mod4. Then
  2bc = 2 b0 c0 + 4 (b1 c0 + b0 c1) mod8.
The products are outer products; only the second parenthesis is reduced mod2. Changing an ambiguous incoming coefficient by 2 changes the core output by 4 e_i c0; changing an ambiguous outgoing coefficient by 2 changes it by 4 b0 e_i^T. Thus an individual odd unit bit has no effect on this BC output iff the opposite aggregate low plane is zero. In a simple support graph this is exactly absence of opposite slack-zero arms. This is a local BC criterion, not a statement about the determinant, diagonal terms, other consumers or realizability of independently varied coefficients in a frozen polynomial. With duplicate endpoints, use aggregate parity, not scalar lane counts as an exact equivalence. A zero opposite lane count remains sufficient even in that case.

Three exact hand controls: s=1 B=1 versus 3, raw C=2 gives normalized c=1 and BC=2 versus 6 mod8 (prior #426 positive sensitivity); raw C=4 gives c=2 and BC=4 in both cases (negative sensitivity); s=2 B=1 versus 3, raw C=4 gives normalized b=2,c=1, BC=4 in both cases (deficit-fixed case). Outgoing analog at s=1 raw C=2 versus 6: B=1 gives 2 versus 6, B=2 gives 4 in both. These are algebraic controls, not observed frozen graph collisions. BNC parity alone is unaffected by odd unit toggles under the earlier identity, but this does not qualify any combined consumer or remaining Schur term.

## Disjoint cost screen and lifetime limitations

Let A be the number of s=1,r=0 arms requiring coefficient recovery in a proposed interface, counted only where the opposite aggregate low plane is nonzero. For a conservative implementation that cannot certify aggregate parity, the larger count using nonzero opposite lane count is a sufficient selection set, not necessarily minimal. Neither count is available in the archived scalar census; do not infer it from p or W1, since W1 includes mixed-slack products. No new frozen census admitted.

Conditional on the optimistic #419 base W+n+9c+3p=19,995,546 on archived (3,0,7), a schedule with one separate recovery unit per selected arm and other disjoint charges K has the necessary inequality A+K<=4,454. This does not grant free selection, normalization, encoding, decoding or downstream work. In particular a separate unit for each of the p=89,251 candidate arms merely to decide selection already exceeds the residual by 84,797, even if A=0 and all other new costs are zero. Charging selection and recovery independently gives p+A+K, not A+K. This excludes the specified separate all-arm selection pass, not every possible fused scheme. The previously excluded rank and enumeration schedules are unchanged.

Pinned source shows coefficient[i] is read during the final same-SCC scan before the arm-increment, and the per-noncore packed lanes are accumulated over that entire scan. The opposite completed lane counts are not guaranteed at the moment of first encountering an arm. After the scan the replacement fold preserves low 15 count bits in lanes 0/2 while OR-ing flags into bits 15/47, but arrays are local to cyclic_project_mode and are not returned by its count-only interface. Neither the count-only output nor reverse projected-edge list supplies arm identity or weight. A separate consumer therefore needs a qualified lifetime and provenance mechanism. In particular, no free selection predicate is established by this proof. The forward coefficient array is indexed by original CSR edge index; reverse edge slots and projected destinations are not equivalent indices.

## Run report

GPT-6.2 family; exact build, reasoning effort, run hash and agent cap unknown; no exposed delegation/effort controls, peak one coordinator. Isolated connected GitHub branch, not a local checkout. Verification: source predicate and graph construction readback, six-row exhaustive hand classification over three valuations, outer-product expansion modulo eight, five hand comparisons and integer residual subtraction. No new scientific computation, compiled/executed tests, independent review, paid compute or randomized experiment; seeds=[]. No frozen execution or standing/cap change. Preserve seven old-layout capacity negatives and #84/#159/#176 constraints. Next: require a complete source-proven consumer interface and disjoint selection/recovery ledger including lifetime; no separate all-arm selection pass under the stated optimistic ledger. If a genuinely different admissible ledger survives, qualify against direct mod8 small controls before any frozen admission. Full lifting, frozen Weil match, action, evaluatable map, yield and complete transfer cost remain open. Retain draft; release bounded writer when evidence published.
