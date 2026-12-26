# Mixed-plane cross-Gram obstruction

This experiment preserves the numerical controls for the genus-two mixed-plane
obstruction. It does not change the same-plane real-multiplication construction,
the LFD root import, or the pinned Lean audit set.

For the even characteristic, Fourier restriction gives the quadratic form

    sum_{r,s} Omega[r,s] * n[r]^T * (M[r] * M[s]^T) * n[s].

The usual collapse to period `ell*Omega` requires every Gram block to equal
`ell*I`. In particular `Mx*M0^T = ell*I`, which forces `M0 = Mx`.

## Controls

- Distinct planes with non-diagonal `Omega`: the proposed identity fails.
- The same distinct planes with diagonal `Omega`: the identity holds.
- A common plane with non-diagonal `Omega`: the identity holds.

The off-diagonal bilinear-form argument and the matrix forcing statement are
formalized independently in `formal/ICFallDegrees/MixedPlaneObstruction.lean`.

## Reproduce

    python3 experiments/mixed-plane-obstruction/verify.py
    cd formal && lake build ICFallDegrees.MixedPlaneObstruction
    cd formal && lake env lean -DwarningAsError=true ICFallDegrees/MixedPlaneObstruction.lean

The expected numerical relative errors are approximately:

- `6.724e-06` for the failing non-diagonal/distinct-plane case;
- `8.784e-16` for the diagonal positive control;
- `7.020e-16` for the common-plane positive control.
