"""Rebuild sampled depth-zero and depth-one cycle rows with Python integers."""
import sys
from functools import lru_cache

import numpy as np

from check_cycle_obstruction import PAIRS, STRIDE, UNIT, require
from check_nine_cycle import OFFSETS
from check_queue_products import F, J, S


def trunc(x, d):
    return np.sign(x)*(abs(x)//d)


def sample(data, paths):
    raw = np.memmap(data, dtype="<i8", mode="r")
    f = np.array(F, dtype=object)
    require(np.array_equal(raw[:288], f.reshape(-1)))
    require(np.array_equal(raw[288:300], J))
    start = 300+2*11**2
    end = start+PAIRS*2*2*4*2
    edges = raw[start:end].reshape(PAIRS, 2, 2, 4, 2)
    table = raw[end:].reshape(3, PAIRS, 3, 12, 12)

    @lru_cache(None)
    def parent(s, r):
        return trunc(table[s+1, r].astype(object)*UNIT, 2*10**12)

    def step(s, r, bit, child):
        # Derive the carry and digit directly, without the grouped x index.
        total = np.zeros((3, 12, 12), dtype=object)
        for k in (0, 1):
            row = np.zeros_like(total)
            for i in (0, 1):
                t, j = divmod(s+1+k-bit-i, 2)
                for target, weight in edges[r, i, j]:
                    if weight:
                        row += int(weight)*child(t, int(target))
            a, b, c = trunc(row, UNIT)
            mixed = a+2*b+c
            pushed = [4*a, -2*(a+b), mixed] if k else [mixed, -2*(b+c), 4*c]
            total += f[k] @ np.array(pushed, dtype=object)
        return trunc(total, S)

    count = 0
    rays = range(0, PAIRS, STRIDE)
    for i, path in enumerate(paths):
        rate = 24816940+OFFSETS[i]

        @lru_cache(None)
        def seed(s, r):
            original = parent(s, r) @ f[0]
            return trunc(rate*original, 25000000*S)-step(s, r, 0, parent)

        rows = np.memmap(path, dtype="<i8", mode="r",
                         shape=(2, 3, len(rays), 3, 12, 12))
        for s in (-1, 0, 1):
            for slot in (0, 1, len(rays)//2, len(rays)-1):
                r = rays[slot]
                require(np.array_equal(seed(s, r), rows[0, s+1, slot]))
                bit = (1024 >> i)//513
                require(np.array_equal(step(s, r, bit, seed), rows[1, s+1, slot]))
                count += 2
    print(count, "integer rows reproduced,", count*432, "entries")


if __name__ == '__main__':
    require(len(sys.argv) == 11)
    sample(sys.argv[1], sys.argv[2:])
