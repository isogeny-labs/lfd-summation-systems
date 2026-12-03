# Pinned proof runtime restored

The task-local runtime is ready. Lean 4.19.0 (commit `6caaee842e94`) and
Lake 5.0.0 were extracted from the official Linux release archive. Its
343,842,845-byte identity and SHA-256 are retained in `runtime-archive.json`.
All nine dependency checkouts match `formal/lake-manifest.json`; the manifest
remains byte-identical, and each dependency working tree is clean.

The first cache attempt failed because the shallow commit-only ProofWidgets
checkout did not carry the manifest input tag. Fetching the exact existing
`v0.0.57` tag at the unchanged pinned commit fixed its cloud-release lookup.
No package source, pin, build configuration, or acceptance gate was changed.
The failure is preserved in `runtime-cache-first.{json,log}`. The supported
release target then succeeded, and `lake exe cache get` downloaded and
unpacked all **6,641** cached files. Mathlib was not rebuilt from source.

## Focused prerequisite replay

- `lake build PaddedResultantProof`: exit 0 in 132.082 seconds.
- `lake env lean -o .lake/build/lib/lean/N10PaddedInterchangeProbe.olean N10PaddedInterchangeProbe.lean`:
  exit 0 in 5.697 seconds; exactly 17 printed declarations, all using only
  `propext`, `Classical.choice`, and `Quot.sound`.
- Existing N8/N9/N10 source files pass the canonical comment-aware prohibited
  source scan. Source and importable-olean hashes are in `runtime-ready.json`.

No full `ICFallDegrees` default/certificate build was attempted. No new
N11 theorem is qualified by this setup record. The proof worker received
sole Lake ownership only after both runtime-owned build processes exited.

## Reuse in this checkout

From the `formal/` directory, use the task-local binary directory on PATH:

```sh
export PATH=/workspace/scratch/0fa0dde44471/toolchains/lean-4.19.0-linux/bin:$PATH
lake env lean N11PaddedInterchangeDescent.lean
```

The N11 command is for the new proof worker's ongoing module; this setup
record does not claim its success. Existing N10 can be imported from the generated
`.lake/build/lib/lean/N10PaddedInterchangeProbe.olean`. The pinned runtime and
cached artifacts are local reproducible setup, not source changes.

Detailed receipts: `runtime-dependencies.json`, `runtime-cache.json`,
`runtime-focused-build.json`, `runtime-n10.json`, and `runtime-ready.json`.
Root separately owns Rust restoration for the independent control worker.
