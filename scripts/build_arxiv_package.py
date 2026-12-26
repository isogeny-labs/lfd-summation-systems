"""Assemble and verify the arXiv source bundle for the curve-bounds manuscript.

arXiv takes LaTeX source, not a PDF, and builds it with its own TeX Live. This
script gathers the sources the manuscript actually needs, compiles them in
isolation so that a missing input fails here rather than at arXiv, checks the
result against the committed PDF, and writes a reproducible tarball.

The bundle is assembled rather than committed: copying the manuscript and its
figures into the repository a second time would drift from the canonical ones.

Usage:  python3 scripts/build_arxiv_package.py [--out DIR] [--keep]
"""
from pathlib import Path
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tarfile, tempfile

ROOT = Path(__file__).resolve().parent.parent
PAPER = ROOT / 'paper'
MAIN = 'curve-lfd-bounds.tex'
# arXiv's TeX help says plainly: "You should not use \pdfoutput to change the
# output format." Its AutoTeX picks pdflatex itself, and PDF figures are
# supported there. So the line is NOT injected by default. Older advice to add
# it is widespread and out of date; --pdfoutput remains as an escape hatch for
# the one failure it would fix, AutoTeX choosing DVI mode and rejecting the
# PDF figures.
PDFOUTPUT = '\\pdfoutput=1'
# Fixed epoch, as the manuscript build uses, so the tarball is reproducible.
EPOCH = 1793318400


def referenced_inputs(tex):
    """The \\input files and \\includegraphics targets the manuscript names."""
    inputs = re.findall(r'\\input\{([^}]+)\}', tex)
    figures = re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', tex)
    return inputs, figures


def assemble(stage, inject_pdfoutput, report):
    tex = (PAPER / MAIN).read_text()
    inputs, figures = referenced_inputs(tex)

    lines = tex.split('\n')
    if inject_pdfoutput and not any(l.startswith('\\pdfoutput') for l in lines[:5]):
        # Only on request: the canonical source must not carry it either, since
        # its sha256 is pinned in the ePrint submission sheet.
        lines.insert(1, PDFOUTPUT)
        report['pdfoutput_injected'] = True
    else:
        report['pdfoutput_injected'] = False
    (stage / MAIN).write_text('\n'.join(lines))

    missing = []
    for name in inputs:
        src = PAPER / (name if name.endswith('.tex') else name + '.tex')
        if not src.exists():
            missing.append(str(src.relative_to(ROOT)))
            continue
        shutil.copy2(src, stage / src.name)
    for name in figures:
        src = PAPER / name
        if not src.exists():
            missing.append(str(src.relative_to(ROOT)))
            continue
        dest = stage / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)

    report['inputs'] = sorted(inputs)
    report['figures'] = sorted(figures)
    report['missing'] = missing
    unused = sorted(p.name for p in (PAPER / 'figures').iterdir()
                    if f'figures/{p.name}' not in figures)
    report['figures_in_repo_not_used'] = unused
    return not missing


def compile_isolated(stage, report):
    """Compile with the staged tree as the only source, as arXiv does.

    TEXINPUTS is pinned to the staged directory so that a file left behind in
    paper/ cannot silently satisfy an \\input.
    """
    env = dict(os.environ, SOURCE_DATE_EPOCH=str(EPOCH), FORCE_SOURCE_DATE='1',
               TZ='UTC', TEXINPUTS=f'{stage}:')
    log = ''
    for _ in range(3):
        run = subprocess.run(
            ['pdflatex', '-no-shell-escape', '-interaction=nonstopmode',
             '-halt-on-error', MAIN],
            cwd=stage, env=env, text=True, capture_output=True)
        log = run.stdout + run.stderr
        if run.returncode != 0:
            report['compile'] = 'failed'
            report['compile_tail'] = log[-3000:]
            return False
    report['compile'] = 'passed'
    report['overfull_boxes'] = len(re.findall(r'Overfull \\[hv]box', log))
    report['latex_warnings'] = len(re.findall(r'^LaTeX Warning:', log, re.M))
    report['undefined'] = len(re.findall(r'Citation .* undefined|Reference .* undefined', log))
    return True


def pdf_pages(path):
    out = subprocess.check_output(['pdfinfo', str(path)], text=True)
    return int(re.search(r'^Pages:\s+(\d+)', out, re.M).group(1))


def pdf_words(path, workdir):
    txt = workdir / (path.stem + '.txt')
    subprocess.run(['pdftotext', str(path), str(txt)], check=True)
    body = txt.read_text(errors='ignore')
    return body.split(), body


def compare_with_committed(stage, report, workdir):
    """The bundle must rebuild the manuscript, not merely compile."""
    built = stage / 'curve-lfd-bounds.pdf'
    committed = PAPER / 'curve-lfd-bounds.pdf'
    report['pages_built'] = pdf_pages(built)
    report['pages_committed'] = pdf_pages(committed)
    bw, btxt = pdf_words(built, workdir)
    cw, ctxt = pdf_words(committed, workdir)
    report['words_built'] = len(bw)
    report['words_committed'] = len(cw)
    # A font fallback that breaks T1 ligatures shows up here, not in the log.
    report['ligature_built'] = btxt.count('prime-field')
    report['ligature_committed'] = ctxt.count('prime-field')
    report['text_identical'] = (bw == cw)
    ok = (report['pages_built'] == report['pages_committed']
          and report['ligature_built'] == report['ligature_committed']
          and report['ligature_built'] > 0)
    return ok


def write_tarball(stage, out, report):
    """Deterministic tarball: sorted names, fixed mtime and ownership."""
    names = sorted(p.relative_to(stage).as_posix()
                   for p in stage.rglob('*')
                   if p.is_file() and p.suffix in {'.tex', '.pdf'}
                   and p.name != 'curve-lfd-bounds.pdf')
    tar_path = out / 'arxiv-curve-lfd-bounds.tar'
    with tarfile.open(tar_path, 'w', format=tarfile.GNU_FORMAT) as tar:
        for name in names:
            info = tar.gettarinfo(stage / name, arcname=name)
            info.mtime, info.uid, info.gid = EPOCH, 0, 0
            info.uname = info.gname = ''
            with open(stage / name, 'rb') as handle:
                tar.addfile(info, handle)
    gz_path = out / 'arxiv-curve-lfd-bounds.tar.gz'
    subprocess.run(['gzip', '-n', '-9', '-f', str(tar_path)], check=True)
    report['files'] = names
    report['tarball'] = str(gz_path)
    report['tarball_bytes'] = gz_path.stat().st_size
    report['tarball_sha256'] = hashlib.sha256(gz_path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', default=str(ROOT / 'build' / 'arxiv'))
    parser.add_argument('--keep', action='store_true',
                        help='keep the staged tree for inspection')
    parser.add_argument('--pdfoutput', action='store_true',
                        help="inject \\pdfoutput=1; only if arXiv's AutoTeX "
                             'picks DVI mode and rejects the PDF figures')
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    for tool in ('pdflatex', 'pdfinfo', 'pdftotext', 'gzip'):
        if not shutil.which(tool):
            print(json.dumps({'status': 'failed', 'reason': f'{tool} not installed'}))
            return 1

    report = {}
    work = Path(tempfile.mkdtemp(prefix='arxiv-'))
    stage = work / 'bundle'
    stage.mkdir()
    try:
        if not assemble(stage, args.pdfoutput, report):
            report['status'] = 'failed: referenced source missing'
        elif not compile_isolated(stage, report):
            report['status'] = 'failed: the bundle does not compile on its own'
        elif not compare_with_committed(stage, report, work):
            report['status'] = 'failed: the bundle does not reproduce the manuscript'
        else:
            write_tarball(stage, out, report)
            report['status'] = 'passed'
        if args.keep:
            kept = out / 'bundle'
            shutil.rmtree(kept, ignore_errors=True)
            shutil.copytree(stage, kept)
            report['staged_tree'] = str(kept)
    finally:
        if not args.keep:
            shutil.rmtree(work, ignore_errors=True)
        else:
            shutil.rmtree(work, ignore_errors=True)
    print(json.dumps(report, indent=2))
    return 0 if report.get('status') == 'passed' else 1


if __name__ == '__main__':
    sys.exit(main())
