#!/usr/bin/env bash
set -euo pipefail

source_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
output_dir=${1:?Usage: bash verify.sh OUTPUT_DIRECTORY}
mkdir -p "$output_dir"
output_dir=$(cd "$output_dir" && pwd)
rustc_bin=${RUSTC:-rustc}

version=$("$rustc_bin" --version)
case "$version" in
  'rustc 1.90.0 '*) ;;
  *) printf 'Expected pinned Rust 1.90.0, observed %s\n' "$version" >&2; exit 1 ;;
esac
"$rustc_bin" --version --verbose > "$output_dir/toolchain.txt"

"$rustc_bin" --edition=2021 -O -C overflow-checks=yes -D warnings \
  --test "$source_dir/as_sign_controls.rs" -o "$output_dir/as_sign_tests"
"$output_dir/as_sign_tests" --test-threads=1 --nocapture \
  > "$output_dir/test-output.txt" 2>&1
cat "$output_dir/test-output.txt"

"$rustc_bin" --edition=2021 -O -C overflow-checks=yes -D warnings \
  "$source_dir/as_sign_controls.rs" -o "$output_dir/as_sign_controls"
"$output_dir/as_sign_controls" > "$output_dir/point-counts.csv"
cmp "$source_dir/point-counts.csv" "$output_dir/point-counts.csv"

"$rustc_bin" --edition=2021 -O -C overflow-checks=yes -D warnings \
  "$source_dir/pr159-replay.rs" -o "$output_dir/pr159-replay"
"$output_dir/pr159-replay" > "$output_dir/pr159-output.txt"
if [[ -f "$source_dir/validation/pr159-output.txt" ]]; then
  cmp "$source_dir/validation/pr159-output.txt" "$output_dir/pr159-output.txt"
fi
cat "$output_dir/pr159-output.txt"
printf 'Exact point-count table reproduced; PR159 arithmetic replay passed.\n'
