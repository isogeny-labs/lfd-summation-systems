# Linearized binary Edwards invariant query — 2026-11-28

## Decision

The invariant (f_3) admits an exact quadratic root query that avoids building
the finite-pair image ideal for a single target. On the existing matched
degree-nine factor base, its complete 126-target query time is at parity with
an optimized point-complement lookup and slower than a cold same-target BSGS
control. It preserves the relation rows and does not lower the previously
measured solver degree. This is a useful exact formulation, but does not pass
the current end-to-end cost gate.

## Construction and proof

On the binary Edwards (E_{(1,1)}), write (t(P)=x(P)+y(P)),

\[
 e=t_1+t_2,\quad \psi(t)=t^2+t,\quad
 s=\psi(t_1)\psi(t_2).
\]

The checked invariant summation polynomial is
\(f_3=e^2+s\psi(t_R)+t_R^2\). Set \(u=\psi(t_1)\) and
\(z=\psi(e)\). Since \(\psi(t_2)=\psi(e+t_1)=z+u\),
\(s=u^2+zu\). For \(\psi(t_R)\ne0\), every root must satisfy

\[
 u^2+zu=(e^2+t_R^2)/\psi(t_R).
\]

Enumerate (e) in the exact sumset (T+T) of allowed scalar coordinates,
solve this linear equation over \(\mathbb F_2\), invert the saved map
\(\psi:T\to\mathbb F_{2^n}\), and retain only pairs with
\(t_2=e+t_1\in T\). When \(t_R\in\{0,1\}\), the equation reduces to
\(e=t_R\); enumerate the allowed (t_1) directly. The preimage step is
necessary because \(\psi(t)=\psi(t+1)\). A polynomial root gives a candidate
coordinate pair; the runner checks every returned factor-base pair against
signed point addition and all four rational torsion corrections before
recording a relation row. These steps give exactly the zeros of the invariant
polynomial on (T^2), then exactly the checked group relations in that set.

The linear solve uses the repository's binary-field matrix solver. Its
kernel has dimension at most one for each fixed (e), so there are at most
two (u) roots. The algebraic transformation changes the query algorithm,
not the relation ideal or the scalar-coordinate LFD. It does not construct
the exact finite image ideal used in the prior degree-eight measurement.

## Matched screen

The input is the frozen [binary Edwards yield panel](../torsion-symm-screen-20261125/binary-edwards-yield.json).
For each cell, the runner queries **every** nonidentity point of the chosen
prime-order subgroup, using identical factor-base columns, signs, and torsion
corrections in both arms. It checks the returned row sets for equality on
every target and checks the first 24 against the previously saved independent
point enumeration. Cold BSGS is run independently for each target and its
scalar is verified. Each arm's setup and complete target stream is timed 20
times with the raw wall times in [results.json](results.json). Target
generation and common curve construction are outside all three timings.

| Field degree | Columns | Targets | Checked rows | Direct query adds | Quadratic solves | Linearized point checks | Median direct setup + query | Median linear setup + query | Median cold BSGS |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 1 | 10 | 2 | 80 | 20 | 32 | 0.000613 s | 0.000329 s | 0.000548 s |
| 7 | 1 | 28 | 2 | 224 | 56 | 32 | 0.002143 s | 0.000805 s | 0.003078 s |
| 9 | 6 | 126 | 72 | 6,048 | 3,276 | 1,152 | 0.063313 s | 0.065275 s | 0.031375 s |

The degree-five and degree-seven cells have only one column and are
degenerate controls. The degree-nine linearized query is about 1.03 times
the direct cold cost; this close result should be treated as parity in this
Python implementation. BSGS is about twice as fast on the same 126 targets.
These timings are not a complete ECDLP comparison: the relation matrix solve
is absent, and the small subgroup makes BSGS especially cheap. The exact
operation counts and complete-target row equality are the durable findings.

The candidate count is 72 factor-base pairs across the 126 degree-nine
targets; every one yields a checked row here. This is a property of the
small selected curve and base, not an assumption in the algorithm. The
quadratic branch is taken 3,276 times; no target has \(t_R\in\{0,1\}\) in
this panel, though the implementation covers that branch.

## Reproduction

```sh
python3 experiments/binary-edwards-linearized-20261128/run.py
```

The runner records its own SHA-256, input SHA-256, Python/platform identity,
all 20 repeats, per-target counts and times, and fails if row equality,
saved-row counts, or BSGS scalar checks fail.

**Next gate:** a new formulation needs to reduce a measured solver degree on
the *same* Boolean system or substantially improve exact relation yield per
total collection cost. The present quadratic inversion alone does neither.
