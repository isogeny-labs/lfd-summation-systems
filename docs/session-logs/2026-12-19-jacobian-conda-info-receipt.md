# LFD-ECC2K130-JACOBIAN: pinned package metadata receipt

2026-12-19 UTC. Executed non-scientific toolchain custody qualification, no mathematical exclusion.

## What was done

Re-read main (base c480975d7b83d30c0636dcdfb4b0f159aafed122), #523 open draft head 1715d59ecd4fe388bb461dcc8ed24baf85bff157 and #432 open draft head 6636cb6751a93a7650acb1d2073159b9c2c804b3 (workspace base 1c1166fd3a1bad5e3e086aca791dfe57375112e3), canonical files, latest custody receipt, AGENTS.md and goal_brief.py. #165/#168/#173 merged; sole matching open PR #523. Scoped instructions under docs, docs/session-logs, .github, .github/workflows and workspace docs/results returned 404. Both matching ACTIVE lines were released, claimed on existing dedicated branches at 9436820eff1abe12a3a19557332890dc93f2f2f8 and 7019f34b67258f1b1a39d55dcb253a4c687738ae. Dedicated research-KB/lead-atlas tools absent; research-kb README accessible, crypto-autoresearcher README UTF-8 decode 400; no new readable atlas evidence. Local git ls-remote and curl failed DNS (curl 6); zstd available, rustc/conda/micromamba/pixi/gh absent. Public Prefix metadata and SCIP 10.0.3 FAQ read (https://prefix.dev/channels/conda-forge/packages/scip and https://scipopt.org/doc-10.0.3/html/FAQ.php).

Question: does the hash-pinned SCIP package itself record the exact SoPlex build previously acquired, rather than merely a matching suite version? Success: two pinned package byte digests and sizes, CRC-clean ZIPs, unique info archive, checked package identity and recipe presence, inspect embedded host pins and direct runtime requirements. No installation or execution of package code. One sequential hosted worker under existing 524288 KiB virtual memory / 90 s cap, 20 s per HTTP fetch, 25 MB per package, 64 MB aggregate declared info tar member budget per package. Python used only for acquisition/metadata, not scientific computation; deterministic, no seed.

Workflow .github/workflows/jacobian-conda-info-qualification.yml at a948960a013f2e2ca15aff6095e6c790fde3a43d, checkout 3d3c42e5aac5ba805825da76410c181273ba90b1 and upload cf430e030ddbb5b0abf93d22962f4752f3646cd9. [Run 50536371446](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50536371446), job 155934093327, completed success. Both byte SHA256/size pins and ZIP CRC checks passed. Six named metadata members retained for each package. Recipe YAML and build.sh digests match across both packages:
- recipe.yaml 2c4edebf677902d29e85a45392b44169f0ecc95d89fb6df62997b6e0277b936c
- build.sh 28d8ed24ceeea6a2082e18c5c9bbd6af2b6d3b5b0e7e433b193d913f0b015c6f
- suite source archive SHA256 declared b6af618adc62c2f945a531f28eaf65f152a201913fa261000a5b711d5968aa85; not fetched or compared to upstream git trees.
- SCIP hash_input.json 7aaf03928db6e95b2a83998d7166c13da6edfa8563b7dd5ea765e7a5258da75a explicitly records soplex = "8.0.3 he2d2783_0", libpapilo_static = "3.0.1 h49437bd_0", zimpl = "3.7.1 h00856d5_0". Recipe calls exact pin_subpackage for SoPlex and notes static linking; build.sh requests GMP for SCIP and GMP/Boost/MPFR for SoPlex.
- SCIP index.json cd2f191f0600995d29578e35ef6d3fc86d828e4f0ac6ec3238b544efb2171dea declares 12 direct requirements: __glibc >=2.17,<3.0.a0; libgcc >=14; libstdcxx >=14; libgfortran5 >=14.3.0; libgfortran; libzlib >=1.3.2,<2.0a0; tbb >=2023.0.0; gmp >=6.3.0,<7.0a0; libblas >=3.9.0,<4.0a0; ipopt >=3.14.19,<3.14.20.0a0; libboost >=1.90.0,<1.91.0a0; mpfr >=4.2.2,<5.0a0.
- SoPlex index.json bca153f1d60c988f12c8cbc9960e78b68451a66b316a1cd9c173420ff7c12bdb additionally declares libpapilo-static ==3.0.1 h49437bd_0 and libboost-devel ==1.90.0 hfcd1e18_1 (11 direct requirements total).

Artifact 17329152039, 55644 bytes, SHA256 af7d6e449212a78b78e88cae1c1d2479e8cb712056c631e9034d04f9e33f9007 agrees between service and upload log, artifact ZIP not independently downloaded. Package archives were CRC-checked inside the job, unlike the separate result artifact. This authenticates package-contained declared host build identity, not actual static object provenance or signed build attestation. Runtime requirements are ranges, not a transitive lock. No package installed, binary header/readback or solver execution, target dispatch or exclusion.

## Open threads

Freeze an explicit linux-64 runtime dependency solution (including exact filenames, digests and virtual host constraints) under unchanged resource ceilings; inspect static-engine payload and source archive correspondence if attainable. Do not infer binary behavior from recipe metadata. Then actual exact mode before read, signed-integer/2^53 boundary controls, authenticated transformed root and same-byte independent VIPR verification. 415 conditional exclusions, 170 unresolved, zero solver-certified; general realization open, standing unchanged.

## Run report

GPT-6.2; exact build, effort, provider session ID, concurrency cap unavailable; no delegation or effort override exposed, peak one coordinator and one sequential hosted job. Run hash not recomputed. Live PR/source checks, pinned byte/ZIP and selected metadata inspection executed; no independent scientific review, full workspace validator or aggregate CI. No merge requested.
