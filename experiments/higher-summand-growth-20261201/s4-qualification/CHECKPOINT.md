# S4 determinant binding: pinned qualification receipt

Lead LFD-HIGHER-SUMMAND-GROWTH only. 2026-12-01 Pacific. Successor to #216 (merged externally); no scientific closure inferred from merge. Written slope 1/14, sharp 1/4 conjectural.

## Actual new evidence
Run https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46802411215, head 53d47e7a616a4f05fc2597c4e989bb093532177f, Lean job 143191957878, Python job 143191957536, aggregate check 143205380090 all completed successfully. Pinned Lean 4.19.0 commit 6caaee842e94, Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b. All-file audit: build passed, 239 modules built, 1007 declarations audited, other_axioms=[].

Downloaded artifact 15567938764 (lean-audit, 92030 bytes); locally computed SHA256 0086ee30a137e373d61a6a5efe1d6d355f3f84be79b85185b1550ef8c470c37d matches GitHub digest. _temp/lean-check/axioms.log SHA256 1a1f4750ab4670a12df3453a5b021d9b0bc6e892075f2e3d2785841ae3d5cc23; _temp/lean-check/summary.json SHA256 00d603c841a641b42d5951aeda9cf1e6999708a573d7d4cd1579c141f5070a92. Audit summary source_sha256:
- formal/N8S4SymmetryProbe.lean b097ad5ba37565d6aad2c62dad6a022643e8409260a4b48b8fd0fa3933a08a4e
- formal/lean-toolchain 55e97be96000b5e9e290c9e74482e5e317861499a5540353ce845471bded8cea
- formal/lake-manifest.json 98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547

GitHub fetch_file of exact run head and continuation branch both returned blob 357cbbbe6ad6f8bd2e0f3f4a2548f02812f78e33 and identical text. These hashes refer to the audited source, not to any later edited version. Exact log excerpt:

    $ lake env lean N8S4SymmetryProbe.lean
    N8S4SymmetryProbe.lean:50:50: warning: Used `tac1 <;> tac2` where `(tac1; tac2)` would suffice
    note: this linter can be disabled with `set_option linter.unnecessarySeqFocus false`
    'HigherSummandS4Probe.det_quadratic_padded' depends on axioms: [propext, Classical.choice, Quot.sound]
    'HigherSummandS4Probe.swap_first' depends on axioms: [propext, Quot.sound]
    'HigherSummandS4Probe.swap_last' depends on axioms: [propext, Quot.sound]
    'HigherSummandS4Probe.swap_middle' depends on axioms: [propext, Quot.sound]
    'HigherSummandS4Probe.matrix_eq_s4' depends on axioms: [propext, Classical.choice, Quot.sound]
    'HigherSummandS4Probe.matrix_swap_middle' depends on axioms: [propext, Classical.choice, Quot.sound]

    [exit 0, 12 s]

All six declarations now kernel-checked, no sorryAx. The prior determinant timeout is resolved without modifying the heartbeat limit or theorem statement. The nonfatal linter warning is preserved. Local replay commands actually executed: sha256sum /mnt/data/github-actions-artifact-15567938764.zip; unzip -l same archive; unzip -p same archive '*axioms.log' | grep -A12 -B2 'lake env lean N8S4SymmetryProbe.lean'; unzip -p same archive '_temp/lean-check/summary.json' | python -c (parse build, audited_declarations, other_axioms, source_sha256 and axioms_by_declaration); SHA256 of the two extracted audit files. No new local Lean/Rust execution; command -v lean lake elan rustc cargo gh returned no paths. This is qualification of a prior source repair, not a new performance experiment.

## Exact mathematical scope and next step
The six statements certify the fixed 4x4 prescribed-degree determinant, its equality to the explicit scalar S4 expression and middle adjacent transposition over every CommRing. Written corollary: first and last adjacent transpositions of the actual matrix determinant follow by rewriting each side with matrix_eq_s4 and then swap_first or swap_last respectively. All permutations of four inputs follow by adjacent transpositions; that generic permutation corollary is not separately kernel-checked. No degree or nonsingularity premise is needed for these fixed-size identities. This does not yet identify a generic recursively generated polynomial with the native generator, and does not supply the arbitrary-degree elimination interchange.

Next smallest implementation obligation: define the exact padded determinant R_(d,e) over a commutative ring using the row/column indexing in universal-recursion/CHECKPOINT.md, then prove the coefficient-ring map lemma and degree bounds for R_(d,2) and R_(2,2). Use the already checked fixed-size identity as the d=e=2 binding test; retain the padding negative control (P=L=1 prescribed degrees 2,2 gives zero, not one). Then prove the generic interchange with the universal-coefficient root-product argument, and only then transport the symmetry to the native first-pair recursion. Remaining normalized source, rational target existence, CurveModel/FEI and independent review stay open. GrowthSlice.slice_lfd_gt still requires explicit FEI, slice idealSpace membership and unit ideal hypotheses.

## Ownership, provenance and workspace handoff
Main 9767560edf52e4a4a068b98f722fccae63864359 at startup; root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615 and goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, ACTIVE, Nov23 session 7c1fae155f462176ede921e7277fa576b718e96c, current source, universal-recursion and #216 checkpoint read. #45/#163/#171/#216 merged; same-lead open PR search empty and predecessor ACTIVE explicitly released its bounded writer. Scoped formal, experiments and lead-root AGENTS and Dec1 session path returned 404. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0, research-kb README b4b845e3151e764c7542c0b82c29b13f653b236c, KB ACTIVE and knowledge ACTIVE read. Live KB search not exposed; lead-atlas README returned 404. No novelty claim. Workspace results index a8b9ddad2e5abc39e3c6ae04df3097d7540188ae has no matching lead row. Handoff for index: exact source and audit hashes above, six declarations kernel-qualified, independent review pending, full theorem conditional/open; shared index unchanged pending its integration. No promotion of unrelated KB records.

Dedicated branch research/higher-summand-s4-qualified-20261202, tracking commit f2229222bc9bc61fc267616ea950447eb1a44ba5, draft #222; ACTIVE/draft ownership per actual repository instructions. No foreign Conductor requirement. Coordinator GPT-6.2; effort setting and runtime concurrency cap not exposed; peak one coordinator, zero delegated workers, no independent review. No paid computation. Disposition active; bounded writer released after publication, retain draft and do not merge.
