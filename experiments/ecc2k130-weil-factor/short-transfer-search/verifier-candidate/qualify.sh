#!/usr/bin/env bash
# Source qualification only. No lattice search or timing.
set -euo pipefail
cd "$(dirname "$0")"
export RUSTUP_TOOLCHAIN=1.90.0
rustc --version --verbose
cargo --version
# The caller must provide an approved toolchain and registry access/cache.
# Original model and Frobenius polynomial are frozen inputs, not generated replacements.
test "$(git hash-object ../../explicit_ppav.json)" = 8b81c7415eafe7dc98d05ba4b84bd616a13b5333
test "$(git hash-object ../../P_A.json)" = afafdc4326ed342ccddb9c76442e4ea760ee83dc
sha256sum ../../explicit_ppav.json ../../P_A.json tests/model_input.rs
sha256sum Cargo.toml Cargo.lock src/lib.rs src/degree_pairing.rs src/valuation.rs
timeout 120s cargo test --locked -- --list
timeout 120s cargo test --locked
