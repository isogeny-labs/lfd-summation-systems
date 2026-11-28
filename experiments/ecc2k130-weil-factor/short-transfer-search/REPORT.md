# ECC2K-130 short transfer vector search

Status: exact controls passed; short-vector search incomplete. The two
bounded PARI reductions returned no basis before their caps. Neither timeout
is evidence that short target-preserving vectors are absent.

## Exact setup

For the pinned principally polarized module B, the script constructs the
260-dimensional integer Gram matrix G on the source O_K basis. For
`c=a(zeta)+alpha*b(zeta)`, `deg(h_c)=c^t G c/2`, conditional on B being a
Jacobian and h_c arising from a curve map. The construction uses the
recorded `u*m` polarization in `construct_ppav.py`; its Gram SHA-256 is
`ed7e497ce4ab9d5ebf8be18f0a30e5468d296108a8f46a8ec55b91a451377b6d`.

On the rational order-r line, `F=alpha*zeta=1`. Of the two roots of
`alpha^2+alpha+2` modulo r, exactly one has `Phi_131(alpha^-1)=0`:

```
r       = 680564733841876926932320129493409985129
alpha_r = 196511074115861092422032515080945363956
zeta_r  = 242026829863007917255143807206232310586
```

Thus the target test for c is the exact residue
`a(zeta_r)+alpha_r*b(zeta_r) mod r`. Zero means the associated transfer
kills this rational subgroup; nonzero means it is invertible on it. This
criterion is for the O_K sublattice, not yet for every vector in the full
homomorphism lattice.

`CONTROLS.json` independently records that the degree of 1 matches the
[two-conjugate proof](../../../docs/proofs/ecc2k130-two-conjugate-degree-20261128.md),
the degree of alpha is twice that value, and `alpha*zeta-1` has target
residue zero while retaining positive degree.

## Bounded attempts

From the repository root:

```sh
python3 experiments/ecc2k130-weil-factor/short-transfer-search/search.py --controls-only --seconds 30 --output experiments/ecc2k130-weil-factor/short-transfer-search/CONTROLS.json
python3 experiments/ecc2k130-weil-factor/short-transfer-search/search.py --seconds 180 --output experiments/ecc2k130-weil-factor/short-transfer-search/RESULT.json
python3 experiments/ecc2k130-weil-factor/short-transfer-search/search.py --flag 1 --seconds 150 --output experiments/ecc2k130-weil-factor/short-transfer-search/RESULT_FLAG1.json
```

PARI `qflllgram` flag 0 exceeded 180 seconds; flag 1 exceeded 150 seconds.
The result files preserve these as `censored_timeout`. The script recomputes
every returned candidate's degree using exact integer arithmetic before
reporting it, but neither capped call returned a candidate.

## Remaining gate

Find a short vector in the full homomorphism lattice or its O_K sublattice,
verify its exact degree and nonzero target residue, then construct an
actual genus-130 curve and map before any relation-cost comparison. A
different reduction strategy may exploit the cyclotomic structure instead
of presenting a 260-by-260 Gram matrix with very large coefficients to a
generic LLL implementation.
