# Matched parity qualification: hosted receipt audit

Lead LFD-ECC2K130-NONGALOIS-COVER only. Successor to merged #454, base bb4a53187f8081db65e8537633c8ba625635b6b6; tracking #456 e70f8bed0534273a7191ebbf7d3475a071baf010. Canonical #84, #159, #176 and #178 remain merged. No frozen run, cap change, or new Weil match.

## Verified observations

Two hosted executions (run 47619203573/job 145986292380 and run 47619232701/job 145990222404, step 46) each compile the same Rust blob 9aeb4518cf9f64d3d3f87b0fa4be9e858775c78c (runner SHA-256 ee1647920f8eb90c89c7e977f08c86309086dd847160bc6cae2f9656a8a1f4eb). Rust 1.90.0, commit 1159e78c4747b02ef996e55082b704c09b970588. Exact command and output in HOSTED-PARITY-SMALL-RECEIPTS.txt. Three tests passed per run; no failures. Both 22-row parsed outputs agree exactly, and all 18 carry rows match hull size, scale, maximum cyclic SCC dimension and expected determinant. Four signed count rows match 1,-1,4,-1. The compiled assertions establish the signed toy parity series 0x1b, free coordinate cancellation and dependent coordinate counterexample. Both Python jobs failed later with AttributeError: 'NoneType' object has no attribute 'group'; this is not aggregate CI success. These are repeat executions, not independent mathematical reviews or new randomized samples.

```
support=0,scale=1,n=0,k=0,det=0x1
support=0,scale=2,n=0,k=0,det=0x1
support=0,scale=4,n=0,k=0,det=0x1
support=1,scale=1,n=1,k=1,det=0x3
support=1,scale=2,n=1,k=1,det=0x3
support=1,scale=4,n=1,k=1,det=0x3
support=2,scale=1,n=2,k=1,det=0x5
support=2,scale=2,n=3,k=1,det=0x5
support=2,scale=4,n=5,k=1,det=0x5
support=3,scale=1,n=3,k=1,det=0xf
support=3,scale=2,n=5,k=1,det=0xf
support=3,scale=4,n=9,k=1,det=0xf
support=4,scale=1,n=2,k=1,det=0x5
support=4,scale=2,n=3,k=1,det=0x5
support=4,scale=4,n=5,k=1,det=0x5
support=5,scale=1,n=4,k=2,det=0x1b
support=5,scale=2,n=7,k=2,det=0x1b
support=5,scale=4,n=13,k=2,det=0x1b
m=1,counts=[2, 0, 1, 0],signed=1
m=2,counts=[2, 2, 1, 0],signed=-1
m=3,counts=[2, 0, 1, 3],signed=4
m=4,counts=[2, 2, 1, 0],signed=-1
```

## Scope and next action

The controls are univariate tiny examples, not a validation of every multivariate frozen affine row, the degree-five target factor, or a lift. The largest toy SCC has size 2; the maximum toy hull has size 13. No target exclusions follow. Preserve the 84-row manifest, 42 positive obligations, weighted 20M cap and all seven previous negatives. Next: written separate diagnostic accounting contract, with explicit multivariate support generation, checked hull dimensions, edge construction, SCC traversal, output/cap refusal semantics and independent small multivariate controls before any frozen admission. No change to frozen tests or code in this receipt.

## Run report

GPT-6.2 family; exact build, effort, run hash and runtime agent cap unknown; peak one, no delegation controls. No local compilation or new scientific trial; receipt verification only. Tests actually checked: two hosted metadata step passes, exact source blob and hash, 18 row expectations and 4 signed counts, 22-row equality; no independent review. Live repo and source records fetched; research-kb repo metadata accessible, MCP query unavailable, separate lead-atlas repo lookup 404 (not evidence that atlas content does not exist). Workspace official validator not executed. Standing proposal; bounded writer released upon publication. Keep draft pending review.
