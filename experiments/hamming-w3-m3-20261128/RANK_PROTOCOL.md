# Prime-subgroup rank of the complete signed rows

Frozen before rank measurement. Inputs are the exact [degree-17](full_rows_n17.txt)
and [degree-19](full_rows_n19.txt) canonical row files and the target/base
manifest in `results.json`, all from the merged full-output screen. Preserve
their row order and all 24 target cells.

For each field, project every factor-base point and target by the recorded
cofactor: 548 at degree 17 (prime subgroup order 239) and 4 at degree 19
(prime subgroup order 130873). Check every projected point is killed by
its subgroup order. Delete identity columns. Construct two coefficient
matrices over `GF(r)`:

1. **Signed fold:** identify `H` and `-H` as one column, recording a `+1`
   or `-1` coefficient. The canonical representative is the lexicographically
   lesser affine point.
2. **Signed Frobenius fold:** additionally identify every conjugate under
   `(x,y)->(x²,y²)`. Compute the subgroup Frobenius scalar `tau` as a root
   of `tau²+tau+2=0 mod r`, choosing the root that acts correctly on the
   frozen subgroup generator. Map each projected point to the least affine
   representative in its signed Frobenius orbit and multiply its column
   coefficient by the exact signed power of `tau`. Check the resulting
   representative and coefficient reconstruct the point by scalar
   multiplication.

Each three-point row contributes the sum of its three coefficients in
the appropriate matrix. Verify that those three projected points add to
the projected target. Report nonzero column count, zero rows, distinct
coefficient rows, and exact row rank over `GF(r)` separately for each
target class and for the pooled 12-target panel. Also report each target's
rank and row count. Use an independent Sage modular matrix calculation
to check the matrix rank on the same coefficient rows.

The pooled panel is a *coverage/rank diagnostic across targets*. It is not
a cold one-target index-calculus solve. Planted targets are known sums,
and subgroup targets were generated from saved known scalars. Do not turn
pooled rank into a single-target cost claim. Failed or zero projected
rows remain in the saved result.
