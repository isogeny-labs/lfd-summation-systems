# Quadratic adder-tree Hamming constraint

The amended `S4_SOLVER_PROTOCOL.md` includes this exact weight-at-most-three
constraint as a separate candidate arm. It is a binary adder tree, not a
claim of a new Hamming ideal. It can replace the monomial degree-four
membership control in a solver input. The algebraic equation builder and
exhaustive check are in `hamming_adder.py`.

Each balanced-tree internal node adds its two children's binary counts.
For input bits `a,b` and carry `c`, it introduces a sum bit `z` and next
carry `d` with

```text
z + a + b + c = 0
d + ab + ac + bc = 0
```

over `GF(2)`. Every `z` and `d` is a fresh variable determined by values
from earlier nodes or earlier positions of the same addition. Hence every
input bit assignment has exactly one extension to the auxiliary variables.
Induction up the tree makes the root bits the exact binary Hamming weight.
Setting root bits numbered 2 and higher to zero is therefore equivalent
to weight at most three.

| Coordinate block length | Input assignments checked | Accepted | Variables including inputs | Equations | Monomial occurrences | Maximum input degree |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 17 | 131,072 | 834 | 87 | 73 | 204 | 2 |
| 19 | 524,288 | 1,160 | 95 | 79 | 220 | 2 |

The verifier evaluates every internal polynomial on the unique extension
for every input assignment and compares root acceptance to Python's
independent integer popcount. The accepted counts equal
`sum(C(n,k), k=0..3)`. The result file binds the source by SHA-256.

For three summands and one finite split intermediate abscissa, the combined
system would have 278 variables at degree 17 and 304 at degree 19 before
any solver-specific preprocessing. The membership part adds 219 or 237
quadratic equations; the split-S3 part has 34 or 38 cubic equations.
These are exact input dimensions, not a measured solving degree. The
auxiliary-variable increase is a concrete risk to solver cost. No solver
run or complete cold comparison is reported by this note.

```sh
python3 experiments/hamming-w3-m3-20261128/hamming_adder.py
```
