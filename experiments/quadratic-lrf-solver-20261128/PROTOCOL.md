# Frozen quadratic root-coordinate lift solver screen

Frozen after read-only selection of controls and before implementation or
solver measurement. This tests the exact quadratic presentation described
in [the prior derivation](../quadratic-root-lift-screen-20261125/SCREEN.md),
which represents the same two-point relation family as native LRF.

## Identity and controls

Use the existing `experiments/subspace-remainder-cost-20261125/manifest.json`
(SHA-256 `d30bf96488e1a382ca85f575ce9134453485a4fbf636bb6c49af33aa91c7f68a`)
cell `(n,k)=(23,11)`: modulus `8388641`, ordinary binary curve
`y²+xy=x³+894692`, basis `[1,2,...,2^10]`, 2,087 signed factor-base
points, and `dim(V²)=21`. Pick the first manifest target with a nonempty
native two-point relation set and the first with an empty set. A read-only
native scan selected indices 0 and 1, respectively:

- Positive `R=(3073458,1159937)`: two distinct canonical signed point pairs,
  512 linear candidates, 235 split quadratics.
- Negative `R=(1077632,4461296)`: zero pairs, 512 linear candidates,
  248 split quadratics.

Native source hashes: `csd/ic_rootfind.py` SHA-256
`727a14d638964fa19c487294a8d281c2cf87d3ef47fecefa6cefe7469fd58cc5`
and `csd/_rootfind.c` SHA-256
`a50bc1318f2fa37ecbf870ae4095dc5d68109ec1dcb53d7333111d0b474b152f`.
Gate primitive SHA-256:
`e30a00a48bc961ea98f5900dec3964e1c9c17a01c9a9ae07885c1a7faff3b7b0`.
Solver: local Kissat 4.0.4, one process per returned kernel assignment,
fixed seed zero.

## Algebraic predicate

For each nondegenerate target `R`, compute the native LRF affine solution
`s=part+sum(g_j ker_j)`. Let `e1(g)` and `e2(g)` be the resulting affine
field elements, and let `x(z)=sum(z_i 2^i)` range over the base subspace.
The lift imposes the `n=23` coordinate equations

`x(z)^2 + e1(g)*x(z) + e2(g) = 0`.

These equations have Boolean degree at most two in `(g,z)`. Every satisfying
assignment must project to a native LRF relation. The output must be
recovered as signed curve points and independently checked by group
addition. Block the returned kernel coordinate tuple `g` after each SAT
model. Two roots of one quadratic produce one canonical point pair.
Continue until UNSAT, a 256-model cap, or 30 seconds total cold query time.
Any incomplete run is censored.

Before timing, check equation values independently on all 512 kernel
assignments, compare their root sets against direct subspace enumeration,
and verify exact signed point pairs against native LRF and group addition.
Failed parity is a construction error and stops the timing panel.

## Cost comparison

Three fresh-process repetitions per target and arm. Charge Python startup,
field and curve setup, factor-base lifting, affine system construction,
CNF build/serialization, every solver process, output extraction and
verification. The native arm performs the complete two-point LRF query and
verifies its rows. Compare wall and CPU medians separately by target;
preserve raw output, conflicts, source hashes, input sizes and model counts.
The target-selection scan is outside both timed arms and supplies only the
positive/negative controls; it cannot support a yield estimate.

This screen measures input degree and solver cost. It does not by itself
measure algebraic solving degree, higher-arity relation yield, linear
algebra, or total ECDLP cost. Advance only if the exact complete solver
query beats the matched native arm, then measure degree and full pipeline.
