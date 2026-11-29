# Weight-three Koblitz base: exact three-summand coverage

The Hamming-weight-three normal-basis base admitted **all 12 frozen targets**
at both degrees 17 and 19 by three signed summands. The same-base
two-summand control admitted 10/12 and 11/12 respectively. This is an
exact relation-coverage result for these finite workloads. It does not
show a solver advantage: the complete direct pair table already answers
every query, and no Hamming-ideal Gröbner system was run.

The [protocol](PROTOCOL.md) was frozen at `b2f21b7`. A preflight primality
assertion exposed an incorrect assumption about the degree-17 subgroup;
the subgroup rule was amended at `2065d6d` before any pair-table result.
The first run saved no measurement. The amendment is visible in the commit
history and protocol.

## Exact relation and cost record

The curve is `y²+xy=x³+1`. Normal-basis masks of weight at most three give
834 and 1,160 abscissas before rational lifting. Every rational signed
point over those abscissas is retained. The independent Sage replay checked
both curve orders, the reconstructed bases, all 24 targets, and every
positive witness using Sage's elliptic-curve law.

| Degree | Signed base points | Pair attempts / distinct sums | Target class | Two-sum hits | Three-sum hits | Ordered triples | Unordered signed-point triples | Median cold direct wall / CPU |
|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 17 | 783 | 613,089 / 111,895 | planted (6) | 5 | 6 | 24,081 | 4,029 | 4.495 / 4.487 s |
| 17 | 783 | 613,089 / 111,895 | subgroup (6) | 5 | 6 | 15,768 | 2,630 | 4.495 / 4.487 s |
| 19 | 1,331 | 1,771,561 / 391,477 | planted (6) | 5 | 6 | 30,120 | 5,035 | 14.245 / 14.208 s |
| 19 | 1,331 | 1,771,561 / 391,477 | subgroup (6) | 6 | 6 | 16,791 | 2,801 | 14.245 / 14.208 s |

The single pair-table setup took 4.470 wall / 4.462 CPU seconds at degree
17 and 14.196 wall / 14.159 CPU seconds at degree 19. The displayed cold
query charge adds base construction, the full pair table, and one target
scan. It charges setup afresh for a single target. Reusing the table across
the 12-target panel is an amortized measurement and is not the cold cost.
All failed two-summand cases remain in `results.json`. The unordered counts
remove permutations of identical point multisets; they are not matrix-rank
counts and may still include linearly dependent relations.

The three-summand relation condition is sound by construction: for each
base point `P`, the table contains exactly the ordered sums `Q+S`; lookup
at `R-P` is equivalent to `P+Q+S=R`. Sage separately checked one witness
per positive target. The full count was recomputed in a second run with
identical targets and integers; wall and CPU times naturally changed.
As a separate count control, a direct scan over all `783²` signed point
pairs for the first degree-17 planted target found 4,908 ordered triples
and 823 distinct unordered point triples, matching the saved record.

## Decision and next gate

This confirms that the previously unrun weight-three base has strong
three-summand coverage on the two specified fields. It also sets a direct
same-target cost floor. A Hamming-ideal `S4` solver must produce the same
verified rows at lower *complete* cost, including its input construction,
failed calls, extraction, and point verification, to improve relation
finding. It must separately show useful rank and a solving-degree benefit;
neither was measured here. The original weight-two `S3` algebraic oracle
had poor solver-stage cost, but that result does not decide this
weight-three, three-summand cell.

Sources checked (KB): `source:da99f04d835dbf144e4024ee18222599`
points to the weight-two open problem and identifies `w>=3,m>=3` as
untested; `paper:eadc801e34fba1cdf66a9347f243a9b2596549a5780f0d1bf4d07ff09d654c0e`
is the index-calculus background. The [archived protocol](https://github.com/aburan28/crypto/blob/main/research/hamming_ideal_pdp_20260930/PROTOCOL.md)
and [La Scala–Marchesin–Tiwari](https://arxiv.org/abs/2609.18866)
establish the Hamming-membership and GBDecode context; this screen tests
the direct relation workload only.

## Replay

From the repository root:

```sh
python3 experiments/hamming-w3-m3-20261128/screen.py --verify
sage -python experiments/hamming-w3-m3-20261128/verify_sage.py
```

The first command rebuilds every base, pair-table frequency and target
count and checks the saved target stream and all 24 exact counts. The
second uses Sage's independent point law to check the geometric controls
and witnesses. To repeat timings without overwriting the saved record,
pass a new path with `--output` and omit `--verify`.

The saved `results.json` SHA-256 is
`6c65473e39e1ddcb7dc0165f0b9b070ff88ae5e53eae56058ba44ef851fd6ccc`.
