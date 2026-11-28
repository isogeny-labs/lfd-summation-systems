# Degree of the two-conjugate ECC2K-130 transfer

Status: conditional algebraic construction and exact arithmetic for the
recorded principally polarized Deligne module. A genus-130 curve and a map
from that curve have not been constructed.

## Proposition

Use the notation and hypotheses of the
[target-subgroup transfer note](ecc2k130-target-transfer-20261128.md), and
the integral identification in the
[trace-kernel note](ecc2k130-trace-kernel-lattice-20261128.md). In particular,
`W=Res_(F_(2^131)/F_2)(E)`, `A=ker(t)^0`, `tau` cyclically permutes the 131
conjugate factors, and `psi:A->B` is the recorded isogeny of degree
`D=38531015900842053623`. Let `r=#A(F_2)` be
`680564733841876926932320129493409985129`.

The map `Theta=psi*(1-tau):W->B` restricts to an isomorphism
`A(F_2)->B(F_2)`. If the recorded principally polarized `B` is `J(C)` for
a smooth genus-130 curve `C/F_2`, then `Theta` is the trace-pullback of an
`F_(2^131)`-map `f:C->E`. For the recorded polarization, this particular
map has degree

```
47854273265022232102826345227120052967040748573575571774702750000912547679364278578102007838202674398816559551304288845
```

This is a 395-bit degree. It is the degree of this explicit homomorphism,
not a lower bound on all subgroup-preserving maps. The prior degree-58
Blichfeldt bound concerns the minimum of the full homomorphism lattice and
does not identify a vector outside the subgroup-killing congruence.

## Proof

Because `t*tau=t`, the image of `1-tau` lies in `ker(t)`. The image is
connected, so it lies in `A`. On the integral Deligne module `A=O_F[zeta_131]`
from the trace-kernel note, `tau` acts by `zeta_131`. Therefore

```
deg((1-tau)|A) = |Norm_(K/Q)(1-zeta_131)| = 131^2.
```

The first equality is the degree formula for an isogeny on an ordinary
Deligne module; the second follows from `Phi_131(1)=131` and the quadratic
extension `K/Q(zeta_131)`. Thus `Theta|A` is an isogeny of degree
`D*131^2`. The pinned point count and `gcd(r,D*131^2)=1` show that its
kernel misses `A(F_2)`. Since `A(F_2)` and `B(F_2)` have the same order,
the restriction is an isomorphism.

After base change to `F_(2^131)`, restrict `Theta` to one copy of `E` in
`W`; call the restriction `h`. In the induced-module coordinates of the
trace-kernel note, `(1-tau)` sends that component to `1-tau`, which is
`-1` under the identification `(tau-1)O_F[tau] ~= O_F[zeta_131]`.
Consequently `h` is represented by the vector `-1` in the source
`O_K` of `psi`. If `B=J(C)`, the dual of `h`, composed with the Abel-Jacobi
map, gives `f:C->E`, and the conjugate-sum of `f^*=h` is `Theta`.

Let `alpha` satisfy `alpha^2+alpha+2=0`, so `1,alpha` is the standard
integral basis for `O_F`. The canonical alternating pairing on `E` has
`Omega_E(1,alpha)=1` after choosing orientation. Pulling the principal
polarization of `B` back by `h` multiplies this pairing by `deg(f)`.
The sign of the vector `-1` does not affect its norm; hence
`deg(f)=Omega_B(psi(1),psi(alpha))`. The recorded construction gives this
pairing on `O_K` as `Omega0 * multiplication_by(u*m)`.

Writing the numerator of `u*m` as `a(zeta)+alpha*b(zeta)`, the first row
of the Cartan pairing and `alpha*(a+alpha*b)=-2b+alpha*(a-b)` give

```
deg(f) = [2*(a_0-b_0) - (a_1-b_1)] / 131.
```

This is a positive integer by the recorded integrality and positivity
checks. The exact calculation below gives the displayed 395-bit value.

## Reproduction

Run from the repository root with the Python and `flint` environment used
by `construct_ppav.py`. First run that constructor to check the pinned
isogeny degree and polarization hash. Then evaluate the single pairing:

```sh
python3 experiments/ecc2k130-weil-factor/construct_ppav.py
python3 - <<'PY'
import json, math, sys
sys.path.insert(0, 'experiments/ecc2k130-weil-factor')
import flint
from ppav_unit import build_unit

phi = flint.fmpz_poly([1] * 131)
z = flint.fmpz_poly([0, 1])
zi = flint.fmpz_poly([-1] * 130)
def mul(v, w):
    a, b = v
    c, d = w
    return ((a*c - 2*b*d) % phi, (a*d + b*c - b*d) % phi)

unit = tuple(flint.fmpz_poly(v) for v in build_unit()[0])
series = flint.fmpz_poly([0] + list(range(1, 131))) % phi
even = flint.fmpz_poly([int(j % 2 == 0) for j in range(131)]) % phi
invnum = z * series * even % phi
mnum = (zi * invnum % phi, (z + zi) * invnum % phi)
a, b = mul(unit, mnum)
numerator = 2*(int(a[0])-int(b[0])) - (int(a[1])-int(b[1]))
assert numerator % 131 == 0
d = numerator // 131
pa = json.load(open('experiments/ecc2k130-weil-factor/P_A.json'))
ppav = json.load(open('experiments/ecc2k130-weil-factor/explicit_ppav.json'))
r = pa['num_A_F2']
D = ppav['lattice']['degree']
print('degree', d, 'bits', d.bit_length())
print('target gcd', math.gcd(r, D*131*131))
assert d == 47854273265022232102826345227120052967040748573575571774702750000912547679364278578102007838202674398816559551304288845
assert d.bit_length() == 395 and math.gcd(r, D*131*131) == 1
PY
```

The constructor reports isogeny degree `38531015900842053623` and
principal matrix SHA-256
`4ab7dd31504657e5ad4f180a96dbd9e5838d4cfaeb9c7fe7fccde26b988b94a4`.
The second command prints the displayed degree, `bits 395`, and
`target gcd 1`.

## Next gate

The direct vector `1` establishes an exact target-preserving witness
conditional on `B=J(C)`, but its cover degree is too large to serve as the
desired low-degree witness. Search the full homomorphism lattice for a
short vector whose induced map on `A(F_2)` is nonzero, certify its degree
with the exact pairing, and construct `C` and the corresponding map before
measuring relation collection and total cost.
