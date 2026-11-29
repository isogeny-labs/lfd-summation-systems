# Curve25519 prime-subgroup projection of torus points

Freeze before the checker. Use RFC 7748 `p=2^255-19`, Montgomery
`A=486662`, prime subgroup order
`L=2^252+27742317777372353535851937790883648493`, and cofactor 8.
Read the published first 1024 torus traces from
`../curve25519-torus-coset-20261128/torus-coset.json`; use the first
32 whose recorded character is nonnegative. Recover a deterministic
square root of each Montgomery RHS, verify the curve equation, project
by `[8]`, verify `[L]` kills the projected point, and count distinct
signed subgroup columns. Retain each input and projected point.

Recover a lift of the standard `u=9` basepoint and verify its order
`L`. Compute `Q'=[8^(-1) mod L]Q`, and verify `[8]Q'=Q`.
Find an order-eight rational torsion generator, enumerate all eight
`Q'+T` preimages, and verify they all map to `Q` under `[8]`.
For the first two sampled torus points, verify that their sum differs
from the prime-subgroup preimage of its projected sum by one of those
eight torsion points. This checks the cofactor bridge; it does not
find a decomposition of the standard target or bound solver cost.

Record source, protocol, and script hashes. This is exact point
arithmetic on a fixed sample, not a factor-base cardinality proof.
