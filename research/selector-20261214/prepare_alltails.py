"""Precompute endpoint balls and finite continuations for nine-bit prefixes."""
from fractions import Fraction as Q
from itertools import product
import sys

import numpy as np

from check_queue_products import S, require, word
from check_signed_parent import read_candidate, upper
from check_weighted_schur import LEFT, RIGHT

SCALE = 2**34


def emit(y, d):
    require(d > 0 and max(abs(v) for v in y.flat) <= d)
    print(*(v*SCALE//d for v in y.flat))


def main(path, n=128):
    u = read_candidate(path, n)[0][0]
    for m, cap in [(LEFT, 11), (RIGHT, 18)]:
        require(max(sum(map(abs, r)) for r in m) < cap*256)
        for r in m:
            print(*r)
    for bits in product((0, 1), repeat=9):
        g = np.array(word(bits), dtype=object)
        a, x, y = g[0, 0], g[0, 1:], g[1:, 0]
        h = 10**6 - upper(x @ u, a*S)
        require(a > 0 and h > 0)
        z = (a*g[1:, 1:] - y[:, None]*x) @ u
        t, den = 10**6*z, h*a*a*S
        require(max(abs(t).sum(axis=0)) < den)
        require(sum(abs(y)) < a)
        emit(t, den)
        for width in range(3):
            for suffix in product((0, 1), repeat=width):
                g = np.array(word(bits+suffix), dtype=object)
                emit(g[:, 0], g[0, 0])


if __name__ == "__main__":
    require(3*781001 < 3*2**20)
    require((1 + Q(10, 3)*Q(26, 100))*(1 + Q(10, 3)*Q(25, 100))
            + 11*Q(99, 1000) < 5)
    if len(sys.argv) != 2 and sys.argv[2:] != ["--retuned208"]:
        raise SystemExit("usage: prepare_alltails.py CANDIDATE [--retuned208]")
    main(sys.argv[1], 208 if sys.argv[2:] else 128)
