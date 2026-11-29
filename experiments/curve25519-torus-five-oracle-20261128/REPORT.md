# Independent Sage oracle for the five-summand branches

The [frozen Sage checker](check.py) independently constructed the
Montgomery curve over `F_11549`, verified its order `4*2851`, and
enumerated all unordered five-term multisets from each base's 16
signed preimage points. It used the fixed query and four target
preimages from the [published solver-input manifest](../curve25519-torus-five-solver-20261128/REPORT.md),
without reading planted relation rows or solver output.

| Eight-column base | Branch 0 | Branch 1 | Branch 2 | Branch 3 | Total signed full-curve matches |
|:--|--:|--:|--:|--:|--:|
| Torus coset | 16 | 2 | 4 | 0 | 22 |
| Matched random control | 26 | 0 | 0 | 0 | 26 |

The totals are twice the projected-query representation counts of
11 and 13 in the earlier exact yield record: each projected relation
appears with both global signs in an x-coordinate target test.
Every retained sum maps under cofactor 4 to the fixed query or its
negative. The [raw JSON](oracle.json) retains all 48 matching signed
multisets and the zero-count branches.

These are **rational group-solution counts** for one selected query.
They do not measure relation-finding work or solver degree. A
Gröbner basis over the algebraic closure can also contain solutions
using the torus traces that do not lift over `F_11549`; therefore a
nontrivial basis on a zero-count rational branch would not by itself
contradict this oracle. Any extracted relation must be checked as a
rational point identity before use.

Replay: `PYTHONDONTWRITEBYTECODE=1 sage -python experiments/curve25519-torus-five-oracle-20261128/check.py`.

SHA-256: `PROTOCOL.md` `7281b21454b48952adb6bcc9dd7e1d4bce717179a994bc6a8c63f59609ba5cf8`;
`check.py` `2c7cf84134d11adefc6011a41386112b9d7035403ffd0a91269251b86e7e0520`;
`oracle.json` `8cb11b90e69262a265a508bc4900f50818a12d29d690e495e3278c549942cfb5`.
