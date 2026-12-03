#!/usr/bin/env bash
set -euo pipefail

task_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
result_dir=${1:-$(mktemp -d /tmp/ecc2k130-valuation-verify.XXXXXX)}
mkdir -p "$result_dir"
baseline_source="$task_dir/../sign-order31-carry-preflight-20261202/preflight.rs"
flags=(--edition=2021 -O -C overflow-checks=yes -D warnings)

rustc +1.90.0 --version --verbose | tee "$result_dir/toolchain.txt"
test "$(rustc +1.90.0 --version | cut -d ' ' -f 2)" = 1.90.0
(cd "$task_dir" && sha256sum -c SHA256SUMS)
test "$(sha256sum "$baseline_source" | cut -d ' ' -f 1)" = 86691a3c0eeb1c7858a01e95ed81d19fc5a68a28d4dc344dec18d61afb2366fd

rustc +1.90.0 "${flags[@]}" --test "$baseline_source" -o "$result_dir/baseline-tests"
timeout 90s "$result_dir/baseline-tests" --nocapture --test-threads=1 | tee "$result_dir/baseline-tests.txt"
rustc +1.90.0 "${flags[@]}" "$baseline_source" -o "$result_dir/baseline"
timeout 90s "$result_dir/baseline" > "$result_dir/baseline-census.csv"
cmp "$task_dir/baseline-census.csv" "$result_dir/baseline-census.csv"

rustc +1.90.0 "${flags[@]}" --test "$task_dir/valuation_preflight.rs" -o "$result_dir/valuation-tests"
timeout 90s "$result_dir/valuation-tests" --nocapture --test-threads=1 | tee "$result_dir/valuation-tests.txt"
cat "$task_dir/valuation_preflight.rs" "$task_dir/reviews/dense-oracle.rs" > "$result_dir/dense-oracle.rs"
rustc +1.90.0 "${flags[@]}" --test "$result_dir/dense-oracle.rs" -o "$result_dir/dense-oracle-tests"
timeout 90s "$result_dir/dense-oracle-tests" independent_dense_review --nocapture --test-threads=1 | tee "$result_dir/dense-oracle-tests.txt"
rustc +1.90.0 "${flags[@]}" "$task_dir/valuation_preflight.rs" -o "$result_dir/valuation-preflight"
timeout 90s "$result_dir/valuation-preflight" "$task_dir/baseline-census.csv" > "$result_dir/valuation-census.csv"
test "$(wc -l < "$result_dir/valuation-census.csv")" -eq 257
cmp "$task_dir/valuation-census.csv" "$result_dir/valuation-census.csv"
sha256sum "$result_dir/baseline-census.csv" "$result_dir/valuation-census.csv"
printf 'PASS: frozen baseline and valuation-aware preflight reproduced; no high-degree traces evaluated.\n'
