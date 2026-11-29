# Complete signed-row direct collector

Frozen before the full-output measurement. Reuse the exact `native_input.txt`
from the weight-three census, SHA-256
`d271876bb4019a9005de2d49f941dd9d25eb2ba1a1443539078afabd37858a64`.
The candidate is a compiled direct algorithm on the same two fields, bases,
24 targets and point-law relation. It complements the [counting floor](NATIVE_RESULT.md).

For each field, enumerate all unordered pairs of signed base **points**
`(j,k)` with `j<=k`, bucket them by group sum, then for each target and
first index `i` emit each bucket pair with `i<=j` and
`P_i+P_j+P_k=R`. Verify every emitted row by a fresh group addition.
Write one canonical UTF-8 text file per field, sorted first by target
index, then `(i,j,k)`. Each row is `target_index i j k` followed by LF.
Do not include the point at infinity in the base. Check each target's
unordered triple count against the frozen census, including zero counts.

An independent Python enumerator uses the repository's separate field and
group law to generate the same canonical row files. Require byte-for-byte
equality and retain SHA-256 of the files. This is an all-relations query;
the relation matrix rank and logarithm solve are outside this protocol.

Compile the native source as C++20 with Apple clang `-O3 -DNDEBUG`.
Run three fresh processes per field in alternating order, each rebuilding
the base and pair table and serializing and verifying all 12 targets.
Retain exit status, stdout/stderr, source/input/binary hashes, wall and
CPU per stage and for the full process. Compilation is reported but not
charged per query. A cold single-target estimate charges one fresh base
and table plus one target's complete output; reuse across 12 targets is
reported separately. Keep every repetition and failure.
