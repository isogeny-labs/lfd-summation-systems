#!/usr/bin/env bash
# Receipt-shape check only; never runs scientific code or establishes admission.
set -euo pipefail
export LC_ALL=C
check() {
    local d="$1" log="$1/archive.log" status minimum
    [[ -s "$d/archive.status" && -s "$log" ]] || return 1
    status=$(cat "$d/archive.status")
    [[ "$status" == 0 ]] || return 1
    [[ $(grep -Ec '^test result: ok\. 1 passed; 0 failed; 0 ignored; 0 measured; [0-9]+ filtered out; finished in [0-9.]+s$' "$log") == 1 ]] || return 1
    [[ $(grep -Ec '^original form: A=1163 B=-?[0-9]+ C=1163 discriminant=[0-9]+$' "$log") == 1 ]] || return 1
    [[ $(grep -Ec '^rank=[12] generated-span target-preserving minimum=[1-9][0-9]*$' "$log") == 1 ]] || return 1
    minimum=$(sed -nE 's/^rank=[12] generated-span target-preserving minimum=([1-9][0-9]*)$/\1/p' "$log")
    [[ ${#minimum} -le 4 ]] && (( minimum <= 1163 )) || return 1
    if grep -q '^rank=1 ' "$log"; then
        [[ "$minimum" == 1163 ]] || return 1
        ! grep -q '^reduced form:' "$log" || return 1
    else
        [[ $(grep -Ec '^reduced form: A=[0-9]+ B=-?[0-9]+ C=[0-9]+; columns=.*; residues=[0-9]+,[0-9]+$' "$log") == 1 ]] || return 1
    fi
    if (( minimum <= 58 )); then
        [[ $(grep -Ec '^bounded numerator first row: \[.*\]$' "$log") == 1 ]] || return 1
        [[ $(grep -Ec '^bounded numerator second row: \[.*\]$' "$log") == 1 ]] || return 1
    else
        ! grep -q '^bounded numerator ' "$log" || return 1
    fi
    printf 'receipt_shape_complete; minimum=%s; mathematical verification and admission separate\n' "$minimum"
}
self_test() (
    local d summary
    d=$(mktemp -d); trap 'rm -rf "$d"' EXIT
    summary='test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 10 filtered out; finished in 0.00s'
    printf '0\n' > "$d/archive.status"
    printf '%s\n' 'original form: A=1163 B=0 C=1163 discriminant=540? ' > "$d/bad"
    printf '%s\n' 'original form: A=1163 B=0 C=1163 discriminant=5400000' 'reduced form: A=1163 B=0 C=1163; columns=[1, 0],[0, 1]; residues=1,2' 'rank=2 generated-span target-preserving minimum=1163' "$summary" > "$d/good"
    cp "$d/good" "$d/archive.log"; check "$d" >/dev/null
    printf '137\n' > "$d/archive.status"; if check "$d"; then exit 1; fi
    printf '0\n' > "$d/archive.status"
    sed '/^test result:/d' "$d/good" > "$d/archive.log"; if check "$d"; then exit 1; fi
    sed 's/1 passed/0 passed/' "$d/good" > "$d/archive.log"; if check "$d"; then exit 1; fi
    cat "$d/good" "$d/good" > "$d/archive.log"; if check "$d"; then exit 1; fi
    sed 's/minimum=1163/minimum=58/' "$d/good" > "$d/archive.log"; if check "$d"; then exit 1; fi
    printf '%s\n' 'bounded numerator first row: ["1"]' 'bounded numerator second row: ["0"]' >> "$d/archive.log"; check "$d" >/dev/null
    sed 's/minimum=1163/minimum=1164/' "$d/good" > "$d/archive.log"; if check "$d"; then exit 1; fi
    sed '/^reduced form:/d;s/rank=2/rank=1/' "$d/good" > "$d/archive.log"; check "$d" >/dev/null
    sed -i 's/minimum=1163/minimum=58/' "$d/archive.log"; if check "$d"; then exit 1; fi
    printf 'PASS 10 synthetic receipt-shape controls; no scientific execution\n'
)
if [[ $# == 1 && "$1" == --self-test ]]; then self_test; elif [[ $# == 1 ]]; then check "$1"; else printf 'usage: bash %s RECEIPT_DIR | --self-test\n' "$0" >&2; exit 2; fi
