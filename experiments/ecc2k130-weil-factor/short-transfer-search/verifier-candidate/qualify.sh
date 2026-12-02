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
# Archived witnesses and controls are immutable inputs.
test "$(git hash-object ../UNIT_RESULT.json)" = f4aad02cd218fd8eeef3df907d2446cc1f084162
test "$(git hash-object ../UNIT_RESULT_FLAG1.json)" = 37d26e9eef61192fc6ce497bc8efd436d1e625e3
test "$(git hash-object ../FULL_RESULT.json)" = 1e7b72156a9ca303241f769dbec7db439073da56
test "$(git hash-object ../FULL_RESULT_FLAG1.json)" = 3c507fecb13b2c107be308208a76ce2749dd5366
test "$(git hash-object ../CONTROLS.json)" = 70d19f1b5cecc056c67b3a380a350462a2314ecb
sha256sum ../UNIT_RESULT.json ../UNIT_RESULT_FLAG1.json ../FULL_RESULT.json ../FULL_RESULT_FLAG1.json ../CONTROLS.json
sha256sum ../../explicit_ppav.json ../../P_A.json tests/model_input.rs
sha256sum Cargo.toml Cargo.lock src/lib.rs src/degree_pairing.rs src/valuation.rs
timeout 120s cargo test --locked -- --list
timeout 120s cargo test --locked
