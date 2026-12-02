# Full-lattice verifier contract review

2026-12-02. LFD-ECC2K130-SHORT-TRANSFER only. Coordinator source review, not independent external review. No new search or Rust execution.

## Finding: positive exact arithmetic is not a model-bound certificate

The now-executed fractional differential regression qualifies a contraction identity, not a standalone acceptance interface. In degree_pairing.rs, pinned_degree(n,w) takes W from its caller; it tests numerator membership, length, exact denominator divisibility and positivity, but not the identity of W. This is documented in its caller contract. The test harness builds W from the original frozen model; an arbitrary future caller is not automatically subject to that harness.

A symbolic negative control demonstrates the distinction without any experimental search. Let n=263 times the first integral basis vector, and W be the constant 131*k in the power basis for a positive integer k. All other coordinates are zero. The membership predicate accepts n. The cyclic product has t0=131*k*263^2, t1=t130=0, so the returned value is 2*k. For k=29 it is exactly 58, despite this W being an artificial input rather than the frozen polarization. The integral unit vector's target action is nonzero by the archived control. Therefore a candidate degree, membership and nonzero action checked against an unauthenticated W are insufficient even in combination. This is an API-contract counterexample, not a counterexample to the model's bound or a new witness. The existing frozen tests remain valid within their scope.

The independent Cartan regression shares W and the same coefficient arithmetic, and would also agree on this artificial input. Hence differential agreement alone cannot detect model substitution. The archived test has the stronger original-model pins via qualify.sh. It checks m_denominator=131, whereas the fractional regression assumes that value from the frozen model; no issue for the frozen bytes, but the assumption must not be silently generalized.

## Disposition

Maintain separate obligations: (1) arithmetic under pinned inputs, (2) provenance of the model and full lattice equality, (3) target-line interpretation under the pinned geometric assumptions, (4) a new explicit witness if any, (5) independent review. The 58 full-lattice bound and 115 zero-action bound are upper bounds in different lattices; neither certifies a target-preserving degree-58 vector. The previous degree-1163 archived replay and 14-test receipt are unchanged. No genus-130 Jacobian, evaluatable map, or end-to-end cost improvement is established.

Next bounded gate: independent reviewer should assess the acceptance interface and model-provenance conditions, including this artificial-model rejection control, before a new certificate is accepted. Do not accept self-reported degree or a standalone call to pinned_degree as a complete certificate. No changes to frozen model or experiment treatments.

## Run report / custody

Default branch pinned at 49b1f36c7a8ceb5be2eec779ccc80269b9fcd7c8. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615; scoped AGENTS under docs, experiments, parent, lead, verifier and src returned 404. Current #133/#134/#136/#164/#170/#174/#272 read live, all merged. Same-lead search found #272 latest; prior tracking line released, dedicated draft #279 created with tracking commit b9b5548b38dc8761dab5eebd9293f358f5d49dd7. #272 review submissions empty at read. Remote branch isolation; no local worktree. No new execution admission asserted.

Reviewed immutable Git blobs: lib.rs bc04074ccf27498211f49b4bd084559153e0cbde; degree_pairing.rs 6e37bc3e4e26a9cbf7ace7635f3ba4c1be3be8fd; model_input.rs 428ac6c1484ae3e49f24d3d3596d9d354e02fd47; valuation.rs dfce95ed9d5ddbb59d33527c7fb981cd13cd6760; qualify.sh fbccc9d9c41c5a7ddbb4f8102f1a5c96b1dc876e; full_lattice.py 481aa4712e9df3398af4d4a6414be28e902bfa16; full controls 4282138245613960d110fdceae772898495627af; target action proof 24be90b3d05122e2608f507f61287aea2fd69bfc; report 8f00d42adeb394b0234e8682bfcae2bb9974dc7a; previous review 4db0bebe466baec61a4e17c5d91052a18cdb90ca; fractional receipt 6ba27b629a992ccedaf3154e78d142b47640e2bc; latest located relevant session 2026-11-28 be9ac2050694067e1efa57bf9b6704c9ca39bb8f.

Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0 and docs/results/index.json a8b9ddad2e5abc39e3c6ae04df3097d7540188ae checked; no short-transfer entry and no new landed scientific result eligible for promotion. Research-KB README b4b845e3151e764c7542c0b82c29b13f653b236c confirms catalog outside git. Knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b; guessed atlas path returned 404. Live KB/atlas services not exposed; organization exact lead search returned earlier reports, not exhaustive prior-art clearance.

Checks actually performed: live source/receipt reads, source-level symbolic substitution and comparison with Cartan identity, no fresh Rust tests or benchmark, no random seeds or paid computation. Historical 14/14 receipt inherited only. GPT-6.2, effort and worker cap not exposed; one coordinator; no independent worker available. Active, review pending, keep draft; no merge requested.
