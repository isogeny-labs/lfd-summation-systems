# Target action of short ECC2K-130 transfer maps

The full homomorphism lattice has a nonzero vector of polarization degree at
most **58**. This fact alone does not say whether that vector acts nontrivially
on the rational order-`r` target subgroup. In fact, the *zero-action*
sublattice also has a nonzero vector of degree at most **115**. Both are
existence bounds, and neither supplies coordinates for its vector.

## Lattices and action

Use the pinned principally polarized `B/F_2` and
`L=F_(2^131)` in the [full-lattice report](../../experiments/ecc2k130-weil-factor/short-transfer-search/REPORT.md).
The exact integral rank-260 lattice is
`H=Hom_L(E_L,B_L)=O_K+Z*(v/263)`. Its degree Gram matrix `G` satisfies

```
det G = 7^130 * p2^2,
p2 = 146505763881528721.
```

Write `r=680564733841876926932320129493409985129`. Trace of the Galois
conjugates of `h in H` restricts to scalar multiplication on the rational
order-`r` subgroup of the trace kernel. Call this scalar `a(h) mod r`.
Addition of homomorphisms adds scalars, so `a:H -> Z/rZ` is a lattice
homomorphism. The source basis vector `1 in O_K` has `a(1)=1`, by the
exact target-residue calculation in `search.py`. Hence `a` is onto and
`H_0=ker(a)` has index `r`. Its Gram determinant is therefore
`det(G|H_0)=r^2 det G`.

This action is a **trace action**. The degree of an individual
`h:E_L -> B_L` cannot by itself bound the kernel of the induced map from
the trace kernel to `B`: conjugate contributions may cancel. The saved
control `alpha*zeta-1` has zero target residue and positive degree. Its
degree is large, so it does not identify the action of the as-yet
unconstructed degree-58 vector.

## Separate existence bounds

For a positive definite rank-260 Gram lattice, [Blichfeldt's Hermite bound](https://pmc.ncbi.nlm.nih.gov/articles/PMC6743704/)
gives a nonzero vector with squared length at most
`gamma_260 * (det G)^(1/260)`, where
`gamma_260 <= (2/pi) * (131!)^(1/130)`. The polarization degree is half
the squared length. Substitution yields

```
min_{h in H, h != 0} deg(h)
    <= sqrt(7)/pi * (131! * p2)^(1/130) < 59,

min_{h in H_0, h != 0} deg(h)
    <= sqrt(7)/pi * (131! * p2 * r)^(1/130) < 116.
```

Degrees are integers, giving the stated bounds of 58 and 115. The second
inequality is a bound **inside the zero-action sublattice**. It does not
show that the shortest vector of `H` has zero action, nor that every vector
of degree at most 58 does. It makes clear why a generic short-vector
existence theorem cannot certify target preservation here.

The completed reduction in `FULL_RESULT.json` constructs a degree-1163
vector with nonzero target residue. Thus target-preserving vectors exist in
this specific algebraic lattice. Neither existence inequality improves
that explicit degree or makes an evaluatable cover map available.

## Exact replay

Run from the repository root:

```sh
python3 experiments/ecc2k130-weil-factor/short-transfer-search/target_action_bound.py
```

The script reads the full-lattice determinant control, uses the elementary
lower bound `pi > 314159/100000`, raises both inequalities to the 130th
power, and checks them using integers. The determinant and action formula
are conditional on the pinned Deligne-module and polarization
identification. Calling the vectors cover maps also requires `B` to be
the Jacobian of a smooth genus-130 curve; that geometric question remains
open.
