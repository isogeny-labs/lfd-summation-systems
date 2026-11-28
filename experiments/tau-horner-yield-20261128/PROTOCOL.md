# Exact all-subgroup tau-Horner yield screen

Frozen before computing the result. This is an independent exhaustive screen,
not a run of the 200-target `EXP-FROB-5e15ed` contract. That contract names
PCG64 seeds but does not fix a subgroup generator and scalar-to-target map.

## Cells and inputs

Use the four Koblitz cells from `EXP-FROB-5e15ed/specification.yaml` at SHA-256
`8e0f393a29c8dc7354e0c0afb08872e4cc388311bc405757a8f660ae3f1916bf`:
`(n,m,ell)=(17,2,8),(17,3,6),(19,2,9),(19,3,6)`. Use their exact polynomial
moduli and models, and `V={x:deg(x)<ell}`. The base `D` consists of **all
rational points** with `x in V`, including both signs, repeated points in
tuples, and the point with `x=0`. The point at infinity is not in `D`.
The subgroup `H` is the unique order-`q` subgroup, with `(q,h)=(65587,2)`
or `(130873,4)` and full group order `N=h*q`.

## Row and target definitions

For each `x`, choose one rational lift as canonical; the other has sign
`-1`. The order-two point has zero subgroup column. A plain tuple has
point sum `R=sum P_i` and coefficient vector on canonical `x` columns
with signed coefficient `1`. A Horner tuple has
`R=sum tau^(m-1-i)(P_i)` and column coefficients signed by the same
power of the Frobenius eigenvalue `lambda mod q` on `H`. Sum repeated
column coefficients modulo `q`. Retain a row iff its **actual** point sum
lies in `H`; count distinct coefficient vectors, including the zero row,
pooled over **every** target in `H`. Also report nonzero rows. Ordinary
and Horner use the same base and row convention.

The script must recompute the group order, exhibit a full-order generator,
recover the full-group Frobenius multiplier by discrete log, and check
`tau(P)=[Lambda]P` for every base point. It must verify every base-point log
and every tuple's subgroup membership both by integer group coordinates
and by the quotient map `[q]P`. For every distinct row, its group target
must be unique. A second exact count of ordinary rows by unordered
multisets is a positive control. The invariant-base cyclic-group control
in `tools/check_tau_horner_equivalence.py` remains a separate algebraic
check.

## Claim boundary

The primary descriptive ratio is `(distinct Horner rows)/(distinct plain
rows)` over all subgroup targets. It is not a distribution over the frozen
200 selected targets. It measures relation supply only. It does not measure
solver degree, CNF conflicts, relation search time, rank, linear algebra,
or complete ECDLP cost. A benefit against the ordinary arm with exact
symmetry breaking requires those matched measurements, including setup and
failures, before any end-to-end claim.
