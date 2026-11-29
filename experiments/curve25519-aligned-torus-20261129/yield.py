#!/usr/bin/env python3
"""Exact same-size five-sum support for the aligned trace fixture."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_DIR = HERE.parent / "curve25519-torus-yield-20261128"
SOURCE_CODE = SOURCE_DIR / "check.py"
SOURCE_JSON = SOURCE_DIR / "yield.json"
SOURCE_CODE_SHA = "fba9f4ef6c403fecdabf3569d79da34caf1a2cdf242e3544f66bc15ad7559d85"
SOURCE_JSON_SHA = "41256960055fd76ba9460c89431d55e12d46a2265c34bf304e000918b5755004"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


assert digest(SOURCE_CODE) == SOURCE_CODE_SHA
assert digest(SOURCE_JSON) == SOURCE_JSON_SHA
spec = importlib.util.spec_from_file_location("torus_yield", SOURCE_CODE)
assert spec and spec.loader
ec = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ec)


def main() -> None:
    source = json.loads(SOURCE_JSON.read_text())
    p, a, r = ec.P, ec.A, ec.R
    assert (source["p"], source["montgomery_a"], source["prime_subgroup_order"]) == (p, a, r)
    generator = tuple(source["generator"])
    subgroup_logs = {}
    point = None
    for scalar in range(r):
        assert point not in subgroup_logs
        subgroup_logs[point] = scalar
        point = ec.add(point, generator)
    assert point is None and len(subgroup_logs) == r
    square_roots = {y*y % p: y for y in range(p)}
    inverse4 = pow(4, -1, p)
    h, z = (8248, 4949), (10657, 4348)
    g = h
    aligned_columns = []
    for exponent in range(15):
        trace = 2*g[0] % p
        x = (trace+2)*inverse4 % p
        value = x*(x*x+a*x+1) % p
        if value in square_roots:
            lift = (x, square_roots[value])
            projected = ec.scale(lift, 4)
            if projected is not None:
                assert ec.scale(projected, r) is None
                aligned_columns.append({"exponent": exponent, "trace": trace,
                                        "x": x, "lift": lift,
                                        "projected": projected,
                                        "projected_log": subgroup_logs[projected]})
        g = ec.mul(g, z)
    b = len(aligned_columns)
    assert b == 6
    aligned_logs = [v["projected_log"] for v in aligned_columns]
    assert len({min(v, r-v) for v in aligned_logs}) == b
    unaligned_logs = [v["projected_log"] for v in source["torus_columns"][:b]]
    controls = [v["base_logs"][:b] for v in source["arms"]["8"]["random_controls"]]
    assert len(controls) == 16
    queries = source["queries"]
    arms = {"aligned": ec.support(aligned_logs, queries),
            "unaligned": ec.support(unaligned_logs, queries),
            "random_controls": [ec.support(logs, queries) for logs in controls]}
    control_results = arms["random_controls"]
    summary = {
        name: {"support": arm["support"],
               "represented_queries": len(queries)-arm["zero_hit_queries"],
               "distinct_relation_rows": arm["distinct_relation_rows"],
               "independent_row_rank": arm["independent_row_rank"]}
        for name, arm in (("aligned", arms["aligned"]),
                          ("unaligned", arms["unaligned"]))
    }
    summary["random_control_range_median"] = {
        key: [min(v[key] for v in control_results),
              statistics.median(v[key] for v in control_results),
              max(v[key] for v in control_results)]
        for key in ("support", "distinct_relation_rows", "independent_row_rank")}
    summary["random_control_range_median"]["represented_queries"] = [
        min(len(queries)-v["zero_hit_queries"] for v in control_results),
        statistics.median(len(queries)-v["zero_hit_queries"] for v in control_results),
        max(len(queries)-v["zero_hit_queries"] for v in control_results)]
    out = {
        "schema": "curve25519-aligned-torus-matched-yield/v1",
        "protocol_sha256": digest(HERE / "YIELD_PROTOCOL.md"),
        "script_sha256": digest(Path(__file__)),
        "source_code_sha256": digest(SOURCE_CODE),
        "source_json_sha256": digest(SOURCE_JSON),
        "p": p, "a": a, "subgroup_order": r,
        "base_size": b, "aligned_columns": aligned_columns,
        "queries": queries, "arms": arms, "summary": summary,
        "qualification": "Selected exact small-field yield; no solver-degree or runtime claim",
    }
    (HERE / "aligned-yield.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
