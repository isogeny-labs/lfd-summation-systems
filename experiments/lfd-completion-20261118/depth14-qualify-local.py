#!/usr/bin/env python3
"""Offline orchestration only: frozen Rust controls, never a D6/lift certificate.

On an authorized isolated Linux host, pin the actual rustc binary (not a
rustup shim), its SHA256 and exact `rustc --version --verbose` stdout file.
Run: python3 depth14-qualify-local.py --rustc /absolute/toolchain/bin/rustc
  --compiler-sha256 HEX --version-file PINNED.txt --out NEW_DIRECTORY
No download, network, CI, or paid compute. Each compile/test has a 60s wall
cap, 2 GiB address-space cap (stricter than RSS), 128 MiB per-file cap, and
2 GiB free-disk floor. Requires 3 GiB free before starting. Run sequentially
on an isolated local host. Retain every failed/capped receipt; never resume
in place. If actual platform limits are tighter, do not launch this runner.
Test counts include nested modules. Passing is fixture qualification only.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import resource
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest

GIB = 2**30
FILE_CAP = 128 * 2**20
WALL = 60
FOREST = 'recovered-depth14-20261201/forest/'
FROZEN = {
    'depth14-first-divisor-index.rs': 'aec2137173e9bd2829b45c6d9ff059f4e8f5bc68',
    'depth14-reducer-trace-controls.rs': '6d96c33fed26a393a776bf97fd9e4facc1b20f93',
    FOREST + 'lcm_forest.rs': '988c2c51fd4ed4227d5b06dd238879d81b33bfe6',
    'depth14-implicit-lift-seeds.rs': '241315dc597512f3bd57ee8c46d0a8b6b563146b',
    'depth14-quotient-lift-controls.rs': '0cb50a9dd1bf793375a83f7bf95f0fe76c9a5a22',
    'completion-requirements.json': '54c43bed76dd00a1d49d2c35ae0073d1a9d60438',
    'depth14-p65537-input-identity.json': '18c5d26e9c8dc5046d70235ca4f722ac43fe1a97',
    'depth14-p163841-input-identity.json': 'c71f73df52ccfeb0c3df1adde933dffcbcb84ce2',
    FOREST + 'depth14-p65537-D6.txt': 'c79d3976aa836ccece58c594203937ff5ef7ef92',
    FOREST + 'depth14-p163841-D6.txt': 'adef3d639b3c5c44ca42fa4ec2d1115c2259c474',
}
SUITES = [('index', 'depth14-first-divisor-index.rs', 4),
          ('trace', 'depth14-reducer-trace-controls.rs', 8),
          ('forest', FOREST + 'lcm_forest.rs', 7),
          ('seeds', 'depth14-implicit-lift-seeds.rs', 7),
          ('quotient', 'depth14-quotient-lift-controls.rs', 11)]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def blob(data):
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def checked_bytes(path, expected):
    data = path.read_bytes()
    if blob(data) != expected:
        raise ValueError('frozen blob mismatch: ' + str(path))
    return data


def snapshot(root, dest, manifest):
    for name, expected in FROZEN.items():
        data = checked_bytes(root / name, expected)
        target = dest / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        manifest[name] = {'git_blob': expected, 'sha256': digest(data)}
    req = json.loads((dest / 'completion-requirements.json').read_bytes())
    entries = req['depth14_input_certificates']
    if [x['prime'] for x in entries] != [65537, 163841]:
        raise ValueError('original prime list changed')
    for x in entries:
        p = x['prime']
        i = json.loads((dest / f'depth14-p{p}-input-identity.json').read_bytes())
        gen = (dest / FOREST / f'depth14-p{p}-D6.txt').read_bytes()
        if (x['complete'] is not False or (x['k'], x['D']) != (14, 6)
                or (i['p'], i['k'], i['D']) != (p, 14, 6)
                or x['basis_sha256'] != i['target_basis_sha256']
                or digest(gen) != i['input_sha256']):
            raise ValueError('original identity mismatch')
    return entries


def limits():
    for kind, cap in [(resource.RLIMIT_AS, 2 * GIB), (resource.RLIMIT_FSIZE, FILE_CAP)]:
        soft, hard = resource.getrlimit(kind)
        finite = [x for x in (soft, hard, cap) if x != resource.RLIM_INFINITY]
        bound = min(finite)
        resource.setrlimit(kind, (bound, bound))


def run(command, dest, name, wall=WALL):
    log = dest / (name + '.log')
    row = {'command': [str(x) for x in command], 'log': log.name,
           'status': 'not_started', 'returncode': None}
    if shutil.disk_usage(dest).free < 2 * GIB:
        row['status'] = 'free_disk_floor'
        return row
    start = time.monotonic()
    with log.open('xb') as out:
        child = subprocess.Popen(row['command'], cwd=dest, stdout=out,
                                 stderr=subprocess.STDOUT, start_new_session=True,
                                 preexec_fn=limits)
        reason = None
        try:
            while child.poll() is None:
                if time.monotonic() - start >= wall:
                    reason = 'wall_cap'
                elif shutil.disk_usage(dest).free < 2 * GIB:
                    reason = 'free_disk_floor'
                if reason:
                    break
                time.sleep(0.05)
        finally:
            if child.poll() is None:
                try:
                    os.killpg(child.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            child.wait()
        row['returncode'] = child.returncode
        if not reason and shutil.disk_usage(dest).free < 2 * GIB:
            reason = 'free_disk_floor'
        row['status'] = reason or ('ok' if child.returncode == 0 else 'nonzero')
    row['elapsed_seconds'] = time.monotonic() - start
    row['log_sha256'] = digest(log.read_bytes())
    return row


def summary_ok(data, count):
    pattern = (rb'^test result: ok\. ' + str(count).encode()
               + rb' passed; 0 failed; 0 ignored; 0 measured; 0 filtered out;')
    return len(re.findall(pattern, data, re.M)) == 1


def qualify(args):
    root = Path(__file__).resolve().parent
    dest = args.out.absolute()
    dest.mkdir(parents=False, exist_ok=False)
    report = {'schema': 'depth14.local-qualification/v1', 'status': 'incomplete',
              'scope': 'frozen synthetic controls only; 0/2 original certificates',
              'sources': {}, 'steps': [], 'suites': [], 'rng': None,
              'runner_sha256': digest(Path(__file__).read_bytes()),
              'limits': {'wall_seconds_per_process': WALL, 'address_space_bytes': 2 * GIB,
                         'file_bytes': FILE_CAP, 'free_disk_floor_bytes': 2 * GIB}}
    path = dest / 'receipt.json'
    def save():
        tmp = dest / 'receipt.tmp'
        tmp.write_text(json.dumps(report, indent=2) + '\n')
        tmp.replace(path)
    save()
    try:
        if not sys.platform.startswith('linux'):
            raise ValueError('Linux resource-limit semantics required')
        if shutil.disk_usage(dest).free < 3 * GIB:
            raise ValueError('need 3 GiB free at startup')
        src = dest / 'sources'
        report['original_requirements'] = snapshot(root, src, report['sources'])
        if not args.rustc.is_absolute():
            raise ValueError('rustc must be absolute')
        compiler = args.rustc.resolve(strict=True)
        if compiler.name != 'rustc' or digest(compiler.read_bytes()) != args.compiler_sha256:
            raise ValueError('compiler pin mismatch; use actual rustc, not a shim')
        expected = args.version_file.read_bytes()
        report['compiler'] = {'path': str(compiler), 'sha256': args.compiler_sha256,
                              'expected_version_sha256': digest(expected)}
        version = run([compiler, '--version', '--verbose'], dest, 'rustc-version')
        report['steps'].append(version); save()
        if version['status'] != 'ok' or (dest / version['log']).read_bytes() != expected:
            raise ValueError('compiler version output mismatch or capped')
        for name, source, count in SUITES:
            binary = dest / (name + '.test')
            entry = {'name': name, 'expected_tests': count, 'status': 'incomplete'}
            report['suites'].append(entry); save()
            build = run([compiler, '--edition=2021', '--test', src / source, '-o', binary], dest, name + '-build')
            entry['build'] = build; save()
            if build['status'] != 'ok':
                entry['status'] = 'build_' + build['status']; save(); continue
            entry['binary_sha256'] = digest(binary.read_bytes())
            result = run([binary, '--test-threads=1', '--nocapture'], dest, name + '-test')
            entry['test'] = result
            entry['status'] = ('fixture_pass' if result['status'] == 'ok'
                               and summary_ok((dest / result['log']).read_bytes(), count)
                               else 'test_incomplete_or_failed')
            save()
        if len(report['suites']) == len(SUITES) and all(x['status'] == 'fixture_pass' for x in report['suites']):
            report['status'] = 'fixture_pass_only'
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        report['error'] = str(error)
    finally:
        save()
    return 0 if report['status'] == 'fixture_pass_only' else 1


class ToolingControls(unittest.TestCase):
    def test_blob_and_refusal(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'x'; p.write_bytes(b'hello\n')
            self.assertEqual(blob(p.read_bytes()), 'ce013625030ba8dba906f756967f9e9ca394464a')
            self.assertEqual(checked_bytes(p, blob(p.read_bytes())), b'hello\n')
            with self.assertRaises(ValueError):
                checked_bytes(p, '0' * 40)

    def test_summary_refuses_partial(self):
        good = b'test result: ok. 4 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished\n'
        self.assertTrue(summary_ok(good, 4))
        for bad in (b'', good.replace(b'4 passed', b'3 passed'), good.replace(b'0 ignored', b'1 ignored'), good + good):
            self.assertFalse(summary_ok(bad, 4))

    def test_child_status_and_wall(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td)
            self.assertEqual(run([sys.executable, '-c', 'pass'], p, 'ok')['status'], 'ok')
            self.assertEqual(run([sys.executable, '-c', 'raise SystemExit(7)'], p, 'bad')['returncode'], 7)
            self.assertEqual(run([sys.executable, '-c', 'import time; time.sleep(5)'], p, 'cap', wall=0.1)['status'], 'wall_cap')
            with self.assertRaises(FileExistsError):
                run([sys.executable, '-c', 'pass'], p, 'ok')


if __name__ == '__main__':
    if sys.argv[1:] == ['--self-test']:
        unittest.main(argv=[sys.argv[0]])
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rustc', type=Path, required=True)
    parser.add_argument('--compiler-sha256', required=True)
    parser.add_argument('--version-file', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    raise SystemExit(qualify(parser.parse_args()))
