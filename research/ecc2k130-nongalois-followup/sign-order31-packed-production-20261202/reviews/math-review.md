# Independent mathematical review: packed production projection

Lead: `LFD-ECC2K130-NONGALOIS-COVER`. Parent tracking PR: #366.
Reviewer: separate assistant task `/root/packed_math_review`.

This review independently rederives the algebra needed by the count-only
instrument and examines its work contract. The general deductions are written
proofs, not proof-kernel certificates or novelty claims. No high-degree frozen
trace, signed numerator, target cover, transfer cost, or runtime speedup follows
from the count-only result.

## Reviewed predecessor sources

The exact local SHA-256 digests inspected are:

| Source | SHA-256 |
| --- | --- |
| `../../sign-order31-valuation-preflight-20261202/valuation_preflight.rs` | `2ffb2314d437d36d5edbc7d8b8bc1c6d2264865240006dbaa8a74b8f755b80eb` |
| `../../sign-order31-packed-count-20261202/packed.rs` | `553b256b3c60e290550502fe76283ef41eba56405c5f540014adf24a9836fc30` |
| `../../sign-order31-core-excursion-oracle-20261202/fused_compaction.rs` | `b35a82c1b2460a85ca37d2b557df818af626627befa00d763ddc6b3078ef08fb` |
| `../../sign-order31-core-excursion-oracle-20261202/oracle.rs` | `64ba722bb425af563c4f47a4275c1e6682429834560919a5830bccdeae6007b5` |

The predecessor written arguments were read in the core-excursion `REPORT.md`,
`REPLAY_AUDIT.md`, `PACKED_PROJECTION_RECEIPT.md`, and the valuation proof and
red-team review. The production source and its source-bound disposition are
recorded in the final section below.

## 1. Exact potential, core, and excursion truncation

Write `K=k-1`, `q=2^K`, and `R=Z/(2^k)`, with `k` equal to two or three in
this instrument. Let `G` be the actual reduced digit polynomial, with one
coefficient `g_e` per exponent vector. The carry convention is

    M[c,d] = g_(2d-c).

Repeated squaring gives the coefficient-lattice implication

    v_2(g_e)=v<k  =>  e is coordinatewise divisible by 2^(K-v).

This implication concerns coefficients after addition and cancellation. The
production input checks this lattice property. For an actual carry `c`, put

    s(c) = K - min(K, min_i v_2(c_i)),   v_2(0)=infinity.

Zero coordinates do not create positive deficiency. In particular the zero
vector is in the core. The core is every retained state with `s=0`; it is not
the odd-edge cyclic subset. A full-box core count is a safe upper bound for
lane capacity even when some of those states have no cyclic incident edge.

For a nonzero edge `c->d` of valuation `v`, one has

    v >= 1_(s(d)>0) + s(c) - s(d).                 (1)

If `v<s(c)`, the least-divisible coordinate of `c` cannot cancel with `e`;
division of `c+e` by two increases deficiency by one. Maximal deficiency
would make that division nonintegral and is therefore impossible for an
actual edge. In the other case `v>=s(c)`, (1) follows immediately, both when
`s(d)=0` and when `s(d)>0`.

Define the nonnegative slack

    r(c,d) = v + s(d) - s(c) - 1_(s(d)>0).

Along a core-to-core path with exactly `j` internal noncore positions and
no internal core position, the potential telescopes, giving the exact
identity

    sum(edge valuations) = j + sum(edge slacks).   (2)

Positions are counted with multiplicity, so repeated intermediate vertices
cause no exception. Such a path product survives in `R` exactly when the
left side is below `k`. In the core/noncore block decomposition

    M = [[A,B],[C,N]],

this proves `E_j=B*N^(j-1)*C` is divisible entrywise by `2^j` and vanishes
for `j>=k`. The statement is termwise, and cancellation can only make the
matrix coefficient more divisible.

## 2. Determinants require the noncore correction

The potential argument on paths internal to the noncore block gives
`N^(2k-2)=0`. Thus `I-tN` has a polynomial inverse in `R[t]`. Block
elimination over this commutative ring uses no integer division and gives

    det(I-tM) = D_N(t) det(S(t)),
    D_N(t)   = det(I-tN),
    S(t)     = I-tA-sum_(j=1)^(k-1) t^(j+1) E_j.

A degree-`d` term in a principal minor of `N` is a permutation product of
cycles on exactly `d` noncore vertices. The potential telescopes separately
on these cycles, so its valuation is at least `d`. Consequently `D_N` has
degree at most `k-1` modulo `2^k`, and its degree-`d` coefficient is divisible
by `2^d`. Explicitly:

    mod 4: D_N = 1-t*sum_i N_ii;
    mod 8: D_N = 1-t*sum_i N_ii
                   +t^2*sum_(i<j)(N_ii*N_jj-N_ij*N_ji).

The reciprocal-pair term cannot be dropped. `N=diag(2,2)` modulo eight has
`D_N=1-4t+4t^2`; `N=[[2,2],[2,2]]` has the reciprocal terms canceling that
quadratic coefficient. Even the scalar `N=[2]` modulo four is nilpotent
while `D_N=1-2t` is nonconstant. Traces cannot recover determinant
coefficients by division by two or other nonunits.

The valuation-return pruning preserves this determinant: every determinant
permutation term containing a deleted edge has a cycle of valuation at
least `k`. Deleting inter-SCC edges is also harmless for determinants,
since no permutation cycle can use one. Candidate counts in this review
are consequently counts on the graph with inter-SCC edges removed. They
are not asserted to equal open-path counts on the untrimmed graph.

At `k=2`, only `BC` is needed; at `k=3`, only `BC` and `BNC` are needed.
The present instrument computes their individually surviving candidate
product counts. It does not compute either matrix or `D_N`.

## 3. Exact count formulas

For a noncore vertex `i`, let `B_i[a]` count retained core-to-`i` edges with
slack `a`, and `C_i[a]` count retained `i`-to-core edges with slack `a`.
Equation (2) gives:

    k=2: W1 = sum_i B_i[0]*C_i[0];

    k=3: W1 = sum_i (B_i[0]*C_i[0]
                     +B_i[1]*C_i[0]+B_i[0]*C_i[1]),
         W2 = sum_(i->j in N, r(i,j)=0) B_i[0]*C_j[0].

Each term counts choices of actual aggregated matrix entries. At `k=3`,
every surviving `BNC` product has valuation exactly two. Positive slack on
any of its three edges forces the product to vanish modulo eight. A
nonzero product can cancel with another product in the same matrix entry;
`W1` and `W2` must therefore not be labeled nonzero output coefficients.

Useful boundary controls are:

* `s(i)=1`, `B=1,C=2,N=2`: `W1=W2=1` modulo eight.
* Replacing `C` by four makes its slack one, so `W1=1,W2=0`.
* `s(i)=2`, `B=1,C=4`: the first arm has slack one and the second zero;
  `W1=1` modulo eight.
* Two noncore states with arms `B=1,C=4` give two individually surviving
  products but `BC=0` modulo eight.
* A noncore zero-slack cycle with no core arms has projected edges but
  `W1=W2=0`. Those edges must not disappear from the recorded visit count.

## 4. Carry construction proves aggregate-edge uniqueness

The source polynomial is a `BTreeMap<Exp,u32>`, so its exponent keys are
unique. For a fixed source and destination coordinate pair, the carry
identity determines a unique exponent `e=2d-c`. It remains to check that
class enumeration cannot repeat the same source for that exponent.

On every variable box axis, `source_class` enumerates exactly the `q`
residues modulo `2q` with the parity of that exponent. Its mixed-radix
index is a bijection between codes and tuples of these residues. The
`first` and `counts` expressions enumerate each box point in that residue
class exactly once, with step `2q`. Different classes are disjoint. A fixed
axis has source, destination and exponent equal to the fixed hull
coordinate, so its unique coordinate is included exactly once. Finally,
`Box4::encode` is the inverse of the mixed-radix coordinate decoding on
the bounded box.

Thus `graph_from_classes` emits at most one coefficient per ordered vertex
pair. This proves the precondition required for packed arms directly from
the construction; no new unpriced sorting or deduplication pass is needed.
The proof also permits translated boxes and fixed nonzero axes. All
arithmetic is executed with overflow checks; the frozen coordinate ranges
are within the source integer types.

## 5. Packed-lane and SCC interpretation

For each noncore vertex the four lanes are `B0,B1,C0,C1`. Each lane counts
distinct core endpoints and is at most the actual full core count `c`.
The guard `c<=65535`, together with checked increments, therefore prevents
cross-lane carry. Adding `1<<(16*i)` when lane `i` is below 65535 changes
that lane alone. The boundary `65534->65535` must succeed; the next
increment must refuse without mutating the word. Products and accumulated
counts still use checked `u64` arithmetic.

All final SCC labels must exist before projection. An edge is kept exactly
when its endpoint IDs agree. A vertex has an internal outgoing edge if
and only if it is on a directed cycle: this is automatic in a component
of size greater than one, and in a singleton it requires a self-loop.
Thus counting vertices with at least one kept outgoing edge reproduces
the predecessor cyclic-vertex count.

Reverse CSR contents become dead only after the complete reverse DFS.
They can then be overwritten by projection offsets and noncore zero-slack
destinations, while forward destinations and coefficients remain intact.
The projected edge count is no larger than the original reverse edge
length. Reuse preserves capacity; it does not mean that memory has been
freed. A refusal must not emit partial counts as successful zeros.

## 6. Independently priced production work

Let `n` be the full box state count, `E` the allocated forward edge count,
`a` and `e` the cyclic vertex and edge counts, `p` the number of eligible
arm edges, `q` the number of projected noncore edges, and `h` the number of
nonzero packed words. The predecessor SCC algorithm charges `3n+3E`
visits: two DFS passes plus the final vertex/edge scan.

The projection must replace that last scan, not execute it a second time
and call it reused. Beyond the unchanged predecessor visits, the proposed
production schedule charges:

| Operation | Charge |
| --- | ---: |
| Build each cached deficiency, with core counting in the same pass | `n` |
| Initialize packed words | `n` |
| Write projection row offsets and terminal offset | `n+1` |
| Increment eligible arm lanes | `p` |
| Write projected destinations | `q` |
| Fold packed words | `n` |
| Evaluate `W1` terms | `t*h`, where `t=1` for `k=2`, otherwise `3` |
| Visit projected edges and evaluate `W2` terms | `2q` |

The exact extra charge is therefore

    extra = 4n+1+p+3q+t*h.                         (3)

The arms and projected edges are disjoint subsets of cyclic edges, so
`p+q<=e`. Also `h<=a`. Hence

    extra <= 4n+1+3a+3e.                          (4)

This adds one full `n`-operation deficiency fill to the earlier conditional
packed-oracle bound. Using the largest archived row's metadata, (4) gives
`18,197,959+4*137,241+1+3*19,500+3*394,486=19,988,882`, leaving only
11,118 units below 20,000,000. This is an upper-bound calculation, not an
execution result. Actual `p,q,h` can give a smaller measured charge.

Core counting may be fused into the separately charged deficiency build;
it must not create an uncharged extra state scan. Building an uninitialized
capacity reservation and pushing each computed deficiency once avoids
claiming a separately executed zero-initialization pass is free. Existing
fixed-coordinate arithmetic, direct-index lookup, classification and lane
extraction remain grouped inside their stated visit/term operations. This
is the declared logical meter, not a CPU-instruction or wall-time bound.

The original odd-core, quotient, class-generation, two CSR construction
passes and SCC work all remain cumulative in the same per-row 20,000,000
budget. Polynomial multiplication retains its separate 20,000,000-pair
gate. Actual states, graph-array capacities and the new packed/deficiency
array capacities are guarded. The inherited DFS/SCC scratch vectors are
reported separately; their reserved capacities are not additional actual
states, and the source does not assert all scratch capacities are below
the state count cap. Packed and deficiency payloads are additional memory
and must be reported explicitly. Per-array checks do not certify peak RSS
or a combined byte ceiling. New allocations use checked reservation; the
inherited graph/SCC allocation strategy remains unchanged. Detected
overflow, allocation, capacity and budget refusal must preserve
unknown/censored status for incomplete counts.

Computing `W1,W2` does not enumerate those products. A completed count-only
row can therefore have candidate counts larger than the remaining graph
budget. A later materialization stage must charge candidate enumeration,
modular accumulation, determinant correction and its own storage; count
success alone does not admit that stage.

## 7. Production source disposition

Reviewed production source SHA-256:

    be3f4319a044d7c2fe3c43aaf59c59e641b401f110f47a6fd3c556da4fa216b4

I compared the new file with the frozen valuation source. The equations,
polynomial operations, residue distances, class partition, coefficient
storage, odd-core computation and their work charges are unchanged. The
coordinate decoder is enabled outside tests. `cyclic_project` reproduces
the original two DFS traversals, then performs exactly one fused final
`n+E` scan. On success it asserts the original `3(n+E)` SCC charge,
equation (3), original cyclic counts, reverse allocation capacities, and
the complete predecessor counter after subtracting the new extra charge.

The deficiency cache is built with `try_reserve_exact` and one charged
push per state, with full-core counting in that pass. It does not use the
odd-cyclic count as a proxy. Reverse ownership is consumed by the helper;
overwriting begins after the reverse DFS ends, while the forward graph
remains immutably borrowed. Products, sums and packed increments are
checked. Only complete success produces `W1,W2`; refused rows retain `NA`
for unfinished scientific counts. The helper trusts CSR indices produced
by the qualified constructor; it is not a general malformed-CSR parser.

The review found a failure-accounting defect in an intermediate version:
`reserve` returned a late capacity error with zero extra units even after
extra work had been charged. The corrected source passes the current
extra count through that error. The focused regression
`late_capacity_refusal_preserves_extra_counter` is present. I inspected
the parent-owned `validation/production-tests.txt` receipt: all eleven
tests pass, including this regression and exact-cap/one-below controls.
This is source and receipt review, not a second independent execution of
those same tests.

Disposition: **pass for the mathematical formulas and the source's
declared production meter**, under the stated constructor preconditions.
The separately assigned independent small-graph oracle has now passed
against this exact source. I inspected its source (SHA-256
`3dc5004c18f1ce61ecb5d10b12fe7ad22289f5199dc21aef4fab36a0ffe83156`) and
`reviews/independent-oracle-results.txt`: 10,370 cases, including two empty
cases, with independent coordinate enumeration, divisibility-based
deficiencies, real coefficient lookup, reachability-based SCCs, and direct
modular path products. Both exact-cap success and one-below refusal were
checked on all 10,368 nonempty cases; the capacity guards also passed.
This is review of the other worker's execution receipt, not a claim that
this reviewer reran that panel.

The frozen **count-only** 256-row panel is therefore admitted with the
unchanged caps and timeout. Its actual result and any refusals must be
recorded separately; this review does not infer them from an upper bound
or a merge. Matrix materialization, determinant evaluation and high-degree
traces remain outside this admission.

For a later step, (2) also shows that every surviving `BNC` product modulo
eight equals four. Hence `E2` can be expressed as four times the product
over `F2` of the three slack-zero support matrices. This is a deduction
about a possible implementation, not a measured reduction in work. Bitset
setup, matrix products, fill, `E1`, and determinant correction would each
need a separate qualified budget.

## 8. Executed count result and the next algorithm gate

After admission, the parent executed the frozen count-only panel. I read
the resulting `production-census.csv`, SHA-256

    74cf7d37fd2104570748150ecb96f0d058950702ec6a2d9020f8a51f4593dbcd

The production source remains the reviewed `be3f4319...216b4` digest above.
The case `(k,zero_mask,subset)=(3,0,7)` records:

| Recorded quantity | Value |
| --- | ---: |
| Full-box states `n` | 137,241 |
| Full deficiency-zero core states | 1,080 |
| Cyclic vertices `a` | 19,500 |
| Cyclic edges `e` | 394,486 |
| Eligible arm edges `p` | 89,251 |
| Projected edges `q` | 234,448 |
| Nonzero packed words `h` | 13,771 |
| Individually surviving `BC` products `W1` | 158,960 |
| Individually surviving `BNC` products `W2` | 5,846,938 |
| Unchanged predecessor work | 18,197,959 |
| Added count-only work | 1,382,873 |
| Total count-only work | 19,580,832 |
| Remaining budget | 419,168 |

These are executed census inputs. The following interpretation is a
written deduction from them. A continuation that performs one additional
charged visit for each individually surviving candidate product requires
at least

    W1+W2 = 6,005,898

additional visits. That exceeds the 419,168 residual by 5,586,730, even
before pricing any matrix initialization, additional indexing, modular
accumulation, or noncore determinant correction. Thus literal candidate
enumeration **after this exact count pipeline** does not fit the unchanged
cumulative cap.

For comparison, eliminating the count-only stage while retaining the
measured predecessor construction/SCC work would still give

    18,197,959 + 6,005,898 = 24,203,857 > 20,000,000.

This second calculation applies only to that specified construction plus
literal candidate enumeration. It is not a lower bound on all possible
fused, algebraic, parity-based, or matrix-product implementations. Nor is
it an obstruction to the mathematical cover route. It rejects a concrete
next implementation schedule under the present resource contract.

The next discriminating algorithmic question is whether `BNC` can be
computed from its parity structure within the remaining contract. Define
three binary support matrices on the retained SCC graph: `B0` records
slack-zero core-to-noncore arms, `N0` slack-zero noncore edges, and `C0`
slack-zero noncore-to-core arms. For every core pair `(a,d)`, equation (2)
shows directly that

    E2[a,d] = 4 * (B0 * N0 * C0)[a,d] over F2, modulo 8.

Indeed, a surviving three-edge excursion must have all slacks zero; its
coefficient product has valuation two and is exactly four modulo eight.
All other three-edge products vanish. Addition of these fours depends
only on the parity of the number of eligible paths for that core pair.
This is exact despite cancellation and repeated noncore vertices.

The scalar census `W2` alone does not determine the entrywise parity
matrix. A future implementation must retain or rebuild endpoint supports
and price that construction, its binary products, output fill, `E1`, and
`D_N`. No frozen excursion matrix or trace was computed for this deduction.
