# Prospective cold input-generation measurement

Frozen before setup timing, after the GB-stage panel. The new
`cold_generate.py` constructs the **same bytes** as every frozen tree,
one-witness, and reciprocal input in the selected panel, using direct
Boolean field arithmetic and no target-specific relation set. A byte
comparison was performed as an untimed preflight; it is repeated and
recorded for each timed generation.

For each of the four fixed queries in `PROTOCOL.md`, run `tree` and
`onewitness` in ten fresh Python processes each. Run `reciprocal` on the
three target-zero queries in ten fresh processes each. Rotate the arm
order by repetition. Pass `--case N A B TARGET` so each invocation
generates only one target input in a prepared temporary directory. Time
process wall and child CPU from launch to exit; file construction is
included. Validate the generated input hash against the frozen `.ms` file
after timing and preserve every status and hash. Include failures in the
record; do not substitute a previous successful generation.

This is **target-specific equation construction with a supplied factor
base**. Factor-base discovery, target selection, solver work, extraction,
and point verification remain separate costs. The `tree` generator is
the prior frozen generator invoked without the answer-aware direct arm.
The circuit generator is a post-GB implementation improvement; it was not
the implementation used to create the frozen S5 input, and byte equality
is required before using its timings in a cold cost model.
