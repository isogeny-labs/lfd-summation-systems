# Generic prescribed-degree resultant naturality: qualification receipt

Lead LFD-HIGHER-SUMMAND-GROWTH only. Component standing: lean-proven (three declarations below); entire higher-summand theorem still a written candidate. Successor to merged #234, whose writer release was explicit. Startup main 8a2e7182659622b218cd4a39252b8e5539aed507. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd read. Scoped AGENTS under formal, docs, experiments and lead directory returned 404. Live PR #45, #163, #171, #234 and open PR collection checked; no same-lead open writer, ACTIVE #234 released. #241 tracking commit 8a45c178dc348365978deb5bf5b07cca1ef01129. Latest session directory listed; no new dated same-lead log, latest live probe and recovery/recursion checkpoints read (README blob d4ee93e80a7465874cb323a69c4efd322b750fa9, universal-recursion blob f6b725b51857b834a8dec043fbb61e67656a0247). Knowledge ACTIVE no exact lead match; dedicated research-kb service not exposed, guessed atlas path 404, no exhaustive prior-art claim. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0 read and results/index.json a8b9ddad2e5abc39e3c6ae04df3097d7540188ae checked, no prior matching entry.

## Exact verification

CI run 46825290584 head 86a426dd40770f337e8a6ccc717230d62780779b, success. Lean audit job 143268848052, Python job 143268848514 and aggregate check 143284047196 all success. Job checkout log: 9139891 merge of exact head into 2d46c8b6c56c6bb7b71448234e98998dc93b7ba4. Artifact 15578324277, 92239 bytes. Downloaded and ran sha256sum; 5600c08b5e23e411ea74c5885138a42196d4a92a238be7db23440cbd815e7d16 matches advertised digest. Read ZIP _temp/lean-check/summary.json (SHA256 24d70b989baa1b8d0336cfd2e8fc0aa0ce6b751ed6fb3c1ecc74475a3c7beef2) and _temp/lean-check/axioms.log (SHA256 8c7f121b2a85c1a1f9e465a1c804f9e4628f96703c20c05639794de1d6132241). Summary: Lean 4.19.0 commit 6caaee842e94, Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b, build passed, 239 modules, 1010 declarations audited, zero other axioms. Source SHA256 in audit c2aff8d7cfc0390a70a506b2b35d06b3a79538fa2212b652ebdcea8946867c1f. Fetched formal/N8PaddedResultantProbe.lean at exact PR head and default branch; both Git blob 9ec603a475b2d089bfb2f5fb4a2a3ab8c0f45240.

Exact log:

    $ lake env lean N8PaddedResultantProbe.lean
    'HigherSummandPaddedProbe.map_paddedMatrix' depends on axioms: [propext, Classical.choice, Quot.sound]
    'HigherSummandPaddedProbe.map_paddedResultant' depends on axioms: [propext, Classical.choice, Quot.sound]
    'HigherSummandPaddedProbe.matrix_two_two' depends on axioms: [propext, Classical.choice, Quot.sound]

    [exit 0, 2 s]

Prior failed CI 46817103486 and its sorryAx/negative guard failures retained in #234. No weakening, heartbeat change, or new local Lean execution. The repaired module is qualified as a standalone probe, not a proof of canonical recursion or full growth.

## Next mathematical adapter (written, not kernel-checked)

Generalize the row-sensitive degree argument to an arbitrary weight function W on rows. For a square matrix M over R[T] for any commutative ring R, suppose natDegree(M[i,j]) <= W(i) for every entry. Then natDegree(det M) <= sum_i W(i). This works with zero polynomials (natDegree zero = 0), zero divisors, and empty matrices. No assumptions on leading coefficients, field, or determinant nonvanishing.

For each permutation sigma use the actual Mathlib det_apply' term sign(sigma) * product_i M[sigma i,i]. On the finite product, induct on the index set using natDegree_mul_le_of_le, obtaining degree <= sum_i W(sigma i). Reindex along the permutation bijection to obtain sum_i W(i); the sign embedded in R[T] is a constant of natDegree zero. Then finite-sum induction using natDegree_add_le and the same uniform bound yields the result (base zero). This explicitly avoids using a product-degree equality, which is false over rings with zero divisors. For the paddedMatrix d e choose W(i)=a if i.val<e else b, with respective coefficient degree bounds a,b. Split Fin(d+e) at e into Fin e and Fin d; the sum is e*a+d*b. The same entry guards proved in map_paddedMatrix give the bound even when coefficients vanish or a block is empty. Applied to the nested resultant, P is independent of w, Q has w-degree at most 2, so the first inner degree is <=2d; with Q's z-degree <=2 and L independent of z the other inner degree is <=4. Hence both outer prescribed degrees in interchange are justified without assuming any equality of actual degrees.

Pinned Mathlib sources inspected: Degree/Definitions.lean blob ec0045975d450fa4b5fc7320622ceaecc3527bef (natDegree_zero, natDegree_add_le, natDegree_mul_le_of_le); Matrix/Determinant/Basic.lean blob c09346a7bda5e066e0bfc29379af5f2f26316251 (det_apply', column-indexed product). The finite-sum reindex and split still require assembly in Lean. Written controls: d=0,e=2 gives 2a; d=3,e=0 gives 3b; d=3,e=2,a=0,b=2 gives 6; a zero determinant has natDegree zero even if both input bounds positive. No executable controls, no RNG, no Rust or timing work.

## Next exact action and limits

Implement weighted finite-product and finite-sum natDegree bounds in Lean, prove permutation reindex and row split, then instantiate paddedMatrix. Follow with generic elimination interchange via universal coefficient ring and padded root product; connect recursion, actual normalization/slice and prime-field target existence (FEI/CurveModel). Independent review open. Written slope 1/14 and conjectured 1/4 unchanged. Workspace index handoff is this exact component only, not a full theorem. No paid compute. Local command -v found git, no lean/lake/elan/rustc/cargo/gh; git ls-remote failed DNS, connector succeeded. GPT-6.2, exact build/effort and concurrency cap unknown; no worker launch controls exposed, peak one coordinator; no independent review. 
