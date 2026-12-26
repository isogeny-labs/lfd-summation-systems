# `S_3` isotypic closure prototype — validation and savings

Date 2026-12-19. Prototype engine `src/cryptanalysis/hky_fp_tower_sym3.rs`
(`closure_sym3`, `Sym3Mode::Full`), driver `--engine sym3` / `sym3naive` in
`experiments/msum-growth/rust`. The mathematics and the cost model are in
`SYMMETRY.md`; this file records the numbers. The host has 4 cores, shared;
nothing larger than `k = 6, D = 7` was run (owner limit). All runs
`--p 2013265921 --seed 0`.

Every number here is `[pcc:unverified]` (an instrument note); an Otto decision
is not issued from this record and it approves no upstream contract.

## 1. Validation against the definitional split engine (`closure_fast2`)

The prototype must reproduce the full closure: same total rank, same `dims`
profile, same `contains_one`. Per-component ranks are the new output
(`block_rank = [triv, std, sgn]`, each an echelon of the multiplicity space
`U_λ`; `dim V = rank_triv + 2·rank_std + rank_sgn`).

| cell | source | profile `dims[0..=D]` | rank | `1∈V` |
|:--|:--|:--|:--:|:--:|
| `m3 k5 D7` | `fast2` split (baseline) | `1 16 121 576 1941 4944 9949 16384` | 16384 | yes |
| `m3 k5 D7` | **`sym3`** | `1 16 121 576 1941 4944 9949 16384` | 16384 | **yes** |
| `m3 k6 D7` | `fast2` split (baseline) | `0 0 0 0 0 3 2375 19958` | 19958 | no |
| `m3 k6 D7` | **`sym3`** | `0 0 0 0 0 3 2375 19958` | 19958 | **no** |

Both profiles and `contains_one` match exactly.

Per-component ranks (`sym3`):

| cell | rank_triv | rank_std | rank_sgn | `Σ = triv + 2·std + sgn` |
|:--|:--:|:--:|:--:|:--:|
| `m3 k5 D7` | 2992 | 5456 | 2480 | `2992 + 10912 + 2480 = 16384` ✓ |
| `m3 k6 D7` | 3635 | 6649 | 3025 | `3635 + 13298 + 3025 = 19958` ✓ |

### Why the match is decisive (independent of the runtime verify)

The reconstructed `M`-space `Ŵ` of the prototype satisfies `Ŵ ⊆ V`
(`SYMMETRY.md §3`: every stored multiplicity vector lifts to an element of
`V`, because `V` is a closed `F_p[S_3]`-submodule and every operation — `T_v`,
the idempotent projections, the matrix-unit lifts — preserves `V`). The
profile match above gives `dim Ŵ = dim V` degree by degree against the
certified `closure_fast2`. `Ŵ ⊆ V` with equal dimension forces `Ŵ = V`. So the
exact profile + `contains_one` match **is** the validation; the per-component
ranks sum to `dim V` by the module decomposition `(dim)`.

### Runtime closedness verify (`--verify on`), an extra implementation check

The option reconstructs the full `M`-echelon of `Ŵ` and reduces every variable
times every reconstructed `M`-copy of every stored row of degree `< D` against
it; all must be 0. For these instances the only non-trivial closed cell in the
allowed range (`k ≤ 6, D ≤ 7`) is `k6 D7`: at `D ≤ 6` the space is just the
degree-6 generator (rank 1) and at `k ≤ 5` or `k ≤ 4` with `D = 7` the closure
fills `M` (`1∈V`, verify vacuous). So the non-vacuous self-verify is inherently
the 63,004-column `k6 D7` reduction. On a 4-core shared host that reduction did
not finish inside the harness's 40-minute foreground cap (an instrument limit,
not a result; a longer background run is recorded if it completes). The verify
machinery itself is proven in `cargo test --release`:

- `verify_detects_non_closure`: a hand-built one-row space (a degree-1
  `S_3`-invariant) is correctly flagged **not** closed (`verify_nonzero > 0`),
  so the check is not vacuously passing;
- `matches_fast2_small`: closes a synthetic `S_3`-invariant generator at
  `c = 3, 4` with `Sym3Options{verify:true}` and asserts
  `verify_nonzero == 0` on the closed cells (these cells are degree-saturated,
  so the product loop is small, but the reduction path is the same).

## 2. Negative control (`sym3naive`, unsound)

`Sym3Mode::NaiveTrivial` closes the trivial component alone under
`h ↦ e_triv T_v h` — the "naive symmetrised closure" that the task flags as
possibly strictly smaller than `e(V_D)`. It is:

| cell | naive profile | naive rank | true rank |
|:--|:--|:--:|:--:|
| `m3 k6 D7` | `0 0 0 0 0 0 137 767` | 767 | 19958 |

Strictly and massively smaller (`767 ≪ 19958`), and below even the true
trivial-component rank `3635`: closing `e_triv` alone cannot reach the
trivial-component elements that arise only through the `std`/`sgn` components.
This is the concrete obstruction to the naive approach and the reason the full
scheme drives all `d_λ` copies of every irrep.

## 3. Memory / compute savings (dense-style model, `Σ block²`)

From `SYMMETRY.md §4`, confirmed on the measured `k5` column counts
(`N = 16384`):

| storage | memory `/N²` | vs 2-part involution split |
|:--|:--:|:--:|
| full dense | 1 | ×2 |
| involution 2-part split (in engine) | 1/2 | ×1 |
| full isotypic blocks `Σd⁴/\|G\|²` | `S_3` 1/2, `S_4` 0.3125 | `S_3` ×1.00, `S_4` ×0.625 |
| **multiplicity spaces only** `1/\|G\|` | `S_3` 1/6, `S_4` 1/24 | **`S_3` ×1/3, `S_4` ×1/12** |

Empirical (`k5 D7`): involution `part_cols [8448, 7936]`, `Σcol² = 134,348,800`;
`sym3 block_cols [2992, 5456, 2480]`, `Σcol² = 44,870,400`; ratio **0.334**,
matching the predicted `2/6 = 1/3`.

**Headline.** Storing the full isotypic blocks buys nothing over the
involution for `S_3` (both `1/2`). The win comes only from storing the
multiplicity spaces and reconstructing the `d_λ` copies through the group
action — `×1/3` of the current split for `S_3`, `×1/12` for `S_4` — at a
product-formation overhead of the copy-factor `d_λ` per block (a constant, not
a change of exponent). For the out-of-reach `m=4, k=5, D=13` cell (≈440 GB
under the 2-part split), the `S_4` multiplicity model projects ≈ `×1/12` of the
dense-style memory, i.e. ≈ 37 GB-order; realising it needs the `S_4` engine
(specified in `SYMMETRY.md §2.2`, not yet coded) and a measurement, since the
production path is sparse with skipping.

## 4. How to reproduce

```sh
cd experiments/msum-growth/rust && cargo build --release
B=target/release/msum_direct
$B --m 3 --k 5 --p 2013265921 --seed 0 --D 7 --engine sym3 --verify on
$B --m 3 --k 6 --p 2013265921 --seed 0 --D 7 --engine sym3 --verify on
$B --m 3 --k 6 --p 2013265921 --seed 0 --D 7 --engine sym3naive        # control
# baselines:
$B --m 3 --k 5 --p 2013265921 --seed 0 --D 7 --sym on                  # fast2 split
$B --m 3 --k 6 --p 2013265921 --seed 0 --D 7 --sym on --verify on
```

Unit + integration tests (idempotent matrix-unit relations, orbit
lift/project round-trip, and `sym3` vs `fast2` profile/`contains_one`/verify on
small cells): `cargo test --release` in `second-engine/engine`
(`cryptanalysis::hky_fp_tower_sym3::tests`).

---

## 5. Reproduced on the refreshed engine extract (2026-12-25)

`second-engine/engine` was refreshed from crypto `7014d5dd2a` to
`d6b9ed2753`, and `hky_fp_tower_sym3.rs` was re-applied to the new file (one
import line changed: the chain normal form now comes from upstream's
`mul_tower_var_pub`). Both cells of §1 reproduce **exactly** — same profiles,
same `contains_one`, same `block_rank` `2992, 5456, 2480` and `3635, 6649,
3025` — and so does the generic `S_m` engine run at `m = 3`. The driver is
`experiments/msum-growth/rust/src/bin/msum_sym_repro.rs` (new; `src/main.rs`
is frozen by the n12-recursion custody record and `src/bin/msum_direct_opt.rs`
was under repair elsewhere). Details, the four-summand cells and the port's
cost assessment: `records/hky_engine_sym4_20261220/README.md` §6-§7.

The §3 line "≈ 37 GB-order" for `m4 k5 D13` was superseded on 2026-12-20: the
honest projection for the prototype as it stands is **≈ 164 GB**, because it
stores echelon rows densely from the lead while the production engine is
sparse with skipping. See `records/hky_engine_sym4_20261220/README.md` §3 and
§6.5.
