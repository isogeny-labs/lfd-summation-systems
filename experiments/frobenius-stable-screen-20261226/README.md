# Lever (b) closed by proof: no Frobenius-stable LRF factor base at prime `n`

Date 2026-12-26. Owner's pinned goal (2026-11-21), lever (b): use the
Koblitz / Frobenius structure at prime `n` to raise relation yield per linear
system.

`experiments/ic-rootfind-yield/` measured this lever and found it did not
help: the realisable orbit column reduction decayed from 1.40 at `n = 11` to
**1.09** at `n = 23`. That record says plainly what it is — a measurement on
small cells, and "not a theorem excluding every Frobenius-stable factor-base
set."

This screen replaces the extrapolation with exact statements. **Three
independent obstructions close the lever for LRF with a subspace factor base**,
and all three are computed, not fitted. Every number here is
`[pcc:unverified]`; no ECDLP claim is made.

## 1. At `n = 131` there is no Frobenius-invariant subspace of useful dimension

As an `F_2[φ]`-module with `φ` the squaring map, `F_(2^n)` is
`F_2[X]/(X^n − 1)` by the normal basis theorem. Its submodules are the
ideals, one per divisor of `X^n − 1`, and for odd `n` the irreducible factors
of `X^n − 1` over `F_2` are in bijection with the 2-cyclotomic cosets mod `n`.
So the attainable invariant dimensions are exactly the subset sums of the
coset sizes — a classification, not a search.

| `n` | `ord_n(2)` | coset sizes | **every** invariant dimension |
|--:|--:|:--|:--|
| 11 | 10 | 1, 10 | 0, 1, 10, 11 |
| 13 | 12 | 1, 12 | 0, 1, 12, 13 |
| 17 | 8 | 1, 8, 8 | 0, 1, 8, 9, 16, 17 |
| 19 | 18 | 1, 18 | 0, 1, 18, 19 |
| 23 | 11 | 1, 11, 11 | 0, 1, 11, 12, 22, 23 |
| 29 | 28 | 1, 28 | 0, 1, 28, 29 |
| 31 | 5 | 1, then 6 × 5 | 14 values, 0 … 31 |
| **131** | **130** | **1, 130** | **0, 1, 130, 131** |

2 is a primitive root mod 131, so `Φ_131` is irreducible of degree 130 over
`F_2` and there are only four invariant subspaces in total. The LRF operating
point for `m = 3` at `n = 131` is **`k ≈ 44`** (`ic-rootfind-yield`, "Verdict").
**No `φ`-invariant subspace of any dimension between 2 and 129 exists**, so a
`φ`-stable subspace factor base at the operating point is not merely
unmeasured, it is impossible.

The earlier phrasing "no proper Frobenius-invariant subspace at prime `n`" is
imprecise — `F_2` itself (dimension 1) and the trace-zero hyperplane
(dimension `n − 1`) are always invariant. The correct statement is the table.

## 2. For a non-invariant `V`, orbit sharing dies as `2^(−k/2)`

A factor base need not be a subspace closed under `φ`; the orbit trick only
needs many factor-base points to *share* a Frobenius orbit. Two `V`-points
share an orbit exactly when one is an iterated square of the other, i.e.
through `V ∩ φ^j(V)`. For the monomial base `V = <1, w, …, w^(k−1)>`, measured
exactly by linear algebra over `F_2`:

> `dim(V ∩ φ^j(V)) = ⌊(k−1)/2^j⌋ + 1`, whenever `(k−1)·2^j < n`.

Verified against direct computation on `(n,k)` = (11,4), (13,5), (17,6),
(19,7), (23,8), (29,12), (31,10): **zero mismatches** on every `j` where no
wraparound occurs. The maximum over `j > 0` is at `j = 1`.

The share of `V` that has its square root also in `V` is therefore
`2^(⌊(k−1)/2⌋+1) / 2^k ≈ 2^(−k/2)`:

| `n` | `k` | `max_j dim(V ∩ φ^j V)` | sharing fraction |
|--:|--:|--:|--:|
| 11 | 4 | 2 | `2^−2` |
| 13 | 5 | 3 | `2^−2` |
| 17 | 6 | 3 | `2^−3` |
| 19 | 7 | 4 | `2^−3` |
| 23 | 8 | 4 | `2^−4` |
| 29 | 12 | 6 | `2^−6` |
| 31 | 10 | 5 | `2^−5` |
| **131** | **44** | **22** | **`2^−22`** |

This explains the measured decay rather than extrapolating it: the reduction
fell 1.40 → 1.09 exactly as the sharing fraction fell `2^−2` → `2^−4`. At the
ECC2K-130 operating point the fraction is `2^−22`, so the realisable orbit
column reduction is `1 + O(2^−22)`. Nil.

## 3. Frobenius images of a relation carry no new rank

Over `E[ℓ]`, `φ` acts as multiplication by the eigenvalue `τ`. Applying `φ^j`
to a relation `Σ P_i = T` gives `Σ φ^j(P_i) = φ^j(T)`, and in orbit
coordinates — where a point is stored as (orbit, shift) and contributes
`τ^shift` times its representative — the image row is exactly `τ^j` times the
original orbit row. Rank 1. The `n` Frobenius images of one decomposition are
one relation, not `n`.

So the only thing a Frobenius-stable factor base can buy is the column
reduction of §2, which §2 shows is `1 + O(2^(−k/2))`.

## 4. The tension, stated as a trade-off

Sharing can be forced. The sliding window `V = <w, w², w⁴, …, w^(2^(k−1))>` is
`φ`-structured by construction and has `dim(V ∩ φV) = k − 1`, nearly maximal.
But its square span is `dim V₂ = k(k+1)/2`, since the products `w^(2^i + 2^j)`
have distinct exponents, and LRF needs `dim V₂ < n`:

| `k` | 14 | 15 | **16** | 17 |
|:--|--:|--:|--:|--:|
| `dim V₂` at `n = 131` | 105 | 120 | **136 — saturated** | 153 |

At `n = 131` the Frobenius-structured window becomes LRF-infeasible at
**`k = 16`**, while the operating point needs `k ≈ 44`. Orbit sharing and LRF
feasibility pull in opposite directions, and at ECC2K-130 the gap between
where one dies and the other is needed is a factor of nearly three in `k`.

## 5. What is and is not excluded

**Excluded**, for LRF with an `F_2`-subspace factor base at `n = 131`: a
`φ`-invariant subspace at the operating point (§1, impossible); useful orbit
column reduction from a monomial or similar base (§2, `1 + O(2^−22)`); extra
relations from reusing Frobenius images (§3, rank 1); and buying sharing
through the `φ`-structured window (§4, infeasible past `k = 16`).

**Not excluded.** §1 is about subspaces: a `φ`-stable factor-base *set* that
is not a subspace escapes it, though LRF as implemented solves an `F_2`-linear
system over `V` and needs the subspace structure. §2 is computed for the
monomial family; another non-invariant subspace family could in principle have
a different overlap profile, though the three LRF-feasible bases tested in
`ic-rootfind-yield` all sat in the same yield band. §3 is specific to reusing
images of an *already found* relation. And none of this touches lever (b)'s
other half in the owner's wording — a **cover or a descent** — which is a
different construction entirely and is where the `LFD-ECC2K130-JACOBIAN` line
is working.

## 6. Reproduce

```sh
python3 -I experiments/frobenius-stable-screen-20261226/invariant_dims.py 11 13 17 19 23 29 31 131
python3 -I experiments/frobenius-stable-screen-20261226/orbit_overlap.py
```

Both are exact integer computations, no sampling. `orbit_overlap.py` prints a
`mismatch` column: the count of `j` where the closed form disagrees with the
measured dimension on cells without wraparound. It is 0 on every row.
