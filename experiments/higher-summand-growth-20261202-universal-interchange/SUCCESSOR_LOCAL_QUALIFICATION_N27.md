# Local successor qualification through N27

**Disposition: passed exact-source custody checks for 16 modules and 115 distinct printed axiom audits.** This checkpoint extends the earlier N12–N21 inventory by six qualified and independently reviewed modules. It does not claim a new Lean execution, clean grouped build, or hosted whole-project qualification.

Inventory owner: `/root/interchange_review`; parent PR #365. The sole Lean compiler owner remains `/root/interchange_proof`. The new machine-readable inventory is `successor-local-qualification-n27.json`.

## Scope and counts

| Component | Formal source | Printed audits |
| --- | --- | ---: |
| n12-recursion | `formal/N12SummationRecursion.lean` | 24 |
| n13-power-evaluation | `formal/N13PaddedPowerEvaluation.lean` | 5 |
| n14-grouping | `formal/N14SummationGrouping.lean` | 6 |
| n15-grid-unit | `formal/ICFallDegrees/GrowthSliceGridUnit.lean` | 5 |
| n16-symmetry | `formal/N16SummationSymmetry.lean` | 6 |
| n17-degree-reduction | `formal/N17PaddedDegreeReduction.lean` | 5 |
| n18-s3-nonvanishing | `formal/N18S3Nonvanishing.lean` | 3 |
| n19-native-recursion | `formal/N19NativeRecursionBridge.lean` | 2 |
| n20-summation-nonvanishing | `formal/N20SummationNonvanishing.lean` | 5 |
| n21-pair-specialization | `formal/N21SummationPairSpecialization.lean` | 12 |
| n22-target-existence | `formal/N22FiniteFieldTarget.lean` | 5 |
| n23-raw-source | `formal/ICFallDegrees/HigherSummandRaw.lean` | 13 |
| n24-prime-progression | `formal/N24PrimeProgression.lean` | 3 |
| n25-root-grid-unit | `formal/ICFallDegrees/HigherSummandUnit.lean` | 6 |
| n26-target-transport | `formal/N26OrderTwoTargetTransport.lean` | 4 |
| n27-function-field | `formal/ICFallDegrees/HigherSummandFunctionField.lean` | 11 |
| **Total** | **16 modules** | **115 distinct audits** |

Counts were recomputed from the actual `#print axioms` commands and final logs, then compared with every summary. The full declaration-to-axiom maps and the declaration names are preserved in the new JSON; these are selected printed audits, not a claim that these are all declarations in the compiled environments.

## Custody checks performed

The inventory recomputes each source SHA256 and Git blob, final compiler-log SHA256, summary hash, direct project import list and dependency hashes, and independent review hashes. It checks the exact logged `lake env lean -o ...` command against the summary, exit 0, no final diagnostic errors or warnings, and equality of the printed axiom maps. The only permitted axioms are `propext`, `Classical.choice`, and `Quot.sound`. Source scans find no placeholder, new axiom declaration, native proof escape, or resource-limit override.

All sixteen summaries bind Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The current toolchain file and manifest match that pin. Every direct project import is accounted for in its summary, rather than merely checking a subset of named dependencies.

Each independent review is bound either by its exact source hash in Markdown or by an explicitly referenced source-bound review receipt. N13 has a fully source-bound Markdown review and no separate review JSON; N16/N18 bind through their root review receipts. Both forms are preserved. All evidence hashes named by the review receipts are rechecked, including N12’s already-frozen finite-control and native-fragment evidence; no control was rerun.

## Preservation of the earlier inventory

The earlier `successor-local-qualification.json` is unchanged, SHA256 `a3ea303e89d0ff24c0b4111daf85410aa984139124366afa1f14d25d3199a379`. Its ten component source/blob, summary/log, independent-review and receipt hashes, declaration counts and direct dependency maps all match this new inspection. No frozen source, review, receipt, experiment or prior inventory was edited. Historical reviews retain their original component-local scope statements; later components discharge some of those obligations without rewriting the earlier review. The earlier published N11 head is retained only as the earlier inventory’s provenance, not as an assertion about the current PR head.

## What the additional six modules qualify

N22 gives an actual common finite-field E0 target with nonzero ordinate and exceptional-coordinate exclusions. N23 binds the canonical recursion to the literal raw multivariate source, the normalized source input, both parity slices, and the conditional actual-input LFD endpoint. N24 supplies arbitrarily large admissible primes. N25 combines the complete root grid with target existence and the exact normalized source unit. N26 transports the odd-stage target with its correct ordinate and guards. N27 supplies the actual standard function-field coordinates, prime evaluation kernels and the two existing valuation adapters.

These local qualifications and independent reviews are now included in the inventory. They do not prove that native modular interpolation or DFT execution produces the normalized formal source, and they do not bound the unit certificate degree.

## Explicit exclusions

N28 and later work are excluded, regardless of whether a helper probe or candidate file exists. The actual derivation, exact Frobenius constant field, generic differential Wronskian and global height/circuit-spread composition must receive their own final exact-source qualifications and reviews before any later inventory adopts them.

Analytic finite-box spread and FEI for the selected non-two-torsion E0 targets, and therefore the unconditional higher-summand growth theorem, are not attested by this checkpoint. Clean grouped registration and hosted whole-project replay of these sixteen successors remain separate evidence.
