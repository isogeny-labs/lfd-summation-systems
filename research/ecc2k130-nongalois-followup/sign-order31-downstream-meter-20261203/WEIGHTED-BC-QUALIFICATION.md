# Weighted BC qualification gate and sparse-word cost screen (2026-12-03)

Lead LFD-ECC2K130-NONGALOIS-COVER only. PR379 remains open draft; previous evidence head 35820669295184530301bdfe39d8b8edef0769b9. PR84/159/162/176/178/376 verified merged. No new frozen graph execution or changed admission/caps.

## Observed qualification gap

Workflow 47198605824, head 35820669295184530301bdfe39d8b8edef0769b9, Python self-tests job 144583628390: the archived actual-carry and replacement-fold gates pass again, but the log contains no weighted_bc_controls.rs or its three test names. The job fails later in scripts/check_publication_artifacts.py line 105 with AttributeError: 'NoneType' object has no attribute 'group'. This is not a failure of weighted BC and is not a passing weighted BC receipt. Added the missing pinned gate before the existing replacement-fold step, without removing other tests or modifying the publication guard. Gate commit 6f8da12308efc7292cc6f58eea81af6dc421eacf; workflow 47208495966 pending when observed. Exact source blob c30e9e42944e5c2f8653754bdb61f88679a3ed0a; Rust 1.90.0, edition 2021, -O, -C overflow-checks=yes, -D warnings, 90s executable cap, single test thread. No new executed weighted tests verified at this checkpoint. No frozen execution. Local rustc absent; git ls-remote failed DNS.

## New written conditional sparse-word screen

Keep the normalization and destination indexing in WEIGHTED-BC.md. For each normalized C row j and word position w, denote its low/high masks l,h. Set t=h XOR l. Multiplication by 3 modulo four has low mask l and high mask t (because 3*1=3, 3*2=2, 3*3=1). Multiplication by 1 uses l,h; multiplication by 2 uses zero,l. Thus the high masks for weights one and three can be prepared once per source word, not recomputed at every incoming arm. Let L_j,H_j,T_j be the nonzero word lists for l,h,t; each entry stores word index and mask. Their cardinalities are ell,hcount,tcount. These lists are not lists of individual edges. A high-only word must not be dropped merely because its low mask is zero. If h=l != 0 the weight-three high mask vanishes, a valid cancellation.

For each odd incoming weight, perform a pass over L_j: destination high ^= destination low & l, then destination low ^= l. This is three bitwise units per entry (AND, XOR update, XOR update). Follow with a pass over H_j for weight one or T_j for weight three: destination high ^= source mask, one bitwise unit. Weight two only passes over L_j, XORing into destination high. The high-only pass commutes with the low/carry pass because the carry depends only on the old low and the source low. Per incoming arm these passes exactly implement mod-four addition; arbitrary arm sequences preserve the full product by induction. BNC parity may still be XORed into the high output plane using the same SCC destination indexing.

Let b1,b2,b3 count incoming normalized B arms of weights 1,2,3 to j. Under an explicit schedule charging one visit per visited list entry plus its bitwise units, the consumer (excluding per-arm routing and all setup) is exactly

    S_j = [4(b1+b3)+2b2] ell + 2 b1 hcount + 2 b3 tcount.

The dense consumer under the same visit convention, using the original WEIGHTED-BC.md word kernel (including a word visit per nonzero-weight arm), is

    D_j = ceil(|R|/64) (5 b1 + 2 b2 + 6 b3).

This comparison does not claim sparse is always cheaper. The difference D_j-S_j must pay for all incremental list construction, mask preparation, storage, routing, and output consumption. One conservative t-preparation schedule visits and XORs every word in the row (2*ceil(|R|/64) units when b3>0), before nonzero filtering and list appends, which must also be charged. List scans can be more expensive than dense scanning when both low and upper lists are dense; e.g. for b1=1, ell=hcount=width, S_j=6*width > D_j=5*width. Conversely, for a single occupied low-only word in width two with b1=1, S_j=4 < D_j=10 before setup, so the choice is genuinely conditional. No inferred SCC occupancy from the small fixture panel. The largest-row residual remains 281926-5a before *all* consumers. No complete meter and no claim of fitting that cap.

This is a different representation/schedule, not a retroactive repricing of the rejected literal weighted BC path. It retains the need for weighted destination support, exact coefficient recovery, shared BNC indexing, determinant correction and remaining Schur work. Small hand checks: (l,h)=(1,1) gives t=0 and weight three produces one in an empty destination; (0,1) gives t=1 and weight three produces two; two successive weight-one low masks at the same bit produce high=1, low=0. No random inputs, seed manifest empty. Algebra and these hand checks only; no compiled sparse-word controls or independent review.

## Run report

GPT-6.2 family; exact effort/serving build/concurrency cap unknown, no worker delegation controls, peak one coordinator. Tracking reacquisition 4071beeb7be35853d12fe826fc45110537b1f002. Default branch main and AGENTS/ACTIVE fetched; scoped docs/research/workflow instructions returned 404. PR379 current successor; sign checkpoint read on main. Research-KB sources.toml fetched, live KB/atlas query unavailable. No paid compute. Existing CI failure retained. Isolated lead branch via GitHub connector; checkout unavailable. This note is coordinator-reviewed written accounting, not production qualification.

Next: retrieve exact source-bound 47208495966 (or successor) receipt; if all three weighted controls pass, qualify sparse list construction and consumer against scalar and dense reference on deterministic small cases, charging setup and enforcing shared weighted/BNC indexing. Independent review and full meter remain gates before any frozen census. Signed numerator, precisions 4–6, symmetric lift, Weil match, target action, evaluatable map, relation yield, and complete transfer cost remain unresolved.
