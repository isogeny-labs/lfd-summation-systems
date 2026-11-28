# The ECC2K-130 trace kernel has the recorded integral Deligne lattice

Status: exact module argument, conditional only on the standard functorial
Deligne-module description of ordinary Weil restriction. This closes the
source-lattice identification left explicit in the
[target-subgroup transfer note](ecc2k130-target-transfer-20261128.md).
It does not identify the explicit principally polarized variety as a
Jacobian or construct a curve map.

## Setup and claim

Let `k=F_2`, `L=F_(2^131)`, and `E/k: y^2+xy=x^3+1`. Its Frobenius has
characteristic polynomial `X^2+X+2`; write its roots `alpha,beta`, with
`alpha*beta=2`. The ordinary elliptic curve has integral Deligne module
`O_F=Z[alpha]`, the full ring of integers of `F=Q(sqrt(-7))`.

For `W=Res_(L/k)(E_L)`, let `t:W->E` sum the conjugate components and put
`A=ker t`. The kernel is connected: over `L`, `t` is the sum map
`E_L^131->E_L`, split by including one component, so its kernel is
`E_L^130`.

**Claim.** The integral Deligne module of `A` is
`O_F[zeta_131]=O_K`, with Frobenius `alpha*zeta_131` and Verschiebung
`beta*zeta_131^(-1)`. It is the source lattice with basis
`zeta^j, alpha*zeta^j` for `j=0,...,129` in the
[explicit ppav record](../../experiments/ecc2k130-weil-factor/explicit_ppav.json).
Thus the recorded index-`D` inclusion from that lattice applies to the
actual connected trace kernel in the preceding transfer proposition.

## Integral module proof

The ordinary Deligne functor is covariant and preserves this exact sequence
of abelian varieties. Weil restriction from the cyclic extension induces
the 131 conjugate copies of the rank-two module `O_F`; their cyclic shift
is represented by `T`. Consequently

`M_W = O_F[T]/(T^131-1)`, `F_W=alpha*T`, `V_W=beta*T^(-1)`.

The relation `F_W*V_W=2` holds integrally, and `F_W^131=alpha^131`, as
required by base change to `L`. The trace `t` is evaluation at `T=1`:
`epsilon:M_W->O_F`, `sum a_j*T^j |-> sum a_j`. Its kernel is the
augmentation ideal `I=(T-1)M_W`. Since the geometric kernel of `t` is
connected, `M_A=I`.

Put `N(T)=1+T+...+T^130=Phi_131(T)`. Multiplication by `T-1` gives an
`O_F[T,T^(-1)]`-linear surjection `M_W->I`. Its kernel is exactly the
principal ideal `(N)`: in `O_F[T]`,
`(T-1)q` is divisible by `(T-1)N=T^131-1` exactly when `q` is divisible
by `N`. Therefore

`I = M_W/(N) = O_F[T]/(Phi_131(T)) = O_F[zeta_131]`.

Under this isomorphism `F` and `V` act as `alpha*zeta_131` and
`beta*zeta_131^(-1)`. The quadratic field discriminant is `-7`, while
the 131st cyclotomic field discriminant is a power of 131. Their coprime
discriminants give `O_F[zeta_131]=O_K`. The displayed basis follows
because `1,alpha` is an integral basis of `O_F` and
`1,zeta,...,zeta^129` is one of `Z[zeta]`.

The Deligne equivalence is stated in
[Deligne, *Ordinary abelian varieties over a finite field*](https://translations.thosgood.net/IM-8-1969-238.html).
The induced-module computation above fixes the integral lattice, not
merely the rational isogeny class.

## Independent characteristic-polynomial check

The module predicts

`P_A(X) = ((X^131-alpha^131)*(X^131-beta^131))/(X^2+X+2)`
`= (X^262-s_131*X^131+2^131)/(X^2+X+2)`.

The following integer long division, run against the committed
[`P_A.json`](../../experiments/ecc2k130-weil-factor/P_A.json), gives zero
remainder and agrees with all 261 pinned coefficients:

```sh
python3 -c 'import json; a=json.load(open("experiments/ecc2k130-weil-factor/P_A.json")); s=a["s_131"]; v=[0]*263; v[0]=2**131; v[131]=-s; v[262]=1; q=[0]*261; d=[2,1,1];
for k in range(260,-1,-1):
 c=v[k+2]; q[k]=c
 for j in range(3): v[k+j]-=c*d[j]
print("degree",len(q)-1,"remainder",v[:2],"pinned_match",q==a["P_A_coeffs_low_to_high"],"s",s)'
```

Output: `degree 260 remainder [0, 0] pinned_match True s -22283658519494248867`.
This check validates the rational Frobenius characteristic polynomial;
the augmentation-ideal argument supplies the stronger integral model.

## Remaining boundary

Combining this identification with the recorded isogeny of degree
`263*146505763881528721`, coprime to `#A(F_2)`, removes the source-model
caveat from the conditional subgroup-transfer result. The Jacobian
hypothesis remains open. Even if a curve exists, the abstract transfer
does not bound the degree of a subgroup-preserving `C_L->E_L` map or its
construction cost. Those are the next necessary gates before any
smooth-divisor relation-finding comparison.
