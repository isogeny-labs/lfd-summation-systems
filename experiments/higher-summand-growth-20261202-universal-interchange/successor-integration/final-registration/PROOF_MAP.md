# Final higher-summand default registration

Written before the registration edits. Parent tracking PR #370.
Owner and sole local Lean/Lake executor: `/root/interchange_proof`.
Only `formal/ICFallDegrees.lean` and `formal/ICFallDegrees/Audit.lean`
are changed. Every qualified leaf proof, the Lake configuration,
dependency manifest and canonical verification scripts remain frozen.

## Six-field gate

| Field | Exact integration |
| --- | --- |
| **1. Structure above** | The existing default `ICFallDegrees` root and its canonical `ICFallDegrees.Audit` entry point, plus the qualified N48 and N49 declarations. |
| **2. Existing theorem used as stated** | The seven N49 declarations and N48 `actual_spread_bound`, `actual_fei`, and `actual_fei_linear`; their statements and proofs are unchanged. |
| **3. Object/predicate/morphism** | Append the import `ICFallDegrees.HigherSummandGrowth` to the default root. Append the ten exact named `#print axioms` commands to the existing audit. |
| **4. Assembly probe** | Check the project import graph for cycles, preserve before/after source hashes, and attempt direct focused elaboration of the root using only cached imports. If successful, elaborate the complete audit and match all 689 exact audit names. Preserve an actual missing-artifact diagnostic if cached imports are insufficient; do not launch the known heavy default/all-module local build. |
| **5. Missing components only** | Default-root reachability and canonical-audit registration. No mathematical lemma, new hypothesis, resource-limit override or dependency change is added. |
| **6. Inheritance** | The final source-growth theorem inherits the N48 actual analytic proof and N25 exact unit witnesses through its already qualified import graph. The final hosted all-module build remains the complete integration gate. |

## Pre-edit observations

The project contains 330 Lean source modules. The proposed new root
import creates no cycle; the only module importing `ICFallDegrees`
itself is `ICFallDegrees.Audit`. The canonical audit currently has 679
distinct commands. Adding exactly ten distinct qualified names gives
689 commands.

The local artifact cache is deliberately narrower than the complete
default root: 79 direct root dependencies lack an `.olean`, beginning
with `ICFallDegrees.LowerBounds`. The focused attempt will preserve the
actual compiler boundary instead of inferring a successful root build
from the individually qualified leaf proofs. No full local dependency
rebuild is authorized by this registration step.

## Exact frozen leaf bindings

- N48 `GrowthEllipticSpread.lean`: SHA256
  `c52fff451da118ed9919c064421b74e5511c26620cf4a23c8acf91e7367adcb6`.
- N49 `HigherSummandGrowth.lean`: SHA256
  `e90cd4246c787127b419f4ba7420a1de7f2ab7843908743a0410d2a2cda0a840`.

The integration receipt will retain the complete project-source hash
inventory and dependency configuration hashes so the two-file scope
can be checked independently of the evolving publication documents.
