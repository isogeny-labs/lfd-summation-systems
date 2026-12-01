# Independent mathematical review: quadratic sign residues

Lead: `LFD-ECC2K130-NONGALOIS-COVER`

Scope: the fixed curve `E/F2: y^2 + xy = x^3 + 1`. This note reviews mathematical arguments; it does not certify Rust compilation, repository admission, or existence of the required symmetric-monodromy cover.

## 1. Reviewed predecessor

The differential `omega = dx/x` is the invariant differential of this nonsingular Weierstrass model. It is regular and nowhere zero, despite the displayed denominator. As a logarithmic differential it is fixed by Cartier.

For each closed point P, choose a uniformizer t and identify the completed local field with k(P)((t)). Write

`omega = (c_0 + c_1 t + ...) dt`, with `c_0 != 0`.

The local Cartier formula gives

`Res(h^2 omega) = Res(h C(omega))^2 = Res(h omega)^2`.

Consequently `Tr_{k(P)/F2} Res((h^2+h) omega) = 0`. A regular summand also contributes zero residue. Locally reducing a global Artin-Schreier right-hand side therefore preserves its traced residue at each point. The global residue theorem then proves

`sum_P Tr_{k(P)/F2} Res(f_P omega) = 0`.

This verifies the predecessor's necessary condition. A rational simple-jump branch has reduced part `t^-1`, since the only nonzero coefficient is 1; its traced residue is 1. One such branch is impossible. For a ramified quadratic cover the different degree is even and at least 4, so its genus is at least 3.

## 2. Sufficiency on this fixed base field

For distinct existing closed points P_i, prescribe reduced principal parts

`p_i = sum_{j odd, 1<=j<=m_i} a_{i,j} t_i^-j`,

where `m_i` is positive and odd and `a_{i,m_i} != 0`. Let `A = sum_i m_i P_i`, and let `P_A` be the full principal-parts vector space with these pole bounds. Its F2-dimension is `deg A`.

For nonempty support, genus-one Riemann-Roch gives `dim L(A)=deg A`; the kernel of the principal-parts map from `L(A)` consists exactly of F2 constants. Hence its image has dimension `deg A - 1`.

Define the linear functional

`Lambda((p_i)) = sum_i Tr_{k(P_i)/F2} Res(p_i omega)`.

It is nonzero: at any selected P, the coefficient of `t^-1` pairs with the nonzero `c_0`, and the finite-field trace pairing is nondegenerate. Thus `ker Lambda` has dimension `deg A - 1`. The global residue theorem gives `image(L(A)) subset ker Lambda`, so equality holds.

Therefore a prescribed reduced principal-part tuple is realized by a global rational function with no other poles if and only if `Lambda=0`. The resulting equation `z^2+z=f` gives the prescribed branch points and odd jumps; the nonempty odd-pole support ensures geometric connectedness.

This is a theorem about ramified principal parts. It does not prescribe all regular local Artin-Schreier classes or Frobenius splitting behavior. It does not count isomorphism classes of covers. Unramified twists are additional data.

The use of F2 matters: its absolute trace is exactly the base-field-valued residue obstruction. The same argument cannot replace a field-valued condition by an absolute-trace condition over F_{2^r} without further work.

## 3. Explicit criterion and exact counting

The compatibility bit is

`Lambda = sum_i Tr(sum_{j odd} a_{i,j} c_{i,j-1})`.

Set `d_i = deg(P_i)`, `q_i=2^d_i`, `r_i=(m_i+1)/2`. There are

`A_i = (q_i-1) q_i^(r_i-1)`

reduced principal parts with exact jump m_i.

If `m_i=1`, the numbers of such parts contributing residue bit zero and one are respectively

`N_i(0) = q_i/2 - 1`, `N_i(1)=q_i/2`.

If `m_i>=3`, the leading coefficient can be fixed nonzero while `a_{i,1}` remains free. Because `c_{i,0}!=0`, exactly half of all choices give each residue bit:

`N_i(0)=N_i(1)=A_i/2`.

Thus the number of compatible tuples on this fixed support and fixed local coordinates is

`N_good = (product_i A_i + product_i (N_i(0)-N_i(1)))/2`.

In particular:

* If at least one jump is at least 3, `N_good=(product_i A_i)/2`.
* If every jump is 1, `N_good=(product_i(q_i-1)+(-1)^s)/2`, where s is the number of closed branch points.

It follows that the only unrealizable nonempty branch/jump profiles at existing distinct closed points are an odd number of rational jump-one points, with no other branches. Any nonrational branch or any higher odd jump gives at least one realizable choice of principal parts. This statement does not say that every coefficient tuple is compatible.

Point availability must be checked independently. Here `#E(F2)=4`, `#E(F4)=8`, and `#E(F8)=4`, so E has four degree-one places, two degree-two places, and no degree-three places. A proposed degree-three branch is unavailable even if a purely formal residue calculation would allow it.

## 4. Exact algebraic controls

Let `h=x^2+x+1` and write `a^2+a+1=0` in F4.

| Right-hand side f | Branch data | Different degree | Genus | F2 points |
| --- | --- | ---: | ---: | ---: |
| `y/x` | O and (0,1), both rational jump 1 after local reduction | 4 | 3 | 4 |
| `y` | O, rational jump 3 | 4 | 3 | 3 |
| `y/h` | `{(a,a),(a^2,a^2)}`, one closed degree-two jump-one point | 4 | 3 | 4 |
| `xy/h` | O jump 1 and the same degree-two jump-one point | 6 | 4 | 5 |

For `y/h`, the apparent denominator zeros at `(a,0),(a^2,0)` cancel. Implicit differentiation gives `dy/dx=y/x+x`; at y=0 this is x, and `h'=1`, so the regular limiting value is x. For `xy/h`, the regular limiting value is x^2. These canceled points must not be counted as branch points by a point-count implementation.

At `(a,a)`, the residue of `(y/h) omega` is 1, whose F4/F2 trace is zero. The residue of `(xy/h) omega` is a, whose trace is one; this cancels the rational contribution at O. This explicitly verifies compatibility of one rational simple branch together with one nonrational simple branch.

At O, use `t=x/y`. Direct differentiation of the curve gives `dt=t^2 dx`; the leading expansions are `x=t^-2+t^-1+...` and `y=t^-3+t^-2+...`. Removing `t^-2` from y by adding `(t^-1)^2+t^-1` produces the reduced part `t^-3+t^-1`. Its two residue contributions cancel.

These rational-point counts follow directly by inspecting the four F2 base points, assigning one point over a totally ramified rational point, and assigning two or zero points over a regular point according to whether f is 0 or 1. They are mathematical checks, not a claim of executed Rust results.

## 5. All genera in the allowed sign interval occur

For every integer `g>=3`, the global function `f_g=x^(g-3)y` has its only pole at O, of exact odd order `2g-3`. Therefore the smooth projective normalization of

`z^2+z=x^(g-3)y`

is geometrically connected and has different degree `2g-2`, hence genus g. In particular every genus `3<=g<=131` occurs among quadratic covers of this E with different at most 260.

This family establishes that the sign quotient's genus/different budget alone cannot further shrink that interval. These covers have not been shown to lift to the required S_n cover or to meet its frozen Weil-polynomial constraints.

## 6. Conductor comparison and limits

Let M/E be the Galois closure of a separable degree-n cover C/E whose arithmetic monodromy acts as the natural S_n action. Let rho be the n-dimensional permutation representation over a characteristic-zero coefficient field; its determinant is the sign character chi. For every ramification subgroup H, if chi is nontrivial then rho is nontrivial, so

`codim chi^H <= codim rho^H`.

The nonnegative weighted ramification-group formula for the Artin conductor implies `a_P(chi)<=a_P(rho)` at every point. The conductor-discriminant identity identifies these with the local discriminant exponents of the quadratic sign quotient D/E and C/E respectively. Summing with residue degrees yields

`deg Diff(D/E) <= deg Diff(C/E)`.

Under the frozen `g(C)=131`, `g(E)=1` assumptions, Riemann-Hurwitz gives `deg Diff(C/E)=260`. A ramified quadratic sign quotient is geometrically connected and therefore has `3<=g(D)<=131`.

There is a useful equality condition: if `g(D)=131`, then every nontrivial inertia group in the natural permutation action is a single transposition subgroup `C2`. Indeed all weighted differences `codim rho^H - codim chi^H` must vanish. At the inertia group itself this forces `codim rho^H=1`; for a permutation representation that means `n - #orbits(H)=1`, so H fixes n-2 letters and acts as C2 on the remaining pair. Thus a maximal-genus sign quotient cannot accompany extra even-sign ramification or larger inertia. This constrains a future lifting problem but does not by itself obstruct a lift.

D is generally a quotient of the Galois closure, not a quotient of C. In particular one cannot infer that D is ordinary merely from ordinarity of C. Neither a sign quotient, a compatible branch profile, nor a full interval of possible sign genera proves the required genus-131 curve exists. The nonabelian lifting/embedding problem, frozen Frobenius/Weil conditions, explicit target action, evaluatable transfer, relation yield, and full transfer cost remain separate obligations.

## 7. Primary references inspected

1. John Tate, *Residues of differentials on curves*, Ann. Sci. ENS 1 (1968), 149-159. Theorem 3 and its corollary prove the global residue theorem over arbitrary characteristic; Theorem 4 handles trace compatibility; Section 4 explains residue duality. https://www.numdam.org/item/10.24033/asens.1162.pdf
2. The Stacks Project, Tag 0BS6, Lemma 53.5.2, Riemann-Roch and curve duality. https://stacks.math.columbia.edu/tag/0BS6
3. Jeremy Booher and Bryden Cais, *a-Numbers of Curves in Artin-Schreier Covers*, arXiv:1807.10313v3. Equation (1-4) gives the local Cartier formula; Lemma 3.5 states the odd-pole ramification jump; the local computation following Lemma 3.7 gives different exponent `(p-1)(m+1)`. https://arxiv.org/pdf/1807.10313
4. Jeremy Booher and Rachel Pries, *Realizing Artin-Schreier covers of curves with minimal Newton polygons in positive characteristic*, arXiv:2003.09027v2. This paper constructs covers over an algebraic closure and explicitly notes on page 3 that its patching construction does not control the field of definition. It must not be used as a finite-F2 realization theorem. https://arxiv.org/pdf/2003.09027
5. John W. Jones and David P. Roberts, *The tame-wild principle for discriminant relations for number fields*, Algebra & Number Theory 8 (2014), Section 3C. This reviews permutation conductors and the nonnegative inertia-character formula in the number-field setting; the argument in Section 6 above uses the corresponding standard local-field identities in equal characteristic. https://msp.org/ant/2014/8-3/ant-v8-n3-p04-s.pdf

## Review disposition

Pass for the explicitly stated residue criterion, genus-one sufficiency proof, coefficient counts, control geometry, genus-family construction, and conductor equality condition. This is independent mathematical review, not formal proof-assistant certification. Rust compilation/execution and remote workflow status must be reported separately.
