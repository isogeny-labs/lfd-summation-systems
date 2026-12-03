# N30: generic differential Wronskian criterion

Parent task: Higher Summand Growth Proof, PR #365. Source author: root.
The proof worker is the sole Lean/Lake executor. This gate precedes the
source. Independent roadmap review by `/root/interchange_review` accepted
the argument, including its one-direction constant-image assumption.

## Exact missing law and source fidelity

Let K be a commutative ring, C and F fields with algebra maps K -> F and
C -> F, and let D be a K-derivation F -> F. Suppose every D-constant is
in the image of C -> F. For every n and every C-linearly independent
family f : Fin n -> F, the matrix with entry D^i(f_j) has nonzero
determinant. There is no characteristic-zero hypothesis, factorial
division, assumption that F is perfect, or restriction on n.

Only ker(D) contained in image(C -> F) is used in this direction. The
reverse inclusion is needed for later coefficient normalization, not for
this law. N29 will supply equality for the actual Frobenius subfield of
the standard elliptic function field. N28 retains the unscaled tangent
derivation needed by later local estimates. Neither a pole bound nor
spread/FEI is a hypothesis or conclusion of N30.

This is the arbitrary-derivation law described by
`docs/proofs/N8-growth.md`, section 3.1(a). The pinned Mathlib has the
matrix kernel and linear-independence laws used below, but targeted
Wronskian searches in linear algebra, derivations, and differential
fields found no criterion with this interface. The repository's existing
rational-function criterion assumes characteristic zero and cannot be
instantiated at the required positive-characteristic elliptic carrier.

## Six-field instance gate

1. **Structure above:** Mathlib `Derivation K F F`, `Matrix`, function
   iteration, and `LinearIndependent C`. Operations are repeated D,
   determinant, matrix-vector product, finite sums, scalar multiplication,
   field division, and the algebra map. No new field or curve model.
2. **Theorem used as stated:** the missing generic law is precisely the
   criterion above. Its proof uses `Matrix.exists_mulVec_eq_zero_iff`,
   `Matrix.eq_zero_of_mulVec_eq_zero`, `LinearIndependent.comp`,
   `Fintype.linearIndependent_iff`, `Derivation.leibniz`, and existing
   function-iteration and finite-sum laws as stated. The generic law lives
   in `ICFallDegrees/DifferentialWronskian.lean` as an upstream candidate;
   its statement mentions no study curve or growth parameter.
3. **Object as instance:** the matrix is the existing matrix function
   `(i,j) -> (D^[i.val])(f j)`. The later object is N28's actual derivation
   on the standard short-Weierstrass function field, with C the actual
   pth-power intermediate field supplied by N29.
4. **Assembly probe:** the candidate itself type-checks the generic
   interface. The field-specific application is deferred until N29's
   exact constants theorem exists. All candidate diagnostics, final
   source hashes, and printed axioms must be retained by the sole
   executor. Until a successful receipt exists, this is a proof plan.
5. **Missing components only:** composition defining the matrix, and the
   generic independence criterion. The proof does not reprove determinant
   singularity, invertibility, linear independence, or differentiation
   laws. Higher Leibniz/scalar-jet laws are unnecessary for this induction.
6. **Inheritance:** the table below gives every operation's existing law.

## Assembly and inheritance table

| Component or operation | Existing block / law | Composition or use |
| --- | --- | --- |
| Wronskian matrix | `Matrix`, `Function.iterate` | Entry function only |
| Singular matrix witness | `Matrix.exists_mulVec_eq_zero_iff` | Nonzero right-kernel vector |
| Smaller matrix injectivity | `Matrix.eq_zero_of_mulVec_eq_zero` | Applied twice to the leading minor |
| Restricted family | `LinearIndependent.comp` | Composition with `Fin.castSucc` |
| Normalization | Field division and finite-sum multiplication | Divide every coefficient by the nonzero last one |
| Differentiation | Additive-map sum law, `Derivation.leibniz` | Differentiate each row equation |
| Consecutive rows | `Function.iterate_succ_apply'` | Identify D of the i-th iterate |
| Last-coordinate split | `Fin.sum_univ_castSucc`, `Fin.lastCases` | Separate the leading minor and final coordinate |
| Constant coefficients | Explicit constant-image premise | Choose coefficient preimages in C |
| Final contradiction | `Fintype.linearIndependent_iff` | Row zero is a nontrivial C-relation |

## Proof chain, before Lean source

Induct on n. The determinant at n=0 is one. For size n+1, the first n
functions are independent; the induction hypothesis makes their leading
Wronskian minor invertible. If the full determinant were zero, choose a
nonzero vector v in its right kernel. Its last coefficient is nonzero:
otherwise the first n row equations and the smaller matrix's injectivity
force the entire vector to vanish.

Set w_j=v_j/v_last. Finite-sum multiplication preserves every row
relation and gives w_last=1. For each i<n:

1. Differentiate `sum_j D^i(f_j)*w_j = 0` using additivity and Leibniz.
2. Rewrite D(D^i(f_j)) as D^(i+1)(f_j).
3. Replace the sum containing w_j by the next original zero row.
4. The result is `sum_j D^i(f_j)*D(w_j)=0`.
5. D(w_last)=D(1)=0 removes the final column.
6. Invertibility of the smaller Wronskian forces every D(w_j)=0.
7. Choose c_j in C mapping to w_j. Row zero becomes
   `sum_j c_j • f_j=0`.
8. C-linear independence gives c_last=0, contradicting w_last=1.

Each step restructures by a named library law or replaces exactly one
component. This is a generic algebra proof, not a study endpoint that
re-derives a bound. No higher-order product expansion is opened.

## Declaration and fidelity table

| Declaration | Kind | Owner | Exact scope / difference from full goal |
| --- | --- | --- | --- |
| `DifferentialWronskian.matrix` | Generic composition | Matrix/derivation upstream candidate | Ordinary iterates on a finite family |
| `DifferentialWronskian.det_ne_zero_of_linearIndependent` | Generic law | Differential algebra upstream candidate | Arbitrary characteristic; explicit constant-image premise; no height/spread claim |

The n=0 case is retained. For n=1, independence means the function is
nonzero and its Wronskian is itself. In characteristic p, the actual
application has dimension p over the constants, so larger independent
families cannot occur; no cardinality bound is assumed to make the law
vacuous. The theorem's premises do not include its determinant conclusion.

## Verification contract

Pinned Lean 4.19.0, Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
Accept only successful actual execution and standard axioms propext,
Classical.choice, Quot.sound. No placeholder in qualified source,
project axiom, native evaluation, raised limits, dependency update,
parallel Lake owner, or paid computation. Preserve diagnostics from
failed candidates. Independent review checks both mathematical fidelity
and exact source/receipt binding. `tools/lessons.py` is absent from the
available workspace checkout; no lesson command output is represented as
a successful update.
