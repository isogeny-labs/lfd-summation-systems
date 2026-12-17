# Reconstructing the coefficient tensor in Lean

The checker can now start from each tuple (p,a,b,t) and the two stored shift combinations. It needs no external tensor for this mode. The eight records use prime fields with p > 16. This is an executable computation. The abstract [checked descent](checked-descent.md) remains conditional on the mathematical interpretation of the coefficients and on the specified chain facts.

## Replay

From this directory with Lean and leanc 4.19.0 available, run

```sh
out=$(mktemp -d)
bash build_replay.sh "$out"
bash replay_cases.sh "$out/replay"
```

A single case uses, for example,

```sh
"$out/replay" 97 25 15 34 witnesses/97-25-15-34.csv
```

For a separate full comparison, run `python3 -B replay_lean.py` with NumPy. It also builds the executable, reconstructs the tensors by balanced Sylvester determinants, and passes each as a reference file after the witness path. The compiled program compares every entry before checking the witnesses from its own tensor. The earlier raw-tensor mode remains available for corruption controls.

## Computation

[WitnessTensor.lean](../../formal/ICFallDegrees/WitnessTensor.lean) begins with the quadratic S₃. It adds two summands by taking a resultant with another quadratic and interpolating the intermediate variable on five and nine nodes respectively. A final quadratic includes the fixed target. Each remaining coordinate is interpolated on 0 through 16 by a Lagrange matrix. Each pass moves the last axis to the front, so five passes restore the original order. The reconstruction evaluates all ordered tuples without symmetry compression.

For P of formal degree d and Q = AY² + BY + C, write cᵢ for the coefficient of Yⁱ in P. For the quadratic form in these coefficients the diagonal weight is A^(d−i) C^i. For i > j the weight of cᵢ cⱼ is

    A^(d−i) C^j L_(i−j)
    L_0 = 2,  L_1 = −B,  L_m = −B L_(m−1) − AC L_(m−2).

For nonzero A this follows by expanding A^d P(r₁)P(r₂) in the roots of Q. The scaled roots have sum −B and product AC. The formula is a polynomial identity over the integer coefficient ring, so specialization also works when A vanishes. The resultant step uses no division. Interpolation uses inverses modulo the prime p. This derivation is written mathematics.

## Observed agreement

All 1,419,857 coefficients matched on each of eight inputs, giving 11,358,856 comparisons. Both modes accepted the sixteen combinations, and the four corruption controls were rejected. The Lean kernel checks the generic implications in WitnessCheck and CheckedDescent. The executable results do not by themselves prove the concrete LFD result in the kernel.
