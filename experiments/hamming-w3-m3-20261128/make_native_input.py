#!/usr/bin/env python3
"""Convert the frozen JSON census to a minimal native input file."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
data = json.loads((HERE / "results.json").read_text())
lines = []
for cell in data["cells"]:
    lines.append(f'{cell["n"]} {cell["modulus"]} {cell["normal_alpha"]} {len(cell["targets"])}')
    for row in cell["targets"]:
        x, y = row["target"] if row["target"] is not None else (-1, -1)
        lines.append(f'{x} {y} {row["ordered_pairs"]} {row["ordered_triples"]} '
                     f'{row["unordered_point_pairs"]} {row["unordered_point_triples"]}')
(HERE / "native_input.txt").write_text("\n".join(lines) + "\n")
