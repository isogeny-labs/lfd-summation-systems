# Actual Abel coframe executable qualification — 2026-12-11

Lead LFD-ECC2K130-JACOBIAN, draft #523. **Measured small-control execution, not a target verdict.**

## Source-bound receipt
- [Run 48870481762](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/48870481762), [job 150285531748](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/48870481762/job/150285531748), completed success. Checkout log: merge 83e79665e7a724fd0c3294ad5a06452fa974dada into c480975d7b83d30c0636dcdfb4b0f159aafed122 (69a66eb).
- Source git blob 73f9ab40b876d67c1655dd4ac0bce767d2fc6cda, logged SHA256 f4010f9223d3786c33ccdcd79861864a8817c69b4c4af379f0847093b41e1e61. Included adapter blob 9f1afa9e00ffe4ca374e47fe5ab412f949e5138d, logged SHA256 f36dae69869d2e3c85aa0cbdf0d5ec8983c2aaabc32096f6ca73fc5bcb07478a.
- Gate blob 132914df88d3693b1e00417fe71bb4fd388f9e9b. Exact commands: rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2 --test docs/session-logs/2026-12-11-jacobian-actual-abel-coframe-replay.rs -o "$replayOut/actual-abel-jet-tests"; (ulimit -v 524288; timeout 120s "$replayOut/actual-abel-jet-tests" --test-threads=1 actual_abel_coframe_replay). Compiler rustc 1.85.1 (4eb161250 2025-03-15). No random inputs.
- Log: test actual_abel_coframe_replay ... ok; test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 4 filtered out; finished in 0.00s. PASS: actual small-genus Abel coframe controls; no target theta evaluation or Jacobian verdict. Separate preceding adapter test 4 passed; 0 failed. One composite test covers four controls; do not call it four independent test functions.
- Compile log SHA256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855; run log 171c421eee37b816aedf5992171534a62428c79ef470d58133c9f6ebb78f8029; both status files 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa.
- Artifact 16566213261 jacobian-orbit-jet, service digest sha256:fd42c028d7a474bbc08b6d97096ed3473722d36cec6e548c5e5fe0559684ecdc, size 241183 bytes, not expired on inspection. Archive bytes not independently downloaded or hashed; digests above are log/service reported, not new local measurements.

## Scope audit
Reviewed actual test source and gate at the pinned head, decoded job logs and artifact metadata. The secant and flex coframe arrays are frozen analytically derived inputs; the bitangent coframe is generated with GF(4) adjunction arithmetic; the product is a supplied local negative control, not a constructed global product section. The assertions check complete matrices, ranks 2,1,0,0, the restricted square and two gauge equalities. Thus the executable arithmetic independently checks the transformation of the supplied coframe inputs, not the derivation of every coframe coefficient from a global section. No global theta constructor, target geometry, target point, independent scientific reviewer or target verdict. Do not upgrade genus-130 standing.

Aggregate check failed: Python job 150285531379 failed scripts/check_publication_artifacts.py:105, re.search(r'\\((\\d+) pages\\)', sheet).group(1), AttributeError: 'NoneType' object has no attribute 'group'. Lean job 150285531918 succeeded; aggregate job 150314166823 failed. No changes to unrelated parser or gates.

## Next bounded obligation
Close the actual representation gap, not another reconstructed-input test. Read the existing containment/replay obligations for the accepted quotient K0, polarization frame Z, and descended section. Require a single identity-bound candidate and independent geometric review before interpreting a target jet. If inputs are absent, pursue the smallest existing representation/containment obligation, not a target dispatch. General Jacobian realization remains open.

## Run report
GPT-6.2; exact build/effort/session/concurrency cap unknown; no override or delegation exposed, peak one coordinator. Run hash not recomputed. Existing draft reused after #165/#168/#173 verified merged, branch ownership released at preflight; connected GitHub operations used. Root AGENTS.md checked; docs/AGENTS.md and docs/session-logs/AGENTS.md returned 404. Research-kb and knowledge READMEs accessible, standalone lead-atlas README 404; no exhaustive KB retrieval. No new scientific computation run locally; verified hosted replay from prior commit. No merge requested.
