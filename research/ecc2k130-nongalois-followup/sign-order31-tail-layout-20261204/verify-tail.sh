#!/usr/bin/env bash
set -euo pipefail
root=research/ecc2k130-nongalois-followup
d="$root/sign-order31-tail-layout-20261204"
old="$root/sign-order31-actual-carry-fold-20261203/actual_carry.rs"
layout="$d/tail_layout.rs"
control="$d/actual_tail_controls.rs"
test "$(git hash-object "$old")" = df32250cdd61f35ebabcba9c7a8e55bdcb90f512
test "$(git hash-object "$layout")" = 9008394aca3aa7c656531149848bde7aafb3dfbf
sha256sum "$old" "$layout" "$control"
out="$(mktemp -d)"
trap 'rm -rf "$out"' EXIT
rustc +1.90.0 --version --verbose
rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test "$layout" -o "$out/layout"
timeout 90s "$out/layout" --nocapture --test-threads=1
python3 - "$old" "$layout" "$control" "$out/actual.rs" <<'PY'
import sys
from pathlib import Path
source, layout, control, output = map(Path, sys.argv[1:])
s = source.read_text()
anchors = [["    for v in 0..n {\n        meter.final_scan(\"cyclic-vertex\")?;","    #[cfg(test)]\n    let mut tail_probe = if replace_fold { Some(tail_probe::Probe::new(&reverse)) } else { None };\n    for v in 0..n {\n        meter.final_scan(\"cyclic-vertex\")?;"],["            seen_core += 1;","            seen_core += 1;\n            #[cfg(test)]\n            if let Some(probe) = tail_probe.as_mut() { probe.core(v as u32); }"],["                p += 1;","                p += 1;\n                #[cfg(test)]\n                if let Some(probe) = tail_probe.as_mut() { probe.arm(v as u32,w as u32,u32::from(x)); }"],["                reverse.edge[q] = g.edge[i];","                reverse.edge[q] = g.edge[i];\n                #[cfg(test)]\n                if let Some(probe) = tail_probe.as_mut() { probe.project(g.edge[i]); }"],["    reverse.offset[n] = q;","    reverse.offset[n] = q;\n    #[cfg(test)]\n    if let Some(probe) = tail_probe.as_mut() { probe.boundary(g,&reverse,&s,&ids,&arms,p,q,core_states); }"],["        reverse.offset[n] = active;","        reverse.offset[n] = active;\n        #[cfg(test)]\n        if let Some(probe) = tail_probe.as_ref() { probe.after_compaction(&reverse,active); }"]]
for old, new in anchors:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
output.write_text(s + "\n#[cfg(test)]\nmod tail_probe {\n" + layout.read_text() + "\n" + control.read_text() + "\n}\n")
PY
rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test "$out/actual.rs" -o "$out/actual"
timeout 90s "$out/actual" tail_probe::actual_tail_matched --nocapture --test-threads=1
