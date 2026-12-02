# Newton recurrence qualification (2026-12-02)

Lead: LFD-HIGHER-SUMMAND-GROWTH only. Standing: lean-proven for the seven standalone Newton recurrence declarations below, not for the padded resultant root-product, elimination interchange, normalized source specialization, target existence or fixed-m growth theorem. Independent semantic review pending.

## Acceptance and exact evidence

Require a successful pinned audit of the repaired module, source identity, every named declaration with only allowed foundational axioms, and no change to its statement. Repaired PR #274 merged; tested PR head 651b85fd065b54461cd33eee1a6d9d8cbedfb72d. Actual GitHub Actions run [46881906493](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/46881906493) completed success. Jobs 143463091871 (Lean build and axiom audit), 143463093788 (Python self-tests), 143491180944 (aggregate check) all success; pinned Lean 4.19.0 build 6caaee842e94, Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b. Summary: build passed; 239 modules, 238 library files, 51 top-level files, 1021 audited declarations, zero other axioms. Exact source blob on tested head, default branch and this PR tracking head: 8c3243be4697bb65895cd94ba9ae7e8800a637b4. Audit source_sha256 formal/N8PaddedResultantProbe.lean: 1b2137dfffbcadc909fcd8af4fa10f28efdad22109f2c3fc8b94b13c82854a3c (reported by CI; local independent source SHA256 not computed).

Artifact 15606803720, lean-audit, downloaded as newton-qualification.zip. Local SHA256 equals advertised digest 866a24f8ad448c01146e72e843e83d89281266f882e96ab8fb2ed7473a132378. Fresh archive entries (not the repository-path audit logs):
- _temp/lean-check/axioms.log: d41b268e4d881bda0929e442bcbc789852fa56fe5fe0bf5cea2971a28f5176b4
- _temp/lean-check/build.log: 1bd1f4f9bfb515b54711421cbadc6060a3e8eabd3df49c19c11726afafcf8e08
- _temp/lean-check/summary.json: f6c683d04002f92b870386d006aa3ec51dab1dfd26a0aed796f91a14cc678826

Actual module log starts with `$ lake env lean N8PaddedResultantProbe.lean` and ends with `[exit 0, 4 s]`. Extracted seven new declarations (namespace HigherSummandPaddedProbe):
- X_mul_newtonPrefix: propext, Classical.choice, Quot.sound
- newtonCoeff_outside: propext, Classical.choice, Quot.sound
- newtonCoeff_diagonal: propext
- newtonTerm_zero: propext, Classical.choice, Quot.sound
- newtonTerm_succ: propext, Classical.choice, Quot.sound
- newton_sum_step: propext, Classical.choice, Quot.sound
- newton_power_expand: propext, Classical.choice, Quot.sound

Previous failed run 46872589249 remains preserved in the source repair checkpoint; successful audit qualifies the two noncomputable definition changes. No fresh local Lean execution or independent reviewer. The source's older comments describing its pending qualification are historical.

## Next proof boundary (written derivation, not a new Lean theorem)

With B_j = newtonPrefix alpha j and c(k,j,t) = newtonCoeff alpha k j t, qualified expansion X^k B_j = sum_{t=0}^k C(c(k,j,t)) B_{j+t}. For k <= e, extend the t sum to range(e+1) using newtonCoeff_outside, not a coefficient-degree equality. Define h(j,t) = sum_{k=0}^e G(k)c(k,j,t). For Q = sum_{k=0}^e C(G(k)) X^k, distribute Q B_j, substitute the extended expansion, exchange the two finite sums, and use C preserving addition/multiplication to obtain Q B_j = sum_{t=0}^e C(h(j,t)) B_{j+t}. At t=0, newtonCoeff_diagonal gives h(j,0) = sum_{k=0}^e G(k) alpha_j^k = Q(alpha_j). This does not require any condition on Q's leading coefficient, so it respects padding. For j<d, j+t <= d+e-1; in descending coordinates the entry at column N-1-(j+t) is at most N-1-j (lower triangular). This is the direct next Lean obligation, then coefficient-row binding of UM=HT; do not infer the resultant theorem from recurrence alone. No new experiment or randomness.

## Run report and ownership

Startup default head e9627e717d4e69184172a2684f80b9d9e4f90dd0, root AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd, ACTIVE 756463086c1ac194b9978548d6b1414315453557. #45/#163/#171/#274 merged; #274 released. ACTIVE's #277 pointer was misattributed (live #277 concerns different lead, not modified); no open PR search hits and prior same-lead writer released. Dedicated branch research/higher-summand-newton-qualification-20261202, tracking #278. Root-product checkpoint blob 8e44d2abf386035d445efaa9c1815201039b1366. Scoped formal/docs/experiments/lead AGENTS and Dec1/Dec2 daily logs 404. Knowledge ACTIVE 2469b9719705453bce0166975726a6915b80882b has no match. Atlas aburan28/crypto-autoresearcher:knowledge/leads/ecdlp/README.md returned InvalidInputException (not readable file content); dedicated research-kb and Lean LSP not exposed. Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0; #264 open at 83986dbd2f644934a1e90e3dee306555aa9fb16d with 121 records, standing prior qualified components; new Newton component index handoff.

Actual local commands: sha256sum /mnt/data/newton-qualification.zip; unzip -l; Python zipfile/hashlib/json extraction of fresh log digests, axiom lists, summary and module exit; command -v lean lake elan rustc cargo git gh (only git); git ls-remote https://github.com/isogeny-labs/lfd-summation-systems.git HEAD (DNS resolution failure, exit 128). Connector reads and tracking writes worked. No new scientific computation, paid compute, benchmark, seed, or independent review. No foreign Conductor requirement. Model GPT-6.2, exact build/effort unknown, agent cap unknown; no delegation interface exposed, peak one coordinator. Run hash rh1-ff81d94ea8f923bf (run-hash/v1). Session label higher-summand-newton-qualification-20261202, provider session ID unavailable. Lead active; next Q-weighted expansion and triangular determinant assembly, then interchange, recursion, source specialization and target existence. Written lower slope 1/14; sharp 1/4 conjectural. No full theorem claim or merge request.
