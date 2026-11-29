# Prime-subgroup rank of complete weight-three rows

This measures the frozen protocol in [RANK_PROTOCOL.md](RANK_PROTOCOL.md) on
the complete, group-law-checked three-summand rows in
`full_rows_n17.txt` and `full_rows_n19.txt`. The factor base and all 24
targets are exactly those in `results.json`; the source rows were not
sampled or filtered. Both planted and saved-scalar subgroup targets are
included and labeled separately in the machine-readable result.

## Exact result

| Field degree | Prime subgroup order | Cofactor | Arm | Columns | Rows | Zero rows | Distinct coefficient rows | Pooled rank |
| ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 17 | 239 | 548 | signed | 119 | 6,659 | 0 | 6,107 | 119 |
| 17 | 239 | 548 | signed + Frobenius | 7 | 6,659 | 0 | 5,369 | 7 |
| 19 | 130,873 | 4 | signed | 665 | 7,836 | 0 | 7,836 | 665 |
| 19 | 130,873 | 4 | signed + Frobenius | 35 | 7,836 | 0 | 7,741 | 35 |

The Frobenius scalar in the prime subgroup is 166 mod 239 at degree 17
and 41,811 mod 130,873 at degree 19. Each is a root of
`tau^2 + tau + 2 = 0 mod r`, has `tau^n = 1`, and acts on the saved
subgroup generator as coordinate-wise squaring. Every folded coefficient
was checked by scalar multiplication against its original projected
point. Each of the 14,495 saved triples was independently checked to
sum to the projected target before insertion in either matrix.

| Degree | Target index | Target class | Rows | Signed rank | Signed + Frobenius rank |
| ---: | ---: | --- | ---: | ---: | ---: |
| 17 | 0 | planted | 823 | 119 | 7 |
| 17 | 1 | planted | 786 | 119 | 7 |
| 17 | 2 | planted | 771 | 119 | 7 |
| 17 | 3 | planted | 451 | 119 | 7 |
| 17 | 4 | planted | 400 | 115 | 7 |
| 17 | 5 | planted | 798 | 119 | 7 |
| 17 | 6 | subgroup | 438 | 118 | 7 |
| 17 | 7 | subgroup | 463 | 118 | 7 |
| 17 | 8 | subgroup | 410 | 117 | 7 |
| 17 | 9 | subgroup | 439 | 118 | 7 |
| 17 | 10 | subgroup | 438 | 118 | 7 |
| 17 | 11 | subgroup | 442 | 117 | 7 |
| 19 | 0 | planted | 1,038 | 648 | 35 |
| 19 | 1 | planted | 1,005 | 642 | 35 |
| 19 | 2 | planted | 1,045 | 641 | 35 |
| 19 | 3 | planted | 1,015 | 640 | 35 |
| 19 | 4 | planted | 433 | 427 | 35 |
| 19 | 5 | planted | 499 | 499 | 35 |
| 19 | 6 | subgroup | 461 | 461 | 35 |
| 19 | 7 | subgroup | 446 | 444 | 35 |
| 19 | 8 | subgroup | 478 | 477 | 35 |
| 19 | 9 | subgroup | 473 | 472 | 35 |
| 19 | 10 | subgroup | 483 | 481 | 35 |
| 19 | 11 | subgroup | 460 | 457 | 35 |

The rank table is exact over the stated prime fields, not a numerical
rank estimate. Python-flint produced it. An independent Sage matrix
calculation reproduced all 24 per-target ranks, four target-class ranks,
and both pooled ranks in each fold. The Sage receipt binds the rank
summary by SHA-256, and the summary binds each sparse matrix and original
row file. See `rank_results.json`, `rank_rows_n17.json`,
`rank_rows_n19.json`, and `rank_sage_verification.json` for counts,
checksums, and exact coefficients.

## Interpretation and next gate

The signed + Frobenius fold gives full column rank for each individual
target in these two cells. This is evidence that the generated rows are
linearly rich under the exact subgroup action. The signed-only matrix
does not have full per-target rank in 19 of the 24 cells; pooling across
targets increases both signed-only ranks to the column count.

Full row rank alone does not determine a target logarithm: the factor-base
logarithms and target logarithm still need a consistent anchored linear
system. The pooled panel combines different targets and therefore does
not measure a cold single-target computation. These cells also do not
measure the Hamming-ideal S4 solving degree or the cost of producing rows
without the direct enumerator. The next experiment is a same-target
comparison of the Hamming-ideal solver and the direct enumerator, charging
setup, failed attempts, linear algebra, and verification.

## Replay

From the repository root, with Python-flint, SymPy, and Sage installed:

```sh
python3 experiments/hamming-w3-m3-20261128/rank_screen.py
sage -python experiments/hamming-w3-m3-20261128/verify_rank_sage.py
```

The first command reconstructs the subgroup projection and sparse rows
from the frozen manifest and complete row files. The second command
checks all exact ranks with Sage and validates the saved SHA-256 chain.
