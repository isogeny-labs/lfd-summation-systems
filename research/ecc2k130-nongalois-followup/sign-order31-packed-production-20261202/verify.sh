#!/usr/bin/env bash
set -euo pipefail

task_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
result_dir=${1:-$(mktemp -d /tmp/ecc2k130-packed-production.XXXXXX)}
mkdir -p "$result_dir"
prior_dir="$task_dir/../sign-order31-valuation-preflight-20261202"
packed_dir="$task_dir/../sign-order31-packed-count-20261202"
oracle_dir="$task_dir/../sign-order31-core-excursion-oracle-20261202"
flags=(--edition=2021 -O -C overflow-checks=yes -D warnings)

rustc +1.90.0 --version --verbose | tee "$result_dir/toolchain.txt"
test "$(rustc +1.90.0 --version | cut -d ' ' -f 2)" = 1.90.0
(cd "$task_dir" && sha256sum -c SHA256SUMS)
check_hash() {
    test "$(sha256sum "$1" | cut -d ' ' -f 1)" = "$2"
}
check_hash "$prior_dir/valuation_preflight.rs" 2ffb2314d437d36d5edbc7d8b8bc1c6d2264865240006dbaa8a74b8f755b80eb
check_hash "$prior_dir/baseline-census.csv" 78345f4894950cc9b345511395991a490b07cf3e3cbab4e22ad3718246e217a8
check_hash "$prior_dir/valuation-census.csv" 61b8aea2c96e757a5a7492702714e128f2f9b3ee13a82d1333e1a866dc519ae8
check_hash "$packed_dir/packed.rs" 553b256b3c60e290550502fe76283ef41eba56405c5f540014adf24a9836fc30
check_hash "$oracle_dir/fused_compaction.rs" b35a82c1b2460a85ca37d2b557df818af626627befa00d763ddc6b3078ef08fb
check_hash "$oracle_dir/oracle.rs" 64ba722bb425af563c4f47a4275c1e6682429834560919a5830bccdeae6007b5

rustc +1.90.0 "${flags[@]}" --test "$packed_dir/packed.rs" -o "$result_dir/predecessor-packed-tests"
timeout 90s "$result_dir/predecessor-packed-tests" --nocapture --test-threads=1 | tee "$result_dir/predecessor-packed-tests.txt"
rustc +1.90.0 "${flags[@]}" --test "$oracle_dir/oracle.rs" -o "$result_dir/predecessor-determinant-tests"
timeout 90s "$result_dir/predecessor-determinant-tests" --nocapture --test-threads=1 | tee "$result_dir/predecessor-determinant-tests.txt"

rustc +1.90.0 "${flags[@]}" --test "$task_dir/production.rs" -o "$result_dir/production-tests"
timeout 90s "$result_dir/production-tests" --nocapture --test-threads=1 | tee "$result_dir/production-tests.txt"
cat "$task_dir/production.rs" "$task_dir/reviews/independent-oracle.rs" > "$result_dir/independent.rs"
rustc +1.90.0 "${flags[@]}" --test "$result_dir/independent.rs" -o "$result_dir/independent-tests"
timeout 90s "$result_dir/independent-tests" independent_projection --nocapture --test-threads=1 | tee "$result_dir/independent-tests.txt"

rustc +1.90.0 "${flags[@]}" --test "$task_dir/reviews/parity-oracle.rs" -o "$result_dir/parity-tests"
timeout 90s "$result_dir/parity-tests" --nocapture --test-threads=1 | tee "$result_dir/parity-tests.txt"

rustc +1.90.0 "${flags[@]}" "$task_dir/production.rs" -o "$result_dir/production"
timeout 90s "$result_dir/production" --legacy "$prior_dir/baseline-census.csv" > "$result_dir/valuation-census.csv"
cmp "$prior_dir/valuation-census.csv" "$result_dir/valuation-census.csv"
timeout 90s "$result_dir/production" "$prior_dir/baseline-census.csv" "$prior_dir/valuation-census.csv" > "$result_dir/production-census.csv"
cmp "$task_dir/production-census.csv" "$result_dir/production-census.csv"
test "$(wc -l < "$result_dir/production-census.csv")" -eq 257

rustc +1.90.0 "${flags[@]}" "$task_dir/summarize.rs" -o "$result_dir/summarize"
timeout 90s "$result_dir/summarize" "$result_dir/production-census.csv" > "$result_dir/summary.json"
cmp "$task_dir/summary.json" "$result_dir/summary.json"
sha256sum "$result_dir/valuation-census.csv" "$result_dir/production-census.csv" "$result_dir/summary.json"
printf 'PASS: exact packed production census, independent controls and literal-continuation diagnostic reproduced.\n'
