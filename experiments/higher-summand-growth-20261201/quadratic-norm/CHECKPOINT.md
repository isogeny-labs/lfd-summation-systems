# LFD-HIGHER-SUMMAND-GROWTH — quadratic quotient determinant adapter

Date: 2026-12-01. Disposition: active. Written proof and producer-side algebra review only; not a Lean receipt or independent proof. No new closure or sharper slope claimed.

## Source reconciliation and gate status

Default branch `main` at `f1e92db5cac58765cf688dbe9ebbd38111a3e4a7` fetched via GitHub. PRs #45, #49, #50, #58 are merged. Search of open PRs for `growth` returned no results (not an exhaustive lease or branch audit). PR #50's generator-independent conditional slice supersedes the need for preprocessing in that route, but does not discharge the source membership and target existence. Preserve PR #45's separate C_m=4(m-2). Source `AGENTS.md` blob `16dce767a08cc83c1157f1f9f2465051ba118615`, `CLAUDE.md` `1f4bf62001e214f4724c2d87df2058e98f4c2685`, `docs/proofs/N8-higher-summand-growth.md` `33ea515f7460a17b4f17e37df052736b7e7fb0b8`, `formal/ICFallDegrees/GrowthSlice.lean` `f94bd14b09ed0ba46db331a836e36d279b28e452`, `GrowthMain.lean` `4e1af514dde84fa53309429ad12a89bc31bce034`, `GrowthExistence.lean` `bbdaf4e762748b421c8a9f5c3c7d2151b41a058c`, `paper/proof-status.json` `d37532e81082f204d2c8fb1dccc0cb83d8fb7c50`, and prescribed-degree `experiments/higher-summand-identities/check_identities.py` `043b6680f63b8372b7dcc7121513845898bf7d6f` inspected. Read active queue and lead-relevant Nov 21 and Nov 23 session records (`ae2c442b7d0548a57836120714d83591c2d230d6`, `7c1fae155f462176ede921e7277fa576b718e96c`); Nov 30 and Dec 1 session paths and scoped formal AGENTS paths returned 404. `docs/CONDUCTOR.md` returned 404. Workspace `AGENTS.md` `3b25afb19de9e68ba40ad16b9ccd93595f1e91d0`, lean-instance-gate `7d3ffa79b65a92cdcbe1df02043a15e426f3b5c4`, actual `docs/results/index.json` `418a8fe17f13640d3d12c931894d37ce306b51b5` read; 119 rows, no matching lead name/GrowthSlice/higher-summand record. Exact lead searches in workspace and knowledge returned no hits. Atlas path `aburan28/crypto-autoresearcher:knowledge/leads/ecdlp/README.md` returned unreadable content. Research-KB and Conductor not exposed; no claim of exhaustive prior-art review. Local git remote query fails DNS. Lean, Lake, Rust and conductor commands unavailable. No shared lease or tracking draft obtained; no repository edits, no shared results index mutation, no experiment launched. Previous affine-resultant checkpoint manifest passed byte-level verification. This is a private analytical checkpoint, not a parallel repository writer.

## New bounded step: one determinant lemma instead of two

The previous iteration identified Lemma N (padded resultant nonzero despite degree drop in its first input) and Lemma S (square-linear specialization). Both can be obtained from the **same** exact quadratic remainder determinant, without polynomial translation, arbitrary-degree resultants, or companion eigenvalue machinery.

Let R be a commutative ring, d a natural number, P a polynomial with degree at most d (including zero), and Q=l q with l a unit and q=z²+bz+c monic. Use the repository's padded formal degrees (d,2), even if P drops degree. Let r=P mod q=r0+r1 z, using monic division. Then

    Res_(d,2)(P,Q) = l^d (r0² - b r0 r1 + c r1²).             (A)

This is a standard quotient-norm identity with an explicit proof adapted to the frozen matrix convention; no novelty claim for the general identity.

Proof, directly on the coefficient matrix of (A,B) ↦ A P+B Q, with deg A<2 and deg B<d. In increasing coefficient order the domain columns correspond to P,zP,Q,zQ,...,z^(d-1)Q. For each of its first two columns, subtract the appropriate linear combination of the last d columns to replace P,zP by their remainders modulo q. The quotients have degree <d, since deg P≤d and deg(zP)≤d+1; dividing by l is legal. The remainders have degree <2. These column operations preserve the determinant, including the zero and constant cases; no leading term of P is used.

Split the output rows into degrees 0,1 and degrees 2,...,d+1. The lower-left block is zero. The lower-right d×d block, from the Q columns, is upper triangular with diagonal l: entry (i,j), with zero-based indices, equals coeff(Q,2+i-j) when the exponent is nonnegative and is zero otherwise; for i>j the exponent exceeds 2. Its determinant is l^d. In the upper-left block the two columns are the coefficient vectors of r and z r modulo q, using z²≡-b z-c. The block is

    [ r0     -c r1 ]
    [ r1   r0-b r1 ] .

Its determinant is r0²-b r0r1+c r1². Multiplication of diagonal block determinants proves (A). To bind the actual repository row convention, transpose its Sylvester matrix, reverse both input blocks (lengths 2,d) and reverse all d+2 output rows. The combined sign exponent is 1+d(d-1)/2+(d+2)(d+1)/2=d²+d+2, even. Thus (A) has exactly the repository sign, not merely the same vanishing set. The d=0 convention is an empty lower-right block with determinant 1.

A second check of the block construction: the ordered basis (1,z,q,zq,...,z^(d-1)q) of degree <d+2 has a triangular coefficient matrix with diagonal 1, so the same determinant follows by writing AP+BQ in this basis. This is a second producer-side derivation, not independent review.

### Lemma S as an immediate consequence

For Q=l(z-u)², b=-2u and c=u², (A) is l^d(r0+u r1)²=l^d P(u)². Thus with l=(t-1)² it gives exactly the previous source recurrence, including the arbitrary-m parity identities. No translation matrices are needed.

### Lemma N as an immediate consequence over a field

Assume Q has degree exactly two and P,Q coprime. In R[z]/(q) the class of P is a unit by Bezout, so multiplication by P on the two-dimensional quotient has invertible matrix. The upper-left block in (A) is its matrix, so its determinant is nonzero. Conversely, if this determinant is nonzero then multiplication by P is surjective and some class multiplies P to 1, which gives coprimality. This is an exact equivalence for fixed prescribed degree d and unit leading coefficient of Q. In the target-induction field L=bar K(T), the last S3 has leading coefficient (u-T)², a unit. The earlier proof that no root of P is shared with this S3 therefore applies verbatim. The nonzero-specialization and degree bounds and the previous prime-size guard remain unchanged.

This avoids separately formalizing a translated basis or a full arbitrary-degree Sylvester theorem. It does not allow replacing prescribed d by natDegree P in l^d; this factor is essential. It also does not license a specialization with l=0. The universal recurrence must retain its padded matrix at those exceptional evaluations.

## Pinned-library assembly map (not yet type checked)

Lean `formal/lean-toolchain` blob `7aca1d8a939cc24c413eddd793671cdce7070b74`: v4.19.0. Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b, inherited dependency pin. Checked live pinned sources, not current docs alone:

- `Mathlib/Algebra/Polynomial/Div.lean` blob `5a60bfde32d4ed08b3d43c1a1c79cb769ab1829e`: `divByMonic`, `modByMonic`, `degree_modByMonic_lt`, `modByMonic_add_div`, `div_modByMonic_unique`, `add_modByMonic`, `modByMonic_eq_of_dvd_sub`, `eval₂_modByMonic_eq_self_of_root`, `degree_add_divByMonic`. These are the existing quotient/remainder operations and degree laws.
- `Mathlib/RingTheory/Polynomial/Basic.lean` blob `d41dee370bd3f06c84dbc393fa9e58fa25930fc2`: `degreeLT`, `mem_degreeLT`, `degreeLTEquiv` (coefficient representation).
- `Mathlib/LinearAlgebra/Matrix/Determinant/Basic.lean` blob `c09346a7bda5e066e0bfc29379af5f2f26316251`: `det_mul`, `det_transpose`, `det_fromBlocks_zero₂₁`, `det_fin_two`, `det_diagonal`.
- `Mathlib/LinearAlgebra/Matrix/Block.lean` blob `78acd25b711fea2454b610b5467d2861991b81eb`: `det_of_upperTriangular`.
- Public reference for the standard Sylvester coefficient map: https://en.wikipedia.org/wiki/Resultant ; current polynomial division docs https://leanprover-community.github.io/mathlib4_docs/Mathlib/Algebra/Polynomial/Div.html . Do not import a newer resultant API: prior pin lookup found no corresponding file.

Inheritance map: polynomial arithmetic inherited from Polynomial R; remainder and quotient inherited from monic division; finite coefficient vectors inherited from degreeLTEquiv; determinants inherited from Matrix.det; block factorization inherited from det_fromBlocks_zero₂₁ and triangular determinant; the missing component is the explicit column/basis equality and sign for the repository's padded matrix. Place the generic determinant law in the owning polynomial layer, then instantiate in the actual S_n recursion. No ad hoc wrapper treated as the canonical object. A type-checked assembly probe is still required; no new Lean declaration written before the instance gate.

## Deterministic written controls

No randomized streams, code execution, timings, or fresh independent replay. These are algebraic spot checks, not measurements.

1. P=z+2, q=z²+1, d=3, l=1: (A) gives 5. Over Q(i), the product (2+i)(2-i) is 5. The first polynomial is intentionally below its prescribed degree.
2. Same control with Q=3q: result is 135, not 15 (the reduced-degree exponent). The ratio is 3², the precise missing padding factor.
3. q=(z-2)², P=z+1, d=3, l=1: r=(1,1), b=-4,c=4; determinant 1+4+4=9, agreeing with P(2)².
4. Same repeated root with P=z-2: r=(-2,1), determinant 4-8+4=0. This is the common-root negative control.
5. P=2, d=3, Q=3(z²+1): result 108, versus 4 if degree is silently reduced to zero. Also P=0 gives 0 for every d.
6. Missing unit leading coefficient: P=Q=1 with formal degrees (2,2) has zero determinant even though the polynomials are coprime. The block elimination hypothesis is indispensable.
7. d=0, constant P=h: actual prescribed matrix has two diagonal h entries and no Q columns; (A) gives h². The even sign calculation holds here as well.

## Next exact iteration

Obtain the shared lease and tracking draft before source changes. Use pinned toolchain and the existing instance gate to type-check a generic coefficient-column assembly probe for (A), prove the remainder column replacement and determinant equality, then derive both N and S as corollaries. Bind it to the canonical recursion and compile the earlier normalization/unit adapters. The actual general curve-model spread/FEI construction remains an explicit separate analytic premise; this does not close it. The prior written lower bound floor((k-10)/14)+1 and the conjectural sharp slope 1/4 remain in their previous status. No paid compute or remote changes. No claim that the full higher-summand theorem has been kernel checked or independently reviewed.
