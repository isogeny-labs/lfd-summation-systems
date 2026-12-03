# Valuation-aware carry pruning clears the frozen modulo-eight graph gate

Lead: `LFD-ECC2K130-NONGALOIS-COVER` only. Initial tracking PR: #335. Substantive publication: [PR #340](https://github.com/isogeny-labs/lfd-summation-systems/pull/340). Scientific predecessors: #323/#327 for the frozen source, #332 for the raw census, and #334 for its disposition and odd-core condition.

**Standing: exact-checked for the finite, deterministic preflight below.** The general pruning statements have written proofs and independent assistant reviews, not a Lean/kernel certificate or a novelty claim. The independent signed numerator and the broader cover/transfer lead remain open.

## Result and scope

All four cases censored by the predecessor's raw-graph construction now complete under a separately versioned residue-class enumeration. The precision-three full case has 64,306,861 raw edges. The new filter allocates 1,994,229 edges, a 96.8989% reduction in edge count. Of these, 394,486 edges on 19,500 vertices belong to directed cycles. The original 64-million-edge graph is never materialized.

This is an exact reduction of a finite support computation. It is not a measured runtime speedup, a high-degree trace computation, or an independently recovered signed factor. The retained graph conservatively preserves every positive-power trace modulo the selected precision; it can retain edges whose closed walks cancel or cannot be realized from an abstract residue path.

The frozen application is the order-31 primitive-factor control on the quintic construction, not an order-131 target construction. Its independent negative signed numerator still requires the additional work described in [the signed-Euler report](../sign-order31-signed-euler-20261202/REPORT.md). The genus-30 relative numerator has degree 60; a small trace prefix cannot determine its required factor by itself.

## Exact filter

Fix `k=2` or `3` for execution, and put `q=2^(k-1)`. The mathematical argument applies to any `k>=2`. Let

\[
G=\prod_{j\in J} f_j^{2^{k-1}}\pmod{2^k},\qquad
M_{c,d}=G_{2d-c}.
\]

Use coefficients after multiplication and cancellation modulo `2^k`. The carry states lie in the coordinate hull of the nonzero exponent support. A zero polynomial is a separate exact zero case.

Project carries coordinatewise modulo `q`. The abstract edge from residues `a` to `b` has cost

\[
w_{a,b}=\min\{v_2(G_e): e\equiv 2b-a\pmod q\}.
\]

The minimum is over actual nonzero coefficients. Coefficients are not added in the quotient: doing so could remove a cheap projected path through cancellation and invalidate the lower bound. Fixed coordinates of the carry box are suppressed without changing their fixed values.

Let `D(b,a)` be the shortest nonnegative return cost in this residue graph, saturated at `k`; allow the empty path when `a=b`. Retain a real edge `c->d` of actual cost `v` precisely when

\[
\boxed{v+D(d\bmod q,c\bmod q)<k.}
\]

Every real return path projects to an abstract path of no greater cost. If the inequality fails, every closed walk containing that edge has coefficient valuation at least `k`. Each such walk term was already zero modulo `2^k`. Deleting all failing edges simultaneously therefore preserves every diagonal entry of every positive matrix power, and hence every trace. Unrealizable residue paths can cause extra edges to be retained; they cannot cause a false deletion.

The census avoids the old state-by-support Cartesian product. For each exponent `e`, it enumerates parity-compatible source classes modulo `2q`. This extra factor of two is required to determine `((c+e)/2) mod q`. Within a class, the decision is constant. A product of interval counts gives the exact number of actual sources. Every actual edge is represented once, and its integral destination remains in the hull because it is the midpoint of its source and digit exponent.

The filtered graph is then analyzed by strongly connected components. An edge outside a directed cycle cannot contribute to a positive-power trace. The CSV reports the resulting cyclic counts; it does not claim that the implementation stores only those cyclic edges.

## Stronger bound for mixed-valuation walks

The predecessor established that a coefficient of valuation `v` has exponent vector divisible by `2^(k-1-v)`. Set `K=k-1` and define

\[
s(c)=\max\{0,K-\min_i v_2(c_i)\},\qquad v_2(0)=\infty.
\]

The odd core is the sublattice where `s(c)=0`. Every edge `c->d` of cost `v` satisfies

\[
v\ge \mathbf 1_{s(d)>0}+s(c)-s(d).
\]

If `v<s(c)`, the digit is more divisible by two than the least-divisible source coordinate, so division by two increases the deficiency by one. Otherwise the inequality follows directly. Summing along a closed walk cancels the potential terms. Thus

\[
\boxed{\text{noncore positions, with multiplicity}\le\text{total edge valuation}.}
\]

Any walk whose individual weight survives modulo `2^k` visits noncore states at most `k-1` times. In particular, a surviving closed walk of length at least `k` visits the odd core. If `N` is the noncore principal block, the same inequality on open paths gives

\[
N^{2k-2}=0\pmod{2^k},\qquad
\operatorname{tr}(N^m)=0\pmod{2^k}\quad(m\ge k).
\]

These facts do not permit deleting noncore states wholesale. For `G=(1+x)^2 mod 4`, the noncore loop has weight two and changes the first trace. Core/noncore excursions must be retained. Also, nilpotence over this nonreduced coefficient ring does not imply `det(I-TN)=1`: `N=[2] mod 4` is a counterexample. Full proofs and endpoint details are in [math-review.md](reviews/math-review.md) and [proof-redteam.md](reviews/proof-redteam.md).

## Frozen census

The input panel is unchanged: precisions `k=2,3`, all 16 zero-coordinate masks, and all eight subsets of the three fixed equations, giving 256 rows. Integer lifts use coefficient one; restriction precedes powering; coefficients are reduced after every multiplication. There is no random sampling or seed.

| Precision | Successful nonzero rows | Exact zero rows | New censored rows | Previously censored rows now completed |
|---|---:|---:|---:|---:|
| Modulo 4 (`k=2`) | 106 | 22 | 0 | 0 |
| Modulo 8 (`k=3`) | 106 | 22 | 0 | 4 |

All four previously censored cases are retained explicitly as `baseline_status=graph_cap` in [valuation-census.csv](valuation-census.csv):

| `k, zero_mask, subset` | Original raw edges | Filtered allocated edges | Filtered cyclic vertices | Filtered cyclic edges | Tracked graph visits |
|---|---:|---:|---:|---:|---:|
| `3,0,5` | 3,841,720 | 117,065 | 2,362 | 16,782 | 4,394,566 |
| `3,0,6` | 1,800,818 | 80,316 | 2,347 | 16,474 | 6,893,917 |
| `3,0,7` | 64,306,861 | 1,994,229 | 19,500 | 394,486 | 18,197,959 |
| `3,8,7` | 5,204,798 | 487,456 | 8,570 | 221,304 | 2,927,649 |

For the modulo-four full case, 940,528 raw edges become 231,726 filtered edges and 35,893 cyclic filtered edges. The predecessor measured 103,370 cyclic raw edges for that case. Both full cases have an odd-coefficient cyclic core with 395 vertices and 2,272 edges; this core is not the whole weighted trace operator.

For every predecessor row, the executable verifies keys, polynomial support, state-box size, exact raw edge count, and raw CSR payload. For the 208 formerly uncensored nonzero rows, it also checks that filtered cyclic counts do not exceed the measured raw cyclic counts. These are metadata and support-monotonicity checks, not large-matrix trace evaluations.

## Resource accounting

The numerical limits remain 200,000 actual states, 2,000,000 allocated graph edges, and 20,000,000 tracked graph visits per row. Polynomial multiplication independently retains its 20,000,000 input-pair limit per multiplication. Each test executable and complete census executable is bounded by a 90-second timeout.

The old `states * support` cap was a bound for its exhaustive enumeration. The new implementation uses residue classes and charges the visits it actually performs; it does not claim that the original Cartesian-product cap now passes. The immutable predecessor classification remains in the output. This is an explicit change of enumeration, not a relaxation of the frozen raw instrument.

The graph counter includes quotient digit insertions, quotient vertex pairs, Floyd inner visits, exponent/class inspections, generated edges in both CSR passes, and SCC vertex/edge visits. It also includes construction of the odd core. It excludes polynomial construction, allocation/zeroing, metadata and hull scans, prefix sums, stack bookkeeping, I/O, and coordinate arithmetic within a charged visit. It is a defined combinatorial-visit counter, not a complete instruction count or a wall-time benchmark.

The largest case retains only 5,771 edges of headroom below the two-million-edge limit. Its graph work has 1,802,041 visits of headroom. The forward/reverse CSR arrays plus one coefficient byte per forward edge occupy 20,143,933 bytes (about 19.21 MiB). This excludes class records, degree/cursor arrays, SCC scratch, allocation capacity, and other process memory; it is not an RSS measurement. The old raw CSR payload was 516,650,760 bytes before coefficient storage. No inference about higher precision follows from the present margin.

## Executed validation and corrected failures

Pinned toolchain: `rustc 1.90.0 (1159e78c4 2025-09-14)`, `x86_64-unknown-linux-gnu`. Scientific code is dependency-free Rust, compiled with edition 2021, `-O -C overflow-checks=yes -D warnings`.

- The predecessor's five tests pass. Its complete 256-row output is regenerated and matches the archived CSV byte for byte.
- The new instrument's seven tests pass. They include small dense trace comparisons, shifted and two-dimensional classes, positive-cost off-core loops/excursions, cancellation, exact odd-core support controls, and resource guards.
- The independent review oracle's three tests pass on 2,626 cases, including four empty polynomials. The 2,622 nonempty cases produce 20,976 exact trace comparisons through lengths one to eight. Original matrices are rebuilt independently from `e=2d-c`, and every removed nonzero edge is checked against exact shortest returns in the full small matrix. The oracle examines 26,195 original edges and 16,708 retained edges.
- The coordinator independently compiles and executes the final source and reproduces the worker's complete CSV byte for byte. Final source formatting passes pinned `rustfmt`.
- Three independent assistant reviews cover the proof, implementation, and a separate mathematical red-team. This is not a human review or formal proof certification.

The implementation review caught a reporting defect: an odd-core cap would render unavailable core counts as zero. It now renders `NA`, with a targeted regression distinguishing unknown from exact zero. No frozen panel row took that failing path. An initial coordinator invocation omitted the required baseline argument and exited 101 before producing rows; the corrected invocation is in the verifier. An initial formatting check also failed before applying pinned rustfmt. These attempts are preserved in [validation/attempts.json](validation/attempts.json).

Key SHA-256 identities:

| Artifact | SHA-256 |
|---|---|
| Frozen predecessor source | `86691a3c0eeb1c7858a01e95ed81d19fc5a68a28d4dc344dec18d61afb2366fd` |
| Baseline CSV | `78345f4894950cc9b345511395991a490b07cf3e3cbab4e22ad3718246e217a8` |
| Final new source | `2ffb2314d437d36d5edbc7d8b8bc1c6d2264865240006dbaa8a74b8f755b80eb` |
| New complete CSV | `61b8aea2c96e757a5a7492702714e128f2f9b3ee13a82d1333e1a866dc519ae8` |
| Independent oracle | `0a9fe227aee7c7a7ee998abac4ae735a799db583038597526c7016deab497be1` |

From the repository root:

```sh
rustup toolchain install 1.90.0 --profile minimal --no-self-update
bash research/ecc2k130-nongalois-followup/sign-order31-valuation-preflight-20261202/verify.sh /tmp/ecc2k130-valuation-replay
```

The verifier checks the manifest hashes, runs all 15 tests, and reproduces both frozen CSVs. The same command is added to the existing CI workflow. Remote CI state must be read at the published head; local validation and a PR merge are not substitutes for that state.

## Disposition and exact next iteration

The bounded modulo-four/modulo-eight graph-materialization obstacle is cleared for this 256-row fixture. The conservative filter and noncore bound support a next, separately bounded question: can the finite noncore resolvent (`N^2=0 mod 4`, `N^4=0 mod 8`) produce a small core/excursion transfer operator without uncontrolled fill-in? Preserve the nonconstant determinant contribution and validate the resulting identities against dense small controls before using them for high-degree coefficients.

Higher precisions four through six are not screened here. No high-degree frozen traces, independent negative factor, full symmetric lift, frozen Weil match, target action, evaluatable map, relation yield, or whole-method cost is obtained. Preserve the affine exclusion from #84, the alternative-complement constraints from #159, and the sign-endpoint/slack conclusions from #176.

## Run report and custody

The runtime declares the coordinator as GPT-6 Astra Pro; its exact served model ID/version and root reasoning-effort setting are not exposed. The initial three workers inherit that setting, which is not independently verified. A separate proof reviewer was explicitly configured as `gpt-6.2-astra` with `ultra` effort. The exposed concurrency allowance is four active agents including the coordinator; peak simultaneous use was four. Four distinct subagent tasks contributed across the iteration, with one replacement after the first mathematical reviewer completed. No paid compute or performance timing run occurred.

The coordinator is `/root`; a unique runtime session ID is unavailable. Toolchain and deterministic input pins are in [MANIFEST.json](MANIFEST.json). The admission base was `ba16807ad249a68d7432c702e9816eeaf4f30f80`. The raw baseline was imported from #332 at `d21712a2076e5e11eff93133c793ebf7c9bdd60c`; the latest prior scientific checkpoint was #334 at `580c14e3954587710722b8f037f798f40492b7f3`. Root AGENTS blob `16dce767a08cc83c1157f1f9f2465051ba118615` was read; no scoped AGENTS existed in the source tree. KB/atlas availability and the existing workspace index were independently reconciled in the implementation review.

The initial tracking PR #335 was externally merged as `7b580498ae146b90a1984139026df2b6f043e478` before substantive artifacts were ready. Tracking successor #339 was also externally merged before its substantive commit. These administrative merges are not delivery of this iteration's evidence. A focused successor publishes the complete directory, CI hook, session record and task disposition. Direct git push lacked HTTPS credentials; the authenticated GitHub connector is the authorized publication path. The bounded writer is released on substantive publication, while the broader lead remains open.
