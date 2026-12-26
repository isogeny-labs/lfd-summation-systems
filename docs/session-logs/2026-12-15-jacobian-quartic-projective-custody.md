# Projective quartic local census: byte-custody certificate

2026-12-15 UTC; LFD-ECC2K130-JACOBIAN only; follow-up to [execution receipt](2026-12-15-jacobian-quartic-projective-execution-receipt.md). PR #523 predecessor bca759677c8250cb821a4c042ec5e25678771401. No new scientific experiment.

Downloaded actual artifact 16884922700 from run 49551799565 via authenticated GitHub artifact endpoint. Local sha256sum on downloaded ZIP: 6962a584e45e99e781788d8e2c098c1a7f92a026a36c150d432b771d42719170; size 1838 bytes; independently matches live API digest, size, execution head 4be3ad26d976040a8221c314b830960b22509412 and prior upload receipt. unzip -t passed all nine entries; unzip -l shows 1212 uncompressed bytes. build.status and run.status both 0, build.log empty; head.txt and source-blob.txt match frozen head and primary blob. run.log confirms one selected test passed, three filtered, 183600 nonsingular comparisons and 13008 singular controls, all 45 determinant panels across three presentations. toolchain.txt identifies rustc 1.85.1 (4eb161250 2025-03-15), LLVM 19.1.7, x86_64-unknown-linux-gnu. These are archived observations, not a rerun.

## Independent raw source rehash

Fetched base64 raw file contents at both execution head and predecessor; decoded bytes, not normalized text. SHA-256 implementation in connector-side JavaScript qualified by standard abc vector ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad. All six comparisons against actual archive source.sha256 pass:

| Source suffix (docs/session-logs/2026-12-15-jacobian-) | Bytes each | Git blob at both refs | SHA256 at both refs |
|---|---:|---|---|
| quartic-projective-classifier.rs | 3072 | 28d60450cf8edaeb42a3c0accfc30ff2ee38e347 | 5b5df9e759c1ed23589615744157a83294dddc7fd56822dce5ea67a51133159b |
| fixed-p-cubic-check-v3.rs | 10207 | 5f95c3d0af27691b5701492fb5a14dcf315ca64c | 00e631bca0d59213a183c081cd8f403bf5a8056254bdf7c00990cd0ab5e86170 |
| mixed-quartic-capacity-check-v2.rs | 8814 | 3eb3fe56ea7b2e1322607c89840b0674d36a0a17 | 84e6d685f67a1199328c0abeb56a8252b1001beb28eb7de4737e85f78cf23207 |

Replay archive commands: sha256sum github-actions-artifact-16884922700.zip; unzip -t github-actions-artifact-16884922700.zip; unzip -l github-actions-artifact-16884922700.zip; unzip -p github-actions-artifact-16884922700.zip source.sha256. For each source, fetch GitHub contents at both pinned refs with raw bytes, sha256sum the decoded bytes and compare to manifest. Binary.sha256 records 97881f14eee9ec107878b91c1713d3532c7fe4adeb56bc16ecac77f02a9fc9cf; actual executable is absent, so that digest cannot be independently checked.

## Scope and next action

Closes raw archive and source custody only. Independent scientific review, global missing-category coverage, aggregate CI, target tuple and Jacobian realization remain open. Next freeze larger-degree actual common-lift controls using the qualified independent classifier; retain matched direct/affine counts, both strata and all missing category labels, with explicit censor accounting and existing budget. No change to frozen source or theorem standing, no random treatment or target dispatch. Read-only archive checks before ownership claims; both research and workspace claims acquired before publication. Live main AGENTS and PR-branch AGENTS match; scoped docs instructions returned 404. Recovery #165/#168/#173 merged, #523 sole search hit for open exact lead. Dedicated KB/atlas interface not exposed; exact lead search in research-kb and crypto-autoresearcher returned no hits, workspace docs/lead-atlas.md 404, knowledge README accessible. GPT-6.2, exact version/effort/session and cap unknown, no delegation control exposed; one coordinator, no delegate. No fresh Rust; rustc absent on local PATH.
