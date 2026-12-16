"""Use the joint 208-ray comparison with the 384-ray third-trace verifier."""
from bisect import bisect_right
from fractions import Fraction as F
from struct import unpack
import sys

from check_center_states import require
from check_fine_constants import log_interval


def polygon(path, n):
    with open(path, 'rb') as stream:
        ticks, h = [list(unpack(f'<{n}q', stream.read(8*n))) for _ in range(2)]
    require(sorted(set(ticks)) == ticks and ticks[0] == 0 and ticks[-1] < 1440)
    require(720 in ticks and min(h) > 0)
    g = [min(h[i], h[-i]) for i in range(n)]
    return ticks+[1440], g+[g[0]]


def ratio(source, dest):
    x, a = source
    y, b = dest
    maximum = F(0)
    for i, t in enumerate(x[:-1]):
        j = bisect_right(y, t)-1
        den = (y[j+1]-y[j])*a[i]
        num = (y[j+1]-t)*b[j]+(t-y[j])*b[j+1]
        maximum = max(maximum, F(num, den))
    return maximum


def check(path208, path384):
    a, b = polygon(path208, 208), polygon(path384, 384)
    u, v = ratio(a, b), ratio(b, a)
    require(u < F('1.000025') and v < F('1.000131'))
    require(u*v < F('1.000156'))
    frame = F('4.084141')
    scale = F('1.185')*F('.568')*F('1.000156')**2
    require(275*F('.482')*F('.97')**3*scale**3 < F('.542')*frame**3)
    lo, hi = log_interval(frame)
    print("polygon ratios", u, v)
    for target, cutoff in [('24.8152561', 608602), ('24.8152219', 1506775)]:
        x, y = log_interval(F(target)/(F('1.00000001')*F('24.815198478')))
        require((cutoff-1)*y < lo < hi < cutoff*x)
        print(target, "both signs excluded from delay", cutoff)


if __name__ == '__main__':
    check(*sys.argv[1:])
