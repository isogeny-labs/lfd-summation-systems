# Large norm-one torus coset on Curve25519

Frozen before the checker run. Work over `F_(p^2)=F_p[s]/(s^2-2)`, with
RFC 7748 `p=2^255-19`. Set
`S=60824497*213156431`, `h=-3+2*s`, and
`z=h^((p+1)/S)`. Verify both factors of `S` prime using PARI/GP,
`S|(p+1)`, `h` norm one, `z` exact order `S`, and `h^(2*S) != 1`.
The last condition makes traces of `h*<z>` pairwise distinct.

Use seed `20261128` to sample 1024 independent uniform exponents in
`[0,S)`. For each `u=trace(h*z^k)`, verify the trace lies in `F_p`,
the Dickson identity `D_S(u)=trace(h^S)` via a binary recurrence,
and whether `u` lifts to Curve25519's Montgomery model.
Report the lift count as a sample only; it is not a proof that the full
coset supplies that proportion of factor-base points. Keep the
representation-circuit size and the cost of solving its five-summand
system separate from the exact coset cardinality.
