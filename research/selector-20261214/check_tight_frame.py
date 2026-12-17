"""Sharpen the linked comparison on the same 208-ray mesh."""
import sys
from fractions import Fraction
from struct import unpack

import numpy as np

import check_trace_frame as frame


def linked(path):
    # Same proof and low blocks, with narrower angular sectors.
    frame.N = 208
    frame.GRID = 24
    frame.SCALE = 100
    with open(path, 'rb') as stream:
        ticks, h = [unpack('<208q', stream.read(8*208)) for _ in range(2)]
    vertices = []
    for i, t in enumerate(ticks):
        x, y = (360, t-360) if t < 720 else (1080-t, 360)
        vertices.append((x*frame.SCALE*frame.S, y*frame.SCALE*frame.S,
                         360*min(h[i], h[-i])))

    def profiles(maps):
        result = np.array(frame.profiles(vertices, maps), dtype=np.int64)
        assert result.shape == (192*len(maps), 2, 64)
        assert 0 <= result.min() and result.max() < 3300000
        return result

    base = profiles(['identity'])
    # Base times linked, times 64, times the scale in the comparison.
    assert base.max() < 1100000 and 1100000*3300000*64*12029 < 2**63
    total = 0
    for maps in ([None], [-8], [0], [-4], [-3, -2]):
        left = base.reshape(96, 2, 2, 64).repeat(len(maps), axis=0)
        both = np.concatenate([left.reshape(-1, 2, 64), profiles(maps)], axis=2)
        for d in range(64):
            upper = both[:, 0, d:d+64] @ base[:, 0].T
            lower = both[:, 1, d+1:d+65] @ base[:, 1].T
            assert np.all(10000*upper < 12029*lower)
            total += upper.size
    assert total == 14155776
    print(total, 'linked grid checks passed')


if __name__ == '__main__':
    linked(sys.argv[1])
    assert Fraction('120.774018') * Fraction('1.2029')**3 < Fraction('.54004') * Fraction('7.3015')**3
