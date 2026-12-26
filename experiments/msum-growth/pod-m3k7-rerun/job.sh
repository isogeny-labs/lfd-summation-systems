#!/usr/bin/env bash
# Three summands, depth 7, degree 8: the closure that decides LFD(3,7) = 8 (P4) against >= 9.
# Needs a host with >= 128 GB RAM (measured: 74 GB resident after 4 h 20 min on 32 vCPU, not finished)
# and >= 24 h of wall time budget. Lessons of the 2026-11-20 pod runs (README, "The pod runs"):
#   1. the driver's default --max-entries (1.2e9) censors this cell: raise it;
#   2. the output must live on persistent storage, not the pod's container disk;
#   3. a censored or failed record must stop the job (no unconditional D = 9).
# usage: job.sh /persistent/dir  [extra driver args]
set -u
out=${1:?persistent output directory}; shift
here=$(cd "$(dirname "$0")/.." && pwd)
bin="$here/rust/target/release/msum_direct"
mkdir -p "$out"
sha256sum "$bin" | tee -a "$out/job.log"
nproc | tee -a "$out/job.log"; free -g | head -2 | tee -a "$out/job.log"
run() {  # run NAME driver-args...
  local name=$1; shift
  echo "$(date -u +%FT%TZ) start $name" | tee -a "$out/job.log"
  local timer=(); command -v /usr/bin/time >/dev/null && timer=(/usr/bin/time -v)
  "${timer[@]}" "$bin" "$@" --verify on --sym on --max-entries 40000000000 --budget 86400 \
      --out "$out/$name.jsonl" --tag m3k7-rerun > "$out/$name.stdout" 2> "$out/$name.err"
  local rc=$?
  echo "$(date -u +%FT%TZ) end $name rc=$rc" | tee -a "$out/job.log"
  # stop on a censored record or a missing one
  if [ ! -s "$out/$name.jsonl" ] || grep -q '"censored":"' "$out/$name.jsonl"; then
    echo "STOP: $name produced no closure or a censored record; not continuing" | tee -a "$out/job.log"; exit 2
  fi
  return $rc
}
# Reading rule (PREREGISTRATION.md, P4; two instances): unit ideals, so LFD = least D with 1 in V_D.
run U1-D8 --m 3 --k 7 --p 2013265921 --seed 0 --D 8 || exit 1
if grep -q '"contains_one":true' "$out/U1-D8.jsonl"; then
  echo "U1: 1 in V_8 at k = 7, LFD(3,7) = 8 on U1; running U2 for the second instance" | tee -a "$out/job.log"
  run U2-D8 --m 3 --k 7 --p 998244353 --seed 0 --D 8 || exit 1
else
  echo "U1: 1 not in V_8 at k = 7 (closed, verified): LFD(3,7) >= 9 on U1. D = 9 (695,860 columns, ~220 GB) is NOT started automatically." | tee -a "$out/job.log"
fi
echo DONE | tee -a "$out/job.log"
