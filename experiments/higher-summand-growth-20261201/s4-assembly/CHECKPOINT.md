# S4 assembly probe — proof map and qualification checkpoint

Lead LFD-HIGHER-SUMMAND-GROWTH only. Written lower slope 1/14 unchanged; sharp 1/4 conjectural. The full fixed-m theorem, including m>4, remains open.

## Result and source custody

The #201 checkpoint reduced the all-n canonical grouping equivalence to the explicit S4 adjacent swaps and generic padded interchange. This iteration published actual Lean assembly source in #209, `formal/N8S4SymmetryProbe.lean`, substantive commit 7a058bd2c9b8f733fb9a2b2de5f5330fd85bfe6b, blob 80176bc95b231ef9e3a42d510f9dee7330c2795c. Six declaration candidates, four integer examples. #209 externally merged at 490e4cb33f5c0a9fa2302361086753f183384504, final head c6c5a834c9b2acc39b59466bc5ed720ebde2e018. Verified identical source blob at final PR head and default branch b32e9c075382f11435a7f2db2013807e3d31b502; later tracking base b32e9c075382f11435a7f2db2013807e3d31b502 also verified. Changed paths of #209: docs/ACTIVE.md, formal/N8S4SymmetryProbe.lean. This record is not a replacement for that source.

The source uses the existing `SummandGrowthTransfer.quadraticSylvester` expression. The fixed (2,2) descending-row matrix is

    A B C 0
    0 A B C
    D E F 0
    0 D E F.

Laplace expansion along row zero gives

    A*(A*F^2-B*E*F+C*(E^2-D*F))
    - B*(-B*D*F+C*D*E)
    + C*(-A*D*F+C*D^2).

Collecting terms gives (A*F-C*D)^2-(A*E-B*D)*(B*F-C*E). No specialize-first degree stripping; this expression applies even when leading coefficients vanish. Instantiating it with the six S3 coefficients gives the middle adjacent swap obligation of #201. The probe includes all three adjacent swaps, not a generic higher-degree theorem.

## Inheritance and proof map

CommRing K, existing determinant on Fin 4 × Fin 4. No field division, smoothness or symmetry axiom. Pinned Mathlib Matrix.det_succ_row_zero, Matrix.det_fin_three, Fin.sum_univ_succ, Fin.sum_univ_zero provide Laplace/finite-sum laws; ring proves scalar identities. det_quadratic_padded is the matrix binding; s4 instantiates the existing quadraticSylvester expression; swap_first, swap_last, swap_middle are the three adjacent generators; matrix_eq_s4 and matrix_swap_middle assemble them. Existing scalar specialization lemmas are reused, not rewritten. Assembly type-check is outstanding, so the new top-level file is not imported by the production library. No limits raised. After checks, the consumer is #201's all-n grouping proof; generic padded interchange remains a distinct obligation.

## Controls and validation actually performed

Hand controls on a=0,b=-1,(x,y,z,w)=(0,1,2,3): triples (1,4,4),(1,-56,56) give 52^2+60*448=29584. Middle swap triples (4,4,8),(4,-20,25) give 68^2+96*260=29584. Wrong inter-product sign yields -24176 vs -20336, discriminating negative control. Both constant unit polynomials padded to degree two yield 0, not stripped constant-constant value 1. Four Lean examples encode these controls; they were not executed here. No Rust run, random streams, timing, independent review or paid experiment.

Local command -v lean lake elan rustc cargo git gh found only /usr/bin/git; git ls-remote https://github.com/isogeny-labs/lfd-summation-systems.git HEAD exited 128, DNS could not resolve github.com. Authenticated GitHub branch isolated instead of local worktree. Existing .github/workflows/ci.yml (8cc2895d565440e2ecba182b632ae72c22389e29) invokes scripts/lean_check_all.py (3ad9a808ae4fcd31a1958261d7953a127c6d4a65), which elaborates top-level formal/*.lean with #print axioms; no CI or library-root edits. CI run 46795125964 on substantive head was in progress; final PR head run 46795319189 was in progress at post-merge read. No passing conclusion or kernel audit observed. External merge does not establish a proof.

Next exact check: cd formal && lake build ICFallDegrees.SummandGrowthTransfer && lake env lean N8S4SymmetryProbe.lean. Then from root python3 scripts/lean_check_all.py --out <new-audit-dir>. Inspect exact diagnostics and axioms. If matrix change fails, prove each minor by Matrix.ext and fin_cases; if middle ring exhausts default limits, split by coefficient, not raised limits. Independent review required. Then prove generic padded root-product/interchange, bind native recursion, source normalization/grid unit, rational target existence and explicit FEI/CurveModel. No new mathematical certification until those statements pass.

## Source and ownership

Initial main 909407e499994e5bcec8fb308c8104678ab2a2c6; #209 tracking base 3a2748ef3300eda80013ca50c59039cc33a36d07. Root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, CLAUDE 1f4bf62001e214f4724c2d87df2058e98f4c2685, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd and live ACTIVE read. Governing ownership is draft PR and ACTIVE, not foreign Conductor. Scoped AGENTS under formal, formal/ICFallDegrees, experiments and lead root returned 404; Dec1/Dec2 shared logs 404; Nov23 lead log 7c1fae155f462176ede921e7277fa576b718e96c read. Open same-lead search empty before #207/#209 and checkpoint successor. #207 frozen by external ready transition and closed tracking-only; #209 froze after source commit, then externally merged before checkpoint write. Reconciled obsolete active writer lines; bounded writer releases after checkpoint publication. No other lead work.

Sources: native main.rs 34ae4a181e053da7acc5c3c39ead507ae4fa1eb1, docs/proofs/N8-higher-summand-growth.md 33ea515f7460a17b4f17e37df052736b7e7fb0b8, GrowthSlice f94bd14b09ed0ba46db331a836e36d279b28e452, SummandGrowthTransfer f64e443cb120ae98a86e426d575b949a99dde2de, recovery README d4ee93e80a7465874cb323a69c4efd322b750fa9, #201 checkpoint f6b725b51857b834a8dec043fbb61e67656a0247. Lean 4.19.0, manifest 57aacf3b5148a90718f7041e5df22d6fba320b8c; Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b. Pinned determinant Basic c09346a7bda5e066e0bfc29379af5f2f26316251, BigOperators/Fin 96e75bb61818b73d7f187bf30b5a68ecb9d321c5 and Data/Fin/Basic 349296ccc078a3e0dcb868b55e348de8a715b547. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0, lean-instance-gate 7d3ffa79b65a92cdcbe1df02043a15e426f3b5c4 read. KB tools unavailable; exact lead search in workspace/knowledge/crypto-autoresearcher empty; atlas README UnicodeDecodeError invalid UTF-8 0xf6. No exhaustive novelty claim.

Workspace index handoff: current index blob a8b9ddad2e5abc39e3c6ae04df3097d7540188ae had no matching exact lead/higher-summand/GrowthSlice row; uncompiled source does not qualify as promoted result. Source #209, checkpoint PR #212, state uncompiled assembly probe; no shared index mutation or promotion. Coordinator GPT-6.2, exact build/effort controls and worker cap not exposed, peak one coordinator, zero delegated workers. No independent reviewer.

Disposition active; bounded iteration source published and CI pending. Preserve the actual diagnostics before advancing; do not create a duplicate probe. Prior target-side C_m=4(m-2) unchanged.
