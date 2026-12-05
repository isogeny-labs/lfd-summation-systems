# Exact H v2: verified hosted receipt and artifact custody

## What was done

LFD-ECC2K130-JACOBIAN only. Successor to #413 (merged), main at preflight 216840bed6df3d49fb489236ef1a897e48f0e396. The frozen qualification [run 47448133305, job 145442759620](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47448133305/job/145442759620) at eb09b43cdd09ecb9318a64f6b1d3c1b05bf5d5ae completed successfully. The actual uploaded [ZIP artifact 15900367453](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/47448133305/artifacts/15900367453) was downloaded via authenticated GitHub connector, not reconstructed from logs. Local sha256sum equals API artifact digest abbad4d96e3d0b97a66dd6ddff325cb0a996019ab89a11e9c02f0f0076a62fb9 (238138 bytes). unzip -t passed. Artifact expiry 2027-03-04T23:36:46Z; it is not permanent git storage.

The downloaded files have the following independently recomputed SHA256 values:

| Member | SHA256 | Bytes/lines where checked |
|---|---|---|
| exact-h-v2-matrix.txt | e01ecb571710b79dff8ee11033ad5c3218b5aaebe0b24c3131ed4b3655f6a452 | 4052012 / 130 |
| exact-h-v2-principal.txt | 4ab7dd31504657e5ad4f180a96dbd9e5838d4cfaeb9c7fe7fccde26b988b94a4 | 8106130 / 260 |
| exact-h-v2-run.log | fb724f5bf5a54e91a5beeefe2324709ecd59c998244abb63e0de0d8f47730a10 | 243 |
| exact-h-v2-compile.log | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | 0 |
| exact-h-v2-compile-status.txt | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa | 2 |
| exact-h-v2-run-status.txt | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa | 2 |
| exact-h-v2-input.sha256 | 25b9e2e4f999517cdba9f00f6f80d9b6f01dbc54d064251f1bc07964487e8957 | 371 |
| exact-h-v2-outputs.sha256 | 41d752dc7b9a031908a3e6f86e6d3173ed1279f591c257d24cbd98ac96f0676e | 799 |

Both status files contain 0. Toolchain receipt: rustc 1.85.1 (4eb161250 2025-03-15), x86_64-unknown-linux-gnu, LLVM 19.1.7. Hosted stdout:

```
integral_H_entries=16900 CRT_checks=33800 max_decimal_digits=119
det_mod_3=passed
det_mod_5=passed
det_mod_13=passed
mixed_pivot_nonzero=true self_pair_zero=true
PASS: exact H reconstruction internal checks; external principal digest required
```

The principal SHA256 equals the previously archived expected digest from the v1 diagonal audit, and the hosted shell independently reports PASS: exact H reconstruction and archived principal digest; no Jacobian verdict. This closes the specific exact-H reconstruction acceptance gap. The v1 negative replay is still present in the same archive, exit 101 at the false mixed[0] assertion. This is not a new independent mathematical review. Python aggregate CI failed at saved hashes/audit/publication metadata; Lean was still in progress when queried.

## Frozen input and reproduction

The downloaded input manifest reports source d8110933dfadbbe06967d02db921117e63a96f915e8d22ddadcc406c5151a5a1, explicit_ppav.json 6b91b86d53c2d197027cbd35a88a2c9911b2d44917707680298e83dcbc47b483, CRT 87eff42c9aa6bc29a4f36cc7a2286c96e1cdd805c7654eff33c4a874f2537d15. At frozen head the remote blob identities are e7333c0a18fe38f1cd424ba74988ba7bf5dd6e3b (source), 8b81c7415eafe7dc98d05ba4b84bd616a13b5333 (input), 5eb2fbcdaf21a30c020d266fce1f66ea2889de5d (CRT). Input bytes were read through connector, their SHA256 not independently recomputed here. Exact matrix bytes are in downloaded artifact, not committed as a 4 MB git file: the connector accepts text strings, no local-file upload argument, and git transport failed DNS. Use the immutable source and manifest to regenerate the byte-identical matrix after artifact expiry. Existing frozen gates must remain unchanged.

From a checkout of the frozen head, with pinned Rust 1.85.1 and existing resource limits (120s/512MiB), replay the original workflow's exact v2 commands, checking the original input hashes before compilation and the two output hashes above afterward. To verify the downloaded archive without compiling, use:

```sh
sha256sum github-actions-artifact-15900367453.zip
unzip -t github-actions-artifact-15900367453.zip
mkdir -p h-receipt
unzip -q github-actions-artifact-15900367453.zip 'exact-h*' toolchain.txt -d h-receipt
cd h-receipt
sha256sum exact-h-v2*
wc -lc exact-h-v2-matrix.txt exact-h-v2-principal.txt
cat exact-h-v2-run.log exact-h-v2-compile-status.txt exact-h-v2-run-status.txt toolchain.txt
```

These exact artifact checks were executed locally; no new arithmetic/benchmark or toolchain run was executed. No random seeds.

## Decisions made / open threads

Preserve both direct and PLU arms; do not infer the smaller total degree from entry sizes. Next publish a pinned capped Rust fraction-free Hermitian comparison accepting the verified H hash; compute raw and primitive degree products with exact division/content certificates and matched small controls. Retain all cap failures. Permanent matrix Git archive is still open (verified artifact and replay recipe available). Independent geometry review, quotient linearization and general genus-130 realization remain open; no standing promotion.

## Run report

GPT-6.2; exact version, effort, provider session ID and concurrency cap not exposed; peak one coordinator, zero delegates. No worker or effort control exposed. Prior run hash rh1-ff81d94ea8f923bf is not a newly computed run hash. Root AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615; goal_brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped docs and session-log AGENTS 404. #165/#168/#173/#413 merged, no open matching PR before #414. Main ACTIVE writer released. Research-kb metadata and README available; live catalog not exposed; exact KB and lead-atlas GitHub search returned empty. Local git ls-remote exit 128 DNS; rustc/gh absent. Isolated branch through authenticated connector. No merge requested.
