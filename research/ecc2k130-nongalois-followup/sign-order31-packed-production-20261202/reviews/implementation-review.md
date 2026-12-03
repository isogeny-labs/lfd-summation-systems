# Independent production implementation review

Reviewer: `/root/packed_independent_audit`, an assistant worker separate from
the production author. Scope: the bounded packed count-only integration for
`LFD-ECC2K130-NONGALOIS-COVER`. This is a source review and executed independent
Rust control, not a formal proof certificate, external human review, timing
benchmark, or whole-method feasibility claim.

## Exact reviewed source

- `production.rs` SHA256:
  `be3f4319a044d7c2fe3c43aaf59c59e641b401f110f47a6fd3c556da4fa216b4`.
- `reviews/independent-oracle.rs` SHA256:
  `3dc5004c18f1ce61ecb5d10b12fe7ad22289f5199dc21aef4fab36a0ffe83156`.
- Concatenation of those two files SHA256:
  `7393239a16b43528941948a7f24b00552abd280bd3e3c494973e54a49f6df6ed`.
- Frozen valuation predecessor SHA256:
  `2ffb2314d437d36d5edbc7d8b8bc1c6d2264865240006dbaa8a74b8f755b80eb`.

The reviewed diff preserves the predecessor's polynomial equations,
multiplication, box conventions, residue relaxation, class partition, graph
construction, ordinary SCC counter, and seven tests. The prefix differences
are a provenance header, enabling `Box4::decode` in production, and giving the
old entry point a supplied path under `legacy_main`. The new helper and panel
are appended. Archived predecessor files are not edited.

## Independent reconstruction and executed coverage

The independent module is appended to the exact production source to access
its private API. Its reference computations do not call the production
destination function, decoder, deficiency function, residue partition, SCC
routine, or packed lanes. It enumerates coordinates with four nested loops,
constructs the full raw matrix by looking up `G[2*d-c]`, obtains deficiencies
by divisibility tests, and obtains strongly connected components by Boolean
transitive closure. Per-coordinate assertions compare the actual decoder and
deficiency routine against those separately computed reference values.

The count oracle enumerates actual internal core-to-noncore-to-core and
core-to-noncore-to-noncore-to-core paths and multiplies their coefficients
modulo `2^k`. It counts individually nonzero products, including products that
can cancel when accumulated at equal endpoints. It uses no histogram or
slack shortcut for those path counts. The expected work meter is independently
reconstructed from the internal edge set and noncore arm incidences.

Executed with Rust 1.90.0, edition 2021, `-O -C overflow-checks=yes -D warnings`,
and a 90-second test-process timeout:

| Check | Executed result |
|---|---:|
| Independent test functions | 2 passed |
| Carry-input invocations | 10,370 |
| Empty polynomial inputs | 2 |
| Nonempty integrated cases | 10,368 |
| Raw matrix edges | 166,082 |
| Retained production edges | 106,335 |
| Deleted edges checked against full-graph return cost | 59,747 |
| Individually surviving two-edge paths | 7,025 |
| Individually surviving three-edge paths | 2,052 |
| Exact cumulative cap successes | 10,368 |
| One-unit-below cap refusals | 10,368 |
| Deliberately excessive actual-capacity refusals | 4 |
| Full-core lane-bound refusal | 1 |

There were zero reference mismatches. The test log is
`reviews/independent-oracle-results.txt`. The totals include different
translated coefficient inputs that can induce isomorphic graphs; they are
not a claim of 10,370 distinct graph isomorphism classes.

The main panel exhausts every lattice-compatible coefficient assignment on
one-dimensional exponents 0 through 6: 2,048 inputs modulo four and 8,192
modulo eight. It adds 40 translated inputs, 60 controls with multiple active
axes or nonzero fixed residues, and 30 two-dimensional powered examples with
mixed odd coefficient parts. The dense reference is limited to 81 states.
This extends the earlier small coefficient range and exercises the complete
production carry construction rather than only supplied three-vertex graphs.

For each retained edge, the oracle checks uniqueness and exact agreement with
the raw coordinate matrix. Every deleted raw edge is checked against an exact
shortest return valuation in that full small graph: deleting it cannot erase
an individually surviving closed-walk product. The oracle also verifies
cyclic vertex and edge counts, all core states, arm and projected edge counts,
the number of nonzero packed words, and reported allocation capacities.

The capacity test keeps the logical graph empty while separately exceeding
the actual capacity of forward destinations, reverse destinations,
coefficients, and forward offsets. Each returns the corresponding typed cap
refusal before spending work. A synthetic empty graph with 196,605 states and
65,536 core-box states checks the conservative lane bound after exactly
196,605 charged deficiency visits. It returns `Overflow("core-lane-bound")`
before DFS. This is a guard/allocation control, not a frozen experiment or
an additional high-degree trace computation.

## Source review conclusions

**Aggregated edge uniqueness.** A source/destination pair fixes the exponent
as `e=2*d-c`. The polynomial dictionary has one reduced coefficient per
exponent. For a fixed exponent, source residues modulo `2q` with its parity
are disjoint, and the bounded box encoder is a bijection. A class visits each
of its carry coordinates once. Thus the production constructor does not need
an additional sorting pass to establish uniqueness. The small controls check
this directly on every constructed edge, including translations and fixed
coordinate residues.

**Deficiency and core membership.** The new array is filled by one separately
charged visit per actual carry-box state, with the core count computed in the
same visit. Its allocation is reserved and then filled with `push`, avoiding
an additional unpriced zero-fill. The full core means every state of deficiency
zero; it is not the odd-coefficient cyclic core. It is not universally equal
to archived `odd_core.states`, either: the archived routine returns zero if
there are no odd coefficients, even when the actual carry box contains core
states. The production helper correctly computes its own core count.

**SCC lifetime and counting.** The first and reverse DFS loops retain the
predecessor's charges and finish before reverse storage is overwritten. The
reverse CSR is consumed by value. Its offsets and destinations are repurposed
only after all SCC identifiers are final; the forward CSR and coefficients
remain immutably borrowed. The final already charged vertex/edge traversal is
actually fused with projection, rather than performed twice and labeled as
reuse. Internal outgoing-edge existence agrees with the predecessor's cyclic
vertex criterion, including isolated self-loops. The helper checks the two
criteria agree.

**Packed counts.** Four 16-bit lanes represent the two eligible incoming and
two eligible outgoing slack classes. The core cardinality guard and unique
aggregated edge precondition bound each lane, while every increment still
checks overflow explicitly. Products and sums are checked. Modulo four uses
the zero-slack arms; modulo eight also uses slack one and the internal
zero-slack noncore projection. Projected edges are still visited when their
source packed word is zero. Thus no-arm cycles do not disappear from the
work ledger. These counts measure surviving candidate products, not the
number of nonzero matrix entries after cancellation.

**Meter.** If `n` is the full carry-box cardinality and `E` the filtered input
edge count, the unchanged SCC baseline contributes exactly `3*(n+E)` visits.
The fused final scan contributes `n+E` of those baseline visits. If `p` is the
eligible arm-edge count, `q` the projected edge count, and `h` the number of
nonzero packed words, the additional charge is exactly

```
4*n + 1 + p + 3*q + t*h,  where t=1 for k=2 and t=3 for k=3.
```

This includes the extra deficiency pass. Consequently the previously written
three-`n` projection estimate alone is not the production cost. Every control
checks the full cumulative total and passes exactly at that total; one unit
less returns `Cap::Work`, never a successful zero count. Ordinary allocations,
small coordinate arithmetic, stack housekeeping and several baseline costs
remain excluded as specified by the inherited combinatorial meter. This is
not an all-instruction or wall-clock budget.

**Capacity and error scope.** Actual input CSR capacities, packed capacity,
and deficiency capacity are guarded and reported. Reverse capacities are
unchanged. Packed plus deficiency payload is `8*packed_capacity +
deficit_capacity`. DFS stacks, SCC sizes, finishing order and identifiers are
also reported, but the program does not claim a single global memory ceiling,
allocator-overhead bound or measured peak RSS. The helper trusts the frozen
constructor's valid CSR offsets, indices, reverse graph and coefficient-lattice
preconditions; it is not a general malformed-CSR validation API. A stopped
operation consumes its reverse storage and produces no success counts.

## Corrected findings and attempts

1. Initial source review found that `reserve<T>` could return a late capacity
   refusal with `extra_units=0` after extra work was already charged. That
   would mislabel the baseline/extra split in a censored CSV row. The author
   now passes the current extra counter into `reserve`, and added a focused
   regression. The final source hash above includes the correction. No frozen
   panel had run when this was found.
2. The first independent-oracle compilation failed with Rust `E0689`, because
   its loop variable `k` was not explicitly typed before `saturating_sub`.
   Annotating the independent loop as `[2u32, 3]` fixed the oracle. No tests
   executed in that failed build. This was a reviewer-harness compile defect,
   not a production numerical mismatch.
3. The first executed independent panel passed. The capacity guard test and
   additional explicit per-coordinate/capacity assertions were then added and
   both tests were rerun successfully against the final source hash above.

## Admission decision and limits

The reviewed implementation is qualified to attempt the frozen count-only
panel under the unchanged caps, with cap refusals retained as results. This
review does not itself execute or certify that panel. The mathematical review
supplies the general slack argument; finite controls support the implementation
but do not prove all inputs. No excursion matrix, determinant, frozen
high-degree trace, signed numerator, full symmetric lift, target map, relation
yield or total cryptanalytic cost is established by these tests.

Reproduction from the repository root:

```sh
d=research/ecc2k130-nongalois-followup/sign-order31-packed-production-20261202
cat "$d/production.rs" "$d/reviews/independent-oracle.rs" > /tmp/ecc2k-packed-independent.rs
rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test /tmp/ecc2k-packed-independent.rs -o /tmp/ecc2k-packed-independent
timeout 90s /tmp/ecc2k-packed-independent independent_projection --nocapture --test-threads=1
```

## Separate parity consequence control

After the main count source and independent oracle were frozen, the reviewer
added a separate standalone test file, `reviews/parity-oracle.rs`, SHA256
`993cda7478bc4d88bd222b89d531beebde206d116e4e6f2e62a1d5bcafdc1cd5`.
It imports no production code and changes neither source hash above. Its two
tests passed under the same Rust flags and a separate 90-second process cap;
the receipt is `reviews/parity-oracle-results.txt`.

For arbitrary small matrices satisfying the deficiency potential inequality,
it compares direct weighted `B*N*C` entries modulo eight with four times a
two-stage Boolean matrix composition over F2 of the three slack-zero edge
supports. Every individually surviving weighted three-edge product is checked
to equal four. The matrix test runs 165,888 deterministic invocations with
all three-state deficiency assignments, all directed presence masks, three
valuation increments and four odd-unit patterns. These are invocations, not
distinct-matrix claims. It executes 276,480 core-matrix entry comparisons,
including 9,216 individually surviving products and 936 nonempty entries whose
products cancel to zero.

Six separate hand controls cover a single surviving odd-unit product, two
surviving paths that cancel, a deficiency-two intermediate state, an essential
positive-slack exclusion, an empty graph, and no core. In the exclusion control,
using all nonzero edges instead of slack-zero edges gives a false value four;
the direct weighted entry is zero. Thus the control also refuses the tempting
unfiltered-support shortcut.

This supplies a small exact algebra control for a future binary-composition
backend. It does not implement such a backend, construct the frozen `B*N*C`,
bound its fill-in or full execution cost, or modify the completed count-only
experiment.

```sh
d=research/ecc2k130-nongalois-followup/sign-order31-packed-production-20261202
rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test "$d/reviews/parity-oracle.rs" -o /tmp/ecc2k-packed-parity
timeout 90s /tmp/ecc2k-packed-parity --nocapture --test-threads=1
```
