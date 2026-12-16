# Executed quartic kernel-pair synthetic qualification
2026-12-16 UTC. LFD-ECC2K130-JACOBIAN only; no target execution or general realization claim.

Source frozen at 052b337e1813c2411398e45d86da31f99b6bff5f, blob 8fd8504a7b1fa21005e835cbb9360efd1fdcb977; execution head d739c16b792afea1867bd68d5cf6fdb6a2e0f376, workflow blob d9ba2cb38f1493215a3a84fce3ed39bdc19dc209. Prior interrupted tracking-only claims ee1c9a243e6726359f58b731ceb802ac5e1926a7 and workspace 5f459bdb04996f67da4012986a8f3e79e09b6e84 retained; resumed same writer after reported stop, live heads unchanged. Root AGENTS, default and branch canonical checkpoint, active records and index checked; #165/#168/#173 merged, #523/#432 open drafts. KB/knowledge README accessible, dedicated KB retrieval not exposed; atlas path and scoped docs AGENTS return 404. No novelty assertion.

## Execution
[Run 49684168467](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49684168467), job 153041033189, completed success; checkout, toolchain, selected test and upload steps passed. Rust 1.85.1 (4eb161250e340c8f48f66e2b929ef4a5bed7c181, x86_64-unknown-linux-gnu). Commands: timeout 120s rustc +1.85.1 --edition=2021 --test -O docs/session-logs/2026-12-15-jacobian-quartic-kernel-pair-replay.rs -o CHECK; (ulimit -v 524288; timeout 120s CHECK --exact frozen_quartic_kernel_pair_replay --test-threads=1 --nocapture). Five source blob gates and SHA256 postchecks passed. Selected 1/1 passed, 5 inherited tests filtered, no failures, no censors. No performance claim.

| Frozen control | Observed |
|---|---:|
| Local derivative vs direct root-count comparisons | 21600 |
| Joint unit-pair visits (all nonzero P residues) | 151875 |
| Repeated-factor ring panels | 12 |
| Units visited in repeated-factor panels (derived sum) | 195075 |
| Degree-45 actual selected first columns | 24 |
| Common-lift groups | 48 |
| Equal/opposite derivative groups | 24/24 (derived from printed panel rows) |
| Actual paired lift rows | 1536 (derived) |

For each third quartic and each pair of nonzero determinant residues, independent zero-place classification and derivative counts give 112 opposing and 113 matching out of 225 unit pairs. Repeated-factor panels count 225, 3600, 3600, 57600 units each for exponents (1,1),(2,1),(1,2),(2,2), and verify equal residue fibers. Two fixed synthetic degree-45 determinants with all six ordered ZZC/ZZN categories and first lexicographic matched B controls qualify exact halved caps on opposing derivatives and retain old caps for equal derivatives. Direct rows match affine rows; independent projective and transformed classifiers agree.

Exact rational envelope printed by replay:
old=17610430944/50543214624;
paired=3961163247840/11372223290400;
decrement=1183714560/11372223290400.
The inherited +2^-28 residue error remains; no further decrease or standing change. This is a qualification of the existing conditional model, not a population estimate or Jacobian obstruction outside that model.

[Artifact 16946953275](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49684168467/artifacts/16946953275), 2269 bytes, API and upload log SHA256 agree: 2cf666066a056423b3840c509db5dab8f61d1b6718bc02612962e9f9e968f9b0. Nine members reported uploaded; raw ZIP/source/binary custody not yet checked. No independent scientific reviewer. Local git DNS failed, rustc absent from PATH; connected publication/hosted synthetic run used. Initial canonical update included unsupported ref argument and failed before write; corrected. Model GPT-6.2, exact build, effort, provider session ID and concurrency cap unavailable; no delegate or effort override; peak one coordinator and one hosted job.

Next: raw archive custody then seek a new joint restriction (e.g. full shared-space correlation across the remaining categories), with independent review still open. General genus-130 Jacobian realization remains open; no target tuple, full Weil match, aggregate CI or merge.
