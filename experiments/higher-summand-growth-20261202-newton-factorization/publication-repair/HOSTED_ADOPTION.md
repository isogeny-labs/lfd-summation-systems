# Verified hosted Lean receipt adoption

The local full replay could not complete: both isolated heavy-module attempts
exited 137. Those failed attempts remain recorded. The replacement canonical
files are unmodified outputs of successful hosted execution.

## Custody and source binding

- Workflow run: `46997638627`; successful Lean job: `143881475671`.
- Workflow head: `d42db2a1c0ae06e07f807b6262071356ceef54f1`.
- Actual checked-out PR merge: `caa45a6c23917b335508543ff4707d7c1e963b68`.
- Artifact: `15669859253`, 93,802 bytes.
- Archive SHA-256: `52c0b67d6d45a1bc7670314b0cfcd9c984d1f3851c38577d50b2edd4651922fe`.
- All six archive members passed ZIP CRC and exact inventory checks.
- All 294 canonical source hashes match the repair checkout: 290 Lean files,
  three dependency/configuration files, and the canonical verification script.
- Formal sources and the verification, all-module audit, publication-check,
  and paper-build scripts match the actual tested merge byte for byte.
- The Lean workflow job is unchanged. The current workflow separately adds
  a Jacobian job and its aggregate dependency; this receipt does not attest it.

The full job log, retrieved metadata, original archive, pre-adoption validation
record, and detailed `hosted-adoption.json` are saved alongside this note.
Custody records contain no signed ephemeral download URLs or unmasked
authorization headers; `custody-privacy-scan.json` records this check.

## Checks and separate scopes

The canonical default audit contains 679 unique declarations. Its exact names
match `Audit.lean`; its recorded map matches the fresh `axioms.log`; its axiom
sets use only `propext`, `Classical.choice`, and `Quot.sound`. There are no
project axioms or placeholders, and the canonical report records no native
evaluation. Lean 4.19.0 and Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b` match the frozen pins.

The separate all-module audit passed 240 build targets and 99 audit files.
Its 1,142 printed axiom answers cover 1,055 unique declarations. Every logged
file elaboration exited zero. All nine N9 declarations are present with
axioms exactly matching the existing component `lean-receipt.json` and with
the same N9 source hash. This confirms the published N9 module in hosted CI;
it does not complete the higher-summand growth theorem.

The sparse demo is attested by the successful unchanged canonical script,
its enforced `[some 0, some 0, none, none]` assertion, and its fresh report.
`sparse-demo.log` was not uploaded in this workflow's archive. Its existing
local copy is preserved as a historical log and is not described as fresh.

The whole workflow's aggregate check failed because the separate Python job
encountered the stale publication hash. Lean-job success is distinct from
aggregate CI success.

## Adopted files

| Canonical path | SHA-256 | Byte change |
| --- | --- | --- |
| `experiments/ic-lean/verification.json` | `4223fae7c176d363f5c4fec1a80f1cd18f56f5abed439aebb60a40e229054622` | changed |
| `experiments/ic-lean/axioms.log` | `f1b477a5e11bbb63459941bf7c092ef6e0ffb20b4347132ee3a7a23616f449a1` | identical |
| `experiments/ic-lean/build.log` | `99752b899c990120e0724f5969efe586b5b9fb1656eb08a1776f9071598cca93` | changed |

All three files were copied byte for byte from the archive. Original versions
of these files and `sparse-demo.log` are preserved under `canonical-before/`.
The canonical report's non-source claim fields and declaration map are
unchanged. Its inventory gains five previously absent source files, and its
Lake configuration digest is refreshed. No source, pin, or validator was
modified to obtain acceptance.

The unchanged transitional publication guard, run after Lean adoption and
before paper-worker handoff, reported exactly the expected dependent-receipt
mismatch: `ic-curve-paper:source_sha256:experiments/ic-lean/verification.json`.
That intermediate result is not the final publication state. The paper
worker owns the canonical paper rebuild and final publication guard.
