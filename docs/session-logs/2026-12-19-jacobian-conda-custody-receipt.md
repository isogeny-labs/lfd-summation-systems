# LFD-ECC2K130-JACOBIAN: bounded prebuilt package custody receipt

2026-12-19 UTC. New executed package-byte custody evidence only, no solver execution or mathematical exclusion.

## What was done

Reconciled #523 (open draft, research/jacobian-signature-receipt-20261210, prior head f1df3f0a3cda44647cdea7c5551db66940e397d4) and workspace #432 (open draft, prior head a8c7dce5f8d181695d82e17cffea295067984e60). #168 and #173 merged; sole matching open draft #523. Base SHAs reported c480975d7b83d30c0636dcdfb4b0f159aafed122 and 1c1166fd3a1bad5e3e086aca791dfe57375112e3. Current AGENTS.md (blob 16dce767a08cc83c1157f1f9f2465051ba118615), goal_brief.py, main and draft canonical sources, prior package gate and ACTIVE read; scoped docs/AGENTS.md, docs/session-logs/AGENTS.md, workspace docs/results/AGENTS.md 404. Existing writer released; tracking claims 0b1e20c8816e599cb1145945a3d285bd7428675b and 42b5e21002378eac9ce71f4b9c2226106a9bc337. Dedicated KB/atlas tools not exposed; research-kb README read, crypto-autoresearcher README UTF-8 decode 400; earlier atlas custody remains unresolved, not a novelty result. Local git ls-remote DNS failure, curl prefix.dev DNS failure (6), no local checkout or rustc/conda/micromamba/pixi/gh on PATH. Public package listing and documented unauthenticated variant GraphQL endpoint checked (https://prefix.dev/docs/prefix/graphql_api). Public binary download and variant page unavailable through web retrieval.

Source-pinned workflow .github/workflows/jacobian-conda-custody-qualification.yml at 3374197473ad0fe87499ca5ff0bb65b648f02614, checkout 3d3c42e5aac5ba805825da76410c181273ba90b1, upload-artifact cf430e030ddbb5b0abf93d22962f4752f3646cd9. Single sequential worker, acquisition subprocess 524288 KiB address-space and 90s timeout, 20s per HTTP request, 25 MB per package, HTTPS-only. The Python orchestration is non-scientific byte acquisition/hash verification; no new scientific computation, no RNG. No package installation, extraction or code execution. Package binaries deleted after hashing.

[Run 50530370886](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50530370886), job 155915289013 completed success, source checkout SHA verified in log. Observed package bytes matched both public metadata SHA256 values and the Prefix size:

| Linux-64 filename | Exact bytes | SHA256 |
|---|---:|---|
| scip-10.0.3-h311443d_0.conda | 16232388 | 4d93e0677e8c13304d8d624223b1644dd42b3e985f140e29962da6eea39f8961 |
| soplex-8.0.3-he2d2783_0.conda | 9963276 | 05424dec0261f2036e021cf0d7c900bb7928b324dbffed89e7f72949fa5a5c0f |

Both logs explicitly show metadata_agreement=true and download_verified=true. Artifact 17326063524 (6801 bytes), SHA256 6f1f19259b5b87b2083f09dbce2c784433f3908275978e0da7a6677670ec9fb7 agrees with service and upload log; ZIP contents not independently checked. These are content-integrity pins, not cryptographically independent publisher attestations: Prefix may mirror Anaconda metadata. No host/runtime lock, authenticated embedded SoPlex identity, source attestation or exact executable obtained. Earlier source audit remains binding. Preserve the prior signed precision-boundary controls unmodified.

## Open threads

Reacquire exact pinned bytes in the authorized bounded environment, inspect info/ recipe metadata and host build dependency pins without running package code; recover explicit transitive runtime lock and verify byte digests and available provenance. Confirm static embedded LP engine and exact runtime before actual signed controls and same-byte root/VIPR verification. No target dispatch until qualified. 415 conditional exclusions, 170 unresolved, zero solver-certified. General realization open, standing unchanged.

## Run report

Model GPT-6.2; exact build, thinking level, provider session ID and concurrency cap not exposed; no delegation or effort override available. Peak one coordinator and one hosted sequential job. Run hash not recomputed (exact model version unavailable). Checks: live source/PR reads, ownership claim, local DNS failure probes, bounded hosted download and exact hash/size checks, workflow/job logs and artifact digest agreement. No independent scientific review, aggregate CI or full workspace validation. No merge requested.
