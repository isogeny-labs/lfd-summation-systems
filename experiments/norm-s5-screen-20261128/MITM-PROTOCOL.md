# Prospective cold direct pair-table baseline

Frozen before the pair-table timings, after the one-witness GB and setup
measurements. Use the same four finite-target `(n,a,b,t)` queries, ordered
factor bases, field moduli, and relation definition as `PROTOCOL.md`.

For each query, launch ten fresh Python processes of `direct_mitm.py`.
Each process reads the frozen manifest, lifts every base abscissa and target
abscissa to rational points, constructs the ordered signed pair-sum table,
finds all target-compatible pairs by group subtraction, verifies every
output witness by direct addition, and writes the complete ordered
abscissa-relation set and one signed witness per tuple. Time process launch
through output serialization, with a 20-second cap, on the same local host.
Retain status, process wall and child CPU, output hash, and failure/censor
records. Independently check exact relation sets against the existing Sage
point replay and manifest counts after timing; validation is not part of
the timed algorithm. Do not use the expected relation set to construct its
table or output.

This is a cold, supplied-factor-base direct relation-finding baseline.
It includes point lifting, pair-table construction, query, witness checks,
and output. It is not an ECDLP solve; attack-level setup, linear algebra,
and matched rho are separate. If it beats the algebraic arms here, the
small-field result cannot support a total relation-finding advantage even
if the algebraic GB stage beats its own tree baseline.
