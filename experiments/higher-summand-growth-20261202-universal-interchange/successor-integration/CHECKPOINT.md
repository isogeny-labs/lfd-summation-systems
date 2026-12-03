# Focused successor root integration

The requested command was exactly `lake build PaddedResultantProof`, using
pinned Lean 4.19.0. It completed with exit 0 in 41.631 seconds.
No full local default project build was run.

The receipt binds all 17 registered roots and all 122 recursively
imported project sources, together with lakefile.toml, lake-manifest.json,
lean-toolchain, the pinned Mathlib commit and the exact build command.
Every recorded input hash was unchanged across the run. The exact lake
configuration is also retained as lakefile.toml.snapshot.

The build log SHA256 is
405bf236ca53510ce2880978d80d694d8cd4e3bdb8df37d99e5d06d5686999c7.

There were no errors. The 23 recorded linter warnings are in existing
predecessor sources, including N8S4SymmetryProbe line 50; they do not
change the exit result. Their exact text is retained in the receipt.
No frozen proof module or its individual qualification receipt was
edited by this integration check.
