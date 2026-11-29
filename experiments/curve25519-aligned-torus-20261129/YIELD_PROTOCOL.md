# Aligned trace matched-yield amendment

Freeze before the yield checker. Use the exact 14-bit Montgomery
reduction, `p=11549`, `A=486662 mod p`, torus coset `h=(8248,4949)`,
`z=(10657,4348)`, `S=15`, and the 16 fixed same-target queries from
`../curve25519-torus-yield-20261128/yield.json`.

Map each coset trace `t` to `x=(t+2)/4`, lift to the target curve where
possible, and cofactor-project by 4. Verify all resulting signed
prime-subgroup columns are distinct. Let `B` be their exact count.
Compare this aligned base with the first `B` columns of the original
unaligned torus base and the first `B` columns of each of the frozen
16 random controls. For every base, enumerate all unordered five-term
multisets of signed columns; retain exact support, representation
counts for all 16 queries including zero-hit queries, distinct
relation rows, and rank modulo 2851. Use the published source checker
for group arithmetic and pin its SHA-256. Record source and script
hashes and all raw arms. This is a selected small-field comparison,
not a scaling law or a five-summand solver benchmark.
