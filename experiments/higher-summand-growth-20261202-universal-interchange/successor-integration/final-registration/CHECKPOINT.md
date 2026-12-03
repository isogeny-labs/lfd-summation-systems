# Final default registration checkpoint

## Completed registration

`formal/ICFallDegrees.lean` now imports
`ICFallDegrees.HigherSummandGrowth`. The canonical audit now contains
689 distinct declarations: its original 679 commands are preserved in
their original order, followed by N48's three actual spread/FEI
endpoints and all seven N49 declarations. Each added name is present
in the corresponding frozen, exit-zero leaf qualification receipt.

The import-graph check covered all 330 project modules and found no
cycle after the new import. Only `ICFallDegrees.Audit` imports the root
module. The complete before/after source inventory verifies that the
root and Audit are the only changed Lean sources. Every leaf source,
the Lake configuration, the manifest and the toolchain declaration
remain unchanged. The two-file `git diff --check` passed.

## Exact integration bindings

| File | SHA256 after registration |
| --- | --- |
| `formal/ICFallDegrees.lean` | `6e642cc33137008a59e7b6226006b64b826f56a4d531e340e7bae0b8892f940a` |
| `formal/ICFallDegrees/Audit.lean` | `b23a8eebc9be6bfe5befec5b778f3cc5d03f4d1517e1a42e146884b9158ba84f` |
| `summary.json` | `86d6a6895db466c8fb80e4bd6d04b0665522585fc60fe209250b2f31c08fd093` |
| `root-focused.log` | `47e48887fc90fccc111aef3285c2096611f97740efcc03b9563a5725266d4f97` |

`gate-receipt.json` was written before either source edit and retains
all 330 source hashes, the three configuration hashes, the exact audit
count, the proposed import-cycle check and the local cache inventory.
`root-before.lean`, `audit-before.lean`, `root-after.lean` and
`audit-after.lean` retain the exact registration transition.

## Observed local integration boundary

The sole focused root command was:

```text
lake env lean -o .lake/build/lib/lean/ICFallDegrees.olean ICFallDegrees.lean
```

It ran with the pinned Lean 4.19.0 toolchain and exited **1** in
**0.788 seconds**, reporting that the cached object file
`ICFallDegrees/LowerBounds.olean` does not exist. This is the first of
79 direct root dependencies absent from the local artifact cache. The
exact command, compiler diagnostic and exit are retained in
`root-focused.log` and bound in `summary.json`.

The command did not elaborate the complete root, and the dependent
689-entry canonical audit was therefore not launched. No default or
all-module local build was run. This checkpoint does not claim a
successful full local integration or hosted qualification. The final
hosted default/all-module build and complete canonical audit remain
the integration gate.

The new mathematical leaf modules are separately qualified and frozen:
N48 has 14 exact permitted-axiom answers, N49 has seven, and the N49
least-degree endpoint is importable. The local cache boundary does not
change those exact-source receipts or their independently reviewed
statements.
