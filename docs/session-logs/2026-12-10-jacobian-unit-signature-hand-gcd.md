# LFD-ECC2K130-JACOBIAN — explicit hand Euclidean signature certificate

2026-12-10 UTC. Exact written arithmetic certificate; not an executable Rust receipt or independent review. General genus-130 realization remains open.

## Custody and scope
Main c480975d7b83d30c0636dcdfb4b0f159aafed122 includes merged #522 (head 5a6ef0c9bbb870c234cc70f1303a27a3408e7093). Its cyclic-reduction proof blob fe90ffe275d16899500bb71ebf9d3f185cc8e9bb and Rust source blob 00a3d9f19bf1096999604580ae7cf15011ee4192 were fetched. Prior signature proof read. #165/#168/#173/#521 merged; open searches for Jacobian and exact lead empty at preflight, latest ACTIVE line released. Main AGENTS blob 16dce767a08cc83c1157f1f9f2465051ba118615, ACTIVE blob 1e2f616d4f6df346c1d81f85dfeeb5409dd9860b, goal_brief blob 3a3e94b050f1960a7ea721aea729f582f8885dfd, canonical tail and workspace #432 index read. Scoped docs and session-logs AGENTS 404. Dedicated KB/atlas unavailable; repository search used, not exhaustive. Tracking commit a9dd4692500e2751a08490402758a27d0e99e2db, PR linkage 02a02f000edda61e224e66f9958319bc283b00e3, focused #523. Local git ls-remote failed DNS (128), rustc/cargo absent on PATH and standard toolchain directories; connected branch API used. No target dispatch.

## 1. Finite certificate
Use the frozen folded support from #522, not a new treatment. The bit polynomial W is hexadecimal c16c9b2534559a30 (bit i is coefficient X^i), Q=1ffffffffffffffff. The prediction for maximal circular-unit signature rank is gcd(W,Q)=1. The following is a hand Euclidean transcript. Each row (q,r) asserts a=q*b+r over F2[X], with degree(r)<degree(b), then replace (a,b) by (b,r). q is specified by its shift exponents, not integer multiplication. All remainders are hexadecimal with leading zeros omitted.

| Shift exponents of q | r |
|---|---|
|1|7d26c9b59754cb9f|
|1|3b21084e1afc0d0e|
|1|b64d929a2acd183|
|2,1|7bdebbd516e804|
|5,4,3,0|7ce8b2cbef967|
|4,0|f88232478713|
|3|a9abe82c1ff|
|4,3|5fc2e7d971b|
|1|162e279efc9|
|2|77a79a283f|
|2,1,0|2494bf3774|
|1,0|1a1a5b71a3|
|1,0|aba52a591|
|1,0|5d4ac9f10|
|1|1130b9bb1|
|2,0|8b896a65|
|1|4194f7b|
|5,1|921bf3|
|3,0|1b8b10|
|3,2,1,0|cf203|
|1|26f16|
|2,1|19077|
|1,0|df8f|
|1|2f69|
|2,1,0|1390|
|1|849|
|1|302|
|2,1,0|147|
|1,0|cb|
|1,0|1a|
|3,0|1|

Final relation cb XOR (1a << 3) XOR 1a = 1. Thus the written certificate gives gcd(W,Q)=1, pending independent reproduction. Hand scratch arithmetic initially produced an impossible gcd divisible by X+1; Q(1)=1 excludes that. The mistaken XORs were corrected by regrouping into four-hex-digit blocks; final transcript checked by same coordinator. No automated checks of this transcript or direct rank were performed. It is independently falsifiable one row at a time. Controls: Q(1)=1, W(1)=0 (weight 28); W=0 gives gcd Q and rank one in the zero-H control; W=1 gives gcd 1. These are written controls, not runner results.

## 2. Consequence conditional on inherited certificates
The previous cyclic proof gives rank =129-deg gcd(H,Q^2). Coprimality of W and Q implies coprimality of H and Q^2, so the circular signature span has rank 129. The quadratic norm obstruction already bounds the full signature rank above by 129. Therefore the written arithmetic certificate, if reproduced, fixes delta_L=1, and exactly two principal polarizations on each represented fixed-form F2 variety under the inherited Rosati/endomorphism-order premises. The remaining exact-order-65 constituents do not require additional units if the certificate checks. This is not a claim of complete isogeny-class coverage, geometric inequivalence or Jacobian nonexistence.

## Open threads
Execute the unchanged Rust 1.85.1 checker (source blob above) and independently verify the full transcript and direct rank, preserve stdout and compiler identity, independently audit inherited positive trace form/local saturation. Then examine whether the arithmetic polarized pair becomes geometrically isomorphic over extensions; do not equate arithmetic polarization classification with Torelli membership. Cases I/III, actual geometry, global cycle and authorized containment/replay remain open. No random sampling, seed manifest or timing applicable. No aggregate CI or independent reviewer. Keep draft, no merge requested.

Run report: GPT-6.2; exact served build, effort, provider session ID and worker cap unknown/not exposed; no delegate/effort override interface found, peak one coordinator, zero delegates. Run hash not recomputed. Same-coordinator written hand arithmetic only; no Rust execution, no target dispatch.