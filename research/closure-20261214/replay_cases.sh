#!/usr/bin/env bash
# Execute the eight committed cases with no external coefficient tensor.
set -euo pipefail
exe=${1:?provide the path to the compiled replay executable}
if [[ "$exe" != /* ]]; then exe="$PWD/$exe"; fi
cd "$(dirname "$0")"
count=0
{
    read -r header
    [[ "$header" == p,a,b,t,* ]]
    while IFS=, read -r p a b t rest
    do
        "$exe" "$p" "$a" "$b" "$t" "witnesses/$p-$a-$b-$t.csv"
        count=$((count + 1))
    done
} < coefficients.csv
[[ $count == 8 ]]
