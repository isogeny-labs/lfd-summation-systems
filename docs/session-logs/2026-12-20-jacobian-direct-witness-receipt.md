# LFD-ECC2K130-JACOBIAN — jointly consistent direct dependency projection

2026-12-20 UTC. Toolchain qualification only; no mathematical standing change.

## What was done

Live default main cd93f26c2231057957f22c4af8677aa32ce51674 and canonical main blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01 inspected. Root AGENTS.md 16dce767a08cc83c1157f1f9f2465051ba118615 identical on main and branch; docs/AGENTS, docs/session-logs/AGENTS, .github/AGENTS and .github/workflows/AGENTS 404. tools/goal_brief.py 3a3e94b050f1960a7ea721aea729f582f8885dfd read. #165/#168/#173 merged, #523 only matching open successor, head 386041c2223783cfba152d6b2e94c7081f06dcb5; previous direct receipt 1e8eb150c29785494232b0b69d0b7e22913cd11c. Workspace main 0a3cd9b0f63995fd3d8a0fab38404a9c5996ea13; AGENTS f424667ae419767404f759858daeb9c525eabc59, #432 open draft head d98d41f1f17d00ba4e2ccbb7f2414307d34bbd8e. Both ACTIVE entries released at preflight, claimed via 2ca761822815ef45c87a83bf3fa18ceec217df9e and 397e90501c986b96d71c226e2d68e7edccde4293. Theta custody note 7a79fe33ca29674af5a3462223e3b2acd8cc269f re-read; no new theta evidence. Research-KB and knowledge README read; exact lead repository searches empty; dedicated KB service not exposed. Atlas file at root 404, search found references to atlas not readable lead evidence. No novelty assertion. Git present but git ls-remote DNS failure; rustc/cargo/gh/conda not on PATH. Existing remote branches used as isolated write scopes; no local checkout.

New custody blocker: original artifacts 17335933288 and 17338467934 both returned GitHub API 404 on this run; run artifact listings both empty. Public artifact URLs inaccessible, local /mnt/data empty before new download. Both original jobs are still terminal success and complete logs were recovered; log upload SHA256s match prior receipts. This does not prove permanent deletion. The original complete Linux/noarch index bytes (hashes 8e2066a9142b6bbf2648f0195685c78e57fe6438881b4e19102ed686d8cdfc45 and be10d4482950e57bddcb335562c0de78701d88cbfe650f46cbb296fd82aae877) cannot be recovered in this run. Do not substitute a fresh index silently. The twelve committed direct shard pins remain usable; progress within that frozen projection is possible without new index reads.

Decision: seek a jointly consistent direct assignment, report all deferred external and virtual requirements explicitly, not a full transitive lock. Workflow [jacobian-conda-direct-witness.yml](https://github.com/isogeny-labs/lfd-summation-systems/blob/8cfaf76531eb5565c5f9dc86f2313b16a4d07a1b/.github/workflows/jacobian-conda-direct-witness.yml), blob da6a510fb96a11b66a5df6c33ee5cb4c26b8c7df. Same pinned Conda 26.9.4 MatchSpec, 12 frozen addresses and unchanged 524288 KiB/90 s, per-fetch 8 MB/decompression 32 MB caps; additionally 5000 search-node cap. Deterministic descending VersionOrder, build number, timestamp and filename; minimum remaining candidate count with lexical name tie-break. All chosen internal depends and constrains checked; absent external constrains do not create providers. External depends and host specs deferred, not satisfied. No RNG; Python infrastructure tooling, no scientific Rust computation.

## Executed evidence

[Run 50565463838](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50565463838), job 156025306063, terminal success at source commit 8cfaf76531eb5565c5f9dc86f2313b16a4d07a1b. 12 direct shard hash/mutation controls passed; 4 projection assertions passed: root partial acceptance, incomplete witness rejection, deliberately contradictory GMP dependency rejection, external optional constraint retention/acceptance. Search reported 12 nodes, zero prunes, 12 selected records, 27 internal requirement edges and 34 deferred entries. First selected path sufficed for the direct projection. Not a proof of complete dependency solvability.

### Exact selected record identities from producer log (metadata digests, not freshly downloaded package bytes)

| Name | Filename | SHA256 |
|---|---|---|
| gmp | gmp-6.3.0-hfd2156b_3.conda | f36c336efc874f346a53a9011f67e997f9faac505562cc18c13b6d399cfe61c7 |
| ipopt | ipopt-3.14.19-he45328a_2.conda | b8a81c003b22e7410c1f649eb35431411f53895f569728fbaef80b4df00b99f2 |
| libblas | libblas-3.11.0-12_h4a7cf45_openblas.conda | 6a6263c3d4a484dbac4ae7a8191be5f868c0574bbc7faa42b258bb59dc6d5fa2 |
| libboost | libboost-1.90.0-h7e4b7b8_6.conda | 5a9fb7bbca32c38835341e4c488f4aeef5e417475b0dd38cd81013655a4323d6 |
| libgcc | libgcc-16.2.0-ha9f2e26_8.conda | 95d27d2942f5fc6e381bfd5e3113476aa67e92a79f74c482685fb423cc114618 |
| libgfortran | libgfortran-16.2.0-h69a702a_8.conda | 9c0ced9f3957d7ca8da2990e8245ec3ef2284f52e8ee8390736f0a5a838c4617 |
| libgfortran5 | libgfortran5-16.2.0-h6b99dfc_8.conda | e9a8cc72a0e8db37333c02db10a883b050d92e02b008b2902c1dcca2276048c1 |
| libstdcxx | libstdcxx-16.2.0-h934c35e_8.conda | c5b1574a8f1a09ef5bd949726861969e096cd6196e28bb423776156c4dc2a399 |
| libzlib | libzlib-1.3.2-hc0fcb76_4.conda | 0b0ff174da9faea7d76cbb844cc6bc566a1bb2ab7a03d1d4d2959ea984d247c3 |
| mpfr | mpfr-4.2.2-ha2cb11d_1.conda | 0be79ef2ee536e0c5d3ddb4a52bbae9f26d08560623299f33db2f4c4a17c525a |
| scip | scip-10.0.3-h311443d_0.conda | 4d93e0677e8c13304d8d624223b1644dd42b3e985f140e29962da6eea39f8961 |
| tbb | tbb-2023.2.0-haa8c3ee_0.conda | 5f95cb083354fbd84da9a6e80413bd00a36981487c70a0adefd64bc583f327ce |

### Deferred requirements (all 34, including duplicate-origin conditions)

| Origin | Kind | Effective spec |
|---|---|---|
| scip | depends | `__glibc >=2.17,<3.0.a0` |
| mpfr | depends | `__glibc >=2.17,<3.0.a0` |
| ipopt | depends | `__glibc >=2.17,<3.0.a0` |
| ipopt | depends | `ampl-asl >=1.0.0,<1.0.1.0a0` |
| ipopt | depends | `liblapack >=3.9.0,<4.0a0` |
| ipopt | depends | `libspral >=2025.9.18,<2025.9.19.0a0` |
| ipopt | depends | `mumps-seq >=5.8.2,<5.8.3.0a0` |
| libzlib | depends | `__glibc >=2.17,<3.0.a0` |
| libzlib | constrains | `zlib 1.3.2 *_4` |
| gmp | depends | `__glibc >=2.17,<3.0.a0` |
| libboost | depends | `__glibc >=2.17,<3.0.a0` |
| libboost | depends | `bzip2 >=1.0.8,<2.0a0` |
| libboost | depends | `icu >=79.1,<80.0a0` |
| libboost | depends | `liblzma >=5.8.3,<6.0a0` |
| libboost | depends | `zstd >=1.6.0,<1.7.0a0` |
| libboost | constrains | `boost-cpp <0.0a0` |
| tbb | depends | `__glibc >=2.17,<3.0.a0` |
| tbb | depends | `libhwloc >=2.15.0,<2.15.1.0a0` |
| tbb | depends | `tcm 1.6.0 haa8c3ee_0` |
| libgcc | depends | `__glibc >=2.17,<3.0.a0` |
| libgcc | depends | `_openmp_mutex >=4.5` |
| libgcc | constrains | `libgcc-ng ==16.2.0=*_8` |
| libgcc | constrains | `libgomp 16.2.0 he0feb66_8` |
| libstdcxx | depends | `__glibc >=2.17,<3.0.a0` |
| libstdcxx | constrains | `libstdcxx-ng ==16.2.0=*_8` |
| libgfortran5 | depends | `__glibc >=2.17,<3.0.a0` |
| libgfortran | constrains | `libgfortran-ng ==16.2.0=*_8` |
| libblas | depends | `libopenblas >=0.3.34,<0.3.35.0a0` |
| libblas | depends | `libopenblas >=0.3.34,<1.0a0` |
| libblas | constrains | `blas 2.312   openblas` |
| libblas | constrains | `libcblas   3.11.0   12*_openblas` |
| libblas | constrains | `liblapack  3.11.0   12*_openblas` |
| libblas | constrains | `liblapacke 3.11.0   12*_openblas` |
| libblas | constrains | `mkl <2027` |

13 nonvirtual mandatory edges over 12 unique names, 10 virtual glibc edges, 11 conditional constraint edges. Notably ipopt requires liblapack, so the libblas conditional OpenBLAS build constraint on liblapack must be enforced in the next stage; libgcc's libgomp constraint becomes active if libgomp is selected through the OpenMP mutex. Distinguish mandatory names from optional providers.

Artifact [17341096479](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/50565463838/artifacts/17341096479), 253844 bytes, ZIP SHA256 1d5fa839c3c52a8427ceaa397860dd57774b8a9a376ab71567498ee785fac876 matches upload log, service and local file. 45/45 unique ZIP member CRCs passed; head.txt exact source SHA, inspect.status 0, stderr empty. direct-witness.json SHA256 59fdbd39f76418e0de5060dbc47e1975f0c730f37be1cc6d994bde4f58cf2884 matches log and local. Local Python 3.13.5/msgpack 1.1.2/zstd CLI 1.5.7 under ulimit -v 524288 and timeout 90: rehashed each of 12 compressed members against frozen projection, decoded with zstd -dc --memory=64MB, reconstructed full active maps excluding removed, compared selected records and 11 root candidate memberships, and independently reconstructed internal/external edge partition by package names. All passed. This replay does not independently implement Conda MatchSpec version semantics. Preserve the selected filenames, hashes and deferred specs here in durable git, because artifact availability is not guaranteed.

## Open threads

Recover the exact old index bytes through an authorized backup or exact digest-matching retrieval, then acquire shards for the 12 mandatory deferred names and follow transitive closure under unchanged caps. If old indexes cannot be recovered, explicitly document and preregister a separate new snapshot treatment with exact root identity, full fresh direct revalidation and cross-snapshot differences; do not pass off as old snapshot. Preserve active effective constraints and backtrack as needed. No full lock, host qualification, package archive verification for all selected dependencies, install, actual exact-mode execution, target solve, independent scientific review or new exclusion. Exact readback and authenticated root/VIPR gate remains before target. SCIP exact mode documentation https://www.scipopt.org/doc-10.0.3/html/FAQ.php requires enabling before reading problem and addresses presolve/certificate scope. General realization open; 415 conditional / 170 unresolved / zero solver-certified.

## Run report

GPT-6.2, exact served build/effort/provider session unknown; run hash rh1-ff81d94ea8f923bf per existing unknown-field schema; concurrency cap unknown, no effort override or delegation interface exposed, peak one coordinator and one sequential hosted job. No scientific Rust computation, RNG, timing claim, independent review, aggregate CI or full workspace validator. Keep both drafts open and preserve existing oversized PR bodies; append run report in comment; body update remains a gap.
