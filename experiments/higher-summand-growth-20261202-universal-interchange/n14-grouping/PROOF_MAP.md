# N14 canonical grouping and order-two specialization: instance gate

Parent PR #365. The source owner retains sole Lean/Lake execution. N11,
N12, and N13 are already locally kernel qualified at their frozen receipts.

## Exact statements

For every CommRing R and j>=0, the canonical scalar family satisfies

    V_(j+2)(a,b,u) = Res_(2^(j+1),4)(P_j.coeff,
      coeff[S4(C(a),C(b),X,C(u(j+2)),C(u(j+3)),C(u(j+4)))]) .

The prescribed dimensions do not change after specialization. The S4 on
the right is the existing ring-proved `HigherSummandS4Probe.s4` formula,
bound explicitly to the canonical inner determinant.

As a consequence, when b=-1-a and u(j+3)=u(j+4)=1,

    V_(j+2)(a,-1-a,u) = ((a+3)^4)^(2^(j+1)) * V_j(a,-1-a,u)^4.

This pins the final two arguments. Reordering a different source arrangement
into that form requires the subsequent symmetry theorem.

## Six-field gate

1. **Structure above:** CommRing, Polynomial, the frozen canonical recursion,
   and the existing fixed-size padded determinant API. No new resultant or
   recursion definition is introduced.
2. **Named laws:** N11 `interchange_canonical`; N12
   `summationValue_succ_source`, `interchangeQz_s3Tensor`, `map_s3Coeffs`,
   `s3Polynomial_coeff`, and `summationPolynomial_reconstruct`; N8
   `matrix_two_two`; N8S4 `det_quadratic_padded`, `swap_first`, `swap_middle`,
   and `swap_last`; N13 `paddedResultant_quartic_linear_power`; existing
   `SummandGrowthTransfer.order_two_pair_specialization`.
3. **Instance:** d=2^(j+1), F=P_j.coeff, Q=s3Tensor(a,b,u(j+2)), and
   L=s3Coeffs(a,b,u(j+3),u(j+4)). The canonical inner's order is Qz then C(L).
   The first S3 has arguments (u(j+2),X); S4.swap_first converts this to
   (X,u(j+2)) without changing the second pair.
4. **Assembly:** compile the S4 determinant binding, double-recursion N11
   instance, and quartic order-two specialization, then audit every printed
   declaration and bind receipts to the actual source/dependencies.
5. **Missing components only:** the finite S4 adapter, one canonical-inner
   orientation adapter, grouping by exact rewrites, and the order-two scalar
   consequence. All determinant/root/degree arguments are inherited.
6. **Inheritance:** grouping inherits universal interchange; S4 identity
   inherits the already proved quadratic determinant formula; degenerate
   quartic specialization inherits N13. No nonsingularity, field, splitting,
   nonzero scalar, or exact-degree premise is introduced.

## Fidelity and outstanding claims

| Claim | Status before execution |
| --- | --- |
| Scalar stage 1 is existing S4 | kernel checked |
| Canonical inner is exact S4 polynomial | kernel checked |
| Two-step grouping at fixed dimensions | kernel checked |
| Final two order-two arguments yield fourth-power recurrence | kernel checked |
| All-argument symmetry and native first-pair binding | subsequent obligation |
| Full coordinate support, interpolation correctness, source slice, growth | open |

Degenerate a+3, the zero ring, and characteristics two/three are included.
The quartic factor can vanish; the formula remains a fixed-degree
determinant identity. The final formula is not a nonvanishing statement.
