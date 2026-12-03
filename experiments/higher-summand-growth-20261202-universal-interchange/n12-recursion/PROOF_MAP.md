# N12 canonical summation recursion: instance gate

Parent PR #365. N11 is frozen at source SHA256
`a93f3f07d87a6846550b7b48387466e485b9513fa705ec5dd09c70ecd44308da`.
This gate precedes the N12 source edits. Runtime's separate source map and
the independent review have separate owners.

## Exact object and endpoint

For every commutative ring R, parameters a,b, and sequence u : Nat -> R,
P_j is a polynomial in its final argument T and represents S_(j+3).
It consumes exactly the first j+2 entries of u. P_0 is the literal S3
quadratic in the canonical source; P_(j+1) is the fixed-degree resultant
of P_j(prefix,Z) and S3(u_(j+2),T,Z), prescribed degrees (2^(j+1),2).
Scalar S_(j+3) is P_j evaluated at u_(j+2).

The first endpoints are exact coefficient-ring naturality, finite-prefix
dependence, the literal source-form successor equation, and last-variable
natDegree(P_j) <= 2^(j+1). This is an upper bound, not an equality or a
multivariate coordinate-support bound. Raw m-input S_(m+1) uses j=m-2
when m>=2; an eventual Fin-indexed raw adapter must retain that constraint.

## Six-field gate

1. **Structure above:** CommRing, RingHom, Polynomial, the existing
   quadraticCoeffs, paddedPolynomial, and interchangeLeftInner APIs.
   The input sequence is Nat -> R with a proved finite-prefix law.
2. **Laws reused as stated:** N11 map_paddedPolynomial and
   map_interchangeLeftInner; N10 interchangeLeftInner_degree,
   paddedPolynomial_natDegree_bound, and eval_paddedResultant; Mathlib
   Polynomial.coeff_map_eq_comp, eval_map, eval₂_at_apply, and ring-hom
   arithmetic laws. S3 identities use ring normalization over CommRing.
3. **Instance binding:** S3(u,T,Z) has the symmetric 3x3 ascending coefficient
   table [[a²-4bu,-2au-4b,u²],[-2au-4b,-2(u²+a),-2u],[u²,-2u,1]],
   zero outside indices 0..2. It is encoded with existing quadraticCoeffs.
   A proved coefficient-polynomial bridge binds this table to the literal
   canonical S3 formula before the recursion is used as a source object.
4. **Assembly probe:** the new module will instantiate interchangeLeftInner
   at that table, compile map/prefix/degree/scalar source equations, and
   print every reported theorem's axioms. This assembly has now exited 0
   with 24 permitted axiom lists; `compile.log` and `summary.json` bind the
   exact source and its dependencies.
5. **Missing obligations only:** generic mapping/finite-sum adapters for
   quadraticCoeffs; explicit S3 coefficient table and its map/orientation
   bridge; recursive definition; structural induction for map and prefix
   dependence; inherited last-variable degree and scalar evaluation laws;
   prescribed-array reconstruction and recovery by evaluation at X over R[X].
6. **Inheritance:** determinant construction, matrix sizes, degree estimates,
   and coefficient transport are inherited. No determinant permutation
   expansion, root theorem, interchange proof, or alternate resultant is
   introduced. Generic quadratic adapters live in the padded API namespace;
   S3/recursion adapters live in their study namespace.

## Fidelity and scope

| Claim | Exact obligation | Status |
| --- | --- | --- |
| Literal S3 base | ascending C,B,A formula equals evaluated P_0 | kernel checked |
| Literal right recursion | tensor definition equals Res(P_j,S3(u,T,Z)) | kernel checked |
| Naturality | every ring hom, including noninjective maps | kernel checked |
| Prefix | P_j independent of indices >= j+2 | kernel checked |
| Last argument degree | <=2^(j+1), over arbitrary CommRing | kernel checked |
| Prescribed array | padded reconstruction retains the whole P_j | kernel checked |
| Polynomial recovery | scalar family over R[X] with final X recovers P_j | kernel checked |
| All-coordinate bound | requires separate support/renaming adapter | open |
| All-n symmetry and left/right grouping | N11 plus S4 and adjacent swaps | next obligation |
| Native interpolation correctness | includes distinct-node/d<p requirement | open |
| Full source slice and growth | further nonvanishing/target adapters | open |

The final coefficient ring may be the zero ring, have nilpotents or zero
divisors, or have characteristic two. No exact-degree, field, or nonsingular
curve assumptions are allowed in the basic recursion lemmas. The first
pair native Rust recursion and right pair canonical recursion are distinct
until grouping is proved. Equality at finite field points is never used to
infer a polynomial identity.
