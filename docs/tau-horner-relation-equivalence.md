# Exact relation equivalence for a Frobenius-stable base

## Statement

Let `G` be a finite abelian group, `tau` an automorphism of `G`, and `D` a
finite set of *points* satisfying `tau(D) = D`. Fix an arity `m >= 2` and a
target `R in G`. The ordinary and tau-Horner ordered solution sets are

    U_R = {(Q_1,...,Q_m) in D^m : Q_1+...+Q_m = R},
    W_R = {(P_1,...,P_m) in D^m :
           tau^(m-1)(P_1)+...+tau(P_(m-1))+P_m = R}.

The coordinate map

    F(P_1,...,P_m) = (tau^(m-1)(P_1),...,tau(P_(m-1)),P_m)

is a bijection of `D^m`, because each power of `tau` permutes `D`.
It restricts to a bijection `W_R -> U_R` **for each fixed target R**.
After applying `F` and forgetting tuple order, the resulting multiset of
point-relation rows is exactly the ordinary one, including multiplicities.
The statement therefore also holds for any chosen target subgroup `H <= G`
without averaging over `H`. It does not require an independence or
uniform-relation heuristic.

For an elliptic curve over `GF(2^n)`, the field Frobenius is an automorphism
of `E(GF(2^n))`. On an invariant prime-order subgroup where `tau` acts as
the known scalar `lambda`, the weighted row in the original point labels is
the same row as the ordinary sum of the transformed points. Signed-point
orbits and any quotient/coset corrections must be handled consistently.
Counting distinct abscissas or sign-folded rows requires applying the same
canonicalization to both arms **after** this point-level map.

## Cost and scope

On a tau-stable base, the Horner form cannot supply a new set of point
relations or a higher relation yield for any target. An encoding may still
change search order, learned constraints, solving degree, or cost per
verified independent row. Those are separate measurements. A fair test
uses the same point base and targets, checks transformed rows by group
addition, and charges encoding, failed queries, row extraction, rank,
linear algebra, and target verification. A smaller input polynomial degree
alone is not an end-to-end cost result.

If `tau(D) != D`, the coordinate map instead sends `D^m` to
`tau^(m-1)(D) x ... x tau(D) x D`. This is a *colored ordinary sum* over
different coordinate sets; fixed-target yields may differ. The exact
full-group mean number of ordered tuples remains `|D|^m/|G|` in either
arm, since every tuple has one sum. A subgroup-target mean can differ and
must be counted using the actual subgroup and base. Charging the orbit
closure or any extra base-log columns is essential when comparing costs.

### Boundary for the frozen Koblitz proposal

The four frozen cells of `EXP-FROB-5e15ed` use the polynomial-basis
abscissa space `V = {deg(x) < ell}` rather than a Frobenius-stable point
base. Its frozen specification has SHA-256
`8e0f393a29c8dc7354e0c0afb08872e4cc388311bc405757a8f660ae3f1916bf`.
Direct rational-point witnesses from that specification's four curves are:

| Field degree `n` | `ell` | Point `(x,y)` | `x(tau P) = x^2` |
| ---: | ---: | ---: | ---: |
| 17 | 8 | `(17,124076)` | 257 |
| 17 | 6 | `(8,42505)` | 64 |
| 19 | 9 | `(32,76219)` | 1024 |
| 19 | 6 | `(8,441754)` | 64 |

Each `x` is below `2^ell`, while its square in the specified polynomial
field is at least `2^ell`. The replay script independently checks each
point and its Frobenius image against the curve equation. Thus these
actual point bases fail the theorem's `tau(D)=D` hypothesis. The theorem
does **not** settle the frozen proposal's claimed yield ratio or its
solver-cost comparison. That panel requires its own exact relation count,
symmetry-broken control, and full cost accounting.

## Reproducible control and next falsifier

Run `python3 tools/check_tau_horner_equivalence.py` from the repository
root. The script exhausts every target at arities 2, 3, and 4 in `Z/31Z`
and every target in the order-31 subgroup of `Z/93Z` for a stable base. It
checks the full frequency table of unordered point rows. A nonstable base
is a negative control: the fixed-target row tables differ, while their
full-group mean tuple counts agree. It also verifies the four frozen
Koblitz noninvariance witnesses above using a separate schoolbook binary
field arithmetic path.

For the open tau-Horner lead, the next falsifier is a **matched solver-cost**
comparison against ordinary summation with explicit symmetry breaking.
Record conflicts and elapsed work per verified independent relation on
identical Koblitz targets and base sizes, plus a size-matched ordinary-curve
control. A relation-count gain on a stable base would contradict the
bijection and signals an accounting or canonicalization error. A solver
gain must survive setup, failures, and complete target recovery before it
supports the broader relation-finding goal.
