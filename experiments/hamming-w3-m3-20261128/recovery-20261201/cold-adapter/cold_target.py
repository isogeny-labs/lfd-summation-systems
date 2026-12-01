#!/usr/bin/env python3
"""Data-only adapter for the existing native_full_output.cpp collector.

No solver or collector is launched here. Prepare and check are intended for
an admitted one-target cold pipeline; use only frozen source and archive bytes.
"""
import argparse
import hashlib
import json
from pathlib import Path

INPUT_SHA = 'd271876bb4019a9005de2d49f941dd9d25eb2ba1a1443539078afabd37858a64'
ROW_SHA = {17: '8d30f04d5b7e7c29ddc398494da6a096abca0fd5777314278996e114b8cdddf8',
           19: 'a2bb60943ca9a783b927868c716086c33932b50221d2830616946bd5cbfcdd5b'}
BASE = {17: 783, 19: 1331}
HEADERS = {17: (17, 131081, 3, 12), 19: (19, 524327, 3, 12)}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def bind(raw, digest):
    if sha(raw) != digest:
        raise ValueError('frozen source digest mismatch')


def canonical_ints(line, width):
    vals = tuple(map(int, line.split()))
    if len(vals) != width or line != ' '.join(map(str, vals)):
        raise ValueError('noncanonical record')
    return vals


def lines(raw):
    if not raw:
        return []
    if not raw.endswith(b'\n'):
        raise ValueError('missing final LF')
    return raw.decode('ascii').split('\n')[:-1]


def parse_input(raw):
    bind(raw, INPUT_SHA)
    ls = lines(raw)
    if len(ls) != 26:
        raise ValueError('wrong frozen input length')
    cells = {}
    for n, start in [(17, 0), (19, 13)]:
        header = canonical_ints(ls[start], 4)
        if header != HEADERS[n]:
            raise ValueError('wrong frozen header')
        targets = [canonical_ints(l, 6) for l in ls[start+1:start+13]]
        cells[n] = (header, targets)
    return cells


def select(raw, n, t):
    if n not in HEADERS or not 0 <= t < 12:
        raise ValueError('invalid target')
    header, targets = parse_input(raw)[n]
    selected = targets[t]
    # read_cell returns immediately for the requested field; exactly one
    # header and row are sufficient. No solver oracle rows are consulted.
    payload = (' '.join(map(str, (*header[:3], 1))) + '\n' +
               ' '.join(map(str, selected)) + '\n').encode('ascii')
    return payload, {'n': n, 'target_index': t, 'local_index': 0,
                     'kind': 'planted' if t < 6 else 'subgroup',
                     'target': list(selected[:2]), 'expected_rows': selected[-1],
                     'parent_sha256': INPUT_SHA, 'child_sha256': sha(payload)}


def parse_rows(raw, n, panel):
    out = []
    for line in lines(raw):
        row = canonical_ints(line, 4)
        t, i, j, k = row
        if not (0 <= i <= j <= k < BASE[n]):
            raise ValueError('invalid canonical indices')
        if not (0 <= t < (12 if panel else 1)):
            raise ValueError('invalid target index')
        if out and row <= out[-1]:
            raise ValueError('duplicate or unordered row')
        out.append(row)
    return out


def check_rows(input_raw, oracle_raw, native_raw, n, t):
    _, mapping = select(input_raw, n, t)
    bind(oracle_raw, ROW_SHA[n])
    panel = parse_rows(oracle_raw, n, True)
    expected = [r[1:] for r in panel if r[0] == t]
    actual = [r[1:] for r in parse_rows(native_raw, n, False)]
    if len(expected) != mapping['expected_rows']:
        raise ValueError('archive count disagrees with manifest')
    if expected != actual:
        raise ValueError('exact witness parity failed')
    return {**mapping, 'rows': len(actual), 'native_sha256': sha(native_raw),
            'archive_sha256': ROW_SHA[n], 'exact_parity': True}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path)
    p.add_argument('n', type=int, choices=[17,19])
    p.add_argument('t', type=int, choices=range(12))
    sub = p.add_subparsers(dest='action', required=True)
    prep = sub.add_parser('prepare'); prep.add_argument('output', type=Path)
    check = sub.add_parser('check'); check.add_argument('oracle',type=Path); check.add_argument('rows',type=Path)
    a = p.parse_args(); raw = a.input.read_bytes()
    if a.action == 'prepare':
        payload, receipt = select(raw, a.n, a.t)
        with a.output.open('xb') as f:
            f.write(payload)
    else:
        receipt = check_rows(raw,a.oracle.read_bytes(),a.rows.read_bytes(),a.n,a.t)
    print(json.dumps(receipt, sort_keys=True))

if __name__ == '__main__':
    main()
