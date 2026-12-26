# Jacobian lead — exact relative class number execution receipt

2026-12-16 UTC. Disposition: deterministic arithmetic certificate executed successfully; interpretation as narrow norm-kernel order remains conditional on inherited arithmetic hypotheses. No Jacobian realization or exclusion, target dispatch, standing change, or merge request.

## Preflight and scope

Main head d29dade6c03edf9af84c130b61cd902e5444adee, AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, main canonical blob 969c27251551f75bcf1c494cf0d72c4b5fc42a01. PRs #165/#168/#173 and stale-writer predecessors #474/#436/#461 verified merged; sole open Jacobian search result #523, open draft head bc6d7ed7a2331e0178a0c4ca90a8d288bfe19496. Research and workspace bounded writer claims 4f763a62ae70b97e146a7f0b98947df53e8b5a2c and 2019294b1cdb640a90b9f11f65937be15b9448c9; workspace #432 prior head 54c9349d73b23b5ed85f43086f448632053bffee. Main/branch AGENTS inspected; docs and session-logs scoped AGENTS returned 404. Knowledge README 4940005baa03a770032dbb82d131a17548a83831 and research-kb sources.toml cff6583e2f50653d96f3292e4535d0e6e6f08586 retrieved. Dedicated KB/atlas interface not exposed; connected search returned recovery and historical survey, not an independent novelty certificate. Local git ls-remote exit 128 DNS failure; rustc/cargo absent from PATH. Isolated existing connected branch used, no local checkout.

## Frozen inputs and replay

Proof blob a75a7886a3c429756b35712eec777aead960fa08; source [class-number checker](2026-12-16-jacobian-class-number-check.rs) commit 7723c28192ff9f3c7113a8e21f303a2b0f5f64ca, blob 39c347a6c88f751fb4fc4968bbc6ef1742ff7e0e. Workflow at commit 394d64d84489832712fbeb56528923fe45738d64. Deterministic input: first 26 primes in increasing order starting at 1000000007, verified by trial division; first 23 reconstruction, last 3 held-out (1000000433, 1000000439, 1000000447). No RNG or seeds, no benchmark or timing comparison. Source also generates coefficients from the 130 residues and full conductor-917 weighted sums independently of the folded formulas. Two modular determinant algorithms: Gaussian elimination with row pivoting on cyclic/negacyclic multiplication matrix and Euclidean polynomial resultant recurrence. Negative signed magnitudes reconstructed with 688-bit modulus, exceeding the 651-bit sufficient bound; magnitude bounds checked. Exact division by 262 repeated 64 times, then integer multiplication. Held-out residues of both determinants and final quotient checked. Small controls: p=5 cyclotomic determinant, cyclic/negacyclic sign, singular cyclic matrix, pivot swap, primitive vs imprimitive factor. All 52 determinant cross-comparisons passed; zero censored.

Exact replay: rustc +1.85.1 --edition=2021 --test -O docs/session-logs/2026-12-16-jacobian-class-number-check.rs -o class-number ; ./class-number --exact relative_class_number_certificate --test-threads=1 --nocapture. Hosted Ubuntu 24.04, rustc 1.85.1 (4eb161250 2025-03-15), LLVM 19.1.7; workflow 5-minute job cap, 120-second compile and run caps, 524288 KiB virtual memory cap for run. [Run 49820461816](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49820461816), job 153501119378, success; build and run status 0, 1 passed, 0 failed, 0 ignored. Reported test duration 0.02s is not an isolated benchmark.

## Exact integer outputs

```
D_A = -1682954341827877615023149292599698168099098808324792746940264783086538712062447383342776978020614888515460284941049132971533097916496976257835287690615112305127217967818342400
D_T = -39592645880790834632739517939715950531305963
-D_A/262^64 = 28496379729272136525
h0 = 1128247071505617895582943540743356840380563482194685535482598575
h0_bits = 210
```

Thus under the inherited norm-image, unit-signature, Hasse unit-index, and polarized-fiber certificates the class-wide F2-polarized count is now an explicit integer expression:
N_ppav = 1128247071505617895582943540743356840380563482194685535482598575 * (146505763881528722/131) * 263^65 * 146505763881528723^64.
This is not a Jacobian count. The computation certifies the stated integer resultant ratio, not the inherited geometric or global arithmetic premises.

## Evidence custody

[Artifact 17010357864](https://github.com/isogeny-labs/lfd-summation-systems/actions/runs/49820461816/artifacts/17010357864), 2524 bytes, downloaded ZIP SHA256 7b36b95d003e0295bcf8afe60f645b5e62099441c38d22b2afc0424b9300d0b5 exactly matches service digest. Local Python zipfile.testzip() returned None, nine members, no CRC errors. Local archive head and source blob match workflow; run.log SHA256 ec19fd9e3c3556e89bdfc1e6bd4571cfec5ff583a39b43270e522d075f988e33, numerical output matches hosted log. Archived source SHA256 5cd01a2183e1b370592a62a06d43fe82e8bf06715f5f711899fb7a1bf90051aa; proof SHA256 ed24f5b778befd70175212afa03d039d7a44484089274538c3c77a0432c247ad. Workflow checked Git blobs and SHA256 of checked-out source/proof pre/post. Local independent raw source SHA256 and executable bytes not checked; binary digest reported d30c8b6ad3256ab2cb9c9406ae8bb4d91c7ee3275630a43b8ec90cee665ddcb7.

## Limits and exact next iteration

Same-coordinator implementation and two independent algorithmic checks, not independent scientific reviewer. No aggregate CI, formal proof, target theta geometry or target evaluation. Model GPT-6.2, exact build, reasoning effort, provider session ID and agent cap not exposed. No delegation or effort-control interface discovered; peak one coordinator and one hosted scientific job. Run hash rh1-ff81d94ea8f923bf recomputed with unknown version/effort. The arithmetic invariant is evaluated and archive integrity checked; do not repeat this computation absent new evidence. Next prioritize independent review of the polarized-order classification premises and a polarization-sensitive geometric discriminator, specifically an admissible theta/Abel membership or nonmembership certificate under existing containment/replay gates. General genus-130 Jacobian realization open. No merge requested.
