# Curve25519 order-eight symmetry and five-summand cost gate

Frozen before the checker output. Public parameters are RFC 7748 Curve25519.

1. Derive an order-eight point from the first Montgomery `u` in `[2,99]` with a rational lift whose `[l]` projection has order eight. Use the previous Curve25519 screen's Edwards addition and independently check that `2S=(1,0)`, `4S=(0,-1)`, `8S=O`.
2. For eight nonzero multiples of the RFC base point, check all sixteen `±P+kS` points, the translation formula, distinctness, and cofactor projections. Keep exceptional failures as data.
3. Derive the five-summand support bound from unordered multisets of size five on `B` signed columns and the RFC subgroup order `l`. Report it as a necessary cost gate, not an algorithm or an observed relation rate.
4. Include the complete script and its SHA-256 in the JSON output. No timed solver run is implied by this screen.
