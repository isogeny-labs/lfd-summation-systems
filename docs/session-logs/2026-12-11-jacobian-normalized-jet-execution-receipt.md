# LFD-ECC2K130-JACOBIAN — executed normalized local-jet qualification

## What was done

2026-12-11 UTC. Live main c480975d7b83d30c0636dcdfb4b0f159aafed122; #165/#168/#173 merged, #523 sole open same-lead search result, open draft head 353c5bf35d1f5989027e6a9a028ddf753f4190a7 at preflight. AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; scoped docs/session-logs/scripts AGENTS returned 404. Prior #523 writer released; current tracking-only claim c7035151444d2d22de78a058dff85bb95e747c57. Read live main and branch canonical records, goal_brief and prior source, workspace #432 current head, knowledge and research-kb READMEs. Exact lead searches on research-kb and crypto-autoresearcher default branches returned no hits; dedicated KB/catalog/atlas interface unavailable, not evidence of absence. No foreign lease imposed. Local git DNS failed; rustc/cargo/gh absent on PATH. Used connected GitHub branch writes, no checkout or benchmark.

The previous [CI run 48837377660](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/48837377660) did not run the normalized adapter, despite its orbit/jet job passing. Logs show only the previous six orbit-jet tests plus earlier separate replays. Aggregate CI failed at scripts/check_publication_artifacts.py:105, AttributeError: 'NoneType' object has no attribute 'group' from page-count regex; Lean job passed. Do not attribute aggregate CI success or a new adapter pass to that run.

Appended a separate gate to scripts/check_jacobian_orbit_jet_replay.sh at commit 20f54f89d1e3020d14affaa9ae91b26ad5d6d496, blob 5c05455b9fd98d619720d260fa2db1b5873af2a1. Remote prefix comparison confirms the entire previous script (blob 526d495235ab6872595de5d6c5a101ea80038100) is byte-for-byte unchanged. No workflow or existing gate changed. Source blob pinned to 9f1afa9e00ffe4ca374e47fe5ab412f949e5138d, deterministic inputs (no RNG/seeds). Existing six-minute job cap retained, 120-second execution cap, 524288 KiB virtual memory cap, one test thread.

## Executed receipt

[Run 48848480001, job 150207483027](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/48848480001/job/150207483027) reported completed/success. Decoded logs confirm:

- frozen_reconstructed_jet_controls ... ok (matrices and ranks 2,1,0,0; 2048 gauge vector comparisons; 28 nonzero projective scalings);
- rejects_dependent_tangent_basis - should panic ... ok;
- rejects_off_tangent_basis - should panic ... ok;
- wrong_frame_and_dropped_diagonal_controls ... ok.
- 4 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out.
- PASS: normalized second-jet adapter reconstructed inputs only; no theta evaluation or Jacobian verdict.

Exact gate: rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2 --test "$jetSource" -o "$replayOut/normalized-jet-tests"; (ulimit -v 524288; timeout 120s "$replayOut/normalized-jet-tests" --test-threads=1). No new scientific timing measurement. Source SHA256 f36dae69869d2e3c85aa0cbdf0d5ec8983c2aaabc32096f6ca73fc5bcb07478a; compile log e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855; test log a03a3cdae32afe8529d42844605c92903dccbb35e2999bb83414c023d1125a65; both status files 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa, as printed by CI. Archive bytes not independently downloaded. New aggregate CI still in progress at inspection.

## Additional exact scope check: uniqueness modulo section gauge

For fixed nonzero covector a and restricted-square diagonal, the difference of two ambient Hessians with the same restricted form is an alternating bilinear form M. Choose k with a_k nonzero. Set b_k=0 and b_i=M_ki/a_k for i!=k. The gauge M'=M+a b^t+b a^t kills row/column k. If M restricts to zero on ker(a^t), so does M'. For t_i=e_i+(a_i/a_k)e_k, i!=k, M'(t_i,t_j)=M'_ij, proving M'=0. Conversely every such gauge vanishes on ker(a^t). Hence the restriction of the off-diagonal coefficients is surjective onto alternating forms on the tangent hyperplane, kernel exactly the g-1 independent gauge directions, and the fixed diagonal restricts to the prescribed semilinear square values. Given the restricted form, choose the unique mixed-coefficient representative with row/column k zero. In dimension 130 there are 8385 mixed coefficients, 129 gauge freedoms and 8256 independent alternating restriction entries. This is a written linear-algebra identity, not an independent theta evaluation: reconstructing coefficients from the expected restriction necessarily picks a gauge representative of that expected output. Thus the 4 passing tests qualify the adapter, not the theta construction. Matched controls: changing one off-k entry of a gauge-fixed difference changes the corresponding tangent restriction; a pure gauge leaves all tangent entries unchanged. No new random or target experiment.

## Open threads

Obtain actual normalized local section expansions on frozen Klein controls independently of the expected restricted forms, including the doubled divisor; bind a,m,P from that geometry and compare projective full matrices. Then accepted target K0/Z/section under unchanged containment/replay and independent polarization review. General Jacobian realization remains open, no standing upgrade, no merge requested. Aggregate publication-artifact failure is outside this lead's scientific scope; retain, do not bypass.

## Run report

Model GPT-6.2; exact build/version, thinking level, provider session ID and worker cap unknown/not exposed; no override or delegation, peak one coordinator. Run hash rh1-ff81d94ea8f923bf recomputed with SHA256 over frozen run-hash/v1 fields. Tracking and gate commits above; final remote publication/checkpoint separately recorded. Decisions: use existing capped hosted replay job instead of unavailable local Rust, append gate without modifying old checks; verify execution from job logs. No independent scientific reviewer, actual target geometry or independent Klein section expansion.
