#!/usr/bin/env python3
"""Verify custody of the frozen, byte-exact N12 native Rust fragment."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def verify() -> dict:
    checker = Path(__file__).resolve()
    directory = checker.parent
    repository = directory.parents[2]
    provenance_path = directory / "native-fragment-provenance.json"
    manifest_path = directory / "controls-frozen-inputs.json"
    provenance_bytes = provenance_path.read_bytes()
    manifest_bytes = manifest_path.read_bytes()
    provenance = json.loads(provenance_bytes)
    manifest = json.loads(manifest_bytes)
    require(
        digest(provenance_bytes)
        == manifest["files"]["native-fragment-provenance.json"],
        "Provenance file differs from the frozen manifest",
    )

    source_relative = Path(provenance["source_path"])
    require(
        not source_relative.is_absolute() and ".." not in source_relative.parts,
        "Original source path must be relative to the repository",
    )
    source = (repository / source_relative).read_bytes()
    require(len(source) == provenance["source_bytes"], "Original source byte length differs")
    require(digest(source) == provenance["source_sha256"], "Original source digest differs")
    require(
        provenance["source_path"] == manifest["original_native_source_path"]
        and provenance["source_sha256"] == manifest["original_native_source_sha256"],
        "Original source identity differs from the frozen manifest",
    )

    parts = []
    observed_spans = []
    previous_end = 0
    for index, span in enumerate(provenance["spans"]):
        start = span["start_inclusive_byte"]
        end = span["end_exclusive_byte"]
        require(type(start) is int and type(end) is int, f"Span {index}: noninteger boundary")
        require(previous_end <= start < end <= len(source), f"Span {index}: invalid boundaries")
        require(
            source[start:].startswith(span["start_marker_utf8"].encode("utf-8")),
            f"Span {index}: start marker differs",
        )
        require(
            source[end:].startswith(span["end_marker_utf8"].encode("utf-8")),
            f"Span {index}: end marker differs",
        )
        require(
            source[:start].count(b"\n") + 1 == span["start_line_1based"]
            and source[:end].count(b"\n") + 1 == span["end_line_1based"],
            f"Span {index}: recorded line boundaries differ",
        )
        part = source[start:end]
        require(digest(part) == span["sha256"], f"Span {index}: digest differs")
        parts.append(part)
        observed_spans.append(
            {"start_inclusive_byte": start, "end_exclusive_byte": end, "sha256": digest(part)}
        )
        previous_end = end
    require(len(parts) == 2, "The frozen extraction must contain exactly two spans")

    separator = bytes.fromhex(provenance["separator_hex"])
    require(separator == b"\n", "The frozen separator must be exactly one newline")
    reconstructed = separator.join(parts)
    require(provenance["fragment_path"] == "native-fragment.rs", "Unexpected fragment path")
    saved = (directory / provenance["fragment_path"]).read_bytes()
    require(reconstructed == saved, "Saved fragment is not the exact recorded concatenation")
    require(digest(saved) == provenance["fragment_sha256"], "Saved fragment digest differs")
    require(
        digest(saved) == manifest["files"]["native-fragment.rs"],
        "Saved fragment differs from the frozen manifest",
    )

    return {
        "schema": "isogeny-labs.exact-source-fragment-custody/v1",
        "status": "passed",
        "verified_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": sys.version,
        "verifier_sha256": digest(checker.read_bytes()),
        "frozen_manifest_sha256": digest(manifest_bytes),
        "provenance_sha256": digest(provenance_bytes),
        "source_path": provenance["source_path"],
        "source_sha256": digest(source),
        "spans": observed_spans,
        "separator_hex": separator.hex(),
        "fragment_sha256": digest(saved),
        "checks": {
            "frozen_source_identity": True,
            "full_original_source_hash_and_length": True,
            "exact_byte_and_line_boundaries": True,
            "start_and_end_markers": True,
            "each_span_digest": True,
            "separator": True,
            "saved_fragment_bytes_and_digest": True,
        },
        "scope": "Provenance verification only; no scientific controls or Lean process executed",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--receipt", type=Path, help="Save the same JSON printed to stdout")
    arguments = parser.parse_args()
    output = json.dumps(verify(), indent=2) + "\n"
    if arguments.receipt is not None:
        arguments.receipt.write_text(output)
    sys.stdout.write(output)


if __name__ == "__main__":
    try:
        main()
    except (KeyError, TypeError, ValueError, OSError) as error:
        print(f"Native fragment custody check failed: {error}", file=sys.stderr)
        raise SystemExit(1) from error
