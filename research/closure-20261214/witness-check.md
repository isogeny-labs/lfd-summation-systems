# Lean replay of the sixteen shift combinations

For the newer parameter-only mode and independent tensor comparison, see [the Lean tensor reconstruction](lean-tensor.md).

[WitnessCheck.lean](../../formal/ICFallDegrees/WitnessCheck.lean) defines a zero-extended modular convolution of the input coefficient tensor with a list of shifts. Each shift has three indices in `Fin 15`. Accumulation uses natural numbers, with reduction modulo p after the sum.

The checker accepts one combination at a time. The kernel checks two implications for any coefficient function g.

* `survives` proves that every nonzero coefficient in the shifted box meets the hypotheses of [CarrySupport](carry-support.md). The only skipped exterior pairs have combined weight below six. The first three weights sum to at most twelve, so a skipped entry cannot reach 18.
* `responses` proves that every entry of the two 5×5 projections has the required value. It imports the same `WitnessDescent.response` used in the [direct descent](witness-descent.md). The reversed projection must vanish.

## Replay

From this directory with Lean and leanc 4.19.0, Python 3.12 and NumPy on the path, run

```sh
python3 -B replay_lean.py
```

[The driver](replay_lean.py) builds into a temporary directory. It uses the Sylvester evaluator from [the earlier verifier](verify_witnesses.py) to export 17⁵ coefficients in C order as four-byte little-endian residues. [The compiled Lean program](Replay.lean) reads the original CSV files and checks both combinations directly. All eight input pairs passed. It rejected a changed shift coefficient, a repeated shift index, a changed polynomial coefficient and a truncated tensor. The controls modify only temporary files.

The two implications are Lean theorems. Acceptance of the individual CSV files is a compiled computation using the exported tensors. Neither the file contents nor their correspondence with the chain polynomial is a kernel-checked theorem here. The lifting, link and intersection hypotheses of the closure argument are still separate.
