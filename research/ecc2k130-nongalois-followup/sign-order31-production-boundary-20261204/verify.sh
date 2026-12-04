#!/usr/bin/env bash
set -euo pipefail
root=research/ecc2k130-nongalois-followup
old="$root/sign-order31-actual-carry-fold-20261203/actual_carry.rs"
control="$root/sign-order31-production-boundary-20261204/boundary_controls.rs"
test "$(git hash-object "$old")" = df32250cdd61f35ebabcba9c7a8e55bdcb90f512
test "$(git hash-object "$control")" = 1917aa23c1b69d5a3f53fc486ac1bcd427780fcb
sha256sum "$old" "$control"
out="$(mktemp -d)"
trap 'rm -rf "$out"' EXIT
python3 - "$old" "$control" "$out/boundary.rs" <<'PY'
import sys
from pathlib import Path
source, control, output = map(Path, sys.argv[1:])
s = source.read_text()
def insert_once(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old,new)
insert_once("    for v in 0..n {\n        meter.final_scan(\"cyclic-vertex\")?;",
"""    #[cfg(test)]
    let mut boundary_core = Vec::<u32>::with_capacity(if replace_fold { core_states as usize } else { 0 });
    for v in 0..n {
        meter.final_scan("cyclic-vertex")?;""")
insert_once("            seen_core += 1;",
"""            seen_core += 1;
            #[cfg(test)]
            if replace_fold { boundary_core.push(v as u32); }""")
insert_once("    reverse.offset[n] = q;",
"""    reverse.offset[n] = q;
    #[cfg(test)]
    if replace_fold {
        boundary_controls::at_boundary(g, &reverse, &s, &mut ids, &mut sizes, &arms, &boundary_core, p, q, a, ec);
    }""")
output.write_text(s+"\n"+control.read_text())
PY
rustc +1.90.0 --version --verbose
rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test "$out/boundary.rs" -o "$out/boundary"
timeout 90s "$out/boundary" boundary_controls:: --nocapture --test-threads=1
