# Independent target-branch oracle

Freeze before running Sage. Use the committed five-summand input
manifest `../curve25519-torus-five-solver-20261128/manifest.json` and
the exact yield source `../curve25519-torus-yield-20261128/yield.json`.
Construct the Montgomery reduction as a Sage elliptic curve over
`F_11549`, independently verify its order `11404=4*2851`, and verify
the subgroup generator order 2851 and the fixed query point.

For each of the eight torus lifts, choose the rational point whose
cofactor-4 projection matches the source column. For the first
eight-column random control, compute the unique prime-subgroup
preimage under cofactor 4. Enumerate every unordered five-term
multiset of each base's 16 signed points. Compare the full-curve sum
x-coordinate with all four target-preimage x-coordinates from the
input manifest; retain every matching multiset and its signed sum.
Check each match maps under cofactor 4 to either the fixed query or
its negative, and record all zero-count branches. Do not use the
manifest's positive witness rows or solver output to form the oracle.
Keep source hashes and exact counts. This is an offline correctness
oracle, not an IC relation-finding algorithm or timing sample.
