# Formal saturation and threshold theorem

[SelectorTransferSaturation.lean](../../formal/ICFallDegrees/SelectorTransferSaturation.lean) formalizes the global projector argument of [active.md](active.md). From the repository root run

```sh
cd formal
lean -DwarningAsError=true ICFallDegrees/SelectorTransferSaturation.lean
```

The report for `saturation` lists propositional extensionality. The report for `exact_above` lists propositional extensionality and the standard quotient axiom.

## Three generated spaces

The theorem uses a single inductive definition with two independent conditions. The first determines which input rows are initially available. The second checks the weight of a source before multiplying by a coordinate.

| Space | Eligible inputs | Multiplication |
|---|---|---|
| W at T | Weight ≤ T | Source weight < T |
| Visible at T | Weight ≤ T | Unrestricted |
| Full | All | Unrestricted |

The definition of `Bound` requires each full-ideal row a in W at budget max(d,wt a). The definition of `Covers` requires the visible ideal to contain the full ideal.

## How the proof works

* `Piece` records a decomposition from base coefficient functions. Each multiplication grows the weight, and a sum is allowed when it preserves the maximum weight of its parts. For the intended application the terms have different X exponents. Their coefficients vanish on the inactive fibres.
* `correct` inducts on this decomposition. At a growing step, both the previous row and its projected representative are below the budget. Their difference can legally be multiplied.
* `projected` inducts separately on unrestricted derivations from eligible inputs. A projected representative always fits below D. This is why the actual weight of an intermediate unrestricted row never needs to be bounded.
* `saturation` proves W at T equals the weight-T slice of Visible at T whenever T ≥ D. `upper` gives a bound of max(D,L) if the generators up to L suffice.
* `Early` requires all full-ideal projection differences to belong to the **ideal** visible at D−1. They need not be derivable at that budget. This holds in the written specialization because the pivot inputs enter by D−1 and the differences lie in the selected pivot ideal.
* `necessary` shows a putative bound L implies coverage already at any T ≥ max(D−1,L). `threshold` and `exact_above` yield the equivalence and exact minimum, including the boundary Δ = D.

## Scope

The theorem is parametric. The algebra and filtration laws, the existence of a linear projector with low representatives, the coefficient decomposition, the base and coordinate corrections and the early ideal condition are hypotheses. The [local recurrence theorem](recurrence.md) handles the central univariate calculation under its own hypotheses. Their specialization to the concrete square-chain quotient and the identification with the repository's ordinary polynomial LFD definition remain written arguments. Neither file imports or replaces the project's full Mathlib build.
