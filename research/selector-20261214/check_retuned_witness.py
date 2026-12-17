"""Test a fixed unweighted signed parent on delays 18 through 21."""
from fractions import Fraction as Q
from math import ceil, floor
import sys

from check_queue_products import require, word

INTERVALS = (
    (-38346020, -38345914),
    (-51076542, -51076458),
    (-55178781, -55178712),
    (-70996629, -70996569),
)


def check(path):
    with open(path, encoding="ascii") as stream:
        coeff = [list(map(int, line.split())) for line in stream]
    require(len(coeff) == 12 and all(len(row) == 12 for row in coeff))
    for c, interval in enumerate(INTERVALS, 18):
        g = word((0, 0)+(1,)*(c-15))
        mass = sum(abs(v) for row in g for v in row)
        require(0 < mass < 6*g[0][0])
        # Zero twist. The direction (1,-1) costs four entry errors.
        center = sum(coeff[i][j]*g[j][i] for i in range(12) for j in range(12))
        error = 4*781001*mass
        scale = Q(10**12, 2**58*g[0][0])
        lo, hi = floor((center-error)*scale), ceil((center+error)*scale)
        require((lo, hi) == interval and hi < 0)
        print(c, lo, hi)


if __name__ == "__main__":
    check(sys.argv[1])
