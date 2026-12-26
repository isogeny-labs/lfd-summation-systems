# Lever (a) measured to its ceiling: a free candidate oracle still loses to rho

Date 2026-12-26. Follow-up to `SCREEN.md`, which derived a quadratic lift of
the root-membership condition, called building and timing it "the cheapest
next falsifier", and left it undone. Owner's pinned goal (2026-11-21),
lever (a): factor bases / summand counts that give more relations per linear
system.

Every number here is `[pcc:unverified]`. `m = 3` throughout. No ECDLP claim.

## 1. The screen's derivation is correct (first check of it)

`verify_lift.py` builds `F(g,z) = x(z)² + e₁(g)·x(z) + e₂(g)` on real targets
and tests the screen's two assertions exactly.

| cell | systems | degree-2 failures | `gᵢgⱼ` terms | `zᵢzⱼ` terms | LRF = lift | relations |
|:--|--:|--:|--:|--:|--:|--:|
| `n=23, k=10, δ=6` | 400 | **0** | **0** | **0** | **400 / 400** | 17 |
| `n=17,19,23` low δ | 30 | 0 | 0 | 0 | 30 / 30 | 1 |

- **Degree two holds exactly.** The multilinear coefficients were extracted
  from evaluations and the reconstruction re-tested at random points: 0
  failures in 400 × 64 identity tests. No pure `gᵢgⱼ` or `zᵢzⱼ` term exists,
  as the screen says.
- **The projection is right.** `{g : ∃z, F(g,z) = 0}` equals the native LRF
  relation set on every system. The lift side is solved by `F₂` linear
  algebra — `x ↦ x² + e₁x` is `F₂`-linear, so membership is an image test
  with `k` columns — which never forms a square root, a trace or the `Q` map,
  so it reaches the answer by a different route than LRF does.
- The 400-system row carries **17 real relations**, so the agreement is not
  an agreement between empty sets. (An earlier 25-system run found none: the
  `goodset_structure.py` density figures are conditional on a system having a
  relation, and most do not.)

So the lift is sound. The question is whether it can pay.

## 2. The yield map, extended past where the grid stopped

`yield_baseline.py` sweeps `k` only to `n//3 + 2`. A solver that removed the
`2^δ` candidate cost would push `k` to the monomial saturation point, so
`yield_highk.py` runs the rest. Cells with `dim V₂ = n` return **no solvable
systems at all** — that is the real boundary — so the usable maximum is
`2k − 1 < n`.

| `n` | `k` | `dim V₂` | `δ` | cost/rel | targets/rel | mismatches |
|--:|--:|--:|--:|--:|--:|--:|
| 17 | 6 | 11 | 0 | 369.6 | 184.5 | 0 |
| 17 | 7 | 13 | 3 | 406.7 | 45.2 | 0 |
| **17** | **8** | **15** | **6** | **916.0** | **14.1** | 0 *(new)* |
| 19 | 7 | 13 | 1 | 573.4 | 191.3 | 0 |
| 19 | 8 | 15 | 4 | 848.3 | 49.9 | 0 |
| **19** | **9** | **17** | **7** | **1500.5** | **11.6** | 0 *(new)* |
| 23 | 8 | 15 | 0 | 1625.7 | 812.3 | 0 |
| 23 | 9 | 17 | 3 | 1732.1 | 192.5 | 0 |
| **23** | **10** | **19** | **6** | **3068.4** | **47.2** | 0 *(new)* |
| **23** | **11** | **21** | **9** | **5817.7** | **11.3** | 0 *(new)* |

The enumeration cross-check still passes on every new cell
(`mismatches = 0`).

**The two columns diverge.** Pushing `k` makes `cost/rel` worse — candidate
sifting explodes — while `targets/rel` collapses toward a constant:

| | scaling over `n = 11 … 23` |
|:--|:--|
| measured optimum (`cost/rel`) | `2^(+0.333 n)` |
| candidate-free optimum (`targets/rel`) | **`2^(−0.008 n)` — flat** |

At the largest usable `k`, **11 to 14 targets yield a relation, at every `n`
tested**. Nearly every target decomposes once the factor base is that large.
The whole `2^(n/3)` is candidate sifting, `2^δ` with `δ ≈ (n−5)/2`.

### A correction to this session's own earlier reading

Working from the truncated grid, an intermediate analysis in this session put
the ceiling on any such solver at a constant 8–11× with the exponent
unchanged. **That was wrong**, and the high-`k` cells are why: the ceiling is
not a constant factor, it is flat in `n`. The lift is aimed at the right
target after all — the entire difficulty of this construction is concentrated
in picking the good candidate out of `2^δ`.

## 3. The ceiling, charged against rho

That makes the prize look unbounded, so it has to be charged properly. Grant
the strongest possible version of lever (a): a **free** oracle that returns
the good candidate with no work. Relation collection still needs about one
relation per factor-base element, `2^k` of them.

| `n` | `k*` | targets/rel | relations needed | systems in total | `log₂` | rho `log₂` | **IC − rho** |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 11 | 5 | 13.2 | 32 | 422 | 8.7 | 5.5 | **+3.2** |
| 13 | 6 | 10.8 | 64 | 689 | 9.4 | 6.5 | **+2.9** |
| 17 | 8 | 14.1 | 256 | 3,617 | 11.8 | 8.5 | **+3.3** |
| 19 | 9 | 11.6 | 512 | 5,954 | 12.5 | 9.5 | **+3.0** |
| 23 | 11 | 11.3 | 2,048 | 23,224 | 14.5 | 11.5 | **+3.0** |

**Mean `+3.1`, trend `−0.008` per `n`: flat.** Even with candidate selection
free, this LRF construction costs about `2^3` more than rho, and the gap does
not close as `n` grows.

Three things make that a **lower bound** on the disadvantage:

1. A "system" is an `F₂` linear solve of size `n`; rho's unit is a group
   operation. One solve costs more than one group operation, not less.
2. The linear algebra on the relation matrix is not charged at all.
3. Rho here is plain `2^(n/2)`. The ECC2K-130 reference is faster than that —
   the `⟨−1, φ⟩` automorphism group of order `2n` buys `√(2n) ≈ 2^4` at
   `n = 131`, which is how `2^(131/2) = 2^65.5` becomes the `2^61` the yield
   record quotes. Against the real reference the gap is nearer `2^7`.

## 4. Verdict on lever (a)

The quadratic lift is sound, its derivation is now checked rather than
asserted, and it is aimed at the one term that matters. But the term it
attacks cannot be worth enough: **a perfect, free solver for it still leaves
this LRF construction about `2^3` behind rho, flat in `n`, before charging
linear algebra and before using the real rho reference.** Building and timing
a Gröbner or SAT solver against the screen's millisecond gate would answer a
question whose best possible outcome has now been measured, and the best
possible outcome is a loss.

What this does **not** say. It is five fields, `n ≤ 23`, and flatness over
that range is measured, not proved asymptotically. `k*` is the ceiling for
the *monomial* base; a family with slower `dim V₂` growth would move it,
though the LRF-feasible bases tried in `ic-rootfind-yield` all sat in the same
band and random bases have `dim V₂ = n`. It is `m = 3`. And it bounds methods
that make candidates cheaper — not a different decomposition that would
produce *more relations*, which is a separate lever and is untouched here.

## 5. Reproduce

```sh
python3 experiments/quadratic-root-lift-screen-20261125/verify_lift.py \
        --cells 23:10 --want-delta 6 --targets 400
python3 experiments/ic-rootfind-yield/yield_highk.py --targets 120 --seed 1 \
        --out experiments/ic-rootfind-yield/highk_s1.jsonl
```

Exact integer arithmetic, cross-checked against enumeration on every target.
