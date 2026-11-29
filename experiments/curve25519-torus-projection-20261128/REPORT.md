# Prime-subgroup bridge for Curve25519 torus coordinates

The [torus-coset candidate](../curve25519-torus-coset-20261128/REPORT.md)
is described by x-coordinates of points on the full Curve25519 group.
To use them as columns in its prime-order subgroup of order `L`, map
each lifted point `V` to `[8]V`. The [frozen checker](check.py)
recovered the first 32 lifts in the published coset sample and
verified that all 32 projected points are nonidentity, killed by
`[L]`, and distinct up to sign. This is an exact sample check, not a
count for the entire coset.

For any prime-subgroup target `Q`, set `Q'=[8^(-1) mod L]Q`.
Then `[8]Q'=Q`, and the full preimage of `Q` is
`Q'+E(F_p)[8]`. The checker found an order-eight rational torsion
generator and verified all eight preimages of the standard `u=9`
basepoint. Consequently, a projected five-column relation
`[8](V_1+...+V_5)=Q` is equivalent to one of eight full-curve
relations `V_1+...+V_5=Q'+T`, with `T` among those torsion points.
For a two-point sample, the checker verified the difference is the
fourth multiple of its order-eight generator. The same group identity
applies to five points; the check does not locate a five-point
decomposition of the standard target.

This bridge gives a sound way to keep the torus membership equations
on the original x-coordinates while collecting prime-subgroup
columns. It adds a constant eight target branches. It does not show
that any branch can be solved within the per-target cost needed for
`O(p^(2/5))` IC, nor does it establish full-base cardinality or
independent relation yield. The [raw points and hashes](projection.json)
permit exact replay.

Replay: `PYTHONDONTWRITEBYTECODE=1 python3 experiments/curve25519-torus-projection-20261128/check.py`.

SHA-256: `PROTOCOL.md` `8cf111d9be8137827763262de4cbc572e472f79cc291a8bd4659161ca4fdd711`;
`check.py` `9be1aad24b261fabfa7cf221957abd4ab348de98eb1fe8886af42af32377c038`;
`projection.json` `e1b143572a6266fbee8dbdb6fb6ab77db2af35fac441bc64093824616138f743`.
