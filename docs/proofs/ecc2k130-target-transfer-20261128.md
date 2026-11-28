# Target-subgroup transfer to the explicit ECC2K-130 ppav

Status: conditional group-theoretic proof and local arithmetic check. The
principally polarized variety below has **not** been identified as a Jacobian,
and no curve or evaluatable map is supplied. This note sharpens the target
subgroup caveat in the [isogeny-evaluation report](../../experiments/ecc2k130-weil-factor/round2/isogeny-evaluation/REPORT.md).

## Proposition

Let `k=F_2`, `L=F_(2^131)`, and let `E/k` be `y^2+xy=x^3+1`. Write
`W=Res_(L/k)(E_L)`, let `t:W->E` be the sum of the 131 conjugates, and let
`i:E->W` be the diagonal map. Let `A` be the identity component of `ker t`.
The [explicit ppav record](../../experiments/ecc2k130-weil-factor/explicit_ppav.json)
describes a principally polarized `B/k` and an isogeny `psi:A->B` of degree
`D=263*146505763881528721=38531015900842053623`. Assume that `B`, with
its stated principal polarization, is isomorphic over `k` to `J(C)` for a
smooth genus-130 curve `C/k`.

Then there exists a nonconstant `L`-map `f:C_L->E_L` whose trace-pullback
`Phi_f:W->J(C)` is an isomorphism on the order-`r` rational subgroup,
where `r=#A(k)=680564733841876926932320129493409985129`. This is an
**existence** result. It places no useful upper bound on `deg f` or on the
cost of constructing or evaluating `f`.

## Proof

The diagonal and trace satisfy `t*i=[131]`. Define the integral
endomorphism `P=[131]_W-i*t`. Then `t*P=0`. Because `W` is connected,
`P(W)` lies in the identity component `A` of `ker t`; and for `a in A`,
`P(a)=[131]a`. Thus `Psi=psi*P:W->B` restricts to `[131]*psi` on `A`.

The pinned Weil polynomial gives `#A(k)=r`; the ppav has the same point
count because it is k-isogenous to A. Since `gcd(r,131*D)=1`, the finite
kernel of `psi` misses `A(k)`, and `[131]` is invertible on this group.
Consequently `Psi` maps `A(k)` bijectively onto `B(k)`. In particular, it
preserves the unknown scalar of every point in that prime-order group.

It remains to realize `Psi` as a trace-pullback. After base change to `L`,
`W_L` is the product of the 131 Galois-conjugate copies of `E_L`. An
`k`-homomorphism `W->B` is determined by its restriction `h:E_L->B_L` to
one component; its other component maps are the Galois conjugates of `h`.
Equivalently, `Psi` is the sum of the conjugates of `h`.

The Weil bound gives `#C(L) >= 2^131+1-260*2^(131/2)>0`, so choose a
point of `C(L)` as Abel-Jacobi basepoint. Under the canonical principal
polarizations of `E` and `J(C)`, the dual of `h` is a homomorphism
`u:J(C)_L->E_L`. Compose `u` with the Abel-Jacobi map to obtain
`f:C_L->E_L`. The standard functoriality of Jacobians identifies
`f^*=h`. Since `Psi|A=[131]*psi` is nonzero, `h` and `f` are nonzero;
`f` is therefore nonconstant. Its conjugate-sum pullback is exactly
`Psi`, which proves the proposition.

The product decomposition and conjugate-sum argument are spelled out here
to fix the direction of the Weil-restriction adjunction; the curve-to-
Jacobian pullback/pushforward convention is also described in
[Galbraith, *Mathematics of Public Key Cryptography*, §10.5](https://www.math.auckland.ac.nz/~sgal018/crypto-book/main.pdf).

## Reproducible arithmetic check

The input files are
[`P_A.json`](../../experiments/ecc2k130-weil-factor/P_A.json) (SHA-256
`55b88e2aced066d69ba9408cb101051dbb903ed490a791449baa2fcff7a00fa2`)
and [`explicit_ppav.json`](../../experiments/ecc2k130-weil-factor/explicit_ppav.json)
(SHA-256 `6b91b86d53c2d197027cbd35a88a2c9911b2d44917707680298e83dcbc47b483`).
From the repository root:

```sh
python3 -c 'import json,math; a=json.load(open("experiments/ecc2k130-weil-factor/P_A.json")); b=json.load(open("experiments/ecc2k130-weil-factor/explicit_ppav.json")); r=a["num_A_F2"]; d=int(b["lattice"]["degree"]); print(r,sum(a["P_A_coeffs_low_to_high"]),d,math.gcd(r,131*d),d==263*146505763881528721)'
```

The output is
`680564733841876926932320129493409985129 680564733841876926932320129493409985129 38531015900842053623 1 True`.
This checks the numerical premise, not the conditional Jacobian hypothesis.
The identification of the record's source lattice with the connected norm
kernel `A` is also taken from the existing Deligne-module construction;
the arithmetic command alone does not establish that model identification.

## Cost and construction boundary

The preceding [isogeny-evaluation report](../../experiments/ecc2k130-weil-factor/round2/isogeny-evaluation/REPORT.md)
bounded the **minimum** cover degree by 58 if the explicit ppav were a
Jacobian. The present proof produces some target-preserving `f`, but its
degree need not be that minimum. It does not prove that a degree-at-most-58
map preserves the order-`r` subgroup. The required next gate is to construct
`C` and an explicit low-degree `f`, evaluate `Phi_f` on the public subgroup
generator, and verify that the result has order `r`. Only then can divisor
relation finding and the full target-specific cost be compared with rho.
