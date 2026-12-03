# N12--N49 local qualification: actual higher-summand growth

**The stated E0 prime-field growth theorem is locally kernel-qualified
and independently reviewed. Full hosted integration and publication
consistency are separate gates.** This is the continuation under PR #370.
The earlier N12--N27 and N12--N40 inventories remain unchanged.

## Exact final result

For every number of summands m=j+2>=2, every depth k>=max(24,m), and
every requested lower cutoff L, `HigherSummandGrowth.exists_prime_lfd_window`
constructs a prime p>L with

    2^k divides p-1,  p congruent to 2 modulo 3,
    p > (2^(k+1))^m + 5,

and an actual target R=(t,Y) on E0: Y^2=t^3-1, with Y nonzero and
t outside {0,1,-2}. The input set is exactly the m squaring-chain blocks
and the chain normal form of the canonical S_(m+1) source at that t.
Its ideal contains one, and an actual least last fall degree d exists with

    floor((k-10)/14)+1 <= d <= m*k+1.

The theorem has no FEI, spread, curve-model, grid-nonvanishing, source
unit or finite-LFD-existence assumption. The final source is
`formal/ICFallDegrees/HigherSummandGrowth.lean`, SHA256
`e90cd4246c787127b419f4ba7420a1de7f2ab7843908743a0410d2a2cda0a840`.
For fixed m this supplies a linearly growing lower bound and an upper
bound linear in k. The prime and target may vary with k; at each allowed
depth the prime may exceed any supplied cutoff.

## Evidence inventory

| Item | Binding or count |
| --- | --- |
| Inventory | `successor-local-qualification-n49.json` |
| Inventory SHA256 | `7e074e1fc05513d819be72bd8b695796a10d943cca7046e664f7244019d3caac` |
| Read-only verifier | `verify_successor_local_qualification_n49.py` |
| Verifier SHA256 | `9f2c6abe151b2e13140cb09bf7e3e32d35d1be3073d4e3bfacf46d3df766003a` |
| Components | 38, N12 through N49 inclusive |
| Distinct requested and answered axiom audits | 391 |
| Rechecked file bindings | 265 |
| Rechecked review-evidence references | 161 |
| Frozen N12--N40 prefix | 29 components, 249 audits; revalidated unchanged |
| Lean | 4.19.0, commit `6caaee842e94` |
| Mathlib | `c44e0c8ee63ca166450922a373c7409c5d26b00b` |
| Manifest SHA256 | `98e57d45224a5d6b50996badf5fa6485cb52820f41e815f7c05d49f21eca4547` |

All final local compiles exited zero, match their exact recorded source
and dependencies, and have no diagnostics. The final source scans reject
placeholders, new axioms, unsafe/native evaluation and resource-limit
overrides. Every printed answer uses only `propext`, `Classical.choice`
and `Quot.sound`. Each new component has a source-bound review by an
agent other than its source author. Failed candidates and diagnostics
remain in their component evidence directories.

The new verifier reruns the unchanged historical N40 verifier, verifies
the frozen N40 inventory's exact bytes, and compares every semantic and
evidence field. Only replay time and the descriptive Python interpreter
string are treated as run metadata; both historical and replay interpreter
strings are retained. Each new compilation command is tied to the exact
source and matching importable output, at the recorded historical working
directory. Evidence output uses exclusive creation and cannot overwrite
an existing inventory.

## Closing the analytic and source chain

The N12--N40 prefix supplies canonical padded-resultant recursion,
symmetry and specialization, actual source normalization and parity
slices, arbitrarily large admissible primes and actual source-unit
targets, and the standard elliptic function-field local and differential
components. The final nine modules close the remaining steps:

| Component | Audits | Exact contribution |
| --- | ---: | --- |
| N41 | 15 | Valuation bounds for actual normalized Wronskians, including constant-column invariance. |
| N42 | 8 | Actual finite norm-fiber products with the correct branch multiplicity. |
| N43 | 21 | Actual point fibers, finite coordinate enclosures and coordinate product formula. |
| N44 | 12 | Generic common-budget finite height inequality and exact coefficient-retaining cofactor ratio. |
| N45 | 26 | The two literal coordinates each have exact support of size at most three; their union has size at most six. |
| N46 | 28 | Actual nonzero-function product formula, exact support and integer exponent zero sums. |
| N47 | 11 | Actual replacement-ratio height at infinity and the target, bounded by 6*n*(n-1). |
| N48 | 14 | Actual prime-field circuit spread and FEI for the literal source kernel. |
| N49 | 7 | Actual source-unit/lower/upper assembly and an actual least-LFD floor window. |

N48 transports an already nonzero ordinary Wronskian from the original
Frobenius coefficient field. It never assumes independence over the
larger constants after base change. Replacement coefficients retain
their actual p-th-power witnesses and valuation contributions; no unit
valuation or support restriction is imposed on them. N47 uses the same
coordinate support budget for the two unweighted normalized determinant
families, so the common-pole argument has the stated sharp factor.

The even source slice uses the original target. The odd source slice
uses the proved translated target only in its evaluation kernel; the
original source polynomial and unit witness stay at t. Direct prime-ideal
membership of the exact slice makes the preprocessing cost zero in this
assembly. The older separately charged target-power derivation is not
needed. The upper bound comes directly from the actual generator being
a reduced chain normal form, and well-ordering supplies the actual
minimum from that finite bound.

## Publication boundaries

This inventory attests local exact-source qualification and review, not
a full default or hosted build. Default registration adds the three
actual N48 endpoints and all seven N49 declarations to the prior 679
audits, for 689 requested default audits. Its leaf sources are unchanged.
The local cache lacks earlier default-target artifacts, so the recorded
focused root-import failure is a missing-cache boundary; no heavy local
rebuild or axiom claim was substituted for a hosted run.

The first published N12--N40 snapshot is being checked by hosted run
47082211687 on source head d171620cfb1b30aecc3145cf54f1a17b67cde313.
The source-custody/Rust controls and Jacobian controls passed. Its Python
publication guard reported the old saved lakefile hash while its actual
Lean build and all-module audit continued. Only a verified original
hosted artifact can refresh the saved canonical Lean report. The final
N41--N49 source snapshot requires its own complete hosted qualification.

The mathematical scope is the explicit E0 prime-field family. The
manuscript's broader arbitrary-field/all-curve/Hasse corollary, native
interpolation/DFT correctness, the conjectural slope 1/4, other
presentations and cryptanalytic performance remain separate claims.
