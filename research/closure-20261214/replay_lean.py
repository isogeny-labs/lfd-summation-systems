"""Build the Lean witness checker and replay all eight input pairs."""

import csv
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from verify_witnesses import coefficients, root


def build(out):
    subprocess.run(["bash", root / "build_replay.sh", out], check=True)
    return out / "replay"


def controls(exe, out, raw, path, p):
    def rejects(file, msg):
        result = subprocess.run(
            [exe, str(p), raw, file], capture_output=True, text=True, check=False
        )
        if result.returncode == 0 or msg not in result.stderr:
            raise RuntimeError(f"unexpected negative control: {result}")

    lines = path.read_text().splitlines()
    bad = out / "bad.csv"
    idx, a, b = map(int, lines[1].split(","))
    if idx != 0:
        raise ValueError("expected constant term")
    bad.write_text("\n".join([lines[0], f"0,{(a + 1) % p},{b}", *lines[2:]]) + "\n")
    rejects(bad, "coefficient check failed")
    bad.write_text("\n".join([lines[0], lines[1], *lines[1:]]) + "\n")
    rejects(bad, "bad certificate")
    with raw.open("r+b") as f:
        # Vary the coefficient indexed by (15,15,15,15,15).
        f.seek(4 * 15 * sum(17**i for i in range(5)))
        val = int.from_bytes(f.read(4), "little")
        f.seek(-4, 1)
        f.write(((val + 1) % p).to_bytes(4, "little"))
    rejects(path, "coefficient check failed")
    raw.write_bytes(b"")
    rejects(path, "bad tensor length")
    print(
        "rejected changed shift, duplicate row, changed tensor and truncated tensor",
        flush=True,
    )


def main():
    with (root / "coefficients.csv").open() as f:
        cases = [
            tuple(int(row[key]) for key in ("p", "a", "b", "t"))
            for row in csv.DictReader(f)
        ]
    if len(cases) != 8 or len(set(cases)) != 8:
        raise ValueError("expected eight distinct inputs")
    with TemporaryDirectory() as tmp:
        out = Path(tmp)
        exe = build(out)
        raw = out / "tensor.bin"
        for p, a, b, t in cases:
            path = root / "witnesses" / f"{p}-{a}-{b}-{t}.csv"
            if not (1 < p <= 2**32 and 17 * (p - 1) ** 2 < 2**63):
                raise ValueError("unsafe interpolation modulus")
            full = coefficients(p, a, b, t)
            if not (0 <= full.min() and full.max() < p <= 2**32):
                raise ValueError("invalid tensor")
            full.astype("<u4").tofile(raw)
            subprocess.run([exe, str(p), str(a), str(b), str(t), path, raw], check=True)
        controls(exe, out, raw, path, p)


if __name__ == "__main__":
    main()
