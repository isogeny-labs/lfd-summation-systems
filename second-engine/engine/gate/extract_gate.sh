#!/bin/bash
# Gate of the standalone engine extract (second-engine/engine) against the paper's records.
#
#   1. closures: the 11 recorded unit-instance closures that fit in 16 GB (k = 10..15 at D = 5,
#      k = 10..12 at D = 6), recomputed with --hky3-verify-closed on (closedness re-checked by the
#      engine), compared with experiments/ic-bounds-k14/runs/*.json (columns, profile,
#      contains_one, closed);
#   2. the same cells with --hky3-skip on --hky3-verify-closed on (the configuration of run J4s);
#   3. export + the independent checker hky_basis_check --closedness at k = 10, D = 5 and D = 6;
#   4. checkpoint/resume (SIGKILL and SIGTERM, then resume) at k = 10, D = 5;
#   5. negative controls at k = 10, D = 6, compared with the record's
#      gate/negative_controls_d6.log: the planted target X = 11932 (36 scalar solutions) must change
#      the result; a perturbed X and a wrong a give a unit instance again (same profile, as recorded).
#
# STEPS (default "1 2 3 4 5") selects the steps; the output directory is shared.
#
# The closure and checkpoint steps call the record's own scripts
# (records/hky_paper_runs_20261118/gate/run_gate.sh, ckpt_test.sh) unchanged.
# Usage: [STEPS="…"] extract_gate.sh OUTDIR [SCRATCH]   (needs cargo, jq, bc; CARGO_TARGET_DIR is honoured)
set -u
STEPS=" ${STEPS:-1 2 3 4 5} "
step() { [[ "$STEPS" == *" $1 "* ]]; }
# Every verdict below used to be printed and never tested, so a run in which
# the independent checker REJECTED the basis, or a negative control stopped
# matching the record, still ended in EXTRACT_GATE_DONE and exit 0. Collect
# the verdicts and exit on them. `-e` is deliberately not set: the `step N &&`
# idiom this script used would make a deselected step end the run, so the
# steps below are `if step N; then ... fi` instead and each command that
# carries a verdict is checked explicitly.
fail=0
note_fail() { fail=1; echo "GATE FAILURE: $*" | tee -a "$OUT/SUMMARY.txt" >&2; }
# A cell that did not match the record is a failure, and so is a run with no
# cells at all - `summary` prints "0 cells, 0 match" for both a clean skip and
# a run_gate.sh that produced nothing.
check_all_match() {
  local n m
  # -s covers both "file absent" and "file empty"; without it, `jq -s length`
  # on a missing path prints 0 AND exits non-zero, so a `|| echo 0` fallback
  # yields two lines and the integer test below errors out - which left this
  # function passing the very case it exists to catch.
  if [ ! -s "$2" ]; then note_fail "$1: no rows recorded at $2"; return; fi
  n=$(jq -s 'length' "$2" 2>/dev/null | tail -1)
  m=$(jq -s '[.[] | select(.match)] | length' "$2" 2>/dev/null | tail -1)
  case "${n:-}${m:-}" in *[!0-9]*|'') note_fail "$1: could not read $2"; return;; esac
  if [ "$n" -eq 0 ]; then note_fail "$1: no cells recorded"
  elif [ "$n" != "$m" ]; then note_fail "$1: only $m of $n cells match the record"; fi
}
HERE=$(cd "$(dirname "$0")" && pwd)
ENGINE=$(cd "$HERE/.." && pwd)
ROOT=$(cd "$ENGINE/../.." && pwd)
OUT=$(readlink -m "${1:?OUTDIR}"); SCR=$(readlink -m "${2:-${TMPDIR:-/tmp}/hky3-extract-gate}")
mkdir -p "$OUT" "$SCR"
: > "$OUT/SUMMARY.txt"
export PAPER="$ROOT/experiments/ic-bounds-k14"
GATE="$ROOT/second-engine/records/hky_paper_runs_20261118/gate"
(cd "$ENGINE" && cargo build --release --examples) || exit 2
TD=${CARGO_TARGET_DIR:-$ENGINE/target}
BIN="$TD/release/examples/pkm_tower_pilot"; CHK="$TD/release/examples/hky_basis_check"
sha256sum "$BIN" "$CHK" | sed "s|$TD/||" > "$OUT/binaries.sha256.$$"
mv "$OUT/binaries.sha256.$$" "$OUT/binaries.sha256"
{ cargo --version; rustc --version; nproc; grep MemTotal /proc/meminfo; } > "$OUT/host.txt"
CELLS=(unit-p65537-a1-s10-k10:5:unit-p65537-k10-D5 unit-p65537-a1-s10-k11:5:unit-p65537-k11-D5
  unit-p65537-a1-s10-k12:5:unit-p65537-k12-D5 unit-p65537-a1-s10-k13:5:unit-p65537-k13-D5
  unit-p163841-a3-s21-k13:5:unit-p163841-k13-D5 unit-p65537-a1-s10-k14:5:unit-p65537-k14-D5
  unit-p163841-a3-s21-k14:5:unit-p163841-k14-D5 unit-p65537-a1-s10-k15:5:unit-p65537-k15-D5
  unit-p65537-a1-s10-k10:6:unit-p65537-k10-D6 unit-p65537-a1-s10-k11:6:unit-p65537-k11-D6
  unit-p65537-a1-s10-k12:6:unit-p65537-k12-D6)
summary() { jq -s -r --arg n "$1" '"\($n): \(length) cells, \(map(select(.match)) | length) match; closedness re-check \(map(.verify_products) | add) products, \(map(.verify_nonzero) | add) non-zero; skipped \(map(.skipped_items // 0) | add) of \(map(.queued_items // 0) | add) items"' "$2"; }
# 1. closures with the closedness re-check
if step 1; then
  EXTRA_FLAGS="--hky3-verify-closed on" "$GATE/run_gate.sh" "$BIN" "$OUT/closures" "${CELLS[@]}" > /dev/null \
    || note_fail "closures: run_gate.sh exited $?"
  summary closures "$OUT/closures/rows.jsonl" | tee -a "$OUT/SUMMARY.txt"
  check_all_match closures "$OUT/closures/rows.jsonl"
fi
# 2. the skip configuration
if step 2; then
  EXTRA_FLAGS="--hky3-skip on --hky3-verify-closed on" "$GATE/run_gate.sh" "$BIN" "$OUT/closures-skip" "${CELLS[@]}" > /dev/null \
    || note_fail "closures-skip: run_gate.sh exited $?"
  summary closures-skip "$OUT/closures-skip/rows.jsonl" | tee -a "$OUT/SUMMARY.txt"
  check_all_match closures-skip "$OUT/closures-skip/rows.jsonl"
fi
# 3. export and the independent checker
if step 3; then
  mkdir -p "$OUT/basis-check"
  for D in 5 6; do
    b="$SCR/k10-D$D.basis"
    "$BIN" --instance "$PAPER/instances/unit-p65537-a1-s10-k10.json" --D $D --export-basis "$b" \
      --out "$OUT/basis-check/k10-D$D.json" > /dev/null 2> "$OUT/basis-check/k10-D$D.err" \
      || note_fail "basis-check k10 D$D: export exited $?"
    cp "$b.json" "$OUT/basis-check/k10-D$D.basis.sidecar.json" || note_fail "basis-check k10 D$D: no sidecar to copy"
    "$CHK" --basis "$b" --sidecar "$b.json" --closedness > "$OUT/basis-check/k10-D$D.check.json" 2> "$OUT/basis-check/k10-D$D.check.err"
    rc=$?
    echo "basis-check k10 D$D: rc=$rc $(jq -c '{ok, n_cols, rank, contains_one, profile, closedness}' "$OUT/basis-check/k10-D$D.check.json" 2>/dev/null | cut -c1-400)" | tee -a "$OUT/SUMMARY.txt"
    # The checker's verdict is the point of this step: honour both its exit
    # status and the `ok` field it writes.
    [ "$rc" = 0 ] || note_fail "basis-check k10 D$D: the independent checker exited $rc"
    [ "$(jq -r '.ok' "$OUT/basis-check/k10-D$D.check.json" 2>/dev/null)" = true ] \
      || note_fail "basis-check k10 D$D: the checker did not report ok=true"
    rm -f "$b" "$b.json"
  done
fi
# 4. checkpoint / resume
if step 4; then
  "$GATE/ckpt_test.sh" "$BIN" "$PAPER/instances/unit-p65537-a1-s10-k10.json" 5 "$OUT/ckpt-k10D5" 3 2>&1 \
    | grep -v "Killed  " > "$OUT/ckpt-k10D5.log"
  ckpt_lines=$(grep -E "identical|byte-identical" "$OUT/ckpt-k10D5.log" | sed 's/^/ckpt k10 D5: /')
  # An empty result here is what a resume that did NOT reproduce the run looks
  # like, and it used to be indistinguishable from a passing step.
  if [ -n "$ckpt_lines" ]; then printf '%s\n' "$ckpt_lines" | tee -a "$OUT/SUMMARY.txt"
  else note_fail "ckpt k10 D5: no identical/byte-identical line in $OUT/ckpt-k10D5.log"; fi
fi
# 5. negative controls at the discriminating cell (recorded: 1 in V_6, profile = all of M_<=6)
if step 5; then
  mkdir -p "$OUT/negctl"
  for ov in "--override-x 11932" "--override-x 4272" "--override-a 2"; do
    n=$(echo "$ov" | tr -d ' -')
    # shellcheck disable=SC2086
    "$BIN" --instance "$PAPER/instances/unit-p65537-a1-s10-k10.json" --D 6 $ov --out "$OUT/negctl/k10-D6-$n.json" \
      2> "$OUT/negctl/k10-D6-$n.err" > /dev/null
    got=$(jq -c '{profile, contains_one, closed, muladds}' "$OUT/negctl/k10-D6-$n.json")
    rec=$(grep -F "\"control\":\"$ov" "$GATE/negative_controls_d6.log" | jq -c '{profile, contains_one, closed, muladds}')
    same=false; [ "$got" = "$rec" ] && same=true
    echo "negctl k10 D6 $ov: $got; equal to the record (gate/negative_controls_d6.log): $same" | tee -a "$OUT/SUMMARY.txt"
    [ "$same" = true ] || note_fail "negctl k10 D6 $ov: result differs from gate/negative_controls_d6.log"
  done
fi
if [ "$fail" = 0 ]; then
  echo EXTRACT_GATE_DONE | tee -a "$OUT/SUMMARY.txt"
else
  echo EXTRACT_GATE_FAILED | tee -a "$OUT/SUMMARY.txt"
  exit 1
fi
