#!/usr/bin/env bash
# Source qualification only. No lattice search or timing.
set -euo pipefail
cd "$(dirname "$0")"
export RUSTUP_TOOLCHAIN=1.90.0
rustc --version --verbose
cargo --version
# The caller must provide an approved toolchain and registry access/cache.
sha256sum Cargo.toml Cargo.lock src/lib.rs src/degree_pairing.rs src/valuation.rs
timeout 120s cargo test --locked -- --list
timeout 120s cargo test --locked
