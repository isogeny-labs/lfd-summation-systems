# Split degree-eight certificate: verified input binding and frontier lift

Standing: written mathematical audit and source-only Rust checker, pending compilation, independent review and execution. LFD-SPLIT-DEGREE8 only. 2026-11-30 Pacific. Tracking #161, predecessor #160 and #35. Local-only, no paid compute. Both original obligations remain open.

## Source and byte binding

Read the default branch at 69b4200a43980b0f9175de50ff234b782a74d01a, AGENTS.md, CLAUDE.md, docs/ACTIVE.md, the completion requirements (blob 54c43bed76dd00a1d49d2c35ae0073d1a9d60438), the #35 result README and the actual input and producer/replay receipt files. Scoped experiment AGENTS.md was not found. PR #35 is merged as a checkpoint, not completion. No competing dedicated split D8 PR was found at intake; the requested branch did not exist, and was created before drafting #160. The dedicated branch/PR is the repository's tracking record. Conductor and research-KB/lead-atlas services were not exposed here; no new scientific run or claim of novelty is authorized on the strength of this source lookup. No local worktree was available: git ls-remote failed DNS, and the historical local archive mount was absent.

SHA-256 re-computed from the exact ASCII source texts fetched from the pinned commit (metadata-only computation, SHA-256 implementation checked on abc), all four match the original input hashes in producer receipts. Per prime, headers p,m,k,a and all generator tokens after the eight header fields agree exactly between D7 and D8. Only D and resource-budget headers can differ.

| p | D7 SHA-256 | D8 SHA-256 |
|---|---|---|
|114689|8523eeee5fd23df8ae825d4b85850677c7b010721da27530208a0b9eefd9f3ad|de63da2d681b213b0d624f6969a4c40286c56665484992dc4e6665f75a267a70|
|163841|6c333d2a83af5d6ada6077b495a299642497967d05e2c34058ba5978618dfa08|ce040735cc7c230bba8550195cd42b024d1aa088a3bfc0de05de5a67b4aaaf25|

Files are inputs/split-m5-k3-D{7,8}.txt and inputs/split-p163841-m5-k3-D{7,8}.txt. Original source identity is distinct from budget-adjusted run inputs. Historical D7 replay receipt blobs ad3f2944be8e028ac2c6e11d40464fac60606915 and d592beded0bbc4c57c26d9c14be118001663cc11 report 27,838 rows, no unit, closed_check=true. Their recorded run-input hashes are c65f519e1f93a78e2419c292f78209bfbd6d68593669af81d79acc5150c053c7 and 019c43cc951dc70ecd3b6f064d2699ca32789da367945ccd9f61c10dd0d3e039. The original and run-input hashes must both be checked, including the actual budget-only header change, before seeding.

Historical full D8 prefix replays (blobs 51529692f2628aff7b1dcc9f911494bc0eff496a and 701f180f5a14e0b2c848b543f40ed97139363715) retain 107,024 rows, contains_one=false, closed_check=false. Their producer receipts are capped at 300,041,410 and 300,041,189 stored terms respectively. All such prior failures and caps remain intact.

## Exact frontier reduction

Let R be the quotient by the 15 fixed chain rules (five length-three chains), with three ordinary auxiliary variables. Normal monomials have squarefree chain masks and auxiliary exponents. Let F_d be the degree-at-most-d normal vector space and V_d the smallest subspace containing the normalized input and stable under multiplication by each variable on its elements of degree strictly below d, followed by chain normalization.

Take B a verified degree-ordered echelon basis of V_7. Distinct leading monomials imply that the rows of degree <=j span V_7 intersect F_j: any combination containing a higher-degree pivot row has a highest surviving leading monomial of that higher degree. Thus B_low (degree <=6) has all 18 variable multiples already in V_7. Write B_frontier for the degree-seven rows.

Define W_0 = span(B union {x_i b : b in B_frontier, 0<=i<18}), with all products chain-normalized. Each row of B is in V_8 by monotonicity of bounded closure (each D7 derivation is admissible at D8). Every product in this definition is in V_8, so W_0 is contained in V_8. In fact W_0 = V_7 + sum_i x_i V_7 because the omitted products from B_low are already in V_7.

**One-step sufficient witness.** If coefficients c and d satisfy

    sum_(b in B) c_b b + sum_(i,b in B_frontier) d_(i,b) NF(x_i b) = 1,

then 1 belongs to V_8. This is a positive certificate independently of any D8 closedness calculation. It suffices to resolve the requested D8 unit witness when combined with the same-instance independently checked D7 exclusion. A verified failure of membership in W_0 alone cannot exclude membership in V_8.

**Exact fallback.** For W subset F_8 define T(W)=W+sum_i NF(x_i (W intersect F_7)). Starting from V_7, this is monotone and remains in V_8. Iteration stabilizes because dimensions are finite. Its fixed point is closed at D8 and contains all input, hence equals V_8 by minimality. An echelon producer can queue only the original degree-seven pivots and every newly retained row of degree <=7; it may omit the old <=6 pivots after checking the original full D7 certificate, but not any newly created low row. At terminal queue exhaustion, an independent verifier must still check containment and closure; a cursor alone is not evidence. No change to degree admissibility or original input is needed. This is an adaptation of bounded closure/lift, not a claim of new general algebra.

## Frozen dimensions and work accounting

The normal ambient dimension N_d = sum_(w=0..min(15,d)) binom(15,w) binom(d-w+3,3). Exact combinatorial counts: N_6=44,366; N_7=106,970; N_8=226,325. Both historical closed D7 producer receipts give 106,110 products and 27,838 pivots. The inspected heap producer queues a pivot only if its degree is strictly below D and increments products once for each variable processed (source blob 0c01b0ed64ed6fc0628510dacaa58c330fdd1de5). Conditional on the archived completed run and this matching scheduling semantics, 106,110/18=5,895 low pivots and 21,943 degree-seven pivots. Recompute these counts from the actual replayed basis; do not trust a historical product counter as a proof.

| quantity | count per prime |
|---|---:|
| Old low-pivot shifts discharged by checked D7 closedness | 106,110 |
| Degree-seven frontier rows | 21,943 |
| Frontier shift columns | 394,974 |
| Base plus frontier columns (implicit one-step matrix) | 422,812 |
| Normal D8 coordinates | 226,325 |
| Dimension of F8 / V7 | 198,487 |
| Maximum additional independent low pivots | 79,132 |

The last bound uses dim(F7)-dim(V7), not dim(F8)-dim(V7). These are arithmetic consequences of the recorded counts, not newly measured solver costs. The one-step matrix must not be materialized densely. A sparse streaming or matrix-free exact finite-field solve may yield coefficients; charge all iterations, seed loading/replay, operator applications, extraction, and direct verification. Do not replace the rectangular system with unchecked normal equations over a finite field (rank loss is possible). A positive result must pass the exact identity test; a timeout or negative one-step result is not an exact D8 reading.

The D7 producer receipts record about 3.54 million stored terms (input rows excluded from that counter), compared with about 300 million retained terms in the capped D8 attempts. In the proposed one-step test, generate shifts only as needed and keep the verified D7 seed, not hundreds of millions of D8 echelon terms. This gives a smaller *candidate representation*; it does not establish a memory or runtime win for the solve. The original local resource caps stay unchanged.

## Rust witness-check candidate and controls

PR #160 published split-d8-frontier-witness.rs (source commit e6d5e0c20a006f7fd7ace6f8c62d88c59dfe32da); the external merge 8c5726f737729ce8bcca086cda728aa54ee8d35f occurred before local compilation/review. Do not interpret that merge as scientific acceptance. The subsequent attempt to append a positive carry control returned 409 because its branch was gone; no closed-branch push was made. This note records the control explicitly.

The standalone checker streams a decoded D7 basis, validates its degree/pivot/row/term structure, matches the generator token streams, and verifies the displayed unit identity in normal coordinates. It accepts sparse, sorted witness triples (row_id, op, coefficient), where op=18 is unshifted and op 0..17 shifts a degree-seven seed row. It bounds input/witness bytes, row bytes and total seed terms and stores only the coefficient accumulator, seed pivot set, witness and current row; there is no materialized D8 matrix. A successful output is intentionally labelled identity_passed with seed_membership_checked=false and closed_check=false. The checker alone does NOT bind the hashes, establish seed membership or prove exact D8. The outer harness must verify exact original and budget-adjusted input identities, raw decoded and compressed basis/ledger identities, independent D7 replay/closedness and checker source/binary identities before promoting the conditional witness. No self-reported checker status suffices.

The source contains six proposed controls: carry/wrap and auxiliary shift arithmetic, unshifted identity, wrong unit coefficient, illegal low-row shift, duplicate witness key, truncated row. None was compiled or run here. Additional positive frontier control (hand-checked encoded arithmetic): over p=114689 use row 0 = code127 + code4, row 1 = code120 + code5 - 1. Multiplying row 0 by variable zero wraps the first three bits of 127 from seven to zero (code120), and shifts code4 to code5. Subtracting row 1 gives 1. Seed row degrees are 7 and 4 respectively; use witness triples (0,0,1), (1,18,114688). This is a synthetic identity-checker control, not a claim these rows are derived from the frozen inputs.

Next local iteration: inspect the actual authorized archive for both original D7 input/ledger/basis triples. Rehash, independently replay with closedness and recompute the degree profile; refuse missing bytes, changed generators, invalid pivots, corrupt proofs or unavailable verification. Compile/test the Rust candidate with the positive carry control and adverse controls (wrong input, wrong basis binding, malformed op, incorrect coefficient, truncated stream). Only then preregister a bounded one-step W_0 solve with unchanged caps and exact source/seed/command pins, measuring complete costs and retaining failures. If the one-step test is inconclusive, proceed to the exact seeded frontier closure only under the same local restrictions. No paid resources, scientific program execution, verified D8 witness, new D7 raw replay, or fresh timing occurred in this iteration. Neither rustc nor the historical archive mount was available in the current environment. Workspace results index has no settled matching entry; no result is promoted or registered as completed. Both original requirements remain false.
