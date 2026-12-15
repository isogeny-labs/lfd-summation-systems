"""Compute c5 directly by interpolation, independently of the roots-of-unity input grid."""

import csv
import itertools
import json
import math
from collections import Counter

from verify_inputs import polynomial, root

rows = [
    json.loads(s)
    for s in (root / "../../experiments/ic-bounds-msum/results.jsonl")
    .read_text()
    .splitlines()
]
cases = [r for r in rows if (r["m"], r["k"]) == (5, 4)]
assert len(cases) == 8
nodes = range(17)
with (root / "depth-bounds.csv").open("w", newline="") as out:
    w = csv.writer(out, lineterminator="\n")
    w.writerow(
        [
            "p",
            "a",
            "b",
            "t",
            "c5",
            "depth",
            "degree g",
            "LFD lower bound",
            "published upper bound",
            "proposed upper bound",
        ]
    )
    for r in cases:
        p, a, b, t = (r[key] for key in ("p", "a", "b", "t"))
        # Coefficient of X^15 in each degree-16 Lagrange basis polynomial
        weights = [
            (i - sum(nodes)) * pow(math.prod(i - j for j in nodes if j != i), -1, p) % p
            for i in nodes
        ]
        evaluate = polynomial(p, a, b)
        c = 0
        for xs in itertools.combinations_with_replacement(nodes, 5):
            multiplicity = 120 // math.prod(
                math.factorial(u) for u in Counter(xs).values()
            )
            c = (
                c
                + multiplicity * math.prod(weights[i] for i in xs) * evaluate(xs + (t,))
            ) % p
        assert c == r["top_coefficient"] != 0
        maxdepth = ((p - 1) & -(p - 1)).bit_length() - 1
        for k in range(5, maxdepth + 1):
            w.writerow([p, a, b, t, c, k, 20, 21, 5 * k + 1, 5 * k])
        print("p, t, c5, maximum depth:", p, t, c, maxdepth)
