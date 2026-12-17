"""Verify raw file identities and regenerate the grouped evidence tables."""

import csv
import json
from collections import Counter
from hashlib import sha1
from itertools import groupby
from pathlib import Path

root = Path(__file__).resolve().parent


def rows(name, expected):
    data = (root / name).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == expected
    return [json.loads(line) for line in data.splitlines()]


merged = rows(
    "../../experiments/ic-solving-degree/rows-merged.jsonl",
    "dda00e5e7a8585c232f4ee1831322b1e50ed9cfa",
)
raw = rows(
    "../../experiments/ic-bounds-msum/results.jsonl",
    "a0941a97e178676a2b90bec74c5ba7804f78409b",
)
exact = [r for r in merged if r["lfd"] is not None]
assert all(
    (r["lfd"] is None) == (r.get("sd_drl") is None) == (r.get("sd_grlex") is None)
    for r in merged
)
assert all(r["sd_drl"] == r["sd_grlex"] >= r["lfd"] for r in exact)
print(
    "Merged rows, exact rows, distinct exact IDs:",
    len(merged),
    len(exact),
    len({r["id"] for r in exact}),
)
assert len({r["id"] for r in merged}) == len(
    {json.dumps(r, sort_keys=True) for r in merged}
)
print(
    "sd > LFD by (family, m):",
    Counter((r["family"], r["m"]) for r in exact if r["sd_drl"] > r["lfd"]),
)
# Reconcile S4 with its parent experiment using multiplicities and actual zero counts.
s4 = Counter((r["id"], r["lfd"], r["points"]) for r in exact if r["set"] == "S4")
assert s4 == Counter(
    ("m{m}k{k}p{p}a{a}b{b}t{t}".format(**r), r["lfd_exact"], r["zeros"])
    for r in raw
    if r["lfd_exact"] is not None
)
print("Parent rows, S4 exact rows:", len(raw), sum(s4.values()))
high = [r for r in exact if r["family"] == "prime" and r["m"] >= 5]
assert all(r["lfd"] == r["m"] * r["k"] + 1 and r["k"] < r["m"] for r in high)
print(
    "Prime m>=5 exact rows, unique IDs, cells:",
    len(high),
    len({r["id"] for r in high}),
    len({(r["m"], r["k"]) for r in high}),
)


def cell(r):
    return (r["family"], r["m"], r["k"] or 0)


with (root / "degree-cells.csv").open("w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(
        [
            "field",
            "m",
            "k",
            "exact_rows",
            "distinct_ids",
            "min_lfd",
            "max_lfd",
            "lfd_histogram",
            "sd_above_lfd",
        ]
    )
    for (family, m, k), group in groupby(sorted(exact, key=cell), key=cell):
        records = list(group)
        h = Counter(r["lfd"] for r in records)
        w.writerow(
            [
                family,
                m,
                k or "missing",
                len(records),
                len({r["id"] for r in records}),
                min(h),
                max(h),
                json.dumps(dict(sorted(h.items()))),
                sum(r["sd_drl"] > r["lfd"] for r in records),
            ]
        )
# Apply the written lemma only to unit inputs with the required degrees.
with (root / "degree-exceptions.csv").open("w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    keys = [
        "m",
        "k",
        "p",
        "a",
        "b",
        "t",
        "nf_degree",
        "shift_degree",
        "zeros",
        "lfd_upper",
        "nf_sha256",
    ]
    w.writerow(keys + ["derived_lfd", "reason"])
    for r in raw:
        m, k = r["m"], r["k"]
        if r["lfd_exact"] is not None or not (m >= 5 or 2 <= k < m):
            continue
        n = m * k
        assert r["zeros"] == 0
        if r["nf_degree"] == 0:
            assert r["nf_terms"] == 1
            value, reason = 0, "nonzero constant"
        else:
            assert n >= 3 and r["nf_degree"] == n - 1 and r["shift_degree"] == n
            value, reason = n, "unit lemma in degree.md"
        w.writerow([r[key] for key in keys] + [value, reason])
for label, group in [
    ("paper range", [r for r in raw if 2 <= r["k"] < r["m"]]),
    ("high arity", [r for r in raw if r["m"] >= 5]),
]:
    print(
        label,
        len(group),
        Counter(
            "cap"
            if r["lfd_exact"] == r["m"] * r["k"] + 1
            else "constant"
            if r["nf_degree"] == 0
            else "unit lemma"
            for r in group
        ),
    )
