# ECC2K-130 short transfer vector search

Status: exact controls passed and a target-preserving O_K vector of degree
1,163 was certified. The original-basis PARI reductions timed out; a
cyclotomic-unit basis change made the same lattice reducible. The result is
conditional on the recorded ppav being a Jacobian and is a cover-map
component, not an end-to-end relation-finding result.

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

## Structured unit and completed reductions

The pinned polarization unit is a product of 69 circular units in the
real conductor-917 field. `optimize_unit_signs.py` uses their real
embeddings, the trial polarization, and the Cartan weight to screen choices
of inverse factors. It fixes seed `20261129` and uses 100 annealing runs of
90,000 steps. This double-precision screen only selected a vector; it
does not certify its degree or optimality.

`unit_precondition.py` constructs the selected algebraic unit exactly from
the recorded 35 flip indices. It checks that the induced 260-by-260 change
of O_K basis has determinant of absolute value 1, and computes the
preconditioned Gram matrix with exact integers. The selected unit has
degree **5,091** and nonzero target residue. Its matrix has maximum entry
bit length 15, versus very large coefficients in the original basis.

Both PARI `qflllgram` modes completed in this basis. Flags 0 and 1 returned
the same best basis vector, whose degree and target residue were recomputed
independently against the original Gram matrix:

```
degree                 1163
target residue         370943053133358845097284002776898450217
source Gram SHA-256     ed7e497ce4ab9d5ebf8be18f0a30e5468d296108a8f46a8ec55b91a451377b6d
reduced Gram SHA-256    c1fe7efebc5f0d7c89de186c1ed42626cbf977896a94c105dd5527756c8870a3
```

The exact 260 coordinates are in `UNIT_RESULT.json` and
`UNIT_RESULT_FLAG1.json`. They agree byte for byte. Reproduce from the
repository root:

```sh
python3 experiments/ecc2k130-weil-factor/short-transfer-search/optimize_unit_signs.py
python3 experiments/ecc2k130-weil-factor/short-transfer-search/unit_precondition.py --controls-only --seconds 30 --output experiments/ecc2k130-weil-factor/short-transfer-search/UNIT_CONTROLS.json
python3 experiments/ecc2k130-weil-factor/short-transfer-search/unit_precondition.py --seconds 180 --output experiments/ecc2k130-weil-factor/short-transfer-search/UNIT_RESULT.json
python3 experiments/ecc2k130-weil-factor/short-transfer-search/unit_precondition.py --flag 1 --seconds 60 --output experiments/ecc2k130-weil-factor/short-transfer-search/UNIT_RESULT_FLAG1.json
```

The vector's nonzero target residue proves that its trace-pullback acts
invertibly on the order-r rational subgroup, conditional on the algebraic
map and Jacobian interpretation in the preceding notes. Degree 1,163 is
above the 58 upper bound for the *minimum* vector in the full homomorphism
lattice; these are different lattice scopes. The result does not establish
that a genus-130 curve or evaluatable map exists.

## Full homomorphism lattice

`full_lattice.py` checks the entire `Hom_(F_(2^131))(E,B)` integral lattice
for the pinned module, beyond the `O_K` sublattice. Let
`T=O_K+Z*v/D` be the recorded ppav lattice, with `D=263*p2` and
`p2=146505763881528721`. An `O_F`-linear map from the elliptic module
`O_F` to `T` is determined by `b in T` with `alpha*b in T`. For
`b=a+t*v/D`, this condition reduces to `t*(alpha*v-k*v)=0 mod D`, where
`k=(alpha*v)_0` because `v_0=1`. The exact coordinate gcd is `263`, so
the least admissible `t` is `p2`. Therefore

```
Hom(E,B) = O_K + Z*(v/263),     [Hom(E,B):O_K] = 263.
```

The script expresses this extra generator in the certified cyclotomic-unit
basis and constructs the integral degree Gram matrix. Its determinant is
exactly `7^130*p2^2`, matching the previously recorded full-lattice
formula. The Gram SHA-256 is
`1c04f931d040b457213be7695c2758a03052033753453e44e67b03aa7598f947`;
its largest entry has 19 bits. These index, integrality, and determinant
checks are in `FULL_CONTROLS.json`.

Both PARI `qflllgram` modes completed in the full lattice. Each returned
minimum **among its 260 reduced basis vectors** of degree 1,163; the
best vector has target residue
`165394784958704872221552055564694390719`. The exact numerator over
263 is in `FULL_RESULT.json` and `FULL_RESULT_FLAG1.json`, and the two
files agree on this vector. Its numerator is divisible by 263 in all 260
coordinates, so this particular vector is already in `O_K`. This is not
a proof that 1,163 is the lattice minimum. The full-lattice degree-58
existence bound remains a separate, unconstructed witness.

The [target-action audit](../../../docs/proofs/ecc2k130-short-transfer-target-action-20261128.md)
shows that the zero-action sublattice has index `r` and itself contains
a nonzero vector of degree at most 115 by Blichfeldt's bound. The
degree-58 bound alone does not certify that its witness preserves the
rational target subgroup. The explicit degree-1163 vector above does have
certified nonzero action. Check both integer bounds with
`python3 experiments/ecc2k130-weil-factor/short-transfer-search/target_action_bound.py`.

Reproduce the full-lattice checks from the repository root:

```sh
python3 experiments/ecc2k130-weil-factor/short-transfer-search/full_lattice.py --controls-only --seconds 30 --output experiments/ecc2k130-weil-factor/short-transfer-search/FULL_CONTROLS.json
python3 experiments/ecc2k130-weil-factor/short-transfer-search/full_lattice.py --seconds 120 --output experiments/ecc2k130-weil-factor/short-transfer-search/FULL_RESULT.json
python3 experiments/ecc2k130-weil-factor/short-transfer-search/full_lattice.py --flag 1 --seconds 120 --output experiments/ecc2k130-weil-factor/short-transfer-search/FULL_RESULT_FLAG1.json
```

## Remaining gate

Search the full homomorphism lattice for a degree near its bound, and
continue reduction or structured combinations in O_K. The main geometric
gate is to construct an actual genus-130 curve and evaluatable map. Only
then can relation yield, solver degree, and full target-specific cost be
compared with rho and other matched methods.
