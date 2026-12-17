# Recovering arbitrary coefficients from the checked matrices

[CoefficientRecovery.lean](../../formal/ICFallDegrees/CoefficientRecovery.lean) proves the following theorem for the five primes and three node counts in [the interpolation certificates](interpolation-check.md).

Let c₀ through cₙ₋₁ be arbitrary natural numbers. Suppose an array of length n contains, at each k from 0 to n−1, a representative congruent modulo p to

    c₀ + c₁ k + ⋯ + cₙ₋₁ kⁿ⁻¹.

Then the array operation `(interpolation p n).map (dot p values)` returns cᵢ mod p at each index i below n. This is the operation used in `WitnessTensor.extend`. Two coefficient lists with equal samples modulo p agree coefficient by coefficient modulo p.

## Argument

1. `dot_eq` translates the actual loop into a finite sum modulo p.
2. `polynomial` inducts on the number of terms. The next monomial contributes its coefficient times the corresponding entry of the matrix product verified in #635. The entry is one exactly at the requested index.
3. `recover` allows any representatives of the sample residues. The result works for every matrix satisfying the left-inverse identity. `certified_recovery` supplies the identities for all fifteen matrices.
4. `unique` uses the same argument on two evaluation functions.

The theorem requires correct samples and a degree below n. It leaves the resultant identities, the five-axis data layout in `rotate`, and the connection of the concrete tensors to the chain system as separate proof obligations. The compiled replay checks coefficient agreement on the eight inputs.

## Replay

From this directory with Lean and leanc 4.19.0, run

```sh
out=$(mktemp -d)
bash build_replay.sh "$out"
cd ../../formal
export LEAN_PATH="$out"
lean -DwarningAsError=true -o "$out/ICFallDegrees/InterpolationCheck.olean" ICFallDegrees/InterpolationCheck.lean
lean -DwarningAsError=true ICFallDegrees/CoefficientRecovery.lean
```

The reported dependencies of `certified_recovery` are propositional extensionality, classical choice and the quotient axiom.
