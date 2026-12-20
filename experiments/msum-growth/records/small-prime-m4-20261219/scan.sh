#!/usr/bin/env bash
# Search for a four-summand unit instance at a prime the 16-bit coefficient
# path of the engine is exact for (p <= 46340, hky_coef::U16_MAX_P).
#
#   scan.sh LO HI K SEEDS... > scan.jsonl
#
# Every p in [LO, HI] with p = 1 (mod 2^K) is tried; the driver itself rejects
# the composites (`assert!(is_prime(p))`) and the depths with 2^K not dividing
# p - 1, so no primality code is needed here. One JSON record per (p, seed)
# that passes, with |Z|, deg g, the generator term count and the c_tau check.
set -u
lo=$1; hi=$2; k=$3; shift 3
bin=$(cd "$(dirname "$0")/../../../.." && pwd)/target/release/msum_direct_opt
step=$((1 << k))
for ((p = lo + (step - (lo - 1) % step) % step; p <= hi; p += step)); do
  for s in "$@"; do
    "$bin" --m 4 --k "$k" --p "$p" --seed "$s" --tag scan 2>/dev/null || true
  done
done
