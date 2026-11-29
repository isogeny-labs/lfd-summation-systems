# Split-S3 input preflight for the Hamming S4 gate

This is an intermediate input-construction measurement under
`S4_SOLVER_PROTOCOL.md`. It does not include Hamming membership generators,
a solver call, model extraction, or a solving-degree measurement. The draft
PR remains open for those steps.

For each of the 24 frozen targets, `s4_input_screen.py` reconstructs the
frozen normal basis and signed point base and builds the two finite-link
equations `S3(x1,x2,u)=0` and `S3(u,x3,x(R))=0` as squarefree Boolean
polynomials. It checks the saved group-law witness against both numeric
links and evaluates every descended coordinate polynomial on its normal
coordinates. All 24 witnesses use a finite intermediate point; none of
these witness checks exercised the point-at-infinity branch.

| Degree | Targets checked | Coordinate variables | Intermediate variables | Coordinate equations | Maximum input degree | Coordinate monomial occurrences | Median in-process construction wall |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 17 | 12 | 51 | 17 | 34 | 3 | 46,623–46,818 | 0.0091 s |
| 19 | 12 | 57 | 19 | 38 | 3 | 75,359–75,531 | 0.0139 s |

The term ranges reflect target-dependent cancellations. These timings are
in-process diagnostics on this host, so they cannot be compared directly
with the saved fresh-process cold direct timings. A finite-link solution
is only an abscissa candidate; rational lift, Hamming membership, signs,
and exact target addition remain mandatory. The direct `S4` resultant
and finite split can differ at the intermediate infinity branch and at
common quadratic roots outside the base field. The complete cost gate
therefore depends on checked point triples, not polynomial zeros.

The exact per-target counts, timings, witness checks, and frozen manifest
digest are in `s4_split_input_results.json`. Reproduce with:

```sh
python3 experiments/hamming-w3-m3-20261128/s4_input_screen.py
```
