# A4: prospective cold-cost floor against complete pair-table queries

28 November 2026, after the GB-only 81-run panel and before any A4 timing.
The original full-solve path remains censored by msolve's parametrization
loop; A4 does not replace or relabel those rows. The GB-only panel showed
the crossed presentation slower than one tree on all nine frozen queries.
The new question is whether **cold input generation plus the measured GB
stage** already exceeds a complete direct relation query on the identical
target and factor base. If so, no extraction implementation can make that
specific algebraic pipeline cheaper on the frozen query.

Use exactly the nine `(n,a,b,target,base)` rows in the original manifest,
including positive and zero-relation cells. `cold_compare.py` must regenerate
every tree and crossed input byte-for-byte from the curve, target, and base,
without reading the expected relation set. Its direct arm uses the cold
ordered signed pair-table algorithm already preserved in
`../norm-s5-screen-20261128/direct_mitm.py`: lift rational points, build
pair sums, join target complements, verify every signed witness, and serialize
all ordered abscissa tuples. Before timing, compare the generated polynomial
input hashes to the frozen `.ms` hashes and the direct tuple SHA-256 to the
independent Sage replay. The preflight is not timing evidence.

For each query, run `tree`, `crossed`, and `direct` in ten fresh Python
processes, rotating order by repetition. Each invocation constructs only
one target's output. Time launch through output serialization with a
20-second cap, preserving wall, child CPU, output hash, errors, and timeouts.
No prior answer set is available to any timed arm. Factor-base discovery is
held fixed and excluded for all arms. Run on one local host in a usable CPU
window. Verify all hashes and the direct Sage tuple digest after timing.

Sum separately measured median cold generation and original GB medians as
a **derived component floor**, not a measured full algebraic query. Compare
it to the complete direct query median. If the component floor is already
larger, close that cell as negative for this exact crossed encoding; if it
is close, repeat or pursue extraction rather than rounding the result into
a win. The GB and cold measurements occurred in separate host windows, so
report both component values and their scope. A negative here cannot rule
out every future summation-polynomial encoding or larger-field regime.
