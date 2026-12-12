#!/usr/bin/env bash
# Reproduce the frozen dimension-two control with the pinned Rust compiler.
# Python is used only as the unchanged reference and for comparing receipts.
set -euo pipefail

replayRepo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
cd "$replayRepo"
replayOut=${1:-$(mktemp -d "${TMPDIR:-/tmp}/jacobian-orbit-jet.XXXXXX")}
mkdir -p "$replayOut"
replayOut=$(cd "$replayOut" && pwd)
replaySource=docs/session-logs/2026-12-02-jacobian-orbit-jet-independent-replay.rs
replayReference=docs/session-logs/2026-12-02-jacobian-orbit-jet-independent-replay.py
replayReceipt=docs/session-logs/2026-12-02-jacobian-f8-execution-receipt.md
replayModels=docs/session-logs/2026-12-02-jacobian-genus3-model-screen.rs

sha256sum --check <<'CHECKSUMS'
e04569a54dddd61bf18ea81f3d4365e27660319590d04a2ea84193e6b60052c6  docs/session-logs/2026-12-02-jacobian-f8-execution-receipt.md
79f825ed6e2c80b196508ba463620d8e68e8c6436a26dd05723a52032c818786  docs/session-logs/2026-12-02-jacobian-orbit-jet-independent-replay.py
CHECKSUMS

rustc +1.85.1 --version --verbose > "$replayOut/toolchain.txt"
cat "$replayOut/toolchain.txt"
sha256sum "$replaySource" "$replayReference" "$replayReceipt" "$replayModels" > "$replayOut/inputs.sha256"

rustc +1.85.1 --edition=2021 -C opt-level=2 -C overflow-checks=yes -D warnings \
  "$replaySource" -o "$replayOut/orbit-jet"
timeout 120s "$replayOut/orbit-jet" > "$replayOut/rust-replay.log" 2>&1
cat "$replayOut/rust-replay.log"

rustc +1.85.1 --edition=2021 -C opt-level=2 -C overflow-checks=yes -D warnings \
  --test "$replaySource" -o "$replayOut/orbit-jet-tests"
timeout 120s "$replayOut/orbit-jet-tests" --test-threads=1 > "$replayOut/rust-tests.log" 2>&1
cat "$replayOut/rust-tests.log"

timeout 120s python3 "$replayReference" > "$replayOut/python-reference.log" 2>&1

rustc +1.85.1 --edition=2021 -C opt-level=2 -C overflow-checks=yes -D warnings \
  "$replayModels" -o "$replayOut/genus3-model-screen"
timeout 120s "$replayOut/genus3-model-screen" > "$replayOut/genus3-model-screen.log" 2>&1
cat "$replayOut/genus3-model-screen.log"

python3 - "$replayOut" <<'PY'
import ast
import hashlib
import json
import re
import sys
from pathlib import Path

outputDir = Path(sys.argv[1])
pythonLines = (outputDir / "python-reference.log").read_text().splitlines()
rustLines = (outputDir / "rust-replay.log").read_text().splitlines()
pythonResult = {}
for line in pythonLines:
    if line.startswith(("field_root=", "fixed_g2=", "degree3_orbits=")):
        pythonResult.update({key.lower(): int(value) for key, value in re.findall(r"(\w+)=(\d+)", line)})
    elif line.startswith(("affine_jets=", "boundary_jets=")):
        key, payload = line.split("=", 1)
        # Round-trip normalizes integer keys and tuples to the Rust JSON format.
        pythonResult[key] = json.loads(json.dumps(ast.literal_eval(payload)))
rustPayloads = [line.removeprefix("replay_json=") for line in rustLines if line.startswith("replay_json=")]
assert len(rustPayloads) == 1, "expected exactly one Rust result"
rustResult = json.loads(rustPayloads[0])
expectedKeys = {
    "field_root", "e64", "e8", "order7", "anti", "fixed_g2",
    "fixed_wrong_g2", "intersection", "degree3_orbits", "affine_jets", "boundary_jets",
}
assert set(pythonResult) == expectedKeys, "incomplete Python reference result"
for key in sorted(expectedKeys):
    assert rustResult[key] == pythonResult[key], (key, rustResult[key], pythonResult[key])
assert pythonLines[-1] == "PASS: independent finite-orbit and first-jet replay (dimension-two control only)"
assert rustLines[-1] == "PASS: frozen Rust orbit/jet replay and tangent controls (dimension-two control only)"
assert hashlib.sha256((outputDir / "python-reference.log").read_bytes()).hexdigest() == "e367cf214a80912cc6830c3b5de765a4a05d43deb108ab7d2513fc9d752abfe0"
assert "release: 1.85.1" in (outputDir / "toolchain.txt").read_text()
modelLines = (outputDir / "genus3-model-screen.log").read_text().splitlines()
modelRows = []
for line in modelLines:
    if re.fullmatch(r"[1-7],[01](?:,\d+){6},(?:true|false)", line):
        values = line.split(",")
        numerator, constant, *counts = map(int, values[:-1])
        pointCounts, affineCounts = counts[:3], counts[3:]
        assert pointCounts == [affineCounts[i] + [1, 1, 4][i] for i in range(3)]
        matches = values[-1] == "true"
        assert matches == (pointCounts == [1, 5, 4])
        modelRows.append({"numerator_mask": numerator, "constant": constant, "point_counts": pointCounts, "matches": matches})
assert len(modelRows) == 14
assert {(row["numerator_mask"], row["constant"]) for row in modelRows} == {(n, c) for n in range(1, 8) for c in range(2)}
survivors = [row for row in modelRows if row["matches"]]
assert [(row["numerator_mask"], row["constant"]) for row in survivors] == [(2, 1)]
assert "translated_cubic_controls=14" in modelLines
assert "target_weil_descending=[1, -2, 2, -3, 4, -8, 8]" in modelLines
assert modelLines[-1] == "PASS: exhaustive 14-model genus-three screen (dimension-two control only)"
files = ["toolchain.txt", "inputs.sha256", "rust-replay.log", "rust-tests.log", "python-reference.log", "genus3-model-screen.log"]
qualification = {
    "schema_version": 1,
    "scope": "dimension-two Jacobian control; no genus-130 realization claim",
    "compiler_release": "1.85.1",
    "python_rust_core_fields_matched": sorted(expectedKeys),
    "affine_triples_matched": 9,
    "boundary_triples_matched": 15,
    "rust_result": rustResult,
    "model_screen": {"rows": modelRows, "survivors": survivors, "point_counts_target": [1, 5, 4], "weil_polynomial_descending": [1, -2, 2, -3, 4, -8, 8]},
    "output_sha256": {name: hashlib.sha256((outputDir / name).read_bytes()).hexdigest() for name in files},
}
(outputDir / "qualification.json").write_text(json.dumps(qualification, indent=2, sort_keys=True) + "\n")
print("PASS: pinned Rust/Python agreement for all 24 first-jet triples and finite-orbit invariants")
PY
sha256sum "$replayOut/qualification.json"

# Additional distinct frozen map check; preceding orbit/jet contract is unchanged.
mapSource=docs/session-logs/2026-12-02-jacobian-explicit-map-replay.rs
mapBlob=$(git hash-object "$mapSource")
printf '%s\n' "$mapBlob" > "$replayOut/explicit-map-git-blob.txt"
test "$mapBlob" = b2c928dd021f6f16da33397c39bec55160054306
sha256sum "$mapSource" > "$replayOut/explicit-map-input.sha256"
if rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2 \
    "$mapSource" -o "$replayOut/explicit-map" > "$replayOut/explicit-map-compile.log" 2>&1; then
  printf '0\n' > "$replayOut/explicit-map-compile-status.txt"
else
  status=$?
  printf '%s\n' "$status" > "$replayOut/explicit-map-compile-status.txt"
  cat "$replayOut/explicit-map-compile.log"
  exit "$status"
fi
if timeout 120s "$replayOut/explicit-map" > "$replayOut/explicit-map-run.log" 2>&1; then
  printf '0\n' > "$replayOut/explicit-map-run-status.txt"
else
  status=$?
  printf '%s\n' "$status" > "$replayOut/explicit-map-run-status.txt"
  cat "$replayOut/explicit-map-run.log"
  exit "$status"
fi
cat "$replayOut/explicit-map-run.log"
test "$(tail -n 1 "$replayOut/explicit-map-run.log")" = 'PASS exact rational identities 3; wrong identity mutations 6; double-double orientations 6+6; degree-two residue gates 3; exceptional charts 12; slopes 3+3'
sha256sum "$replayOut"/explicit-map-*.log "$replayOut"/explicit-map-*.txt > "$replayOut/explicit-map-outputs.sha256"
cat "$replayOut/explicit-map-input.sha256" "$replayOut/explicit-map-outputs.sha256"

# Separate regular-lift archive gate; all preceding checks are unchanged.
liftSource=docs/session-logs/2026-12-02-jacobian-regular-lift-replay.rs
liftBlob=$(git hash-object "$liftSource")
printf '%s\n' "$liftBlob" > "$replayOut/regular-lift-git-blob.txt"
test "$liftBlob" = 2aa88ccada6726484e755cc1bf02893feeb155e0
sha256sum "$liftSource" "$replayReceipt" > "$replayOut/regular-lift-input.sha256"
if rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2 \
    "$liftSource" -o "$replayOut/regular-lift" > "$replayOut/regular-lift-compile.log" 2>&1; then
  printf '0\n' > "$replayOut/regular-lift-compile-status.txt"
else
  status=$?
  printf '%s\n' "$status" > "$replayOut/regular-lift-compile-status.txt"
  cat "$replayOut/regular-lift-compile.log"
  exit "$status"
fi
if timeout 120s "$replayOut/regular-lift" > "$replayOut/regular-lift-run.log" 2>&1; then
  printf '0\n' > "$replayOut/regular-lift-run-status.txt"
else
  status=$?
  printf '%s\n' "$status" > "$replayOut/regular-lift-run-status.txt"
  cat "$replayOut/regular-lift-run.log"
  exit "$status"
fi
cat "$replayOut/regular-lift-run.log"
test "$(tail -n 1 "$replayOut/regular-lift-run.log")" = 'PASS: 813 regular lifts, three predicted archive columns and six wrong-column controls; dimension-two only'
sha256sum "$replayOut"/regular-lift-*.log "$replayOut"/regular-lift-*.txt > "$replayOut/regular-lift-outputs.sha256"
cat "$replayOut/regular-lift-input.sha256" "$replayOut/regular-lift-outputs.sha256"

# Separate high-dimensional ppav replay; all existing controls are unchanged.
ppavSource=docs/session-logs/2026-12-03-jacobian-unit-generator-replay.rs
ppavInput=experiments/ecc2k130-weil-factor/explicit_ppav.json
printf '%s\n' "$(git hash-object "$ppavSource")" > "$replayOut/ppav-source-git-blob.txt"
printf '%s\n' "$(git hash-object "$ppavInput")" > "$replayOut/ppav-input-git-blob.txt"
test "$(cat "$replayOut/ppav-source-git-blob.txt")" = 6639d8d6215a8267e7241ad371863ef6a51afc66
test "$(cat "$replayOut/ppav-input-git-blob.txt")" = 8b81c7415eafe7dc98d05ba4b84bd616a13b5333
sha256sum "$ppavSource" "$ppavInput" > "$replayOut/ppav-input.sha256"
if rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2 \
    "$ppavSource" -o "$replayOut/ppav-replay" > "$replayOut/ppav-compile.log" 2>&1; then
  printf '0\n' > "$replayOut/ppav-compile-status.txt"
else
  status=$?
  printf '%s\n' "$status" > "$replayOut/ppav-compile-status.txt"
  cat "$replayOut/ppav-compile.log"
  exit "$status"
fi
if timeout 120s "$replayOut/ppav-replay" "$ppavInput" > "$replayOut/ppav-run.log" 2>&1; then
  printf '0\n' > "$replayOut/ppav-run-status.txt"
else
  status=$?
  printf '%s\n' "$status" > "$replayOut/ppav-run-status.txt"
  cat "$replayOut/ppav-run.log"
  exit "$status"
fi
cat "$replayOut/ppav-run.log"
test "$(tail -n 1 "$replayOut/ppav-run.log")" = 'PASS: exact unit and local generator replay; no Jacobian verdict'
sha256sum "$replayOut"/ppav-*.log "$replayOut"/ppav-*.txt > "$replayOut/ppav-outputs.sha256"
cat "$replayOut/ppav-input.sha256" "$replayOut/ppav-outputs.sha256"

# Separate E8 small arithmetic control; preceding frozen contracts unchanged.
e8Source=docs/session-logs/2026-12-03-jacobian-e8-jet-controls.rs
e8Proof=docs/session-logs/2026-12-03-jacobian-e8-explicit-coframe.md
test "$(git hash-object "$e8Source")" = 40bce64ba9436d129a73e512ebd6979cae26357d
test "$(git hash-object "$e8Proof")" = 39ef3da787407ad9140059ffdcf5eaca16c68ac9
sha256sum "$e8Source" "$e8Proof" > "$replayOut/e8-input.sha256"
if rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2 \
    "$e8Source" -o "$replayOut/e8-jet" > "$replayOut/e8-compile.log" 2>&1; then
  printf '0\n' > "$replayOut/e8-compile-status.txt"
else
  status=$?
  printf '%s\n' "$status" > "$replayOut/e8-compile-status.txt"
  cat "$replayOut/e8-compile.log"
  exit "$status"
fi
if timeout 120s "$replayOut/e8-jet" > "$replayOut/e8-run.log" 2>&1; then
  printf '0\n' > "$replayOut/e8-run-status.txt"
else
  status=$?
  printf '%s\n' "$status" > "$replayOut/e8-run-status.txt"
  cat "$replayOut/e8-run.log"
  exit "$status"
fi
cat "$replayOut/e8-run.log"
test "$(tail -n 1 "$replayOut/e8-run.log")" = 'PASS: E8 rational chart addition and first-jet controls; no theta rank or Jacobian verdict'
sha256sum "$replayOut"/e8-*.log "$replayOut"/e8-*.txt > "$replayOut/e8-outputs.sha256"
cat "$replayOut/e8-input.sha256" "$replayOut/e8-outputs.sha256"

# Actual target CRT replay; no changes to preceding frozen controls.
crtSource=docs/session-logs/2026-12-04-jacobian-target-mod2.rs
crtInput=experiments/ecc2k130-weil-factor/explicit_ppav.json
test "$(git hash-object "$crtSource")" = 99265f765b38e4d11ffae451941b37acc3f13ef0
test "$(git hash-object "$crtInput")" = 8b81c7415eafe7dc98d05ba4b84bd616a13b5333
sha256sum "$crtSource" "$crtInput" > "$replayOut/target-crt-input.sha256"
compileStatus=0
rustc +1.85.1 --edition=2021 -C opt-level=2 -C overflow-checks=yes -D warnings \
    "$crtSource" -o "$replayOut/target-crt" > "$replayOut/target-crt-compile.log" 2>&1 || compileStatus=$?
printf '%s\n' "$compileStatus" > "$replayOut/target-crt-compile-status.txt"
cat "$replayOut/target-crt-compile.log"
if [ "$compileStatus" -eq 0 ]; then
  runStatus=0
  timeout 120s "$replayOut/target-crt" "$crtInput" > "$replayOut/target-crt-matrices.txt" 2> "$replayOut/target-crt-stderr.log" || runStatus=$?
  printf '%s\n' "$runStatus" > "$replayOut/target-crt-run-status.txt"
  cat "$replayOut/target-crt-stderr.log"
  cat "$replayOut/target-crt-matrices.txt"
else
  printf 'not-run\n' > "$replayOut/target-crt-run-status.txt"
fi
sha256sum "$replayOut"/target-crt-*.log "$replayOut"/target-crt-*.txt > "$replayOut/target-crt-outputs.sha256"
cat "$replayOut/target-crt-input.sha256" "$replayOut/target-crt-outputs.sha256"
test "$compileStatus" -eq 0
test "$runStatus" -eq 0
test "$(wc -l < "$replayOut/target-crt-matrices.txt")" -eq 394
test "$(sed -n '1p' "$replayOut/target-crt-matrices.txt")" = 'H(alpha=0)'
test "$(sed -n '132p' "$replayOut/target-crt-matrices.txt")" = 'H(alpha=1)'
test "$(sed -n '263p' "$replayOut/target-crt-matrices.txt")" = 'C=H(alpha=1)^-1'
test "$(grep -Ec '^[01]{130}$' "$replayOut/target-crt-matrices.txt")" -eq 390
test "$(tail -n 1 "$replayOut/target-crt-matrices.txt")" = 'PASS: exact CRT congruence and matched controls'

# Separate deterministic PLU qualification; preceding frozen checks unchanged.
pluSource=docs/session-logs/2026-12-04-jacobian-target-plu.rs
pluInput=docs/session-logs/2026-12-04-jacobian-target-crt-matrices.txt
test "$(git hash-object "$pluSource")" = cf9479d3f42b83bf501bd337d6d54d6faa162508
test "$(git hash-object "$pluInput")" = 5eb2fbcdaf21a30c020d266fce1f66ea2889de5d
sha256sum "$pluSource" "$pluInput" > "$replayOut/target-plu-input.sha256"
pluCompile=0
rustc +1.85.1 --edition=2021 -C opt-level=2 -C overflow-checks=yes -D warnings \
  "$pluSource" -o "$replayOut/target-plu" > "$replayOut/target-plu-compile.log" 2>&1 || pluCompile=$?
printf '%s\n' "$pluCompile" > "$replayOut/target-plu-compile-status.txt"
cat "$replayOut/target-plu-compile.log"
pluRun=not-run
if [ "$pluCompile" -eq 0 ]; then
  pluRun=0
  timeout 120s "$replayOut/target-plu" "$pluInput" > "$replayOut/target-plu-factors.txt" 2> "$replayOut/target-plu-stderr.log" || pluRun=$?
  cat "$replayOut/target-plu-stderr.log"
  cat "$replayOut/target-plu-factors.txt"
fi
printf '%s\n' "$pluRun" > "$replayOut/target-plu-run-status.txt"
sha256sum "$replayOut"/target-plu-*.log "$replayOut"/target-plu-*.txt > "$replayOut/target-plu-outputs.sha256"
cat "$replayOut/target-plu-input.sha256" "$replayOut/target-plu-outputs.sha256"
test "$pluCompile" -eq 0
test "$pluRun" -eq 0
test "$(tail -n 1 "$replayOut/target-plu-factors.txt")" = 'PASS: deterministic PLU lift qualification; no Jacobian verdict'

# Exact H reconstruction and principal-form digest, separate from frozen checks.
hSource=docs/session-logs/2026-12-04-jacobian-target-exact-h.rs
hInput=experiments/ecc2k130-weil-factor/explicit_ppav.json
hCRT=docs/session-logs/2026-12-04-jacobian-target-crt-matrices.txt
test "$(git hash-object "$hSource")" = 0bf0e11af7aec7b736e0e3e8b527edfef31d56c6
test "$(git hash-object "$hInput")" = 8b81c7415eafe7dc98d05ba4b84bd616a13b5333
test "$(git hash-object "$hCRT")" = 5eb2fbcdaf21a30c020d266fce1f66ea2889de5d
sha256sum "$hSource" "$hInput" "$hCRT" > "$replayOut/exact-h-input.sha256"
hCompile=0
rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2 \
  "$hSource" -o "$replayOut/exact-h" > "$replayOut/exact-h-compile.log" 2>&1 || hCompile=$?
printf '%s\n' "$hCompile" > "$replayOut/exact-h-compile-status.txt"
cat "$replayOut/exact-h-compile.log"
hRun=not-run
if [ "$hCompile" -eq 0 ]; then
  hRun=0
  (ulimit -v 524288; timeout 120s "$replayOut/exact-h" "$hInput" "$hCRT" "$replayOut") > "$replayOut/exact-h-run.log" 2>&1 || hRun=$?
  cat "$replayOut/exact-h-run.log"
fi
printf '%s\n' "$hRun" > "$replayOut/exact-h-run-status.txt"
sha256sum "$replayOut"/exact-h-*.log "$replayOut"/exact-h-*.txt > "$replayOut/exact-h-outputs.sha256"
cat "$replayOut/exact-h-input.sha256" "$replayOut/exact-h-outputs.sha256"
# v1 is a preserved negative regression: its mixed pivot assertion is false.
test "$hCompile" -eq 0
test "$hRun" -eq 101
grep -F '2026-12-04-jacobian-target-exact-h.rs:211:5' "$replayOut/exact-h-run.log"
grep -F 'assertion `left == right` failed' "$replayOut/exact-h-run.log"
test ! -e "$replayOut/exact-h-matrix.txt"
test ! -e "$replayOut/exact-h-principal.txt"

# Corrected v2 gate; same input, caps and external principal digest acceptance.
# Exact H reconstruction and principal-form digest, separate from frozen checks.
hSource=docs/session-logs/2026-12-04-jacobian-target-exact-h-v2.rs
hInput=experiments/ecc2k130-weil-factor/explicit_ppav.json
hCRT=docs/session-logs/2026-12-04-jacobian-target-crt-matrices.txt
test "$(git hash-object "$hSource")" = e7333c0a18fe38f1cd424ba74988ba7bf5dd6e3b
test "$(git hash-object "$hInput")" = 8b81c7415eafe7dc98d05ba4b84bd616a13b5333
test "$(git hash-object "$hCRT")" = 5eb2fbcdaf21a30c020d266fce1f66ea2889de5d
sha256sum "$hSource" "$hInput" "$hCRT" > "$replayOut/exact-h-v2-input.sha256"
hCompile=0
rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2 \
  "$hSource" -o "$replayOut/exact-h-v2" > "$replayOut/exact-h-v2-compile.log" 2>&1 || hCompile=$?
printf '%s\n' "$hCompile" > "$replayOut/exact-h-v2-compile-status.txt"
cat "$replayOut/exact-h-v2-compile.log"
hRun=not-run
if [ "$hCompile" -eq 0 ]; then
  hRun=0
  (ulimit -v 524288; timeout 120s "$replayOut/exact-h-v2" "$hInput" "$hCRT" "$replayOut") > "$replayOut/exact-h-v2-run.log" 2>&1 || hRun=$?
  cat "$replayOut/exact-h-v2-run.log"
fi
printf '%s\n' "$hRun" > "$replayOut/exact-h-v2-run-status.txt"
sha256sum "$replayOut"/exact-h-v2-*.log "$replayOut"/exact-h-v2-*.txt > "$replayOut/exact-h-v2-outputs.sha256"
cat "$replayOut/exact-h-v2-input.sha256" "$replayOut/exact-h-v2-outputs.sha256"
test "$hCompile" -eq 0
test "$hRun" -eq 0
test "$(wc -l < "$replayOut/exact-h-v2-matrix.txt")" -eq 130
test "$(wc -l < "$replayOut/exact-h-v2-principal.txt")" -eq 260
test "$(sha256sum "$replayOut/exact-h-v2-principal.txt" | cut -d' ' -f1)" = 4ab7dd31504657e5ad4f180a96dbd9e5838d4cfaeb9c7fe7fccde26b988b94a4
test "$(tail -n 1 "$replayOut/exact-h-v2-run.log")" = 'PASS: exact H reconstruction internal checks; external principal digest required'
echo 'PASS: exact H reconstruction and archived principal digest; no Jacobian verdict'

# Separate deterministic normalized second-jet adapter test. Reconstructed
# inputs only; this does not evaluate an actual Klein theta section.
jetSource=docs/session-logs/2026-12-11-jacobian-normalized-second-jet.rs
jetBlob=$(git hash-object "$jetSource")
printf '%s\n' "$jetBlob" > "$replayOut/normalized-jet-git-blob.txt"
test "$jetBlob" = 9f1afa9e00ffe4ca374e47fe5ab412f949e5138d
sha256sum "$jetSource" > "$replayOut/normalized-jet-input.sha256"
jetCompile=0
rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2 \
  --test "$jetSource" -o "$replayOut/normalized-jet-tests" > "$replayOut/normalized-jet-compile.log" 2>&1 || jetCompile=$?
printf '%s\n' "$jetCompile" > "$replayOut/normalized-jet-compile-status.txt"
cat "$replayOut/normalized-jet-compile.log"
jetRun=not-run
if [ "$jetCompile" -eq 0 ]; then
  jetRun=0
  (ulimit -v 524288; timeout 120s "$replayOut/normalized-jet-tests" --test-threads=1) > "$replayOut/normalized-jet-run.log" 2>&1 || jetRun=$?
  cat "$replayOut/normalized-jet-run.log"
fi
printf '%s\n' "$jetRun" > "$replayOut/normalized-jet-run-status.txt"
sha256sum "$replayOut"/normalized-jet-*.log "$replayOut"/normalized-jet-*.txt > "$replayOut/normalized-jet-outputs.sha256"
cat "$replayOut/normalized-jet-input.sha256" "$replayOut/normalized-jet-outputs.sha256"
test "$jetCompile" -eq 0
test "$jetRun" -eq 0
grep -F 'test result: ok. 4 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out;' "$replayOut/normalized-jet-run.log"
echo 'PASS: normalized second-jet adapter reconstructed inputs only; no theta evaluation or Jacobian verdict'

# Separate actual Abel coframe control. Previous reconstructed-input gates unchanged.
actualJetSource=docs/session-logs/2026-12-11-jacobian-actual-abel-coframe-replay.rs
test "$(git hash-object "$actualJetSource")" = 73f9ab40b876d67c1655dd4ac0bce767d2fc6cda
test "$(git hash-object "$jetSource")" = 9f1afa9e00ffe4ca374e47fe5ab412f949e5138d
sha256sum "$actualJetSource" "$jetSource" > "$replayOut/actual-abel-jet-input.sha256"
actualJetCompile=0
rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2 \
  --test "$actualJetSource" -o "$replayOut/actual-abel-jet-tests" > "$replayOut/actual-abel-jet-compile.log" 2>&1 || actualJetCompile=$?
printf '%s\n' "$actualJetCompile" > "$replayOut/actual-abel-jet-compile-status.txt"
cat "$replayOut/actual-abel-jet-compile.log"
actualJetRun=not-run
if [ "$actualJetCompile" -eq 0 ]; then
  actualJetRun=0
  (ulimit -v 524288; timeout 120s "$replayOut/actual-abel-jet-tests" --test-threads=1 actual_abel_coframe_replay) > "$replayOut/actual-abel-jet-run.log" 2>&1 || actualJetRun=$?
  cat "$replayOut/actual-abel-jet-run.log"
fi
printf '%s\n' "$actualJetRun" > "$replayOut/actual-abel-jet-run-status.txt"
sha256sum "$replayOut"/actual-abel-jet-*.log "$replayOut"/actual-abel-jet-*.txt > "$replayOut/actual-abel-jet-outputs.sha256"
cat "$replayOut/actual-abel-jet-input.sha256" "$replayOut/actual-abel-jet-outputs.sha256"
test "$actualJetCompile" -eq 0
test "$actualJetRun" -eq 0
grep -F 'test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 4 filtered out;' "$replayOut/actual-abel-jet-run.log"
echo 'PASS: actual small-genus Abel coframe controls; no target theta evaluation or Jacobian verdict'
