# Source and refusal-semantics audit (2026-12-04)

Lead LFD-ECC2K130-NONGALOIS-COVER only; reuse draft #400, prior head edc606a98e5a530878acd28829f90578199380d4, tracking reacquisition 6585f5ddb723871df30230b99c551c5e8df80116. Main AGENTS and ACTIVE, #84/#159/#162/#176/#178 merge metadata, current checkpoint and #366 session log d457269feb7aa93e4a380ce617ea09c4e41644f0, #385/#383/#398 reports and actual source read. Scoped docs/research/lead/tail AGENTS 404. KB registry dc0e44b72a890850c4c3573b1c71c5423f4b7269 read; exact lead GitHub KB search empty, atlas path 404, live services unavailable. No absence inference. PR400 review list empty.

## Record-atomic refusal is not projection-atomic refusal

In actual_tail_controls.rs (74d229131c3533f07a26fa4cd98b9d31b738c680), Probe::new creates a separate scratch copy; capture clones that layout before each attempted record and asserts equality on capacity failure. After failure it sets refused and ignores later events. In verify-tail.sh (5962eb39ce4d88ba947db24f7d7822925e74b93d) the hook is inserted after the real p increment or projected destination write, and never returns a ProjectionStop to cyclic_project_mode. The source df32250cdd61f35ebabcba9c7a8e55bdcb90f512 continues mutating arms, offsets and projected prefix, charging its existing meter, and finishes the fold even for scratch refusals. In the refused branch, after_compaction only checks self.refused; it does not compare a scratch active fold. Thus 64 matched capture outcomes include 15 scratch refusals, not 15 production rejection/rollback tests. The tests establish atomicity of a single Layout::push, not atomicity of the enclosing projection, restoration of its input or safe same-state retry.

Hand counterexample: length two, chronological Project(0), Arm(0,1,1). The first succeeds and writes prefix word 0; the second refuses, leaving the one-word prefix in place, not restoring the initial allocation. This also follows inductively for any accepted nonempty prefix with a changed word. No execution claimed. The distinction does not invalidate the hosted receipt; it narrows any fallback claim inferred from it.

## Meter audit

Layout.used includes q projected-prefix word writes as well as 2p+c tail writes; it is a scratch word-write counter, not an incremental meter over the already charged projection prefix. The production source explicitly charges projection-destination once for each q, arm-increment once for each p, and active-retain separately. Adding Layout.used wholesale to that prefix would charge q again; using it as the entire new operation ledger would omit later traversal, decode, routing, allocator and determinant costs. Neither inference is justified. The conditional 3p+9c schedule and prior rank-only pass exclusion retain their stated assumptions; no change to frozen charges is proposed. A retry after a partially mutated candidate must retain all charges already incurred; resetting its counter to the old prefix would violate cumulative accounting. The test's scratch clone, fallible reserve with expect, and oracle do not qualify an allocator-failure recovery path.

## Mandatory regression manifest

The JSON block below transcribes the seven archived k=3 failures from the previous checkpoint with pinned source blob and the two exact count profiles. It is metadata, not a new frozen fixture run or change to the 64-fixture panel. Any future production qualification must distinguish accepted prefix, first refused event, irreversible writes, cumulative meter and final outcome; compare an authorized fallback separately against an unmodified reference and record allocation failure rather than silently omit it. The seven keys remain required negative controls for the unchanged representation, not evidence that a different layout fails.

```json
{
  "schema": "tail-capacity-regression/v1",
  "lead": "LFD-ECC2K130-NONGALOIS-COVER",
  "source": "research/ecc2k130-nongalois-followup/sign-order31-packed-production-20261202/production-census.csv",
  "source_commit": "7702125b435df2dfbe67700a894fd2d6e256644c",
  "source_blob": "f95cb4ac531a7ea3187a6acf80a522a6f12284bf",
  "scope": "archived count metadata only; not frozen execution admission",
  "cases": [
    {
      "key": [
        3,
        8,
        4
      ],
      "expected": {
        "e": 466,
        "p": 155,
        "q": 164,
        "c": 12,
        "arm_margin": -8,
        "mixed_margin": -20
      },
      "required_outcome": "capacity refusal for unchanged two-word layout; explicit distinct result for any separately qualified fallback"
    },
    {
      "key": [
        3,
        9,
        4
      ],
      "expected": {
        "e": 466,
        "p": 155,
        "q": 164,
        "c": 12,
        "arm_margin": -8,
        "mixed_margin": -20
      },
      "required_outcome": "capacity refusal for unchanged two-word layout; explicit distinct result for any separately qualified fallback"
    },
    {
      "key": [
        3,
        10,
        4
      ],
      "expected": {
        "e": 466,
        "p": 155,
        "q": 164,
        "c": 12,
        "arm_margin": -8,
        "mixed_margin": -20
      },
      "required_outcome": "capacity refusal for unchanged two-word layout; explicit distinct result for any separately qualified fallback"
    },
    {
      "key": [
        3,
        11,
        4
      ],
      "expected": {
        "e": 466,
        "p": 155,
        "q": 164,
        "c": 12,
        "arm_margin": -8,
        "mixed_margin": -20
      },
      "required_outcome": "capacity refusal for unchanged two-word layout; explicit distinct result for any separately qualified fallback"
    },
    {
      "key": [
        3,
        11,
        5
      ],
      "expected": {
        "e": 466,
        "p": 155,
        "q": 164,
        "c": 12,
        "arm_margin": -8,
        "mixed_margin": -20
      },
      "required_outcome": "capacity refusal for unchanged two-word layout; explicit distinct result for any separately qualified fallback"
    },
    {
      "key": [
        3,
        11,
        6
      ],
      "expected": {
        "e": 747,
        "p": 241,
        "q": 266,
        "c": 15,
        "arm_margin": -1,
        "mixed_margin": -16
      },
      "required_outcome": "capacity refusal for unchanged two-word layout; explicit distinct result for any separately qualified fallback"
    },
    {
      "key": [
        3,
        11,
        7
      ],
      "expected": {
        "e": 747,
        "p": 241,
        "q": 266,
        "c": 15,
        "arm_margin": -1,
        "mixed_margin": -16
      },
      "required_outcome": "capacity refusal for unchanged two-word layout; explicit distinct result for any separately qualified fallback"
    }
  ],
  "randomness": "none",
  "execution": "not executed"
}
```

## Run report

GPT-6.2 family; exact effort/build/session/run hash and concurrency cap unavailable, peak one coordinator. Source-level review by the integrating worker, not independent review. No new executable tests, paid compute, frozen execution, cap change, standing change or production change. Manual source trace and hand counterexample only. Next: independent review of the refusal/meter contract and manifest; no production fallback or frozen execution before separate qualification and complete cost evidence. Full nonabelian lift, Weil match and transfer feasibility remain open. Retain draft.
