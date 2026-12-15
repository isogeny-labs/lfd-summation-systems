#!/usr/bin/env bash
# Build a self-contained executable in a caller-supplied scratch directory.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "${1:?provide a scratch directory}"
export LEAN_PATH
LEAN_PATH=$(cd "$1" && pwd)
mkdir -p "$LEAN_PATH/ICFallDegrees"
cd "$here/../../formal"
sources=()
for module in TopStep ProductDescent WitnessDescent CarrySupport WitnessCheck CheckedDescent WitnessTensor
do
    src="$LEAN_PATH/$module.c"
    lean -DwarningAsError=true -o "$LEAN_PATH/ICFallDegrees/$module.olean" -c "$src" "ICFallDegrees/$module.lean"
    sources+=("$src")
done
cd "$here"
lean -DwarningAsError=true -c "$LEAN_PATH/Replay.c" Replay.lean
leanc -O2 -o "$LEAN_PATH/replay" "${sources[@]}" "$LEAN_PATH/Replay.c"
