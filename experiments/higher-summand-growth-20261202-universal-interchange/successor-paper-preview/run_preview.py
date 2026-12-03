#!/usr/bin/env python3
"""Source-bound, offline layout preview. Never replaces publication outputs."""

from pathlib import Path
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import time


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--attempt", type=int, default=1)
    args = parser.parse_args()
    lane = Path(__file__).resolve().parent
    root = lane.parents[2]
    paper = root / "paper"
    output = Path("/tmp/lfd-n49-paper-preview") / f"attempt-{args.attempt}"
    output.mkdir(parents=True, exist_ok=False)
    runtime_path = lane.parent / "publication-refresh/offline-runtime.json"
    runtime = json.loads(runtime_path.read_text())
    for entry in runtime["configuration_files"] + runtime["map_inputs"]:
        assert sha(Path(entry["path"])) == entry["sha256"], entry["path"]
    assert list(Path("/tmp/lfd-offline-texfmt").rglob("pdflatex.fmt"))
    env = dict(os.environ)
    env.update(runtime["environment_overrides"])
    env.update(SOURCE_DATE_EPOCH="1793318400", FORCE_SOURCE_DATE="1", TZ="UTC")
    compiler = "/usr/bin/pdflatex"
    version = subprocess.check_output([compiler, "--version"], text=True).splitlines()[0]
    assert version == runtime["compiler"]
    tex = (paper / "curve-lfd-bounds.tex").read_text()
    inputs = [paper / "curve-lfd-bounds.tex"]
    inputs += [paper / (name + ".tex") for name in re.findall(r"\\input\{([^}]+)\}", tex)]
    inputs += [paper / name for name in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", tex)]
    protected = inputs + [
        paper / "curve-lfd-bounds.pdf",
        paper / "proof-status.json",
        paper / "README.md",
        paper / "eprint-curve-lfd-bounds/EPRINT.md",
        paper / "eprint-curve-lfd-bounds/eprint-abstract.txt",
        root / "docs/proofs/N8-higher-summand-growth.md",
        root / "experiments/ic-curve-paper/verification.json",
        root / "experiments/ic-lean/verification.json",
    ]
    before = {str(p.relative_to(root)): sha(p) for p in protected}
    assert r"\newcommand{\LEANDECLS}{679}" in (paper / "curve-sweep-data.tex").read_text()
    command = [compiler, "-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error",
               "-recorder", "-output-directory", str(output), "curve-lfd-bounds.tex"]
    stages = []
    for number in range(1, 4):
        started = time.monotonic()
        run = subprocess.run(command, cwd=paper, env=env, text=True, capture_output=True)
        stdout = output / f"pass-{number}-stdout.log"
        stderr = output / f"pass-{number}-stderr.log"
        stdout.write_text(run.stdout)
        stderr.write_text(run.stderr)
        log = output / "curve-lfd-bounds.log"
        saved_log = output / f"pass-{number}-tex.log"
        if log.is_file():
            shutil.copyfile(log, saved_log)
        stages.append({"pass": number, "command": command, "cwd": str(paper),
                       "exit_code": run.returncode, "elapsed_seconds": round(time.monotonic()-started, 3),
                       "stdout_path": str(stdout), "stdout_sha256": sha(stdout),
                       "stderr_path": str(stderr), "stderr_sha256": sha(stderr),
                       "tex_log_path": str(saved_log),
                       "tex_log_sha256": sha(saved_log) if saved_log.is_file() else None})
        print(json.dumps({"preview_pass": number, "exit_code": run.returncode}), flush=True)
        if run.returncode:
            break
    final_log = (output / "curve-lfd-bounds.log").read_text(errors="replace")
    warnings = re.findall(r"(?:LaTeX|Package [^\n]+) Warning:[^\n]*", final_log)
    overfull = re.findall(r"Overfull \\[hv]box[^\n]*", final_log)
    references = re.findall(r"[^\n]*(?:undefined|Rerun to get cross-references right|multiply defined)[^\n]*", final_log, re.I)
    trace_inputs = {}
    for line in (output / "curve-lfd-bounds.fls").read_text().splitlines():
        if not line.startswith("INPUT "):
            continue
        path = Path(line[6:])
        if not path.is_absolute():
            path = paper / path
        path = path.resolve()
        if path.is_file() and not path.is_relative_to(output):
            trace_inputs[str(path)] = sha(path)
    pdf = output / "curve-lfd-bounds.pdf"
    info = None
    page_count = None
    if pdf.is_file():
        info_command = [shutil.which("pdfinfo"), str(pdf)]
        info = subprocess.check_output(info_command, text=True)
        (output / "pdfinfo.txt").write_text(info)
        page_count = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
        subprocess.run([shutil.which("pdftotext"), "-layout", str(pdf),
                        str(output / "curve-lfd-bounds.txt")], check=True)
    after = {str(p.relative_to(root)): sha(p) for p in protected}
    assert before == after, "A protected canonical input/output changed during preview"
    report = {
        "scope": "PRELIMINARY LAYOUT PREVIEW ONLY; not canonical PDF/publication qualification or hosted Lean evidence",
        "status": "compiled with diagnostics" if warnings or overfull or references else "compiled without final layout diagnostics",
        "attempt": args.attempt,
        "compiler": version,
        "compiler_sha256": sha(Path(compiler).resolve()),
        "runtime_receipt": str(runtime_path.relative_to(root)),
        "runtime_receipt_sha256": sha(runtime_path),
        "environment_overrides": {**runtime["environment_overrides"], "SOURCE_DATE_EPOCH": "1793318400", "FORCE_SOURCE_DATE": "1", "TZ": "UTC"},
        "historical_LEANDECLS": 679,
        "script_sha256": sha(Path(__file__)),
        "direct_input_sha256": {str(p.relative_to(root)): sha(p) for p in inputs},
        "protected_canonical_files_sha256": before,
        "protected_canonical_files_unchanged": before == after,
        "recorded_file_input_sha256": dict(sorted(trace_inputs.items())),
        "passes": stages,
        "all_three_passes_exit_zero": len(stages) == 3 and all(s["exit_code"] == 0 for s in stages),
        "final_latex_warnings": warnings,
        "final_overfull_boxes": overfull,
        "final_reference_diagnostics": references,
        "page_count": page_count,
        "preview_pdf": str(pdf),
        "preview_pdf_sha256": sha(pdf) if pdf.is_file() else None,
        "final_tex_log_sha256": sha(output / "curve-lfd-bounds.log"),
        "visual_inspection": "pending; separate receipt will identify inspected pages"
    }
    report_path = lane / f"attempt-{args.attempt}-build.json"
    report_path.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({"receipt": str(report_path.relative_to(root)), "pages": page_count,
                      "warnings": warnings, "overfull": overfull, "reference_diagnostics": references,
                      "preview_pdf_sha256": report["preview_pdf_sha256"]}, indent=2), flush=True)


if __name__ == "__main__":
    main()
