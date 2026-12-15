# Kernel verification of the interpolation matrices

[InterpolationCheck.lean](../../formal/ICFallDegrees/InterpolationCheck.lean) checks the same function `WitnessTensor.interpolation` used by [the executable](lean-tensor.md). For each p in {97, 257, 7681, 12289, 65537} and n in {5, 9, 17}, let M be the computed matrix. The theorem `certified` proves that M has n rows of n entries and

    Σ_{k=0}^{n−1} M[i,k] k^j mod p = 1 if i=j, 0 otherwise

for every i,j below n. This is the left-inverse identity for the Vandermonde matrix on nodes 0 through n−1. There are 15 concrete matrices and 1,975 entries in their products.

The construction multiplies the n linear factors once, divides the resulting polynomial by each factor using synthetic division, and normalizes each column by evaluation at its own node. Structural recursion for the power and lists for the small interpolation loops allow the kernel to reduce the computation. Each matrix is checked separately by `decide +kernel`. A negative control changes M[0,0] to 2 in the smallest example and proves rejection.

## Replay

From this directory with Lean and leanc 4.19.0, run

```sh
out=$(mktemp -d)
bash build_replay.sh "$out"
cd ../../formal
LEAN_PATH="$out" lean -DwarningAsError=true ICFallDegrees/InterpolationCheck.lean
```

The certificate module alone took approximately 11.4 seconds in the development environment. Its theorem depends on propositional extensionality and the standard quotient axiom. The negative control has no axiom dependencies. After the change to matrix construction, the independent comparison in `replay_lean.py` again matched all 11,358,856 tensor entries.

The finite identities certify the interpolation matrices. They do not establish the quadratic resultant formula, tensor layout, concrete witness acceptance, or the chain quotient specialization in the kernel.
