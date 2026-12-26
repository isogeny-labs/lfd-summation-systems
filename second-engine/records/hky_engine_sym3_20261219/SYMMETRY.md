# Full `S_m` symmetry of the `m`-summand chain closure: what it buys and how

Date 2026-12-19. Prototype: `src/cryptanalysis/hky_fp_tower_sym3.rs`
(`Sym3Mode::Full`), the `S_3` instance of the argument below; the engine
`hky_fp_tower_fast2` and its involution split are unchanged. This file is a
proof and a cost analysis, not a measurement; the measured validation numbers
are in `README.md`. It extends the involution argument of
`records/hky_engine_skip_20261118/PROOF.md` ("Symmetry (split mode)"); the
notation `M_{≤d}`, `V_{F,c}`, `T_v`, leads, orbit coordinates is that file's.

No literature was reachable in this sandbox; the argument is self-contained
and is ordinary representation theory of `F_p[S_m]` with `p ∤ m!`.

## 0. Setting

The ring is `experiments/msum-growth` with `--m` summands and `--k = t`:
three... `m` blocks of `t` tower variables, block `b` = variables
`b·t .. b·t+t−1`, all blocks carrying the identical chain rule. The symmetric
group `G = S_m` permuting the blocks acts on `R` by `F_p`-algebra
automorphisms `π` with `π(x_v·h) = x_{πv}·π(h)` (so `π T_v π⁻¹ = T_{πv}` as
operators on `M`), and `π` preserves degree. The generator `NF(S_{m+1})` is
`S_m`-invariant (`S_{m+1}(x_1..x_m,t)` is symmetric in `x_1..x_m`). Since
`V = V_{F,c}` is the least degree-truncated `T`-closed subspace containing an
`S_m`-invariant set, `V` is an `F_p[S_m]`-submodule of `M = M_{≤c}`.

For the paper primes `p ≡ 1 (2^k)`, `p` is large and odd, so `p ∤ m!` for
`m ≤ 4`; `F_p[S_m]` is semisimple. Everything below is exact (no sampling).

## 1. Two facts that make block-0 variables sufficient

**(A) Block 0 generates.** Let `W` be `S_m`-invariant, `F ⊆ W`, and
`T_v W ⊆ W` for every variable `v` of **block 0**. Then for any variable
`w = πv` (`π ∈ S_m`, `v` in block 0), `T_w W = π T_v π⁻¹ W = π T_v W ⊆ πW = W`.
So `W` is `T`-closed for all variables, hence `W ⊇ V`. As `V` is itself such a
`W`, `V` is the least `S_m`-invariant, block-0-`T`-closed space over `F`.
Closing under the `t` block-0 variables plus `S_m`-invariance is the whole
closure.

**(B) Block 0 commutes with the block-swaps fixing it.** Let `H ≤ S_m` be the
stabiliser of block 0 (`H ≅ S_{m−1}`, acting on blocks `2..m`). Every block-0
variable `v` is fixed by every `η ∈ H` (`ηv = v`), so `η T_v η⁻¹ = T_{ηv} = T_v`:
`T_v` commutes with `H`, hence preserves every `H`-isotypic subspace of `M`.

## 2. Idempotents adapted to `H`

Decompose `1 ∈ F_p[S_m]` into primitive orthogonal idempotents **refined by
`H`**: for each `G`-irrep `λ` of dimension `d_λ`, pick a basis of `λ` in which
`H` acts block-diagonally according to `λ|_H = ⊕_r ρ_r` (`ρ_r` the `H`-irreps
in the restriction), giving matrix units `e^λ_{ij}` with
`e^λ_{ii} ∈ (H`-isotypic of type attached to row `i)`. Write `e_λ = Σ_i e^λ_{ii}`
(the central idempotent) and `p_i^λ = e^λ_{ii}` (a primitive idempotent). Then

- `V = ⊕_λ e_λ V`, and within the `λ`-isotypic component,
  `e_λ V = ⊕_i e^λ_{ii} V` with every `e^λ_{ii} V ≅ e^λ_{jj} V` via the units
  `e^λ_{ji}` (which are isomorphisms of the multiplicity structure).
- So `e_λ V` is determined by **one** multiplicity space, `U_λ := p_1^λ V`,
  via `e_λ V = ⊕_{i} e^λ_{i1} U_λ`, and `dim e_λ V = d_λ · dim U_λ`.

Thus `V = ⊕_λ (⊕_{i=1}^{d_λ} e^λ_{i1} U_λ)` and

> `dim V = Σ_λ d_λ · dim U_λ`.  (dim)

The engine stores only the `U_λ` (one echelon each, in orbit/multiplicity
coordinates). `S_m`-invariance of the stored space is automatic: each
`u ∈ U_triv` spans a trivial submodule, each tuple `(e^λ_{i1}u)_i` spans a copy
of `λ`.

### 2.1 `S_3` concretely (`H = ⟨τ⟩`, `τ = (1 2)` fixing block 0)

Irreps `triv, std, sgn`, `d = 1, 2, 1`. `std|_H = triv_H ⊕ sgn_H`, so a
`τ`-adapted basis diagonalises `τ = diag(+1, −1)` on `std`. The idempotents
(computed at run time in `GroupAlgebra`, `p ∤ 6`):

- `e_triv = 1/6 Σ_g g`, `e_sgn = 1/6 Σ_g sgn(g) g`,
- `e_std = 1 − e_triv − e_sgn`, and the `τ`-split
  `e₁₁ = e_std·(1+τ)/2` (the `τ=+1` line), `e₂₂ = e_std·(1−τ)/2`,
- off-diagonal units `e₂₁ ∝ e₂₂·(0 1)·e₁₁`, `e₁₂ ∝ e₁₁·(0 1)·e₂₂`, scaled so
  `e₁₂e₂₁ = e₁₁`, `e₂₁e₁₂ = e₂₂` (checked by `idempotents_are_matrix_units`).

`τ`-eigenspaces: `M⁺ = e_triv M ⊕ e₁₁ M`, `M⁻ = e_sgn M ⊕ e₂₂ M`. Stored:
`U_triv = e_triv V`, `U_std = e₁₁ V`, `U_sgn = e_sgn V`;
`V = U_triv ⊕ U_std ⊕ e₂₁U_std ⊕ U_sgn`, `dim V = dim U_triv + 2 dim U_std + dim U_sgn`.

### 2.2 `S_4` concretely (`H = S_3` fixing block 0)

Irreps `triv(1), sgn(1), std(3), std⊗sgn(3), 2dim(2)`; `Σd² = 24`.
Restrictions to `H = S_3` (branching, remove one box):

| `S_4` irrep `λ` | `d_λ` | `λ|_{S_3}` |
|:--|:--|:--|
| triv `(4)` | 1 | `triv` |
| std `(3,1)` | 3 | `triv ⊕ std` |
| 2-dim `(2,2)` | 2 | `std` |
| std⊗sgn `(2,1,1)` | 3 | `sgn ⊕ std` |
| sgn `(1^4)` | 1 | `sgn` |

Each restriction is multiplicity-free, so a primitive `p_1^λ` for the
canonical `S_3`-type (e.g. the `triv_{S_3}` line of `(3,1)`, a `std_{S_3}` line
of `(2,2)`, the `sgn_{S_3}` line of `(2,1,1)`) is well defined, and the
`d_λ` matrix units `e^λ_{i1}` reconstruct the full isotypic block from `U_λ`.
The construction is identical to `S_3`'s, only with five blocks and up to
three copies per block; the 2-dim and 3-dim irreps are handled exactly as
`std` was, with `d_λ` lifted copies instead of 2.

## 3. The closure step is sound (and why a single variable is not enough)

`T_v` (`v` in block 0) preserves each `H`-isotypic subspace (fact B). The
stored space `Ŵ = ⊕_λ ⊕_i e^λ_{i1}U_λ` has `Ŵ ∩ (H`-isotypic `χ)` spanned by
the `e^λ_{i1}U_λ` whose row `i` carries `H`-type `χ`. To enforce `T_v Ŵ ⊆ Ŵ`
we must, for each stored row and each such copy `e^λ_{i1}u`:

1. **Lift** `e^λ_{i1}u` to its `M`-vector (apply the matrix unit to the
   stored multiplicity vector; the lift tables are the images of the
   idempotents on each orbit, built at run time).
2. **Multiply** by `T_v`. The result stays in the same `H`-isotypic subspace.
3. **Project** back with the primitive idempotents of that subspace onto the
   relevant `U_λ`'s. For `S_3`: a copy in `M⁺` projects by `e_triv → U_triv`
   and `e₁₁ → U_std`; a copy in `M⁻` by `e_sgn → U_sgn` and `e₁₂ → U_std`
   (`e₁₂e₂₁ = e₁₁` makes the `e₂₁`-copy project back to its own `U_std`
   coordinate).

Because every row contributes `d_λ` copies (one per `τ`/`H`-eigen-line), and
`T_v Ŵ∩M^ε = ⊕` of exactly the idempotent images we insert, closing all
inserted rows under all block-0 `v` gives `T_v Ŵ ⊆ Ŵ` for all `v`; with
automatic `S_m`-invariance and fact A, the fixpoint `Ŵ` equals `V`. The
`dims` read off the multiplicity echelons by (dim), and `1 ∈ V` iff the
degree-0 (trivial, empty-mask) column is a pivot of the trivial echelon.

This mirrors the involution engine's "form `2π₊` and `2π₋` of `T_v x` from one
orbit representative". The generalisation over the involution is that the
`d_λ` copies of an irrep with `d_λ > 1` are **not** related by the stabiliser
`H` of `v` (they are related by `e^λ_{i1}`, which uses group elements moving
block 0), so each copy is lifted and multiplied separately — a bounded factor
`d_λ`, not a blow-up.

### Why the naive symmetrised closure is strictly smaller

Because `T_v` does **not** commute with `S_m`, closing only the trivial
component under `h ↦ e_triv T_v h` (the `Sym3Mode::NaiveTrivial` control) is
unsound: it computes the least `e_triv`-closed space, which omits the `std`
and `sgn` isotypic components of `V` entirely (and can even miss trivial-
component elements reachable only through the other components). It is kept as
the negative control; its profile is strictly below `V`'s on the paper cells
(`README.md`). The soundness of the full scheme is exactly that all `d_λ`
copies of every irrep are driven, not just the invariants.

## 4. What it buys (dense-style cost model)

Let `N = #columns` and, for a `G`-module close to a sum of regular reps,
`mult_λ ≈ d_λ · N/|G|` (the actual multiplicities are measured, not assumed;
see §4.1). Dense-style memory is `Σ_block (block dimension)²`.

| storage model | block dimension | memory `/N²` | `S_3` | `S_4` |
|:--|:--|:--|:--:|:--:|
| full dense (no symmetry) | `N` | `1` | `1` | `1` |
| involution 2-part split | `N/2` each | `1/2` | `0.500` | `0.500` |
| **full isotypic blocks** | `d_λ·mult_λ` | `Σ_λ d_λ⁴ / \|G\|²` | `18/36 = 0.500` | `180/576 = 0.3125` |
| **multiplicity spaces only** | `mult_λ` | `Σ_λ d_λ² / \|G\| = 1/\|G\|` | `1/6 = 0.1667` | `1/24 = 0.0417` |

Two conclusions:

- **Storing the full isotypic blocks buys essentially nothing for `S_3`**
  (`Σd⁴/|G|² = 1/2`, identical to the involution split that is already in the
  engine), and only `×0.625` for `S_4`. The involution already captures the
  `τ`-halving; the isotypic refinement with full blocks does not add to it.
- The real win is **storing only the multiplicity spaces** and reconstructing
  the `d_λ` copies through the group action, as the prototype does: memory
  `1/|G|` of full dense, i.e. **`2/|G|` of the current 2-part split**
  (`×1/3` for `S_3`, `×1/12` for `S_4`).

Compute (dense elimination `~Σ block³`): multiplicity-only is
`Σ_λ d_λ³/|G|³` of full `~ N³`, i.e. `×2/3 · Σd_λ³/|G|²... ` relative to the
involution's `1/4`: `×0.185` for `S_3`, `×0.0185` for `S_4`. Against this,
product formation carries the copy-factor overhead `d_λ` per block (each
irrep's `d_λ` eigen-copies are lifted and multiplied), i.e. a constant-factor
tax `Σ d_λ·mult_λ / Σ mult_λ`, not a change in the exponent.

### 4.1 Measured (`m=3, k=5, D=7`, `N = 16384`, `--p 2013265921 --seed 0`)

Involution `part_cols = [8448, 7936]` → `Σcol² = 134,348,800`.
`S_3` prototype `block_cols = [2992, 5456, 2480]` (= `mult_triv, mult_std, mult_sgn`)
→ `Σcol² = 44,870,400`. Ratio `0.334`, matching the predicted `2/6 = 1/3`.
`dim V = 2992 + 2·5456 + 2480 = 16384` by (dim). The measured multiplicities
sit near the `N/|G|` heuristic (`triv 2992` vs `2730`, `std 5456` vs `5461`,
`sgn 2480` vs `2730`); the exact values depend on the orbit-type census of
`M_{≤c}`, not on the heuristic.

## 5. Scope and limits

- The argument needs `p ∤ m!` (semisimplicity) and the identical-block chain
  structure; it is exact and makes no toy/scale claim beyond the instance run.
- The prototype implements `S_3` only. `S_4` is specified in §2.2 but not
  coded; the branching is multiplicity-free so the same lift/project machinery
  applies with five blocks and up to three copies. (Coded since, 2026-12-20:
  the generic `S_m` engine `hky_fp_tower_symm.rs`, through Gelfand-Tsetlin /
  Young-Jucys-Murphy idempotents; `records/hky_engine_sym4_20261220/`.)
- Memory factors are a dense-style model (`Σ block²`); the production engine is
  sparse with skipping, so the realised factor differs and must be measured.
  The copy-factor overhead `d_λ` in product formation is real and is why the
  compute win is smaller than the memory win.
- An Otto result does not approve any upstream contract; this is an instrument
  note.
