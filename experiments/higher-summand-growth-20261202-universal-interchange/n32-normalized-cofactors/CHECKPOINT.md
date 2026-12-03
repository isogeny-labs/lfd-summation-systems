# N32 qualified checkpoint

The arbitrary-derivation normalized cofactor laws passed the actual pinned
Lean build: exit zero, 3.055 seconds, seven exact permitted axiom answers,
no warnings. The separate independent review accepts source and semantics.

Source: `formal/ICFallDegrees/DifferentialWronskianCofactors.lean`.
SHA256 `7fcadac80fdc800595f3e1225ceb25209755b09dfd8aa21d4f663d04857ee613`;
Git blob `684689d984a167390dc1bace7b4d949c3328d5f5`.
Summary SHA256 `d3d5ad895acbab01386a8738e01f203947a9e55e0968a1ee144493e43c618b7b`;
log SHA256 `b734c6ba0654ff0ef506e5d5890b814cd7c0fef17baeca3e68ff5b8888af032f`.
Root recomputed these bindings after qualification.

The exact normalized determinant is the ordinary Wronskian times the
product of inverse column functions. Replacing one function by a genuine
D-constant combination changes the normalized determinant by c_i*f_i/g,
with its nonzero column and replacement hypotheses retained. This is an
application of Mathlib's general determinant column-replacement law. It
does not assume or prove a local/global pole bound.

The retained attempts show a missing BigOperators.Field import for
Finset.sum_div and one field-product rearrangement. They did not change
the theorem interface. Lean4.19.0 and Mathlib
c44e0c8ee63ca166450922a373c7409c5d26b00b remain pinned. No native
evaluation, additional axioms, placeholders or raised limits were used.

Next consumer: N41 bounds the entries and resulting normalized determinant
at actual places. Global support, product formula and common-pole height
remain separate. Continuation is tracked in PR #370.
