"""Require all 35 ordinary and delayed bounds from the eighth proof at a smaller cap."""

import re
import subprocess
import sys
from pathlib import Path

from check_eighth_classes import DELAYED, ORDINARY


def verify(binary):
    ordinary = {f"{p} mod {m}" for m, group in ORDINARY.items() for p in group}
    delayed = {f"delay {p}" if q == 1 else f"delay {p}/{q}" for p, q, _, _ in DELAYED}
    lifts = {134217728: "511 mod 1024", 268435456: "1023 mod 2048"}
    todo = ordinary | delayed
    bounds = {}
    for mode in ("base", "three", "lifts"):
        run = subprocess.run([binary, "--eighth-" + mode], text=True,
                             stdout=subprocess.PIPE, check=True)
        for line in run.stdout.splitlines():
            match = re.fullmatch(r"(.*) nodes (\d+) bound (\d+)/1000000", line)
            if not match:
                raise ValueError(line)
            label, size, value = match.groups()
            if mode == "lifts":
                if label:
                    raise ValueError(line)
                label = lifts[int(size)]
            if label not in todo or not (0 < int(value) <= 24836350):
                raise ValueError(line)
            todo.remove(label)
            bounds[label] = int(value)
            print(label, value, flush=True)
    if todo or len(bounds) != 35:
        raise ValueError(f"incomplete partition {todo}")
    label = max(bounds, key=bounds.get)
    print(len(bounds), "checks, largest", label, bounds[label], "/ 1000000")


if __name__ == "__main__":
    verify(Path(sys.argv[1]).resolve())
