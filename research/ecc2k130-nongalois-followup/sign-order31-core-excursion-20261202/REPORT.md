# Finite core/excursion transfer: exact degree truncation and a separate fill-in gate

Lead: LFD-ECC2K130-NONGALOIS-COVER only. Predecessor #340 (head 8f985700a96773ca4e355617a164fb4ca3c323f6, merged 766b4046d34d81fd9f9def8138d8e796d5220ad8). Tracking #345 merged externally before evidence (8e85ca98f59f2c32262561857dd82d143ddf47c8); this substantive successor is #347. Standing: **proposal / written proof, not independently reviewed or Rust-replayed**. No high-degree trace or factor is computed.

## 1. Stronger truncation than noncore nilpotence alone

Work over R=Z/(2^k), with the exact carry matrix M of #340, rows as sources, and block order core/noncore:

    M = [ A B ]
        [ C N ].

Here the core is the full deficiency-zero sublattice intersected with retained vertices, NOT merely the 395 vertices cyclic using odd edges. Use #340's edge inequality v >= 1_{s(destination)>0}+s(source)-s(destination). Sum along a core-to-core path with j intermediate noncore positions and no internal core visit. Both endpoint deficiencies vanish; thus each such product has valuation at least j. Consequently

    E_j = B N^(j-1) C is divisible by 2^j, j>=1;
    E_j = 0 in R for j>=k.

This is stronger than truncating only via N^(2k-2)=0. It follows termwise, so cancellation cannot invalidate it. Empty core or empty noncore blocks use the usual zero-size matrix conventions.

The inverse of I-tN exists polynomially by #340's nilpotence. Block elimination over R[t] (commutative ring; no division by integers or nonunits) gives

    det(I-tM) = D_N(t) det(S(t)),
    D_N(t) = det(I-tN),
    S(t) = I-tA - sum_{j=1}^{k-1} t^(j+1) E_j.

Thus mod 4 only BC is needed, not BNC. Mod 8 only BC and BNC are needed, not BN^2C or BN^3C, even though the nilpotence bound alone allows those terms. All statements refer to the frozen coefficient convention, not arbitrary blocks over R.

## 2. Nonconstant determinant correction has bounded degree

A term of the principal-minor expansion of det(I-tN) in degree d is a product of directed cycles using exactly d noncore vertices, counted once each. The potential telescopes on each cycle, so each term has valuation >=d. Therefore deg D_N <= k-1 modulo 2^k and its degree-d coefficient is divisible by 2^d. No division by d is used. In particular:

    mod 4: D_N = 1 - t sum_i N_ii.
    mod 8: D_N = 1 - t sum_i N_ii
                  + t^2 sum_{i<j}(N_ii N_jj - N_ij N_ji).

The diagonal-pair sum may be accumulated by a running prefix sum of diagonal values. Reciprocal pairs can be charged to a sorted edge lookup or matched CSR traversal, once per unordered pair. This avoids division by 2, which is invalid in R. Nilpotence does not mean D_N=1. A related bound: deg det S <= c+k-1 for c core vertices, since in a determinant product selecting a degree-(j+1) excursion costs valuation >=j, and its extra degree is exactly j. This bound is not a claim that determinant evaluation is cheap.

Both #340 return-cost deletions and removal of edges outside directed cycles preserve the determinant, not only traces: a principal-minor permutation consists of directed cycles, and a term containing a deleted edge either has no cycle or has valuation >=k on one cycle. This justifies using cyclic filtered support for the determinant and the Schur computation. Recompute blocks on that support, not the odd-edge graph. Isolated vertices removed have unit determinant factor.

If later using traces, the formal identity -t D'(t)/D(t)=sum_{m>=1} tr(M^m)t^m holds over R by formal inversion with constant term 1 (Jacobi formula/adjugate). Do not infer determinant coefficients from traces by dividing by nonunits. No such high-degree trace evaluation is admitted here.

## 3. Hand controls (exact modular algebra, no execution)

* Coupled control: mod 8, take A=[1], B=[1], C=[2], N=[2], deficiencies 0,1. The four edge inequalities hold. Direct determinant is (1-t)(1-2t)-2t^2=1-3t. Schur is 1-t-2t^2-4t^3 and correction 1-2t. Multiplication gives 1-3t+8t^4=1-3t mod 8. Both terms matter: dropping BNC produces a spurious +4t^3, dropping D_N changes the linear term. Reducing this same control mod 4 leaves only BC and gives the same direct determinant mod 4.
* Pure noncore control: N=diag(2,2) with both deficiencies 1 mod 8, empty core. N^3=0, but D_N=1-4t+4t^2. Replacing the determinant by 1 or truncating it at degree one fails. With N=[[2,2],[2,2]], both diagonal product and reciprocal term equal 4, canceling the quadratic correction; a diagonal-only computation fails. These are algebraic block controls, not claims that these matrices are realized by the frozen digit polynomial.
* Pure core and empty matrices give S=I-tA and D_N=1. Censoring a cap failure must not be reported as a zero coefficient.

## 4. Feasibility: distinguish storage from construction work

Read the merged #340 valuation-census.csv (blob retrieved on main, SHA256 recorded by predecessor 61b8aea2c96e757a5a7492702714e128f2f9b3ee13a82d1333e1a866dc519ae8). Metadata arithmetic across its 256 rows: maximum full core-state count is 1080, maximum of core_states^2+filtered_cyclic_edges is 1,560,886 in row (k,mask,subset)=(3,0,7). Here 1080^2=1,166,400 and cyclic edge count=394,486; the mod-four full case gives 1,202,293. These are slot-count upper bounds, not measured RSS, actual fill, or proof that the old edge-allocation cap accepts a new instrument. A packed core pair slot containing the A, E1, E2 coefficients would use three bytes before metadata at k=3 (3,499,200 payload bytes at 1080^2). Three separate dense coefficient arrays interpreted as graph edges would exceed the two-million-edge limit; do not do that. The old full CSR has 1,994,229 edges and cannot coexist with all dense pair slots under a combined two-million-slot limit. A separate phase must compact to cyclic support and release raw CSR and charge live allocation explicitly before filling the core pairs. If compaction itself would exceed cap, censor or stream/reuse storage; no implicit relaxation.

Construction cost is not bounded by these slot counts. Define b_i as the number of retained core->noncore i edges and c_i the number of retained noncore i->core edges. The number of candidate products for E1 is

    W1 = sum_i b_i c_i,

and for E2

    W2 = sum_{(i,j) in supp N} b_i c_j.

For k=2 omit W2; for k=3 count it before any enumeration. A tighter exact candidate count uses degree histograms b_i[u], c_i[w], coefficient valuation v_ij, and restricts u+w<k (E1) or u+v_ij+w<k (E2). Every enumerated surviving path contributes once, with modular accumulation into its core pair. It is necessary to charge scanning, histogram construction, pair enumeration, determinant correction and allocation/compaction separately, with checked arithmetic and early saturation at the remaining budget. No enumeration is required to compute the histogram upper bound; if that bound fails, retain censored status (not a mathematical obstruction).

Frozen #340 per-row graph limit is 20,000,000 logical visits; its largest row already used 18,197,959, leaving only 1,802,041 under cumulative accounting. The other limits remain 200,000 actual states, 2,000,000 allocated graph edges, 20,000,000 polynomial input pairs per multiplication and 90 seconds per executable. Do not infer that a new independent work-counter definition grants a fresh budget. First report the proposed per-stage costs separately, use the residual budget if cumulative, and obtain any required new instrument qualification before a larger run. A matrix-free expression S(t) applied to a vector can avoid materializing all core pairs, but cannot by itself certify a cheap determinant. Preserve that distinction.

## 5. Validation and next discriminating action

Executed checks this iteration: read live #84/#159/#176/#178 and the newer #340 report/checkpoint/manifest, ACTIVE, #340 changed filenames and session record; reconciled workspace #260's exact-checked record. Read root AGENTS and probed scoped AGENTS (404). Read all 256 census metadata rows via connector and checked the maximum of the simple slot-count expression; no frozen matrix evaluation. Hand algebra above was checked by expanding both sides. The available container has no rustc/rustup; search of /usr, /opt, /home/oai and /root found no rustc; git ls-remote failed Could not resolve host github.com. The authorized GitHub connector publishes the written result. No local Rust, independent reviewer, formal certification, timing, or paid compute. Source registry research-kb/sources.toml was accessible (blob c35589d6b4295774af0b2ff3b7eae32c135da9c1); no live KB MCP/atlas endpoint exposed; direct atlas repository lookup returned 404 and exact lead-name search in crypto-autoresearcher returned no matches. This is not evidence of absence. No other leads edited.

Next: implement a Rust 1.90.0 dependency-free small-control oracle, with direct Leibniz determinant for small matrices and polynomial Schur products. Include the above controls and exhaustive deterministic small carry cases with fixed integer lifts from #340; match determinant coefficients and traces against dense full matrices; explicit empty seed list (no randomized arm). Validate valuation histogram candidate counts against direct enumeration on small matrices and resource/censored behavior. Only after review and replay, instrument the existing 256 rows for W1/W2 and correction costs, preserving #340's exact raw metadata and caps. No high-degree frozen traces until separately admitted. Precisions 4..6, independent negative signed numerator, full S131 lift, frozen Weil match, target action, evaluatable map, yield and whole transfer cost all remain open. #84/#159/#176 unchanged.

## Durable checkpoint / run report

Predecessor #340 verified source hash 2ffb2314d437d36d5edbc7d8b8bc1c6d2264865240006dbaa8a74b8f755b80eb; checkpoint blob 3fb45cb5d4dd2bca0bf8d44c86f10d43e515b347. This report is the current durable written checkpoint; no executed new scientific result. Model GPT-6.2 family, actual serving version and reasoning effort unknown, no effort control or agent delegation exposed; peak one coordinator, maximum cap unknown. Run hash rh1-d45a57b7e2894da2 (family-level). Session: 2026-12-02 bounded core/excursion proof, exact runtime ID unknown. No paid compute. Keep draft; bounded writer release after publication, next writer must check live PR and gates. Repository-wide CI at #340 had an unrelated pre-existing receipt failure; do not infer CI success from merge. Workspace #260 is the same-lead index draft.
